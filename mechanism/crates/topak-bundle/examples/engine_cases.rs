//! Ask the linked engine about a list of cases, and print what it said.
//!
//!   cargo run --release -p topak-bundle --example engine_cases -- <bundle.tar.gz> <cases.json>
//!
//! `cases.json` is a list of `{"id": .., "input": .., "data": {"<dotted path>": <value>, ..}}`. Each
//! case is evaluated on a fresh instance of the bundle's `policy.wasm`, with the bundle's own
//! `data.json` after the case's values are put at their paths. The output is a list of
//! `{"id": .., "allow": true | false}` or `{"id": .., "error": ".."}`: `allow` is the mechanism's
//! reading of the answer (`affirmative`), and an error is what the mechanism turns into a refusal.
//!
//! `scripts/compare-engines.py` writes the cases and reads the answers. Nothing here decides
//! anything.

use serde_json::{Value, json};
use topak_bundle::{affirmative, evaluate_module, read_bundle_tarball};

/// `data` with `value` at the dotted `path`, creating the objects on the way.
fn put(data: &mut Value, path: &str, value: Value) {
    let mut at = data;
    let mut keys = path.split('.').peekable();
    while let Some(k) = keys.next() {
        if !at.is_object() {
            *at = json!({});
        }
        let obj = at.as_object_mut().expect("an object");
        if keys.peek().is_none() {
            obj.insert(k.to_string(), value);
            return;
        }
        at = obj.entry(k.to_string()).or_insert_with(|| json!({}));
    }
}

#[tokio::main(flavor = "current_thread")]
async fn main() -> anyhow::Result<()> {
    let args: Vec<String> = std::env::args().collect();
    anyhow::ensure!(args.len() == 3, "usage: engine_cases <bundle.tar.gz> <cases.json>");
    let files = read_bundle_tarball(&std::fs::read(&args[1])?)?;
    let cases: Vec<Value> = serde_json::from_slice(&std::fs::read(&args[2])?)?;
    let mut out = Vec::new();
    for case in &cases {
        let mut data = files.data.clone();
        if let Some(over) = case["data"].as_object() {
            for (path, value) in over {
                put(&mut data, path, value.clone());
            }
        }
        out.push(match evaluate_module(&files.wasm, &data, &case["input"]).await {
            Ok(v) => json!({ "id": case["id"], "allow": affirmative(&v) }),
            Err(e) => json!({ "id": case["id"], "error": format!("{e:#}") }),
        });
    }
    println!("{}", serde_json::to_string_pretty(&json!({ "revision": files.revision, "answers": out }))?);
    Ok(())
}
