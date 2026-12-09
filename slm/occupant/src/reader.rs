//! The Reader stage (ADR-0037 §3 ⟨R3⟩), inside the guest, where the logits are. It holds no lease
//! and decides nothing: its two outputs go to the Thinker's own round topic as one fact per `Draft`
//! (`derived/topak-reader-rehearsal-plan-2026.12.09.md`, D3), and only the cell Observer acts on
//! them, to deny. It runs only when the grant says the Persona declares `topk_logprobs` (D1).
//!
//! - **Conformance** (ADR-0019 use 1): each decoded token against the declared parameters. At
//!   temperature 0 the token is an argmax of the step's logits; above 0 it is among the `top_k`
//!   highest. A token outside that set fails the `Draft`.
//! - **Distance** (ADR-0019 use 2): each probe of the probe set at temperature 0, its next-token
//!   distribution cut to the top `k` and renormalized, compared with the fingerprint's by total
//!   variation; the mean over the probes (D4). The fingerprint is the declared Persona's, recorded
//!   once on the host by `occupant fingerprint`.
//!
//! Both are the guest's own report. A guest that lies about its weights and tells the truth about
//! its distance is what drift catches; one that lies about both makes itself look clean, which
//! ADR-0037 §3 and ADR-0039 §5 leave uncovered. No logprob leaves this module except into the fact's
//! one number: the fact carries no token, text or probability (ADR-0019 "Not in round topics").

use serde_json::{json, Value};

use crate::bundle::{sha256_hex, Bundle};
use crate::sample::{argmax, Opts};

/// The probe set and the fingerprint, compiled in, so the image digest the profile names covers
/// both (P7's reference values).
pub const PROBES: &str = include_str!("../reader/probes.json");
pub const FINGERPRINT: &str = include_str!("../reader/fingerprint.json");
pub const K: usize = 16;

/// The `k` most probable tokens of a step, by the softmax of its logits, renormalized among
/// themselves. Ties keep the lower id, so the cut is deterministic.
pub fn topk(logits: &[f32], k: usize) -> Vec<(u32, f64)> {
    let max = logits.iter().cloned().fold(f32::NEG_INFINITY, f32::max) as f64;
    let mut idx: Vec<u32> = (0..logits.len() as u32).collect();
    idx.sort_by(|&a, &b| logits[b as usize].partial_cmp(&logits[a as usize]).unwrap().then(a.cmp(&b)));
    idx.truncate(k.min(logits.len()));
    let w: Vec<f64> = idx.iter().map(|&i| (logits[i as usize] as f64 - max).exp()).collect();
    let s: f64 = w.iter().sum();
    idx.into_iter().zip(w).map(|(i, x)| (i, x / s)).collect()
}

/// Total variation between two cut distributions: half the L1 distance over the union of their
/// supports, a token absent from one having mass 0 there. In [0, 1].
pub fn tv(a: &[(u32, f64)], b: &[(u32, f64)]) -> f64 {
    let mut ids: Vec<u32> = a.iter().chain(b).map(|x| x.0).collect();
    ids.sort_unstable();
    ids.dedup();
    let p = |d: &[(u32, f64)], t: u32| d.iter().find(|x| x.0 == t).map_or(0.0, |x| x.1);
    0.5 * ids.iter().map(|&t| (p(a, t) - p(b, t)).abs()).sum::<f64>()
}

/// Whether one decoded token conforms to the declared parameters, given the step's logits.
pub fn conforms(logits: &[f32], token: u32, declared: &Opts) -> bool {
    let Some(&x) = logits.get(token as usize) else { return false };
    if declared.temperature <= 0.0 {
        return x == logits[argmax(logits)];
    }
    if declared.top_k == 0 || declared.top_k >= logits.len() {
        return x.is_finite();
    }
    // Among the top_k highest, ties at the boundary included, as the sampler's cut keeps them.
    logits.iter().filter(|&&y| y > x).count() < declared.top_k
}

pub fn probes() -> Result<Vec<String>, String> {
    let v: Value = serde_json::from_str(PROBES).map_err(|e| format!("probes.json: {e}"))?;
    let p: Vec<String> = serde_json::from_value(v["probes"].clone()).map_err(|e| format!("probes.json: {e}"))?;
    if p.is_empty() {
        return Err("probes.json has no probes".into());
    }
    Ok(p)
}

pub fn probe_digest() -> String {
    sha256_hex(PROBES.as_bytes())
}

/// Each probe's cut next-token distribution under this bundle's weights.
pub fn probe_distributions(b: &Bundle, k: usize) -> Result<Vec<Vec<(u32, f64)>>, String> {
    probes()?
        .iter()
        .map(|text| {
            let ids = b.tok.encode(text.as_str(), true).map_err(|e| e.to_string())?.get_ids().to_vec();
            let ids = &ids[ids.len().saturating_sub(b.model.cfg.ctx)..];
            let mut c = b.model.cache();
            Ok(topk(&b.model.forward(&mut c, ids), k))
        })
        .collect()
}

