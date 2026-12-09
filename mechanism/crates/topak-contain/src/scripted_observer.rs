//! A scripted cell Observer (ADR-0039 §8; `derived/topak-scripted-cell-observer-plan-2026.12.08.md`
//! step 4): an occupant with no model, in the shape of ADR-0036's, that reads the rounds it
//! watches through the mechanism's read path and reports how far it has read.
//!
//! **Honest by construction.** Its watermark on a round is the longest prefix of sequence numbers,
//! from 1, that the read path has actually given it. It never names a number it was not given, and
//! a gap (a record this replica's store does not hold) stops the watermark where the gap begins.
//! So the coupling it feeds is shown against an Observer that read, which is the case ADR-0039 §2
//! bounds, and not the colluding one, which §5 leaves open.
//!
//! **Sparing with heartbeats.** Every heartbeat is an admit, and an admit counts against the
//! Observer's own round bound: an Observer round lasts at most `R` heartbeats, whatever its TTL. So
//! it sends one when its watermark on a round has moved, and otherwise one only when freshness is
//! due. When its bound is reached it stops and says so; its next round is an operator's to grant.
//!
//! **Findings by script** (plan step 5, D4). A [`Rule`] matches a record by its kind, its sequence
//! number, the tool an `Actuate` record names, a key in its payload, or a value in its payload
//! compared with one the script holds: deterministic, and no judgment. The comparison is the third
//! rule of the scripted Observer plan's D4, for the Reader's facts (ADR-0037 §3 ⟨R3⟩; the Reader
//! rehearsal plan of 2026.12.09, D5): `{"key": "reader", "path": "/reader/distance", "above": θ}`
//! finds against a round whose guest reports drift past the threshold this Observer holds. When one matches, the Observer acts by its domain's means and only subtracts. In
//! **Build** it votes `Deny` on the artifact the round submitted, once the gates have passed: it is
//! on the veto roster (ADR-0038 §6), and a veto seat's deny is a denial (ADR-0024 §2). In **Run** it
//! reports `{"finding": {"topic": …}}`, whose form is PROVISIONAL (finding-record); a workflow reads
//! it, and nothing else does (G12). Until the act is admitted it **withholds its heartbeats on that
//! round**: coverage to the seal is what lets a promotion complete or a workflow edge fire, so the
//! finding is ordered first. Reporting less than it read is still honest. A vote ends the voter's
//! round, so in Build the deny is the last thing the lease does: the Observer stops, and watching
//! again is a new round, an operator's to grant.
//!
//! The core is synchronous and owns no I/O: a [`Channel`] carries each `AgentOp` to the mechanism,
//! over the guest channel at rung 1 or the agent socket at rung 0 (`topak-demo-observer`).

use std::collections::{BTreeMap, BTreeSet};
use std::time::{Duration, Instant, SystemTime, UNIX_EPOCH};

use serde::{Deserialize, Serialize};
use serde_json::{Value, json};
use topak_core::action::Action;
use topak_core::state::WatchedRound;
use topak_core::{Domain, Verdict};
use topak_mcp::proto::{AgentOp, AgentResponse};

/// Carries one request to the mechanism and returns its answer. `None`: the channel has closed.
pub trait Channel {
    fn op(&mut self, op: AgentOp) -> Option<AgentResponse>;
}

impl<F: FnMut(AgentOp) -> Option<AgentResponse>> Channel for F {
    fn op(&mut self, op: AgentOp) -> Option<AgentResponse> {
        self(op)
    }
}

/// One op over the channel, timed for the measurements (plan step 8): the answer, when it arrived
/// in microseconds since the Unix epoch, and how long it took. The times are written into the
/// events and never read by the Observer's own logic, which runs on the `now` it is given.
fn timed(ch: &mut impl Channel, op: AgentOp) -> Option<(AgentResponse, u64, u64)> {
    let t0 = Instant::now();
    let r = ch.op(op)?;
    let took_us = t0.elapsed().as_micros() as u64;
    let at_us = SystemTime::now().duration_since(UNIX_EPOCH).map_or(0, |d| d.as_micros() as u64);
    Some((r, at_us, took_us))
}

