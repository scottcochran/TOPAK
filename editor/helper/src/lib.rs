//! What the editor's helper does for the page (ADR-0082 §2 L-3, §5 V-1 to V-4; Proposed).
//!
//! It reads a working tree and runs, on one bundle directory of it, the programs a gate runs. It decides nothing
//! and re-implements no check:
//!
//! | Check | Program |
//! |---|---|
//! | V-1 | `opa check`, the build `tools/OPA-PIN` names |
//! | V-2 | `opa test`, the same build |
//! | V-3 | `topak_bundle::allowlist::check`, linked into this program |
//! | V-4 | `mechanism/scripts/check-bundle.sh`, and `mechanism/scripts/compare-engines.py --strict` |
//!
//! **A result is one of three things, and only a program's own exit makes it `clean`.** `clean`: the program ran
//! and exited 0. `refused`: it ran and did not. `not_run`: it could not be started, or did not finish. A check
//! that was not run has not passed.
//!
//! **What it trusts.** The programs are the tree's own, and the helper runs them as the author would by hand, so it
//! is pointed only at a tree whose programs the author would run. The bundle's sources and `data.json` are data:
//! they reach a program as a path in an argument and are never interpreted by the helper. Nothing here writes to
//! the tree. The programs write to temporary directories and to cargo's build directory.

use std::collections::BTreeSet;
use std::path::{Component, Path, PathBuf};
use std::process::Stdio;
use std::time::Duration;

use serde::{Deserialize, Serialize};
use serde_json::Value;
use sha2::{Digest, Sha256};
use tokio::io::AsyncReadExt;
use tokio::process::Command;

/// The source of V-3's program as this helper was built with it. Its digest is shown beside V-3's result.
const ALLOWLIST_RS: &[u8] = include_bytes!("../../../mechanism/crates/topak-bundle/src/allowlist.rs");
const ALLOWLIST_PATH: &str = "mechanism/crates/topak-bundle/src/allowlist.rs";
const OPA_PIN: &str = "tools/OPA-PIN";
const OPA_WRAPPER: &str = "tools/opa";
const OPA_IMAGE: &str = "editor/scripts/opa-image.sh";
const CHECK_BUNDLE: &str = "mechanism/scripts/check-bundle.sh";
const COMPARE_ENGINES: &str = "mechanism/scripts/compare-engines.py";
/// What is kept of a program's output. More than this is cut, and the result says so.
const OUTPUT_LIMIT: usize = 64 * 1024;

pub fn sha256_hex(bytes: &[u8]) -> String {
    hex::encode(Sha256::digest(bytes))
}

// ---- the working tree ---------------------------------------------------------------------------

/// A working tree, by its resolved path. Every path the page names is resolved inside it or refused.
#[derive(Clone, Debug)]
pub struct Tree {
    root: PathBuf,
}

impl Tree {
    pub fn open(root: &Path) -> Result<Tree, String> {
        let root = root.canonicalize().map_err(|e| format!("{}: {e}", root.display()))?;
        if !root.is_dir() {
            return Err(format!("{} is not a directory", root.display()));
        }
        Ok(Tree { root })
    }

    pub fn root(&self) -> &Path {
        &self.root
    }

    /// A path of the tree, named relative to its root. Refused when it is absolute, has a `..`, or resolves,
    /// through a link, to somewhere outside the tree.
    pub fn resolve(&self, rel: &str) -> Result<PathBuf, String> {
        let given = Path::new(rel);
        if rel.is_empty() || rel.contains('\0') {
            return Err("no path was given".into());
        }
        if !given.components().all(|c| matches!(c, Component::Normal(_) | Component::CurDir)) {
            return Err(format!("{rel}: a path is named from the tree's root, with no `..`"));
        }
        let full = self.root.join(given).canonicalize().map_err(|e| format!("{rel}: {e}"))?;
        if !full.starts_with(&self.root) {
            return Err(format!("{rel}: resolves outside the working tree"));
        }
        Ok(full)
    }

    pub fn dir(&self, rel: &str) -> Result<PathBuf, String> {
        let p = self.resolve(rel)?;
        if p.is_dir() { Ok(p) } else { Err(format!("{rel}: not a directory")) }
    }