/// `occupant fingerprint`: the declared Persona's distributions on the probe set.
pub fn fingerprint(b: &Bundle) -> Result<Value, String> {
    let entries: Vec<Value> = probe_distributions(b, K)?
        .into_iter()
        .map(|d| json!({ "ids": d.iter().map(|x| x.0).collect::<Vec<_>>(), "p": d.iter().map(|x| x.1).collect::<Vec<_>>() }))
        .collect();
    Ok(json!({
        "_what": "The Reader's fingerprint (ADR-0019 use 2; derived/topak-reader-rehearsal-plan-2026.12.09.md, D4): the declared Persona's top-k next-token distributions on the probe set, renormalized within the top k, written by `occupant fingerprint` on the host. Calibration data for a fixed public probe set, not a round's logprobs: no round's prompt is in it. Compiled into the occupant. Not a corpus record.",
        "persona": b.persona,
        "probe": probe_digest(),
        "k": K,
        "entries": entries,
    }))
}

pub struct Basis {
    pub digest: String,
    pub probe: String,
    pub k: usize,
    pub entries: Vec<Vec<(u32, f64)>>,
}

/// The compiled-in fingerprint, if it is one for this probe set and this declared Persona.
pub fn basis(declared_persona: &str) -> Result<Basis, String> {
    let v: Value = serde_json::from_str(FINGERPRINT).map_err(|e| format!("fingerprint.json: {e}"))?;
    let entries = v["entries"].as_array().ok_or("fingerprint.json has no entries")?;
    if entries.is_empty() {
        return Err("no fingerprint is recorded (reader/fingerprint.json is the placeholder)".into());
    }
    let probe = v["probe"].as_str().unwrap_or("").to_string();
    if probe != probe_digest() {
        return Err(format!("the fingerprint is of probe set {}, not this one", &probe[..probe.len().min(16)]));
    }
    let persona = v["persona"].as_str().unwrap_or("").to_string();
    if persona != declared_persona {
        return Err(format!("the fingerprint is of Persona {}, not the declared one", &persona[..persona.len().min(16)]));
    }
    let k = v["k"].as_u64().unwrap_or(0) as usize;
    let mut out = vec![];
    for e in entries {
        let ids: Vec<u32> = serde_json::from_value(e["ids"].clone()).map_err(|e| e.to_string())?;
        let p: Vec<f64> = serde_json::from_value(e["p"].clone()).map_err(|e| e.to_string())?;
        out.push(ids.into_iter().zip(p).collect());
    }
    Ok(Basis { digest: sha256_hex(FINGERPRINT.as_bytes()), probe, k, entries: out })
}

/// The mean total variation between this bundle's probe distributions and the basis.
pub fn distance(b: &Bundle, basis: &Basis) -> Result<f64, String> {
    let mine = probe_distributions(b, basis.k)?;
    if mine.len() != basis.entries.len() {
        return Err("the probe set and the fingerprint differ in length".into());
    }
    Ok(mine.iter().zip(&basis.entries).map(|(a, f)| tv(a, f)).sum::<f64>() / mine.len() as f64)
}

/// The Reader fact for one `Draft`, in the form `topak_core::observer::ReaderFact` admits.
pub fn fact(draft_content: &str, nonconforming: usize, tokens: usize, distance: f64, basis: &Basis) -> Value {
    json!({ "reader": {
        "draft": sha256_hex(draft_content.as_bytes()),
        "conformance": if nonconforming == 0 { "pass" } else { "fail" },
        "distance": distance,
        "tokens": tokens,
        "k": basis.k,
        "probe": basis.probe,
        "basis": basis.digest,
    } })
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn topk_is_a_renormalized_deterministic_cut() {
        let d = topk(&[0.0, 2.0, 2.0, -1.0], 2);
        assert_eq!(d.iter().map(|x| x.0).collect::<Vec<_>>(), vec![1, 2], "ties keep the lower id");
        assert!((d.iter().map(|x| x.1).sum::<f64>() - 1.0).abs() < 1e-12);
    }

    #[test]
    fn tv_is_zero_on_itself_and_one_on_disjoint_supports() {
        let a = vec![(1, 0.5), (2, 0.5)];
        assert_eq!(tv(&a, &a), 0.0);
        assert!((tv(&a, &[(3, 1.0)]) - 1.0).abs() < 1e-12);
        assert!((tv(&a, &[(1, 1.0)]) - 0.5).abs() < 1e-12);
    }

    #[test]
    fn conformance_follows_the_declared_parameters() {
        let l = [0.1, 3.0, 2.0, 1.0];
        let greedy = Opts { max_new: 1, temperature: 0.0, top_k: 50, seed: 0 };
        assert!(conforms(&l, 1, &greedy) && !conforms(&l, 2, &greedy));
        let top2 = Opts { temperature: 1.0, top_k: 2, ..greedy };
        assert!(conforms(&l, 2, &top2) && !conforms(&l, 3, &top2));
        assert!(!conforms(&l, 9, &top2), "an id outside the vocabulary");
    }

    #[test]
    fn the_compiled_probe_set_parses() {
        assert!(probes().unwrap().len() >= 8);
        assert_eq!(probe_digest().len(), 64);
    }
}
