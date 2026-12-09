//! Observer liveness (ADR-0039 §1): the heartbeat and the policy-floor values the lift reads.
//!
//! A heartbeat is the one fixed-schema record an `observer` seat emits to report liveness. It
//! is a fact, not a finding (ADR-0004): it names a watched round topic and a watermark, the
//! sequence number in that topic through which the Observer says it has read. It never says
//! what was read. Because it is a fact it survives into the control plane verbatim, so every
//! replica applies the same mark from the log.

use serde::{Deserialize, Serialize};
use serde_json::Value;

/// The `observer` block of `floor/genesis-values.json` (ADR-0039 §1). **Placeholders** until
/// measured; deployment or rung choices, not the pattern's values. `K` must be below the round
/// bound `R` of every domain, which the mechanism checks at startup.
#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct ObserverValues {
    #[serde(rename = "T_obs_ms")]
    pub t_obs_ms: u64,
    #[serde(rename = "K")]
    pub k: u64,
}

impl Default for ObserverValues {
    /// The placeholders of 2026.09.29, for states built without a floor (tests). A running
    /// mechanism takes the linked floor's values.
    fn default() -> Self {
        Self { t_obs_ms: 5000, k: 8 }
    }
}

/// The `persona` block of `floor/genesis-values.json` (ADR-0031 A2): the upper bound on a lease's
/// `ttl` at grant and at every renewal, so the Persona is re-attested at least this often
/// (ADR-0016 §6). A **placeholder** of one hour until measured. It bounds the declared value;
/// expiry runs on the local clock, so the interval it bounds is `T_persona` plus drift (ADR-0045
/// finding 2).
#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct PersonaValues {
    #[serde(rename = "T_persona_ms")]
    pub t_persona_ms: u64,
}

impl Default for PersonaValues {
    fn default() -> Self {
        Self { t_persona_ms: 3_600_000 }
    }
}

/// `{"heartbeat": {"topic": "<watched round topic>", "watermark": n}}`, and nothing else.
#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct Heartbeat {
    pub topic: String,
    pub watermark: u64,
}

impl Heartbeat {
    pub fn parse(record: &Value) -> Option<Heartbeat> {
        let obj = record.as_object()?;
        if obj.len() != 1 {
            return None;
        }
        serde_json::from_value(obj.get("heartbeat")?.clone()).ok()
    }

    pub fn record(&self) -> Value {
        serde_json::json!({ "heartbeat": self })
    }
}

/// `{"finding": {"topic": "<round topic>"}}`, and nothing else: an Observer's finding against one
/// round (ADR-0007; ADR-0054 §4's `found`). PROVISIONAL (finding-record): no record fixes a finding's
/// form, and the reference had no producer of one (G12). It is a fact the mechanism reads by shape,
/// as it reads a heartbeat, and it only subtracts: a workflow edge out of that round, or out of any
/// activation whose causal history holds it, is no longer enabled.
#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct Finding {
    pub topic: String,
}

impl Finding {
    pub fn parse(record: &Value) -> Option<Finding> {
        let obj = record.as_object()?;
        if obj.len() != 1 {
            return None;
        }
        serde_json::from_value(obj.get("finding")?.clone()).ok()
    }

    pub fn record(&self) -> Value {
        serde_json::json!({ "finding": self })
    }
}

/// The Reader's conformance verdict on one `Draft` (ADR-0019 use 1). At rung 1 it is the guest's
/// own report, so it may only deny (ADR-0037 §3 ⟨R3⟩, ADR-0019 B12): the floor has no context field
/// that reads it, and the mechanism admits nothing on it.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum Conformance {
    Pass,
    Fail,
}

/// `{"reader": {…}}`, and nothing else: the Reader stage's two outputs for one `Draft`, emitted by
/// the Thinker's guest on its own round topic (ADR-0037 §3 and §9 ⟨R3⟩; the Reader rehearsal plan
/// of 2026.12.09, D3). A fact under ADR-0004: it carries no token, no text and no logprob, and a
/// field this type does not name refuses the record, so a logprob cannot ride along (ADR-0019 "Not
/// in round topics"). `distance` is the mean total-variation distance between the guest's top-`k`
/// on the probe set `probe` and the fingerprint `basis` (plan D4). The mechanism checks the form
/// and who may emit it, never the numbers: a guest that misreports its own distance can only make
/// itself look clean (ADR-0037 §3).
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct ReaderFact {
    /// The `Draft` it judges, by the digest of its content, as the log records it
    /// (`Admitted::Draft`). A `Draft` writes no record to the round topic and has no sequence
    /// number there, so its content digest is what names it.
    pub draft: crate::types::Digest,
    pub conformance: Conformance,
    pub distance: f64,
    /// Tokens decoded in that `Draft`, over which conformance was checked.
    pub tokens: u64,
    pub k: u32,
    pub probe: crate::types::Digest,
    pub basis: crate::types::Digest,
}

impl ReaderFact {
    /// `None` for a record that is not a Reader fact. `Some(Err)` for one that claims to be (a
    /// top-level `reader` key) and is malformed: the mechanism refuses it rather than admitting it as
    /// an untyped `Emit`, so the key cannot be used to carry anything else.
    pub fn parse(record: &Value) -> Option<Result<ReaderFact, String>> {
        let obj = record.as_object()?;
        let body = obj.get("reader")?;
        if obj.len() != 1 {
            return Some(Err("a Reader fact is {\"reader\": …} and nothing else".into()));
        }
        Some(match serde_json::from_value::<ReaderFact>(body.clone()) {
            Err(e) => Err(format!("malformed Reader fact: {e}")),
            Ok(f) if !f.distance.is_finite() || f.distance < 0.0 => {
                Err("a Reader fact's distance is a finite number, not below 0".into())
            }
            Ok(f) if f.k == 0 => Err("a Reader fact's k is at least 1".into()),
            Ok(f) => Ok(f),
        })
    }

    pub fn record(&self) -> Value {
        serde_json::json!({ "reader": self })
    }
}
