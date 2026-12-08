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
//! The core is synchronous and owns no I/O: a [`Channel`] carries each `AgentOp` to the mechanism,
//! over the guest channel at rung 1 or the agent socket at rung 0 (`topak-demo-observer`).

use std::collections::{BTreeMap, BTreeSet};
use std::time::{Duration, Instant};

use serde::Serialize;
use serde_json::{Value, json};
use topak_core::Domain;
use topak_core::action::Action;
use topak_core::state::WatchedRound;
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

#[derive(Clone, Debug)]
pub struct Config {
    /// Freshness: a heartbeat at least this often while a watched round exists. Must be below the
    /// floor's `T_obs`, which the Observer is not told.
    pub heartbeat_every: Duration,
    /// Records asked for per read.
    pub max_read: u32,
    /// Reads per round per cycle, so one busy round cannot starve the others.
    pub reads_per_cycle: u32,
}

impl Default for Config {
    fn default() -> Self {
        Self { heartbeat_every: Duration::from_millis(1000), max_read: 256, reads_per_cycle: 8 }
    }
}

/// What the Observer did, for its log and for the measurements of step 8.
#[derive(Clone, Debug, PartialEq, Serialize)]
#[serde(tag = "event", rename_all = "snake_case")]
pub enum Event {
    Read { topic: String, from: i64, next: i64, seqs: Vec<u64>, sealed: bool, read_to: u64 },
    Heartbeat { topic: String, watermark: u64, fresh_only: bool, admitted: bool, detail: Value },
    Refused { op: String, detail: Value },
    Stopped { reason: String },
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
}

impl Round {
    fn advance(&mut self) {
        while self.seen.contains(&(self.read_to + 1)) {
            self.read_to += 1;
        }
    }
}

pub struct Observer {
    cfg: Config,
    rounds: BTreeMap<String, Round>,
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
        Self { cfg, rounds: BTreeMap::new(), last_beat: None, events: Vec::new() }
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

    /// One cycle: ask what it watches, read each round as far as it goes, then report.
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

        for w in &watched {
            if let Some(stopped) = self.read_round(ch, &w.topic) {
                return stopped;
            }
        }
        self.report(ch, &watched, now)
    }

    fn read_round(&mut self, ch: &mut impl Channel, topic: &str) -> Option<Cycle> {
        for _ in 0..self.cfg.reads_per_cycle {
            let round = self.rounds.entry(topic.to_string()).or_default();
            if round.sealed {
                return None;
            }
            let from = round.position;
            let op = AgentOp::ReadTopic { topic: topic.to_string(), from, max: Some(self.cfg.max_read) };
            let Some(r) = ch.op(op) else { return Some(self.stop("the channel closed".into())) };
            if !r.admitted {
                self.events.push(Event::Refused { op: "read_topic".into(), detail: r.detail.clone() });
                return terminal(&r.detail).then(|| self.stop(format!("read refused: {}", r.detail)));
            }
            let read = &r.detail["read"];
            let records = read["records"].as_array().cloned().unwrap_or_default();
            let seqs: Vec<u64> = records.iter().filter_map(|x| x["seq"].as_u64()).collect();
            let round = self.rounds.get_mut(topic).expect("entered above");
            round.seen.extend(seqs.iter().copied());
            round.advance();
            round.position = read["next"].as_i64().unwrap_or(from);
            round.sealed = read["sealed"].is_string();
            let (next, sealed, read_to) = (round.position, round.sealed, round.read_to);
            self.events.push(Event::Read { topic: topic.to_string(), from, next, seqs, sealed, read_to });
            if records.is_empty() || sealed {
                return None;
            }
        }
        None
    }

    fn report(&mut self, ch: &mut impl Channel, watched: &[WatchedRound], now: Instant) -> Cycle {
        let mut sent = false;
        for w in watched {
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
            let pick = watched.iter().filter(|w| self.read_to(&w.topic) >= w.mark).min_by_key(|w| w.sealed).cloned();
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
        let Some(r) = ch.op(AgentOp::Act { action }) else { return Err(self.stop("the channel closed".into())) };
        self.events.push(Event::Heartbeat {
            topic: w.topic.clone(),
            watermark,
            fresh_only,
            admitted: r.admitted,
            detail: r.detail.clone(),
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

    /// A mechanism in miniature: one Run round with records at the given sequence numbers, a
    /// watched list, and every heartbeat recorded.
    struct Fake {
        seqs: Vec<u64>,
        sealed: bool,
        mark: u64,
        beats: Vec<(String, u64)>,
        bound: usize,
    }

    impl Fake {
        fn answer(&mut self, op: AgentOp) -> Option<AgentResponse> {
            let ok = |detail| Some(AgentResponse { admitted: true, detail });
            match op {
                AgentOp::Watched => ok(json!({ "watched": [{
                    "thinker": "r1", "domain": "run", "topic": "t1",
                    "seq": self.seqs.iter().max().copied().unwrap_or(0), "sealed": self.sealed, "mark": self.mark,
                }] })),
                AgentOp::ReadTopic { from, max, .. } => {
                    let all: Vec<Value> = self.seqs.iter().map(|s| json!({ "seq": s, "kind": "emit" })).collect();
                    let start = (from as usize).min(all.len());
                    let end = (start + max.unwrap_or(256) as usize).min(all.len());
                    let sealed = (self.sealed && end == all.len()).then_some("expired");
                    ok(json!({ "read": { "records": all[start..end], "next": end, "sealed": sealed } }))
                }
                AgentOp::Act { action: Action::Report { record } } => {
                    if self.beats.len() >= self.bound {
                        return Some(AgentResponse {
                            admitted: false,
                            detail: json!({ "reason": "RoundBoundReached(2)" }),
                        });
                    }
                    let h = &record["heartbeat"];
                    let (t, w) = (h["topic"].as_str().unwrap().to_string(), h["watermark"].as_u64().unwrap());
                    self.mark = self.mark.max(w);
                    self.beats.push((t, w));
                    ok(json!({}))
                }
                other => panic!("unexpected {other:?}"),
            }
        }
    }

    fn fake(seqs: &[u64]) -> Fake {
        Fake { seqs: seqs.to_vec(), sealed: false, mark: 0, beats: vec![], bound: usize::MAX }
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