    pub fn file(&self, rel: &str) -> Result<PathBuf, String> {
        let p = self.resolve(rel)?;
        if p.is_file() { Ok(p) } else { Err(format!("{rel}: not a file")) }
    }

    fn rel(&self, p: &Path) -> String {
        p.strip_prefix(&self.root).unwrap_or(p).display().to_string()
    }

    /// A program of the tree and the digest of its file, or why it cannot be named.
    fn program(&self, rel: &str) -> Result<(PathBuf, Program), String> {
        let path = self.file(rel)?;
        let bytes = std::fs::read(&path).map_err(|e| format!("{rel}: {e}"))?;
        Ok((path, Program { name: rel.to_string(), sha256: sha256_hex(&bytes), note: None }))
    }
}

// ---- a bundle directory -------------------------------------------------------------------------

#[derive(Serialize, Debug, Clone, PartialEq)]
pub struct BundleFile {
    /// Relative to the bundle directory, with `/`.
    pub path: String,
    pub sha256: String,
    /// `source` and `data` are what the revision is over. `test` is a `_test.rego`. `other` is anything else.
    pub kind: &'static str,
}

#[derive(Serialize, Debug, Clone, PartialEq)]
pub struct Bundle {
    pub dir: String,
    /// SHA-256 over the sorted (path, bytes) of every non-test `.rego` and `data.json` (ADR-0044 §2), as
    /// `mechanism/scripts/build-bundle.sh` computes it.
    pub revision: String,
    pub files: Vec<BundleFile>,
    /// `mechanism/bundles/<revision>.tar.gz` is in the tree. V-4's programs read it.
    pub tarball: bool,
}

fn walk(dir: &Path, base: &Path, out: &mut Vec<(String, PathBuf)>) -> std::io::Result<()> {
    for entry in std::fs::read_dir(dir)? {
        let entry = entry?;
        let kind = entry.file_type()?;
        let path = entry.path();
        // `find -type f` does not follow a link, and neither does this.
        if kind.is_dir() {
            walk(&path, base, out)?;
        } else if kind.is_file() {
            let rel = path.strip_prefix(base).expect("under base");
            let rel = rel.components().map(|c| c.as_os_str().to_string_lossy().into_owned()).collect::<Vec<_>>().join("/");
            out.push((rel, path));
        }
    }
    Ok(())
}

fn kind_of(rel: &str) -> &'static str {
    let name = rel.rsplit('/').next().unwrap_or(rel);
    if name == "data.json" {
        "data"
    } else if name.ends_with("_test.rego") {
        "test"
    } else if name.ends_with(".rego") {
        "source"
    } else {
        "other"
    }
}

pub fn bundle(tree: &Tree, rel: &str) -> Result<Bundle, String> {
    let dir = tree.dir(rel)?;
    let mut found = Vec::new();
    walk(&dir, &dir, &mut found).map_err(|e| format!("{rel}: {e}"))?;
    // `LC_ALL=C sort` over the names as `find .` prints them: `./a/b`, by byte.
    found.sort_by(|a, b| format!("./{}", a.0).as_bytes().cmp(format!("./{}", b.0).as_bytes()));
    let mut over = Sha256::new();
    let mut files = Vec::new();
    for (name, path) in &found {
        let bytes = std::fs::read(path).map_err(|e| format!("{name}: {e}"))?;
        let kind = kind_of(name);
        if kind == "source" || kind == "data" {
            over.update(format!("./{name}").as_bytes());
            over.update([0]);
            over.update(&bytes);
            over.update([0]);
        }
        files.push(BundleFile { path: name.clone(), sha256: sha256_hex(&bytes), kind });
    }
    let revision = hex::encode(over.finalize());
    let tarball = tree.root().join("mechanism/bundles").join(format!("{revision}.tar.gz")).is_file();
    Ok(Bundle { dir: tree.rel(&dir), revision, files, tarball })
}

// ---- how the pinned OPA is run ------------------------------------------------------------------

#[derive(Serialize, Debug, Clone, PartialEq)]
pub struct Opa {
    /// `binary`: `tools/opa`, which runs the pinned binary and refuses another. `image`: the pinned image by its
    /// digest, through docker. `none`: neither is here.
    pub how: &'static str,
    pub release: String,
    pub says: String,
}