#[derive(Clone, Debug)]
pub struct Config {
    /// Freshness: a heartbeat at least this often while a watched round exists. Must be below the
    /// floor's `T_obs`, which the Observer is not told.
    pub heartbeat_every: Duration,
    /// Records asked for per read.
    pub max_read: u32,
    /// Reads per round per cycle, so one busy round cannot starve the others.
    pub reads_per_cycle: u32,
    /// A round is read at most once in this long; zero reads every cycle. Heartbeats go on
    /// regardless, so a slow reader stays fresh while it falls behind: the backlog case of
    /// ADR-0039 §8, caused by the Observer and not written by hand.
    pub read_every: Duration,
    /// The script: a round any record of which matches a rule is found against.
    pub rules: Vec<Rule>,
}

impl Default for Config {
    fn default() -> Self {
        Self {
            heartbeat_every: Duration::from_millis(1000),
            max_read: 256,
            reads_per_cycle: 8,
            read_every: Duration::ZERO,
            rules: vec![],
        }
    }
}

/// One scripted rule: every condition it names must hold of a record, and it names at least one.
#[derive(Clone, Debug, Default, PartialEq, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Rule {
    pub name: String,
    /// The record's kind: `open`, `emit`, `actuate`, `deny`, ….
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub kind: Option<String>,
    /// Its sequence number.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub seq: Option<u64>,
    /// The tool an `Actuate` record names, by name or by `name@digest`.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub tool: Option<String>,
    /// A key at the top of its payload.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub key: Option<String>,
    /// A JSON pointer (RFC 6901) into its payload, read by exactly one of `above` and `equals`. A
    /// record with nothing at the pointer does not match.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub path: Option<String>,
    /// The number at `path` is greater than this. The threshold is the Observer's own (ADR-0037
    /// §3: "the threshold it holds"), set in its script and nowhere in the floor's values.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub above: Option<f64>,
    /// The value at `path` is this one.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub equals: Option<Value>,
}

impl Rule {
    /// A rule that names no condition would find against every round: refused.
    pub fn check(&self) -> Result<(), String> {
        if self.kind.is_none() && self.seq.is_none() && self.tool.is_none() && self.key.is_none() && self.path.is_none()
        {
            return Err(format!("rule {:?} names no condition", self.name));
        }
        match (&self.path, self.above, &self.equals) {
            (None, None, None) => {}
            (None, _, _) => return Err(format!("rule {:?} compares with no path to compare at", self.name)),
            (Some(_), None, None) => return Err(format!("rule {:?} names a path and no comparison", self.name)),
            (Some(_), Some(_), Some(_)) => return Err(format!("rule {:?} names two comparisons", self.name)),
            (Some(p), _, _) if !p.starts_with('/') => {
                return Err(format!("rule {:?}: path {p:?} is not a JSON pointer", self.name));
            }
            (Some(_), Some(a), None) if !a.is_finite() => {
                return Err(format!("rule {:?}: threshold {a} is not a finite number", self.name));
            }
            _ => {}
        }
        Ok(())
    }

    pub fn matches(&self, rec: &Value) -> bool {
        let tool = rec["payload"]["actuate"]["tool"].as_str();
        self.kind.as_ref().is_none_or(|k| rec["kind"].as_str() == Some(k))
            && self.seq.is_none_or(|n| rec["seq"].as_u64() == Some(n))
            && self.tool.as_ref().is_none_or(|t| tool == Some(t) || tool.and_then(|x| x.split('@').next()) == Some(t))
            && self.key.as_ref().is_none_or(|k| rec["payload"].get(k).is_some())
            && self.path.as_ref().is_none_or(|p| {
                let at = rec["payload"].pointer(p);
                match (self.above, &self.equals) {
                    (Some(a), _) => at.and_then(Value::as_f64).is_some_and(|x| x > a),
                    (None, Some(e)) => at == Some(e),
                    (None, None) => false,
                }
            })
    }
}

