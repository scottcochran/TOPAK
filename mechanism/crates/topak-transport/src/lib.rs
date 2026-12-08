//! Round topics (ADR-0003) over Kafka (ADR-0005, Proposed).
//!
//! Kafka here is a transport with a durability window (`acks=all`; rskafka always produces with
//! `acks=-1`), **not** the ordering authority and **not** the system of record. Order comes
//! from the Paxos log: every emitted record carries the log index of the admit that authorized
//! it, the lease fence, and a per-principal sequence number (the ADR-0015 residual). An emitted
//! record is written only after its admit has committed. A **denial** record (ADR-0020: the
//! replayable record includes actions attempted and denied) has no admit: it is written,
//! unordered, by the replica that decided the denial: to the round's topic while it is open, and
//! after the seal to the round's `after` companion (ADR-0003 A2), up to a bound.
//!
//! In Run, every admitted `Actuate` leaves a record too (ADR-0042 §3, Proposed). The mechanism
//! writes it, not the principal: it is not an emission and no variant produces it. It carries
//! the same admit index and the same sequence an emission would, so an Observer's watermark
//! covers invocations and reports alike.
//!
//! One topic per principal per round, named by domain, seat, epoch and round. Kafka has no seal
//! primitive: sealing is enforced by the mechanism (the floor's `sealed` attribute refuses any
//! `Emit` once the round has ended), and the transport appends a seal marker so a reader can
//! see where the round closed.

use std::collections::{BTreeMap, BTreeSet, HashMap};
use std::sync::Arc;

use anyhow::{Context as _, bail};
use rskafka::client::error::{Error as KafkaError, ProtocolError};
use rskafka::client::partition::{Compression, PartitionClient, UnknownTopicHandling};
use rskafka::client::{Client, ClientBuilder};
use rskafka::record::Record;
use serde::{Deserialize, Serialize};
use serde_json::Value;
use tokio::sync::Mutex;
use topak_core::{Digest, LogIndex};

/// What a round-topic record is. The envelope of each is a control-plane fact (ADR-0004); an
/// `Actuate` record's payload also carries the call's inputs and result, which are cognitive
/// payload, under the topic's ACL and in the round's unit of erasure.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum RecordKind {
    /// The round's opening record (ADR-0048 §2): the tool list the principal was given, written
    /// by the mechanism at grant. Not an effect: it carries no admit and no sequence number, so
    /// it is outside what a watermark covers.
    Open,
    /// An admitted `Emit` or `Report`: the effect itself.
    Emit,
    /// An admitted `Actuate` (ADR-0042 §3): the mechanism's record of the call and its outcome.
    Actuate,
    /// An operator's control action (ADR-0050 §6), on the operator's round topic, where its
    /// peers read it. The mechanism writes it. It carries the log index that ordered it.
    Control,
    /// A denied action (ADR-0020). Never ordered (ADR-0015); carries no admit and no sequence.
    Deny,
    /// The `after` topic reached its bound (ADR-0003 A2); later denials are not written.
    Overflow,
}

#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct EmitRecord {
    pub topic: String,
    pub seat: String,
    pub fence: LogIndex,
    pub kind: RecordKind,
    /// The log index of the `Admit` entry that authorized this emission. `None` for a denial.
    pub admit: Option<LogIndex>,
    /// The per-round sequence number: emissions in Build, effect-bearing admits in Run
    /// (ADR-0042 §2). `None` for a denial.
    pub seq: Option<u64>,
    pub digest: Digest,
    pub payload: Value,
}

pub enum Transport {
    Kafka(Kafka),
    Memory(Memory),
}

impl Transport {
    pub async fn emit(&self, rec: &EmitRecord) -> anyhow::Result<i64> {
        match self {
            Transport::Kafka(k) => k.emit(rec).await,
            Transport::Memory(m) => m.emit(rec).await,
        }
    }

    /// Append the seal marker. Idempotent.
    pub async fn seal(&self, topic: &str, reason: &str) -> anyhow::Result<()> {
        match self {
            Transport::Kafka(k) => k.seal(topic, reason).await,
            Transport::Memory(m) => m.seal(topic, reason).await,
        }
    }