fn pin(tree: &Tree, key: &str) -> String {
    std::fs::read_to_string(tree.root().join(OPA_PIN))
        .ok()
        .and_then(|t| t.lines().find_map(|l| l.strip_prefix(&format!("{key} ")).map(str::to_string)))
        .unwrap_or_default()
}

async fn succeeds(mut cmd: Command) -> Result<String, String> {
    cmd.stdin(Stdio::null()).stdout(Stdio::piped()).stderr(Stdio::piped()).kill_on_drop(true);
    match tokio::time::timeout(Duration::from_secs(20), cmd.output()).await {
        Err(_) => Err("no answer in 20 s".into()),
        Ok(Err(e)) => Err(e.to_string()),
        Ok(Ok(o)) if o.status.success() => Ok(String::from_utf8_lossy(&o.stdout).trim().to_string()),
        Ok(Ok(o)) => Err(String::from_utf8_lossy(&o.stderr).lines().next().unwrap_or("it failed").trim().to_string()),
    }
}

async fn docker() -> Result<String, String> {
    let mut c = Command::new("docker");
    c.args(["version", "--format", "{{.Server.Version}}"]);
    succeeds(c).await.map_err(|e| format!("docker does not answer: {e}"))
}

pub async fn opa(tree: &Tree) -> Opa {
    let release = pin(tree, "release");
    let image = pin(tree, "image");
    let mut wrapper = Command::new(tree.root().join(OPA_WRAPPER));
    wrapper.arg("version").env_remove("OPA").env_remove("OPA_UNPINNED");
    let binary = match succeeds(wrapper).await {
        Ok(_) => {
            let says = format!("{OPA_WRAPPER}: the binary {OPA_PIN} names, sha256 {}", pin(tree, "binary_linux_amd64_static_sha256"));
            return Opa { how: "binary", release, says };
        }
        Err(e) => e,
    };
    if !image.contains("@sha256:") {
        return Opa { how: "none", release, says: format!("{OPA_WRAPPER}: {binary}. {OPA_PIN} names no image by digest") };
    }
    match docker().await {
        Ok(_) => Opa { how: "image", release, says: format!("the image {OPA_PIN} names, {image}, through docker ({OPA_WRAPPER}: {binary})") },
        Err(d) => Opa { how: "none", release, says: format!("{OPA_WRAPPER}: {binary}. The pinned image cannot be run either: {d}") },
    }
}

// ---- results ------------------------------------------------------------------------------------

#[derive(Serialize, Debug, Clone, PartialEq)]
pub struct Program {
    pub name: String,
    pub sha256: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub note: Option<String>,
}

#[derive(Serialize, Debug, Clone, PartialEq)]
pub struct Outcome {
    pub check: String,
    /// `clean`, `refused` or `not_run`.
    pub status: &'static str,
    /// One line: the program's last line, or why it was not run.
    pub summary: String,
    /// What was run, as a command line. Empty when nothing was.
    pub command: String,
    /// The program and what it reads its pin from, each by the digest of its file.
    pub programs: Vec<Program>,
    /// The bundle's directory and the revision it had when the check read it.
    pub dir: String,
    pub revision: String,
    pub exit: Option<i32>,
    pub output: String,
}

/// The checks the helper runs, in the order the page lists them.
pub const CHECKS: [&str; 5] = ["V-1", "V-2", "V-3", "V-4.build", "V-4.engines"];

#[derive(Deserialize, Debug, Default)]
pub struct Ask {
    pub check: String,
    pub dir: String,
    /// The issued rules V-3 reads its two lists from: a file of the tree. None is the empty lists.
    #[serde(default)]
    pub rules: Option<String>,
}

struct Spawn {
    program: PathBuf,
    args: Vec<String>,
    env: Vec<(String, String)>,
    unset: Vec<&'static str>,
    shown: String,
    limit: Duration,
}

fn last_line(text: &str) -> String {
    text.lines().rev().find(|l| !l.trim().is_empty()).unwrap_or("").trim().chars().take(300).collect()
}

