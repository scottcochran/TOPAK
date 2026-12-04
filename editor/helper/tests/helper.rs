//! The helper against the tree it is in, and against trees made for the purpose. No test here needs OPA, docker or
//! a network: V-1, V-2 and V-4 are asked through the running helper in `editor/tests/helper.test.mjs`.

use std::path::{Path, PathBuf};
use std::process::Command;

use topak_editor_helper::{admit, bundle, run, Ask, Tree};

fn repo() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("../..").canonicalize().unwrap()
}

/// A directory of this test's own, removed when the test ends.
struct Scratch(PathBuf);
impl Scratch {
    fn new(name: &str) -> Scratch {
        let p = std::env::temp_dir().canonicalize().unwrap().join(format!("topak-editor-helper-test-{}-{name}", std::process::id()));
        let _ = std::fs::remove_dir_all(&p);
        std::fs::create_dir_all(&p).unwrap();
        Scratch(p)
    }
    fn write(&self, rel: &str, text: &str) {
        let p = self.0.join(rel);
        std::fs::create_dir_all(p.parent().unwrap()).unwrap();
        std::fs::write(p, text).unwrap();
    }
}
impl Drop for Scratch {
    fn drop(&mut self) {
        let _ = std::fs::remove_dir_all(&self.0);
    }
}

#[test]
fn the_revision_is_the_one_the_reference_computes() {
    let root = repo();
    let tree = Tree::open(&root).unwrap();
    let b = bundle(&tree, "policies").unwrap();
    // build-bundle.sh prints the revision. With a tarball tracked for it, it reuses that and needs no docker.
    assert!(b.tarball, "mechanism/bundles/ holds no tarball for policies/: this test needs the tracked one");
    let out = Command::new(root.join("mechanism/scripts/build-bundle.sh"))
        .arg(root.join("policies"))
        .env_remove("TOPAK_BUNDLE_SECRET")
        .env_remove("TOPAK_BUNDLE_REBUILD")
        .output()
        .unwrap();
    assert!(out.status.success(), "{}", String::from_utf8_lossy(&out.stderr));
    assert_eq!(String::from_utf8_lossy(&out.stdout).trim(), b.revision);
    assert_eq!(b.dir, "policies");
}

#[test]
fn a_revision_is_over_the_sources_and_the_data_and_not_the_tests() {
    let s = Scratch::new("revision");
    s.write("b/a.rego", "package a\n");
    s.write("b/sub/c.rego", "package c\n");
    s.write("b/data.json", "{}\n");
    s.write("b/a_test.rego", "package a\n");
    s.write("b/notes.txt", "x\n");
    let tree = Tree::open(&s.0).unwrap();
    let first = bundle(&tree, "b").unwrap();
    let kinds: Vec<_> = first.files.iter().map(|f| (f.path.as_str(), f.kind)).collect();
    assert_eq!(kinds, [("a.rego", "source"), ("a_test.rego", "test"), ("data.json", "data"), ("notes.txt", "other"), ("sub/c.rego", "source")]);
    assert!(!first.tarball);

    s.write("b/a_test.rego", "package a\n# changed\n");
    s.write("b/notes.txt", "y\n");
    assert_eq!(bundle(&tree, "b").unwrap().revision, first.revision, "a test or another file is not in the revision");
    s.write("b/sub/c.rego", "package c\n# changed\n");
    let second = bundle(&tree, "b").unwrap().revision;
    assert_ne!(second, first.revision, "one byte of one source is another revision");
    s.write("b/data.json", "{ }\n");
    assert_ne!(bundle(&tree, "b").unwrap().revision, second, "one byte of data.json is another revision");
}

#[test]
fn a_path_outside_the_tree_is_refused() {
    let s = Scratch::new("paths");
    s.write("tree/policies/a.rego", "package a\n");
    s.write("outside/secret.rego", "package s\n");
    std::os::unix::fs::symlink(s.0.join("outside"), s.0.join("tree/link")).unwrap();
    let tree = Tree::open(&s.0.join("tree")).unwrap();
    assert!(tree.dir("policies").is_ok());
    assert!(tree.dir("./policies").is_ok());
    for bad in ["", "..", "../outside", "policies/../../outside", "/etc", "link", "link/secret.rego", "nowhere"] {
        assert!(tree.resolve(bad).is_err(), "{bad:?} was resolved");
        assert!(bundle(&tree, bad).is_err(), "{bad:?} was read as a bundle");
    }
    assert!(tree.dir("policies/a.rego").is_err());
    assert!(tree.file("policies").is_err());
}

fn ask(check: &str, dir: &str, rules: Option<&str>) -> Ask {
    Ask { check: check.into(), dir: dir.into(), rules: rules.map(str::to_string) }
}