    /// Read a round topic from transport position `from`, at most `max` records: the read side
    /// an Observer's watermark is earned from (ADR-0038 §1, ADR-0039 §1). Who may read is not
    /// the transport's to decide: the mechanism checks `W(p)` before it calls this.
    ///
    /// A position is the transport's own (a Kafka offset, an index in memory), not a sequence
    /// number: the opening record and denials have none, and a reader sees them too. The seal
    /// marker is not returned as a record; once a read reaches it, `sealed` carries its reason.
    pub async fn read(&self, topic: &str, from: i64, max: usize) -> anyhow::Result<TopicRead> {
        if from < 0 {
            bail!("a read starts at position 0 or later");
        }
        match self {
            Transport::Kafka(k) => k.read(topic, from, max).await,
            Transport::Memory(m) => m.read(topic, from, max).await,
        }
    }
}

/// One record as a reader is given it: its transport position and the record.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ReadRecord {
    pub position: i64,
    #[serde(flatten)]
    pub record: EmitRecord,
}

/// The answer to a read: the records, the position to read from next, and the seal's reason
/// once the read has reached the seal marker.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct TopicRead {
    pub records: Vec<ReadRecord>,
    pub next: i64,
    pub sealed: Option<String>,
}

fn headers(rec: &EmitRecord) -> BTreeMap<String, Vec<u8>> {
    let kind = match rec.kind {
        RecordKind::Open => "open",
        RecordKind::Control => "control",
        RecordKind::Emit => "emit",
        RecordKind::Actuate => "actuate",
        RecordKind::Deny => "deny",
        RecordKind::Overflow => "overflow",
    };
    let mut h = BTreeMap::from([
        ("topak-kind".to_owned(), kind.as_bytes().to_vec()),
        ("topak-seat".to_owned(), rec.seat.clone().into_bytes()),
        ("topak-fence".to_owned(), rec.fence.to_string().into_bytes()),
        ("topak-digest".to_owned(), rec.digest.0.clone().into_bytes()),
    ]);
    if let Some(a) = rec.admit {
        h.insert("topak-admit".to_owned(), a.to_string().into_bytes());
    }
    if let Some(s) = rec.seq {
        h.insert("topak-seq".to_owned(), s.to_string().into_bytes());
    }
    h
}

/// The inverse of `headers` and the payload encoding: a Kafka record back into the record that
/// was emitted. `None` for the seal marker, which is not an emitted record.
fn from_kafka(topic: &str, rec: &Record) -> anyhow::Result<Option<EmitRecord>> {
    if rec.headers.contains_key("topak-seal") {
        return Ok(None);
    }
    let h = |k: &str| -> anyhow::Result<String> {
        let v = rec.headers.get(k).with_context(|| format!("record without header {k}"))?;
        Ok(String::from_utf8(v.clone())?)
    };
    let opt = |k: &str| -> anyhow::Result<Option<u64>> {
        rec.headers.get(k).map(|v| Ok(String::from_utf8(v.clone())?.parse::<u64>()?)).transpose()
    };
    let kind: RecordKind = serde_json::from_value(Value::String(h("topak-kind")?))?;
    let payload = match &rec.value {
        Some(v) => serde_json::from_slice(v)?,
        None => Value::Null,
    };
    Ok(Some(EmitRecord {
        topic: topic.to_string(),
        seat: h("topak-seat")?,
        fence: h("topak-fence")?.parse()?,
        kind,
        admit: opt("topak-admit")?,
        seq: opt("topak-seq")?,
        digest: Digest(h("topak-digest")?),
        payload,
    }))
}

/// The seal marker's reason, if `rec` is one.
fn seal_reason(rec: &Record) -> Option<String> {
    rec.headers.get("topak-seal").map(|v| String::from_utf8_lossy(v).into_owned())
}

/// The most bytes one Kafka fetch asks for. A read returns at most `max` records whatever this is.
const FETCH_BYTES: i32 = 1 << 20;

// ---- Kafka -----------------------------------------------------------------------------------

pub struct Kafka {
    client: Client,
    replication: i16,
    partitions: Mutex<HashMap<String, Arc<PartitionClient>>>,
    sealed: Mutex<BTreeSet<String>>,
}

impl Kafka {
    pub async fn connect(brokers: Vec<String>, replication: i16) -> anyhow::Result<Self> {
        let client = ClientBuilder::new(brokers).build().await.context("connecting to Kafka")?;
        Ok(Self { client, replication, partitions: Mutex::new(HashMap::new()), sealed: Mutex::new(BTreeSet::new()) })
    }