async fn spawn(s: Spawn) -> (&'static str, String, Option<i32>, String) {
    let mut cmd = Command::new(&s.program);
    cmd.args(&s.args).stdin(Stdio::null()).stdout(Stdio::piped()).stderr(Stdio::piped()).kill_on_drop(true);
    for k in &s.unset {
        cmd.env_remove(k);
    }
    for (k, v) in &s.env {
        cmd.env(k, v);
    }
    let mut child = match cmd.spawn() {
        Ok(c) => c,
        Err(e) => return ("not_run", format!("{} could not be started: {e}", s.shown), None, String::new()),
    };
    let (mut out, mut err) = (child.stdout.take().expect("piped"), child.stderr.take().expect("piped"));
    let read = async {
        let (mut a, mut b) = (Vec::new(), Vec::new());
        let _ = tokio::join!(out.read_to_end(&mut a), err.read_to_end(&mut b));
        let status = child.wait().await;
        (a, b, status)
    };
    let (a, b, status) = match tokio::time::timeout(s.limit, read).await {
        Ok(x) => x,
        Err(_) => return ("not_run", format!("stopped after {} s without finishing", s.limit.as_secs()), None, String::new()),
    };
    let mut text = String::from_utf8_lossy(&a).into_owned();
    let errs = String::from_utf8_lossy(&b);
    if !errs.trim().is_empty() {
        if !text.is_empty() && !text.ends_with('\n') {
            text.push('\n');
        }
        text.push_str(&errs);
    }
    if text.len() > OUTPUT_LIMIT {
        let mut cut = OUTPUT_LIMIT;
        while !text.is_char_boundary(cut) {
            cut -= 1;
        }
        text.truncate(cut);
        text.push_str("\n[the output is longer, and was cut here]\n");
    }
    match status {
        Err(e) => ("not_run", format!("its exit could not be read: {e}"), None, text),
        Ok(st) => match st.code() {
            Some(0) if text.trim().is_empty() => ("clean", "the program printed nothing and exited 0".into(), Some(0), text),
            Some(0) => ("clean", last_line(&text), Some(0), text),
            Some(c) => ("refused", last_line(&text), Some(c), text),
            None => ("not_run", "it was stopped by a signal".into(), None, text),
        },
    }
}

/// The two lists of the issued rules that W7 to W9 read. A whole `rules.json` parses as this.
#[derive(Deserialize, Default)]
struct IssuedLists {
    #[serde(default)]
    inside_targets: BTreeSet<String>,
    #[serde(default)]
    releasers: BTreeSet<String>,
}

fn allowlist(tree: &Tree, dir: &Path, rules: Option<&str>) -> (&'static str, String, String) {
    let data = dir.join("data.json");
    if !data.is_file() {
        return ("not_run", "the bundle has no data.json, so there is no allowlist to check".into(), String::new());
    }
    let value: Value = match std::fs::read(&data).map_err(|e| e.to_string()).and_then(|b| serde_json::from_slice(&b).map_err(|e| e.to_string())) {
        Ok(v) => v,
        Err(e) => return ("refused", format!("data.json is not JSON: {e}"), String::new()),
    };
    let (lists, read) = match rules.filter(|r| !r.trim().is_empty()) {
        None => (IssuedLists::default(), "no issued rules were named: both lists are empty, as the node passes them until the rules carry them".to_string()),
        Some(rel) => {
            let parsed = tree.file(rel).and_then(|p| std::fs::read(&p).map_err(|e| format!("{rel}: {e}"))).and_then(|b| {
                serde_json::from_slice::<IssuedLists>(&b).map_err(|e| format!("{rel}: not issued rules: {e}"))
            });
            match parsed {
                Ok(l) => {
                    let said = format!("{rel}: {} inside targets, {} releasers", l.inside_targets.len(), l.releasers.len());
                    (l, said)
                }
                Err(e) => return ("not_run", e, String::new()),
            }
        }
    };
    let issued = topak_bundle::Issued { inside_targets: lists.inside_targets, releasers: lists.releasers };
    match topak_bundle::allowlist::check(&value, &issued) {
        Ok(_) => ("clean", "allowlist::check reports nothing".into(), format!("issued rules: {read}\n")),
        Err(why) => {
            let mut text = format!("issued rules: {read}\n");
            for w in &why {
                text.push_str(w);
                text.push('\n');
            }
            ("refused", format!("allowlist::check refuses the bundle, {} reason{}", why.len(), if why.len() == 1 { "" } else { "s" }), text)
        }
    }
}