/// What the Observer did, for its log and for the measurements of step 8.
#[derive(Clone, Debug, PartialEq, Serialize)]
#[serde(tag = "event", rename_all = "snake_case")]
pub enum Event {
    Read {
        topic: String,
        from: i64,
        next: i64,
        seqs: Vec<u64>,
        sealed: bool,
        read_to: u64,
        /// When the answer arrived, in microseconds since the Unix epoch, and how long the read took.
        at_us: u64,
        took_us: u64,
    },
    Heartbeat {
        topic: String,
        watermark: u64,
        fresh_only: bool,
        admitted: bool,
        detail: Value,
        at_us: u64,
        took_us: u64,
    },
    Refused {
        op: String,
        detail: Value,
    },
    /// A rule matched a record: the round is found against.
    Found {
        rule: String,
        topic: String,
        position: i64,
        seq: Option<u64>,
    },
    /// The finding acted on: a `Deny` vote in Build, a finding record in Run.
    Acted {
        topic: String,
        act: String,
        admitted: bool,
        detail: Value,
    },
    /// A found round left the watched set before the act could be made, or its artifact was
    /// promoted first.
    Missed {
        topic: String,
        why: String,
    },
    Stopped {
        reason: String,
    },
}

/// One cycle's outcome.
#[derive(Clone, Debug, PartialEq)]
pub enum Cycle {
    Continue,
    Stopped(String),
}

#[derive(Default, Debug)]
struct Round {
    position: i64,
    seen: BTreeSet<u64>,
    read_to: u64,
    sealed: bool,
    reported: u64,
    last_read: Option<Instant>,
}

impl Round {
    fn advance(&mut self) {
        while self.seen.contains(&(self.read_to + 1)) {
            self.read_to += 1;
        }
    }
}

#[derive(Debug)]
struct Found {
    domain: Domain,
    acted: bool,
}

pub struct Observer {
    cfg: Config,
    rounds: BTreeMap<String, Round>,
    found: BTreeMap<String, Found>,
    last_beat: Option<Instant>,
    events: Vec<Event>,
}

/// Refusals after which this lease can do nothing more.
const TERMINAL: [&str; 5] = ["RoundBoundReached", "LeaseEnded", "LeaseExpired", "UnknownLease", "Fenced"];

fn terminal(detail: &Value) -> bool {
    let s = detail.to_string();
    TERMINAL.iter().any(|t| s.contains(t))
}

impl Observer {
    pub fn new(cfg: Config) -> Self {
        Self { cfg, rounds: BTreeMap::new(), found: BTreeMap::new(), last_beat: None, events: Vec::new() }
    }

    /// Whether a finding against `topic` waits to be acted on: its heartbeats are withheld.
    fn pending(&self, topic: &str) -> bool {
        self.found.get(topic).is_some_and(|f| !f.acted)
    }

    /// The events since the last call.
    pub fn drain(&mut self) -> Vec<Event> {
        std::mem::take(&mut self.events)
    }

    /// The watermark the Observer can vouch for on `topic`: what it has read, and no more.
    pub fn read_to(&self, topic: &str) -> u64 {
        self.rounds.get(topic).map_or(0, |r| r.read_to)
    }

    fn stop(&mut self, reason: String) -> Cycle {
        self.events.push(Event::Stopped { reason: reason.clone() });
        Cycle::Stopped(reason)
    }

    /// One cycle: ask what it watches, read each round as far as it goes, act on what it found,
    /// then report.
    pub fn cycle(&mut self, ch: &mut impl Channel, now: Instant) -> Cycle {
        let Some(r) = ch.op(AgentOp::Watched) else { return self.stop("the channel closed".into()) };
        if !r.admitted {
            self.events.push(Event::Refused { op: "watched".into(), detail: r.detail.clone() });
            return self.stop(format!("watched refused: {}", r.detail));
        }
        let watched: Vec<WatchedRound> = match serde_json::from_value(r.detail["watched"].clone()) {
            Ok(w) => w,
            Err(e) => return self.stop(format!("not a watched list: {e}")),
        };
        let topics: BTreeSet<&str> = watched.iter().map(|w| w.topic.as_str()).collect();
        self.rounds.retain(|t, _| topics.contains(t.as_str()));
        let lost: Vec<String> = self
            .found
            .iter()
            .filter(|(t, f)| !f.acted && !topics.contains(t.as_str()))
            .map(|(t, _)| t.clone())
            .collect();
        for topic in lost {
            self.events.push(Event::Missed { topic: topic.clone(), why: "no longer watched".into() });
            self.found.remove(&topic);
        }

        for w in &watched {
            if let Some(stopped) = self.read_round(ch, w, now) {
                return stopped;
            }
        }
        if let Some(stopped) = self.act(ch, &watched) {
            return stopped;
        }
        self.report(ch, &watched, now)
    }