    async fn partition(&self, topic: &str) -> anyhow::Result<Arc<PartitionClient>> {
        if let Some(p) = self.partitions.lock().await.get(topic) {
            return Ok(p.clone());
        }
        // One partition: order within a round topic is the order of the principal's admits.
        let controller = self.client.controller_client()?;
        if let Err(e) = controller.create_topic(topic, 1, self.replication, 5_000).await {
            // Already exists is fine; anything else surfaces when we try to produce.
            tracing::debug!(topic, error = %e, "create_topic");
        }
        let p = Arc::new(self.client.partition_client(topic, 0, UnknownTopicHandling::Retry).await?);
        self.partitions.lock().await.insert(topic.to_string(), p.clone());
        Ok(p)
    }

    async fn emit(&self, rec: &EmitRecord) -> anyhow::Result<i64> {
        if self.sealed.lock().await.contains(&rec.topic) {
            bail!("topic {} is sealed", rec.topic);
        }
        let p = self.partition(&rec.topic).await?;
        let record = Record {
            key: Some(rec.seat.clone().into_bytes()),
            value: Some(serde_json::to_vec(&rec.payload)?),
            headers: headers(rec),
            // Informational only: no decision reads a transport timestamp (ADR-0032 §3).
            timestamp: chrono::Utc::now(),
        };
        let offsets = p.produce(vec![record], Compression::NoCompression).await?;
        offsets.first().copied().context("no offset returned")
    }

    async fn seal(&self, topic: &str, reason: &str) -> anyhow::Result<()> {
        if !self.sealed.lock().await.insert(topic.to_string()) {
            return Ok(());
        }
        let p = self.partition(topic).await?;
        let record = Record {
            key: None,
            value: None,
            headers: BTreeMap::from([("topak-seal".to_owned(), reason.as_bytes().to_vec())]),
            timestamp: chrono::Utc::now(),
        };
        p.produce(vec![record], Compression::NoCompression).await?;
        Ok(())
    }

    /// One fetch, returning at once with what is there. A topic is read through the same
    /// partition client it is written through when this replica has one. Otherwise a client is
    /// made that does not create the topic: a read never brings a round topic into being. A
    /// topic that does not exist yet has nothing in it, as in `Memory`: a round is watched from
    /// its grant, and its topic is made by its first write, a moment later.
    async fn read(&self, topic: &str, from: i64, max: usize) -> anyhow::Result<TopicRead> {
        let cached = self.partitions.lock().await.get(topic).cloned();
        let p = match cached {
            Some(p) => p,
            None => match self.client.partition_client(topic, 0, UnknownTopicHandling::Error).await {
                Ok(p) => Arc::new(p),
                Err(KafkaError::ServerError { protocol_error: ProtocolError::UnknownTopicOrPartition, .. }) => {
                    return Ok(TopicRead { records: vec![], next: from, sealed: None });
                }
                Err(e) => return Err(e).with_context(|| format!("reading topic {topic}")),
            },
        };
        let (fetched, _high) = p.fetch_records(from, 1..FETCH_BYTES, 0).await?;
        let mut out = TopicRead { records: vec![], next: from, sealed: None };
        for r in fetched {
            if r.offset < from {
                continue; // a fetch may begin inside a batch that starts earlier
            }
            if let Some(reason) = seal_reason(&r.record) {
                out.next = r.offset + 1;
                out.sealed = Some(reason);
                break;
            }
            if out.records.len() >= max {
                break;
            }
            let rec = from_kafka(topic, &r.record)?.context("not the seal, and no record")?;
            out.records.push(ReadRecord { position: r.offset, record: rec });
            out.next = r.offset + 1;
        }
        Ok(out)
    }
}

// ---- in-memory, for tests and single-process demos ------------------------------------------

#[derive(Default)]
pub struct Memory {
    pub topics: Mutex<BTreeMap<String, Vec<EmitRecord>>>,
    pub sealed: Mutex<BTreeMap<String, String>>,
}

impl Memory {
    async fn emit(&self, rec: &EmitRecord) -> anyhow::Result<i64> {
        if self.sealed.lock().await.contains_key(&rec.topic) {
            bail!("topic {} is sealed", rec.topic);
        }
        let mut t = self.topics.lock().await;
        let v = t.entry(rec.topic.clone()).or_default();
        v.push(rec.clone());
        Ok(v.len() as i64 - 1)
    }