fn shown(tree: &Tree, program: &str, args: &[String]) -> String {
    let root = tree.root().display().to_string();
    let mut parts = vec![program.to_string()];
    parts.extend(args.iter().map(|a| a.strip_prefix(&format!("{root}/")).unwrap_or(a).to_string()));
    parts.join(" ")
}

/// Run one check on one bundle directory. `scratch` is a directory of the helper's own, outside the tree.
pub async fn run(tree: &Tree, ask: &Ask, scratch: &Path) -> Outcome {
    let mut o = Outcome {
        check: ask.check.clone(),
        status: "not_run",
        summary: String::new(),
        command: String::new(),
        programs: Vec::new(),
        dir: ask.dir.clone(),
        revision: String::new(),
        exit: None,
        output: String::new(),
    };
    if !CHECKS.contains(&ask.check.as_str()) {
        o.summary = format!("{} is not a check this helper runs", ask.check);
        return o;
    }
    let b = match bundle(tree, &ask.dir) {
        Ok(b) => b,
        Err(e) => {
            o.summary = e;
            return o;
        }
    };
    let dir = tree.root().join(&b.dir);
    let at = dir.display().to_string();
    o.dir = b.dir.clone();
    o.revision = b.revision.clone();

    if ask.check == "V-3" {
        o.programs.push(Program {
            name: ALLOWLIST_PATH.into(),
            sha256: sha256_hex(ALLOWLIST_RS),
            note: Some(match std::fs::read(tree.root().join(ALLOWLIST_PATH)) {
                Ok(now) if now == ALLOWLIST_RS => "linked into the helper, and the tree's file is the same".into(),
                Ok(_) => "linked into the helper. THE TREE'S FILE DIFFERS: build the helper again".into(),
                Err(_) => "linked into the helper. The tree has no such file".into(),
            }),
        });
        o.command = "topak_bundle::allowlist::check(data.json, issued)".into();
        let (status, summary, output) = allowlist(tree, &dir, ask.rules.as_deref());
        (o.status, o.summary, o.output) = (status, summary, output);
        return o;
    }

    // The programs below are the tree's. Each is named with the digest of its file before it is started.
    let need = |rel: &str, o: &mut Outcome| -> Option<PathBuf> {
        match tree.program(rel) {
            Ok((path, p)) => {
                o.programs.push(p);
                Some(path)
            }
            Err(e) => {
                o.summary = format!("the tree does not hold the program: {e}");
                None
            }
        }
    };
    if need(OPA_PIN, &mut o).is_none() {
        return o;
    }
    let root = tree.root().display().to_string();
    let image_env = |how: &Opa| -> Vec<(String, String)> {
        if how.how == "image" { vec![("TOPAK_OPA_ROOT".into(), root.clone())] } else { Vec::new() }
    };

    let s = match ask.check.as_str() {
        "V-1" | "V-2" => {
            let how = opa(tree).await;
            let verb = if ask.check == "V-1" { "check" } else { "test" };
            let (rel, name) = match how.how {
                "binary" => (OPA_WRAPPER, "tools/opa"),
                "image" => (OPA_IMAGE, "opa"),
                _ => {
                    o.summary = format!("no pinned OPA to run: {}", how.says);
                    return o;
                }
            };
            let Some(program) = need(rel, &mut o) else { return o };
            o.programs.last_mut().expect("just pushed").note = Some(how.says.clone());
            let args = vec![verb.to_string(), at.clone()];
            Spawn { shown: shown(tree, name, &args), program, args, env: image_env(&how), unset: vec!["OPA", "OPA_UNPINNED"], limit: Duration::from_secs(180) }
        }
        "V-4.build" => {
            let Some(program) = need(CHECK_BUNDLE, &mut o) else { return o };
            if need("mechanism/scripts/build-bundle.sh", &mut o).is_none() {
                return o;
            }
            if let Err(e) = docker().await {
                o.summary = format!("{CHECK_BUNDLE} needs docker, and {e}");
                return o;
            }
            let args = vec![at.clone()];
            Spawn { shown: shown(tree, CHECK_BUNDLE, &args), program, args, env: Vec::new(), unset: vec!["TOPAK_BUNDLE_SECRET"], limit: Duration::from_secs(900) }
        }
        _ => {
            let Some(script) = need(COMPARE_ENGINES, &mut o) else { return o };
            let how = opa(tree).await;
            let mut env = image_env(&how);
            match how.how {
                "binary" => {}
                "image" => {
                    // tools/opa runs what OPA names. It is given the pinned image, by the digest of the pin, and
                    // told so: the wrapper's own check is of a binary's digest, which an image does not have.
                    let Some(shim) = need(OPA_IMAGE, &mut o) else { return o };
                    env.push(("OPA".into(), shim.display().to_string()));
                    env.push(("OPA_UNPINNED".into(), "1".into()));
                    env.push(("TMPDIR".into(), scratch.display().to_string()));
                    env.push(("TOPAK_OPA_MOUNT".into(), scratch.display().to_string()));
                }
                _ => {
                    o.summary = format!("no pinned OPA to run: {}", how.says);
                    return o;
                }
            }
            if need(OPA_WRAPPER, &mut o).is_none() {
                return o;
            }
            o.programs.last_mut().expect("just pushed").note = Some(how.says.clone());
            for tool in ["python3", "cargo"] {
                let mut c = Command::new(tool);
                c.arg("--version");
                if let Err(e) = succeeds(c).await {
                    o.summary = format!("{COMPARE_ENGINES} needs {tool}, and {e}");
                    return o;
                }
            }
            // --strict: an error at the linked engine is a refusal here, whichever way OPA's evaluator decided.
            let args = vec![script.display().to_string(), "--policies".into(), at.clone(), "--strict".into()];
            let unset = if how.how == "image" { Vec::new() } else { vec!["OPA", "OPA_UNPINNED"] };
            Spawn { shown: shown(tree, "python3", &args), program: PathBuf::from("python3"), args, env, unset, limit: Duration::from_secs(1800) }
        }
    };
    o.command = s.shown.clone();
    let (status, summary, exit, output) = spawn(s).await;
    (o.status, o.summary, o.exit, o.output) = (status, summary, exit, output);
    // The sources may have changed while the program ran. A result names the revision read before and after.
    match bundle(tree, &o.dir) {
        Ok(after) if after.revision == o.revision => {}
        _ => {
            o.status = "not_run";
            o.summary = format!("the bundle's sources changed while the check ran, so this is a result for no one revision (before: {})", &o.revision[..16]);
        }
    }
    o
}