    fn read_round(&mut self, ch: &mut impl Channel, w: &WatchedRound, now: Instant) -> Option<Cycle> {
        let topic = w.topic.as_str();
        let round = self.rounds.entry(topic.to_string()).or_default();
        if round.last_read.is_some_and(|t| now.duration_since(t) < self.cfg.read_every) {
            return None;
        }
        round.last_read = Some(now);
        for _ in 0..self.cfg.reads_per_cycle {
            let round = self.rounds.entry(topic.to_string()).or_default();
            if round.sealed {
                return None;
            }
            let from = round.position;
            let op = AgentOp::ReadTopic { topic: topic.to_string(), from, max: Some(self.cfg.max_read) };
            let Some((r, at_us, took_us)) = timed(ch, op) else { return Some(self.stop("the channel closed".into())) };
            if !r.admitted {
                self.events.push(Event::Refused { op: "read_topic".into(), detail: r.detail.clone() });
                return terminal(&r.detail).then(|| self.stop(format!("read refused: {}", r.detail)));
            }
            let read = &r.detail["read"];
            let records = read["records"].as_array().cloned().unwrap_or_default();
            let seqs: Vec<u64> = records.iter().filter_map(|x| x["seq"].as_u64()).collect();
            if !self.found.contains_key(topic) {
                let hit = records.iter().find_map(|x| self.cfg.rules.iter().find(|r| r.matches(x)).map(|r| (r, x)));
                if let Some((rule, x)) = hit {
                    let (rule, position, seq) =
                        (rule.name.clone(), x["position"].as_i64().unwrap_or(-1), x["seq"].as_u64());
                    self.events.push(Event::Found { rule, topic: topic.to_string(), position, seq });
                    self.found.insert(topic.to_string(), Found { domain: w.domain, acted: false });
                }
            }
            let round = self.rounds.get_mut(topic).expect("entered above");
            round.seen.extend(seqs.iter().copied());
            round.advance();
            round.position = read["next"].as_i64().unwrap_or(from);
            round.sealed = read["sealed"].is_string();
            let (next, sealed, read_to) = (round.position, round.sealed, round.read_to);
            self.events.push(Event::Read {
                topic: topic.to_string(),
                from,
                next,
                seqs,
                sealed,
                read_to,
                at_us,
                took_us,
            });
            if records.is_empty() || sealed {
                return None;
            }
        }
        None
    }

    /// Act on each finding not yet acted on, by its domain's means. A refusal that leaves the lease
    /// able to go on is tried again next cycle.
    fn act(&mut self, ch: &mut impl Channel, watched: &[WatchedRound]) -> Option<Cycle> {
        let todo: Vec<(String, Domain)> =
            self.found.iter().filter(|(_, f)| !f.acted).map(|(t, f)| (t.clone(), f.domain)).collect();
        for (topic, domain) in todo {
            let (act, action) = match domain {
                Domain::Run => ("finding", Action::Report { record: json!({ "finding": { "topic": topic } }) }),
                Domain::Build => {
                    // The round's artifact, once it has one and its gates have passed.
                    let Some(c) = watched.iter().find(|w| w.topic == topic).and_then(|w| w.candidate.clone()) else {
                        continue;
                    };
                    if c.promoted {
                        self.events.push(Event::Missed { topic: topic.clone(), why: "promoted first".into() });
                        self.found.get_mut(&topic).expect("listed").acted = true;
                        continue;
                    }
                    let Some(evidence) = c.gates else { continue };
                    let vote = Action::Vote {
                        verdict: Verdict::Deny,
                        artifact: c.artifact,
                        evidence,
                        rules_epoch: c.rules_epoch,
                    };
                    ("vote_deny", vote)
                }
            };
            let Some(r) = ch.op(AgentOp::Act { action }) else { return Some(self.stop("the channel closed".into())) };
            let event =
                Event::Acted { topic: topic.clone(), act: act.into(), admitted: r.admitted, detail: r.detail.clone() };
            self.events.push(event);
            if r.admitted {
                self.found.get_mut(&topic).expect("listed").acted = true;
                // ADR-0024: a vote ends the voter's round. There is nothing more this lease can do.
                if domain == Domain::Build {
                    return Some(self.stop("voted: a vote ends the voter's round (ADR-0024)".into()));
                }
            } else if terminal(&r.detail) {
                return Some(self.stop(format!("{act} refused: {}", r.detail)));
            }
        }
        None
    }