#[tokio::test]
async fn v3_is_the_references_allowlist_check() {
    let root = repo();
    let tree = Tree::open(&root).unwrap();
    let s = Scratch::new("v3");
    let o = run(&tree, &ask("V-3", "policies", None), &s.0).await;
    assert_eq!((o.status, o.exit), ("clean", None), "{}\n{}", o.summary, o.output);
    assert_eq!(o.revision, bundle(&tree, "policies").unwrap().revision);
    assert_eq!(o.programs[0].name, "mechanism/crates/topak-bundle/src/allowlist.rs");
    assert!(o.programs[0].note.as_deref().unwrap().contains("the tree's file is the same"));

    // The tree's own data.json with one field ADR-0049 does not define on its first entry.
    let mut data: serde_json::Value = serde_json::from_slice(&std::fs::read(root.join("policies/data.json")).unwrap()).unwrap();
    let tools = data.pointer_mut("/topak/tools").unwrap().as_object_mut().unwrap();
    let first = tools.keys().next().unwrap().clone();
    tools[&first].as_object_mut().unwrap().insert("planted".into(), serde_json::json!(1));
    s.write("tree/b/data.json", &serde_json::to_string(&data).unwrap());
    s.write("tree/b/a.rego", "package a\n");
    s.write("tree/rules.json", r#"{"inside_targets":["x"],"releasers":[]}"#);
    s.write("tree/not-rules.json", "[1]");
    let planted = Tree::open(&s.0.join("tree")).unwrap();
    let o = run(&planted, &ask("V-3", "b", None), &s.0).await;
    assert_eq!(o.status, "refused", "{}", o.output);
    assert!(o.output.contains("planted"), "{}", o.output);
    assert!(o.programs[0].note.as_deref().unwrap().contains("no such file"));

    // The issued rules are read when they are named, and a file that is not rules is not a pass.
    let o = run(&planted, &ask("V-3", "b", Some("rules.json")), &s.0).await;
    assert!(o.output.contains("rules.json: 1 inside targets, 0 releasers"), "{}", o.output);
    for bad in ["not-rules.json", "../outside.json", "missing.json"] {
        let o = run(&planted, &ask("V-3", "b", Some(bad)), &s.0).await;
        assert_eq!(o.status, "not_run", "{bad}: {}", o.summary);
    }

    // No data.json, a data.json that is not JSON, a check of another name: none is clean.
    s.write("tree/empty/a.rego", "package a\n");
    assert_eq!(run(&planted, &ask("V-3", "empty", None), &s.0).await.status, "not_run");
    s.write("tree/broken/data.json", "{");
    assert_eq!(run(&planted, &ask("V-3", "broken", None), &s.0).await.status, "refused");
    assert_eq!(run(&planted, &ask("V-9", "b", None), &s.0).await.status, "not_run");
    assert_eq!(run(&planted, &ask("V-3", "../b", None), &s.0).await.status, "not_run");
}

#[tokio::test]
async fn a_check_whose_program_the_tree_does_not_hold_is_not_run() {
    let s = Scratch::new("noprogram");
    s.write("tree/b/a.rego", "package a\n");
    let tree = Tree::open(&s.0.join("tree")).unwrap();
    for check in ["V-1", "V-2", "V-4.build", "V-4.engines"] {
        let o = run(&tree, &ask(check, "b", None), &s.0).await;
        assert_eq!(o.status, "not_run", "{check}: {}", o.summary);
        assert!(o.summary.contains("does not hold the program"), "{check}: {}", o.summary);
        assert_eq!(o.exit, None);
    }
}

#[test]
fn only_the_helpers_own_page_is_answered() {
    let hosts = ["127.0.0.1:4174".to_string(), "localhost:4174".to_string()];
    let origins = ["http://127.0.0.1:4174".to_string(), "http://localhost:4174".to_string()];
    let go = |method: &str, path: &str, headers: &[(&str, &str)]| {
        let h = |name: &str| headers.iter().find(|(k, _)| *k == name).map(|(_, v)| v.to_string());
        admit(method, path, &h, &hosts, &origins)
    };
    let (host, mark, json, own) = (("host", "127.0.0.1:4174"), ("x-topak-editor", "1"), ("content-type", "application/json"), ("origin", "http://127.0.0.1:4174"));

    assert!(go("GET", "/", &[host]).is_ok());
    assert!(go("GET", "/", &[("host", "LOCALHOST:4174")]).is_ok());
    assert!(go("GET", "/assets/x.js", &[host, ("sec-fetch-site", "same-origin")]).is_ok());
    assert!(go("GET", "/", &[host, ("sec-fetch-site", "none")]).is_ok());
    assert!(go("GET", "/api/tree", &[host, mark]).is_ok());
    assert!(go("POST", "/api/check", &[host, mark, json, own]).is_ok());
    assert!(go("POST", "/api/check", &[host, mark, ("content-type", "application/json; charset=utf-8"), own]).is_ok());

    // another name for the same address, as a rebinding page would use
    assert!(go("GET", "/", &[("host", "evil.example:4174")]).is_err());
    assert!(go("GET", "/", &[("host", "127.0.0.1:9999")]).is_err());
    assert!(go("GET", "/", &[]).is_err());
    // another page in the same browser
    assert!(go("GET", "/api/tree", &[host, mark, ("origin", "http://evil.example")]).is_err());
    assert!(go("GET", "/api/tree", &[host, mark, ("origin", "null")]).is_err());
    assert!(go("GET", "/", &[host, ("sec-fetch-site", "cross-site")]).is_err());
    assert!(go("GET", "/api/tree", &[host, mark, ("sec-fetch-site", "same-site")]).is_err());
    // a request a form or an image could make
    assert!(go("GET", "/api/tree", &[host]).is_err());
    assert!(go("POST", "/api/check", &[host, mark, json]).is_err());
    assert!(go("POST", "/api/check", &[host, mark, ("content-type", "text/plain"), own]).is_err());
    assert!(go("POST", "/api/check", &[host, json, own]).is_err());
    assert!(go("POST", "/", &[host, own]).is_err());
    assert!(go("PUT", "/api/check", &[host, mark, json, own]).is_err());
    assert!(go("DELETE", "/index.html", &[host]).is_err());
}
