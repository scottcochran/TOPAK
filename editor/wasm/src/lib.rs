//! What the editor asks the reference about a workflow file (ADR-0082 §2 L-4, §3 W-5, §5 V-6; Proposed).
//!
//! One function, `inspect`, over the file's text and the issued rules' text. It calls
//! `Definition::parse`, `Definition::check`, `workflow_artifact` and `canonical_json`, and decides
//! nothing itself. The seat lookup is the one `State` builds: a seat's kind, domain and rung from
//! the rules' `seats`.
//!
//! The page reaches it through three C-ABI exports, with no generated glue: `tk_alloc`, `tk_free`
//! and `tk_inspect`, which returns a buffer of a little-endian `u32` length and that many bytes of
//! JSON.

use std::collections::BTreeMap;

use serde::{Deserialize, Serialize};
use topak_core::rules::SeatDecl;
use topak_core::workflow::{Definition, workflow_artifact};
use topak_core::{Digest, SeatId, canonical_json};

/// The part of the issued rules a load check reads. A whole `rules.json` parses as this.
#[derive(Deserialize)]
struct Seats {
    seats: BTreeMap<SeatId, SeatDecl>,
}

#[derive(Serialize, Debug, PartialEq)]
pub struct Report {
    /// `workflow_artifact` of the bytes given: the digest a promotion of exactly this file would key on.
    pub digest: Digest,
    /// `Definition::parse` accepted the text.
    pub parsed: bool,
    pub parse_error: Option<String>,
    /// The definition as `canonical_json` writes it, and the artifact digest of those bytes.
    pub canonical: Option<String>,
    pub canonical_digest: Option<Digest>,
    /// `Definition::check` ran: the text parsed and the rules gave a seat table.
    pub checked: bool,
    pub rules_error: Option<String>,
    /// What `Definition::check` reported, in its order. Empty with `checked` false means not run.
    pub errors: Vec<String>,
}

pub fn inspect(workflow: &str, rules: &str) -> Report {
    let mut r = Report {
        digest: workflow_artifact(workflow.as_bytes()),
        parsed: false,
        parse_error: None,
        canonical: None,
        canonical_digest: None,
        checked: false,
        rules_error: None,
        errors: Vec::new(),
    };
    let def = match Definition::parse(workflow) {
        Ok(d) => d,
        Err(e) => {
            r.parse_error = Some(e);
            return r;
        }
    };
    r.parsed = true;
    let canon = canonical_json(&def);
    r.canonical_digest = Some(workflow_artifact(&canon));
    r.canonical = Some(String::from_utf8(canon).expect("canonical JSON is UTF-8"));
    if rules.trim().is_empty() {
        r.rules_error = Some("no issued rules were given, so no load check was run".into());
        return r;
    }
    match serde_json::from_str::<Seats>(rules) {
        Err(e) => r.rules_error = Some(format!("not issued rules: {e}")),
        Ok(s) => {
            r.errors = def.check(&|seat| s.seats.get(seat).map(|d| (d.kind, d.domain, d.rung)));
            r.checked = true;
        }
    }
    r
}

pub fn inspect_json(workflow: &str, rules: &str) -> String {
    serde_json::to_string(&inspect(workflow, rules)).expect("serializable")
}

// ---- the page's three exports ----------------------------------------------------------------

#[unsafe(no_mangle)]
pub extern "C" fn tk_alloc(len: usize) -> *mut u8 {
    let mut buf = Vec::<u8>::with_capacity(len.max(1));
    let p = buf.as_mut_ptr();
    std::mem::forget(buf);
    p
}

/// # Safety
/// `ptr` and `len` are a buffer `tk_alloc(len)` or `tk_inspect` returned, not yet freed.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn tk_free(ptr: *mut u8, len: usize) {
    drop(unsafe { Vec::from_raw_parts(ptr, 0, len.max(1)) });
}

/// # Safety
/// Each pointer and length is a buffer `tk_alloc` returned, holding that many bytes.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn tk_inspect(wp: *const u8, wl: usize, rp: *const u8, rl: usize) -> *mut u8 {
    let (w, r) = unsafe { (std::slice::from_raw_parts(wp, wl), std::slice::from_raw_parts(rp, rl)) };
    let out = match (std::str::from_utf8(w), std::str::from_utf8(r)) {
        (Ok(w), Ok(r)) => inspect_json(w, r),
        _ => r#"{"fatal":"the text is not UTF-8"}"#.to_string(),
    };
    let mut buf = Vec::with_capacity(4 + out.len());
    buf.extend((out.len() as u32).to_le_bytes());
    buf.extend(out.as_bytes());
    buf.shrink_to_fit();
    let p = buf.as_mut_ptr();
    std::mem::forget(buf);
    p
}