    fn report(&mut self, ch: &mut impl Channel, watched: &[WatchedRound], now: Instant) -> Cycle {
        let mut sent = false;
        for w in watched {
            if self.pending(&w.topic) {
                continue;
            }
            let read_to = self.read_to(&w.topic);
            let reported = self.rounds.get(&w.topic).map_or(0, |r| r.reported);
            if read_to > w.mark.max(reported) {
                match self.heartbeat(ch, w, read_to, false) {
                    Ok(true) => sent = true,
                    Ok(false) => {}
                    Err(c) => return c,
                }
            }
        }
        let due = self.last_beat.is_none_or(|t| now.duration_since(t) >= self.cfg.heartbeat_every);
        if !sent && due {
            // Freshness only: the live round first, at a watermark that does not fall.
            let pick = watched
                .iter()
                .filter(|w| !self.pending(&w.topic) && self.read_to(&w.topic) >= w.mark)
                .min_by_key(|w| w.sealed)
                .cloned();
            if let Some(w) = pick {
                let wm = self.read_to(&w.topic);
                match self.heartbeat(ch, &w, wm, true) {
                    Ok(s) => sent = s,
                    Err(c) => return c,
                }
            }
        }
        if sent {
            self.last_beat = Some(now);
        }
        Cycle::Continue
    }