// ---- which requests are answered ----------------------------------------------------------------

/// What a request must carry to be answered. The helper is on the loopback interface, where any page in the
/// author's browser and any local program can reach it, so the address alone is not who is asking.
///
/// - `Host` is this helper's own address. A page reached under another name is refused, whatever it resolves to.
/// - `Origin`, when sent, is this helper's own.
/// - `Sec-Fetch-Site`, when sent, is `same-origin`, or `none` for a page the author opened.
/// - Under `/api/`, the header `X-Topak-Editor: 1`. A page of another origin cannot send it without asking first,
///   and the helper answers no such asking. A `POST` carries `Origin` and a JSON body.
pub fn admit(method: &str, path: &str, header: &dyn Fn(&str) -> Option<String>, hosts: &[String], origins: &[String]) -> Result<(), &'static str> {
    match header("host") {
        Some(h) if hosts.iter().any(|x| x.eq_ignore_ascii_case(&h)) => {}
        _ => return Err("the Host header is not this helper's address"),
    }
    let origin = header("origin");
    if let Some(o) = &origin {
        if !origins.iter().any(|x| x == o) {
            return Err("the request comes from another origin");
        }
    }
    if let Some(site) = header("sec-fetch-site") {
        if site != "same-origin" && site != "none" {
            return Err("the request comes from another site");
        }
    }
    if method != "GET" && method != "POST" {
        return Err("only GET and POST are answered");
    }
    if path.starts_with("/api/") {
        if header("x-topak-editor").as_deref() != Some("1") {
            return Err("an API request carries X-Topak-Editor: 1");
        }
        if method == "POST" {
            if origin.is_none() {
                return Err("a POST carries its Origin");
            }
            match header("content-type") {
                Some(t) if t.split(';').next().unwrap_or("").trim().eq_ignore_ascii_case("application/json") => {}
                _ => return Err("a POST carries a JSON body"),
            }
        }
    } else if method != "GET" {
        return Err("the page's files are read with GET");
    }
    Ok(())
}