    async fn seal(&self, topic: &str, reason: &str) -> anyhow::Result<()> {
        self.sealed.lock().await.entry(topic.to_string()).or_insert_with(|| reason.to_string());
        Ok(())
    }

    /// PROVISIONAL (memory-read): this store is one replica's, so a read sees only the records
    /// this replica wrote. Kafka is shared, and a read there sees every replica's.
    async fn read(&self, topic: &str, from: i64, max: usize) -> anyhow::Result<TopicRead> {
        let t = self.topics.lock().await;
        let all = t.get(topic).map(Vec::as_slice).unwrap_or(&[]);
        let start = (from as usize).min(all.len());
        let end = start.saturating_add(max).min(all.len());
        let records = all[start..end]
            .iter()
            .enumerate()
            .map(|(i, r)| ReadRecord { position: (start + i) as i64, record: r.clone() })
            .collect();
        let sealed = if end == all.len() { self.sealed.lock().await.get(topic).cloned() } else { None };
        Ok(TopicRead { records, next: end as i64, sealed })
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    fn rec(topic: &str, kind: RecordKind, seq: Option<u64>) -> EmitRecord {
        EmitRecord {
            topic: topic.into(),
            seat: "r1".into(),
            fence: 7,
            kind,
            admit: seq.map(|s| 10 + s),
            seq,
            digest: Digest::of(b"x"),
            payload: json!({ "seq": seq }),
        }
    }

    #[tokio::test]
    async fn a_memory_read_returns_positions_in_order_and_the_seal_at_the_end() {
        let t = Transport::Memory(Memory::default());
        let topic = "topak.c.run.r1.e0.r1";
        t.emit(&rec(topic, RecordKind::Open, None)).await.unwrap();
        for s in 1..=3 {
            t.emit(&rec(topic, RecordKind::Emit, Some(s))).await.unwrap();
        }

        let r = t.read(topic, 0, 2).await.unwrap();
        assert_eq!(r.records.iter().map(|r| r.position).collect::<Vec<_>>(), vec![0, 1]);
        assert_eq!(r.records[0].record.kind, RecordKind::Open, "the opening record is read too");
        assert_eq!((r.next, r.sealed.clone()), (2, None));

        t.seal(topic, "expired").await.unwrap();
        let r = t.read(topic, 2, 2).await.unwrap();
        assert_eq!(r.records.iter().map(|r| r.record.seq).collect::<Vec<_>>(), vec![Some(2), Some(3)]);
        assert_eq!(r.sealed.as_deref(), Some("expired"), "the read reached the seal");

        let r = t.read(topic, 1, 1).await.unwrap();
        assert_eq!(r.sealed, None, "a read short of the end has not reached the seal");
        let r = t.read(topic, 99, 5).await.unwrap();
        assert!(r.records.is_empty());
        assert_eq!(r.next, 4, "past the end reads nothing and points at the end");
        let r = t.read("topak.nobody", 0, 5).await.unwrap();
        assert!(r.records.is_empty() && r.sealed.is_none(), "a topic never written is empty");
        assert!(t.read(topic, -1, 5).await.is_err());
    }

    #[test]
    fn a_kafka_record_reads_back_as_the_record_emitted() {
        for r in
            [rec("t", RecordKind::Emit, Some(4)), rec("t", RecordKind::Deny, None), rec("t", RecordKind::Open, None)]
        {
            let k = Record {
                key: Some(r.seat.clone().into_bytes()),
                value: Some(serde_json::to_vec(&r.payload).unwrap()),
                headers: headers(&r),
                timestamp: chrono::Utc::now(),
            };
            assert_eq!(from_kafka("t", &k).unwrap(), Some(r.clone()));
            assert_eq!(seal_reason(&k), None);
        }
        let seal = Record {
            key: None,
            value: None,
            headers: BTreeMap::from([("topak-seal".to_owned(), b"routed".to_vec())]),
            timestamp: chrono::Utc::now(),
        };
        assert_eq!(from_kafka("t", &seal).unwrap(), None);
        assert_eq!(seal_reason(&seal).as_deref(), Some("routed"));
    }
}