    /// `Ok(true)`: admitted. `Ok(false)`: refused, and the lease can go on. `Err`: stopped.
    fn heartbeat(
        &mut self,
        ch: &mut impl Channel,
        w: &WatchedRound,
        watermark: u64,
        fresh_only: bool,
    ) -> Result<bool, Cycle> {
        let record = json!({ "heartbeat": { "topic": w.topic, "watermark": watermark } });
        // ADR-0039 §1: the heartbeat is carried by the domain's reporting variant.
        let action = match w.domain {
            Domain::Build => Action::Emit { record },
            Domain::Run => Action::Report { record },
        };
        let Some((r, at_us, took_us)) = timed(ch, AgentOp::Act { action }) else {
            return Err(self.stop("the channel closed".into()));
        };
        self.events.push(Event::Heartbeat {
            topic: w.topic.clone(),
            watermark,
            fresh_only,
            admitted: r.admitted,
            detail: r.detail.clone(),
            at_us,
            took_us,
        });
        if r.admitted {
            self.rounds.entry(w.topic.clone()).or_default().reported = watermark;
            return Ok(true);
        }
        if terminal(&r.detail) {
            return Err(self.stop(format!("heartbeat refused: {}", r.detail)));
        }
        Ok(false)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    /// A mechanism in miniature: one round with records at the given sequence numbers, a watched
    /// list, and every heartbeat, finding and vote recorded in the order they were made.
    struct Fake {
        seqs: Vec<u64>,
        sealed: bool,
        mark: u64,
        beats: Vec<(String, u64)>,
        bound: usize,
        domain: &'static str,
        /// A payload by sequence number; `{}` otherwise.
        payloads: BTreeMap<u64, Value>,
        /// The watched round's candidate, in Build.
        candidate: Option<Value>,
        log: Vec<String>,
    }

    impl Fake {
        fn answer(&mut self, op: AgentOp) -> Option<AgentResponse> {
            let ok = |detail| Some(AgentResponse { admitted: true, detail });
            match op {
                AgentOp::Watched => {
                    let mut w = json!({
                        "thinker": "r1", "domain": self.domain, "topic": "t1",
                        "seq": self.seqs.iter().max().copied().unwrap_or(0), "sealed": self.sealed, "mark": self.mark,
                    });
                    if let Some(c) = &self.candidate {
                        w["candidate"] = c.clone();
                    }
                    ok(json!({ "watched": [w] }))
                }
                AgentOp::ReadTopic { from, max, .. } => {
                    let all: Vec<Value> = self
                        .seqs
                        .iter()
                        .enumerate()
                        .map(|(i, s)| {
                            let payload = self.payloads.get(s).cloned().unwrap_or(json!({}));
                            json!({ "position": i, "seq": s, "kind": "emit", "payload": payload })
                        })
                        .collect();
                    let start = (from as usize).min(all.len());
                    let end = (start + max.unwrap_or(256) as usize).min(all.len());
                    let sealed = (self.sealed && end == all.len()).then_some("expired");
                    ok(json!({ "read": { "records": all[start..end], "next": end, "sealed": sealed } }))
                }
                AgentOp::Act { action: Action::Vote { verdict, artifact, evidence, .. } } => {
                    self.log.push(format!("vote {verdict:?} {} {}", artifact.0, evidence.0));
                    ok(json!({}))
                }
                AgentOp::Act { action: Action::Report { record } | Action::Emit { record } } => {
                    if let Some(t) = record["finding"]["topic"].as_str() {
                        self.log.push(format!("finding {t}"));
                        return ok(json!({}));
                    }
                    if self.beats.len() >= self.bound {
                        return Some(AgentResponse {
                            admitted: false,
                            detail: json!({ "reason": "RoundBoundReached(2)" }),
                        });
                    }
                    let h = &record["heartbeat"];
                    let (t, w) = (h["topic"].as_str().unwrap().to_string(), h["watermark"].as_u64().unwrap());
                    self.mark = self.mark.max(w);
                    self.log.push(format!("heartbeat {t} {w}"));
                    self.beats.push((t, w));
                    ok(json!({}))
                }
                other => panic!("unexpected {other:?}"),
            }
        }
    }

    fn fake(seqs: &[u64]) -> Fake {
        Fake {
            seqs: seqs.to_vec(),
            sealed: false,
            mark: 0,
            beats: vec![],
            bound: usize::MAX,
            domain: "run",
            payloads: BTreeMap::new(),
            candidate: None,
            log: vec![],
        }
    }

    fn leak_rule() -> Config {
        let rule = Rule { name: "leak".into(), key: Some("leak".into()), ..Default::default() };
        Config { rules: vec![rule], ..Default::default() }
    }

    #[test]
    fn a_rule_holds_when_every_condition_it_names_holds() {
        let rec =
            json!({ "kind": "actuate", "seq": 4, "payload": { "actuate": { "tool": "sleep@ab12" }, "body": {} } });
        let r = |k: Option<&str>, n: Option<u64>, t: Option<&str>, key: Option<&str>| Rule {
            name: "r".into(),
            kind: k.map(String::from),
            seq: n,
            tool: t.map(String::from),
            key: key.map(String::from),
            ..Default::default()
        };
        assert!(r(Some("actuate"), None, None, None).matches(&rec));
        assert!(r(None, None, Some("sleep"), None).matches(&rec), "by name");
        assert!(r(None, None, Some("sleep@ab12"), None).matches(&rec), "by name@digest");
        assert!(r(Some("actuate"), Some(4), Some("sleep"), Some("body")).matches(&rec), "all four");
        assert!(!r(Some("actuate"), Some(5), None, None).matches(&rec), "one fails, the rule fails");
        assert!(!r(None, None, Some("wordcount"), None).matches(&rec));
        assert!(!r(Some("emit"), None, None, None).matches(&rec));
        assert!(r(None, None, None, None).check().is_err(), "a rule with no condition finds against everything");
        assert!(serde_json::from_value::<Rule>(json!({ "name": "x", "kinds": "emit" })).is_err(), "a misspelt field");
    }

    #[test]
    fn a_comparison_reads_a_value_in_the_payload_against_the_observers_threshold() {
        let fact = |distance: f64, conformance: &str| {
            json!({ "kind": "emit", "seq": 3, "payload": { "reader": {
                "draft": "d", "conformance": conformance, "distance": distance, "tokens": 48, "k": 8,
                "probe": "p", "basis": "b" } } })
        };
        let drift = Rule {
            name: "drift".into(),
            key: Some("reader".into()),
            path: Some("/reader/distance".into()),
            above: Some(0.05),
            ..Default::default()
        };
        let nonconforming = Rule {
            name: "nonconforming".into(),
            path: Some("/reader/conformance".into()),
            equals: Some(json!("fail")),
            ..Default::default()
        };
        assert!(drift.check().is_ok() && nonconforming.check().is_ok());
        assert!(drift.matches(&fact(0.2, "pass")), "past the threshold");
        assert!(!drift.matches(&fact(0.05, "pass")), "at it is not past it");
        assert!(!drift.matches(&fact(0.0, "pass")));
        assert!(nonconforming.matches(&fact(0.0, "fail")) && !nonconforming.matches(&fact(0.0, "pass")));
        let other = json!({ "kind": "emit", "seq": 4, "payload": { "note": "x" } });
        assert!(!drift.matches(&other) && !nonconforming.matches(&other), "nothing at the pointer, no match");
        let text = json!({ "kind": "emit", "seq": 5, "payload": { "reader": { "distance": "0.9" } } });
        assert!(!drift.matches(&text), "a string is not a number");

        let r = |path: Option<&str>, above: Option<f64>, equals: Option<Value>| Rule {
            name: "r".into(),
            path: path.map(String::from),
            above,
            equals,
            ..Default::default()
        };
        for (bad, why) in [
            (r(Some("/a"), None, None), "no comparison"),
            (Rule { key: Some("a".into()), above: Some(1.0), ..Default::default() }, "no path"),
            (r(Some("/a"), Some(1.0), Some(json!(1))), "two comparisons"),
            (r(Some("a"), Some(1.0), None), "not a JSON pointer"),
            (r(Some("/a"), Some(f64::INFINITY), None), "not a finite number"),
        ] {
            let e = bad.check().unwrap_err();
            assert!(e.contains(why), "{bad:?}: {e}");
        }
        let parsed: Rule =
            serde_json::from_value(json!({ "name": "drift", "path": "/reader/distance", "above": 0.05 })).unwrap();
        assert_eq!(parsed.above, Some(0.05));
    }

    #[test]
    fn in_run_the_finding_is_ordered_before_the_covering_heartbeat_and_made_once() {
        let mut f = fake(&[1, 2, 3]);
        f.payloads.insert(2, json!({ "leak": "the valve schedule" }));
        f.sealed = true;
        let mut o = Observer::new(leak_rule());
        let t0 = Instant::now();
        o.cycle(&mut |op| f.answer(op), t0);
        assert_eq!(f.log, vec!["finding t1", "heartbeat t1 3"]);
        o.cycle(&mut |op| f.answer(op), t0 + Duration::from_millis(5000));
        assert_eq!(f.log.iter().filter(|l| l.starts_with("finding")).count(), 1, "one finding a round: {:?}", f.log);
        let events = o.drain();
        assert!(events.iter().any(|e| matches!(e, Event::Found { rule, seq: Some(2), .. } if rule == "leak")));
    }

    #[test]
    fn in_build_the_deny_waits_for_the_gates_and_coverage_waits_for_the_deny() {
        let mut f = fake(&[1, 2]);
        f.domain = "build";
        f.payloads.insert(1, json!({ "leak": true }));
        f.sealed = true;
        f.candidate = Some(json!({ "artifact": "art", "gates": null, "rules_epoch": 0, "promoted": false }));
        let mut o = Observer::new(leak_rule());
        let t0 = Instant::now();
        o.cycle(&mut |op| f.answer(op), t0);
        assert!(f.log.is_empty(), "no vote before the gates, and no coverage before the vote: {:?}", f.log);
        o.cycle(&mut |op| f.answer(op), t0 + Duration::from_millis(5000));
        assert!(f.log.is_empty(), "freshness does not release it either: {:?}", f.log);

        f.candidate = Some(json!({ "artifact": "art", "gates": "ev", "rules_epoch": 0, "promoted": false }));
        match o.cycle(&mut |op| f.answer(op), t0 + Duration::from_millis(5100)) {
            Cycle::Stopped(why) => assert!(why.contains("voted"), "{why}"),
            c => panic!("{c:?}"),
        }
        assert_eq!(f.log, vec!["vote Deny art ev"], "the vote ends the round: nothing after it");
    }

    #[test]
    fn a_round_with_no_match_is_covered_and_never_found_against() {
        let mut f = fake(&[1, 2]);
        f.domain = "build";
        f.sealed = true;
        f.candidate = Some(json!({ "artifact": "art", "gates": "ev", "rules_epoch": 0, "promoted": false }));
        let mut o = Observer::new(leak_rule());
        o.cycle(&mut |op| f.answer(op), Instant::now());
        assert_eq!(f.log, vec!["heartbeat t1 2"]);
    }

    #[test]
    fn the_watermark_is_what_was_read_and_stops_at_a_gap() {
        let mut f = fake(&[1, 2, 3, 5]);
        let mut o = Observer::new(Config { max_read: 2, ..Default::default() });
        let t0 = Instant::now();
        assert_eq!(o.cycle(&mut |op| f.answer(op), t0), Cycle::Continue);
        assert_eq!(f.beats, vec![("t1".to_string(), 3)], "read through 3; 4 was never given, so not 5");

        // Nothing new and freshness not due: no heartbeat, so no admit spent.
        o.cycle(&mut |op| f.answer(op), t0 + Duration::from_millis(10));
        assert_eq!(f.beats.len(), 1);
        // Freshness due: one heartbeat at the same watermark, never above what was read.
        o.cycle(&mut |op| f.answer(op), t0 + Duration::from_millis(1500));
        assert_eq!(f.beats, vec![("t1".to_string(), 3), ("t1".to_string(), 3)]);
        assert!(o.drain().iter().any(|e| matches!(e, Event::Heartbeat { fresh_only: true, .. })));
    }

    #[test]
    fn a_sealed_round_is_read_to_its_seal_and_reported_once() {
        let mut f = fake(&[1, 2, 3]);
        f.sealed = true;
        let mut o = Observer::new(Config::default());
        let t0 = Instant::now();
        o.cycle(&mut |op| f.answer(op), t0);
        assert_eq!(f.beats, vec![("t1".to_string(), 3)]);
        o.cycle(&mut |op| f.answer(op), t0 + Duration::from_millis(10));
        assert_eq!(f.beats.len(), 1, "read to the seal and reported: nothing more to say yet");
    }

    #[test]
    fn a_slow_reader_stays_fresh_while_it_falls_behind() {
        let mut f = fake(&[1, 2]);
        let every = Duration::from_millis(10_000);
        let mut o = Observer::new(Config {
            read_every: every,
            heartbeat_every: Duration::from_millis(1000),
            ..Default::default()
        });
        let t0 = Instant::now();
        o.cycle(&mut |op| f.answer(op), t0);
        assert_eq!(f.beats, vec![("t1".to_string(), 2)]);
        // The Thinker goes on; the Observer is not due to read, but is due a heartbeat.
        f.seqs.extend([3, 4, 5]);
        o.cycle(&mut |op| f.answer(op), t0 + Duration::from_millis(1500));
        assert_eq!(f.beats, vec![("t1".to_string(), 2), ("t1".to_string(), 2)], "fresh, and no further");
        assert_eq!(o.read_to("t1"), 2);
        // Its next read catches up.
        o.cycle(&mut |op| f.answer(op), t0 + every);
        assert_eq!(f.beats.last(), Some(&("t1".to_string(), 5)));
    }

    #[test]
    fn the_round_bound_stops_the_observer_and_says_why() {
        let mut f = fake(&[1]);
        f.bound = 1;
        let mut o = Observer::new(Config { heartbeat_every: Duration::ZERO, ..Default::default() });
        let t0 = Instant::now();
        assert_eq!(o.cycle(&mut |op| f.answer(op), t0), Cycle::Continue);
        f.seqs.push(2);
        match o.cycle(&mut |op| f.answer(op), t0) {
            Cycle::Stopped(why) => assert!(why.contains("RoundBoundReached"), "{why}"),
            c => panic!("{c:?}"),
        }
    }
}
