//! The editor's helper as a process (ADR-0082 §2 L-3; Proposed).
//!
//!   topak-editor-helper --root <working tree> --dist <built page> [--port 4174]
//!
//! It listens on 127.0.0.1 and on no other address, and there is no option that changes that. It serves the built
//! page, says what tree it reads, and runs one check at a time on a bundle directory of that tree (lib.rs). It
//! holds no key, session or credential, opens no connection of its own, and writes nothing to the tree.

use std::convert::Infallible;
use std::path::{Component, Path, PathBuf};
use std::sync::Arc;

use http_body_util::{BodyExt, Full, Limited};
use hyper::body::{Bytes, Incoming};
use hyper::header::{HeaderValue, CONTENT_TYPE};
use hyper::server::conn::http1;
use hyper::service::service_fn;
use hyper::{Request, Response, StatusCode};
use hyper_util::rt::TokioIo;
use serde_json::{json, Value};
use tokio::net::TcpListener;
use tokio::sync::Mutex;
use topak_editor_helper::{admit, bundle, opa, run, Ask, Tree, CHECKS};

/// The page may load its own files and ask its own origin, and nothing else. The built page carries the same
/// policy in a meta element (vite.config.ts); here it is a header as well.
const CSP: &str = "default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; style-src 'self' 'unsafe-inline'; \
                   img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; \
                   frame-ancestors 'none'";
const BODY_LIMIT: usize = 64 * 1024;

struct State {
    tree: Tree,
    dist: PathBuf,
    hosts: Vec<String>,
    origins: Vec<String>,
    scratch: PathBuf,
    /// One check at a time: the programs build into shared directories.
    busy: Mutex<()>,
}

fn reply(status: StatusCode, kind: &str, body: Vec<u8>) -> Response<Full<Bytes>> {
    let mut r = Response::new(Full::new(Bytes::from(body)));
    *r.status_mut() = status;
    let h = r.headers_mut();
    h.insert(CONTENT_TYPE, HeaderValue::from_str(kind).expect("a content type"));
    h.insert("content-security-policy", HeaderValue::from_static(CSP));
    h.insert("x-content-type-options", HeaderValue::from_static("nosniff"));
    h.insert("cross-origin-resource-policy", HeaderValue::from_static("same-origin"));
    h.insert("referrer-policy", HeaderValue::from_static("no-referrer"));
    h.insert("cache-control", HeaderValue::from_static("no-store"));
    r
}

fn say(status: StatusCode, v: Value) -> Response<Full<Bytes>> {
    reply(status, "application/json", serde_json::to_vec(&v).expect("serializable"))
}

fn refuse(status: StatusCode, why: &str) -> Response<Full<Bytes>> {
    say(status, json!({ "error": why }))
}

fn kind_of(path: &Path) -> &'static str {
    match path.extension().and_then(|e| e.to_str()).unwrap_or("") {
        "html" => "text/html; charset=utf-8",
        "js" => "text/javascript; charset=utf-8",
        "css" => "text/css; charset=utf-8",
        "json" => "application/json",
        "wasm" => "application/wasm",
        "svg" => "image/svg+xml",
        "png" => "image/png",
        "ico" => "image/x-icon",
        _ => "application/octet-stream",
    }
}

fn page(dist: &Path, path: &str) -> Response<Full<Bytes>> {
    let rel = path.trim_start_matches('/');
    let rel = if rel.is_empty() { "index.html" } else { rel };
    let given = Path::new(rel);
    if !given.components().all(|c| matches!(c, Component::Normal(_))) || rel.contains('%') || rel.contains('\\') {
        return refuse(StatusCode::NOT_FOUND, "no such file");
    }
    match dist.join(given).canonicalize() {
        Ok(full) if full.starts_with(dist) && full.is_file() => match std::fs::read(&full) {
            Ok(bytes) => reply(StatusCode::OK, kind_of(&full), bytes),
            Err(_) => refuse(StatusCode::NOT_FOUND, "no such file"),
        },
        _ => refuse(StatusCode::NOT_FOUND, "no such file"),
    }
}

async fn head_commit(tree: &Tree) -> Option<String> {
    let out = tokio::process::Command::new("git").arg("-C").arg(tree.root()).args(["rev-parse", "HEAD"]).output().await.ok()?;
    out.status.success().then(|| String::from_utf8_lossy(&out.stdout).trim().to_string())
}

async fn body(req: Request<Incoming>) -> Result<Value, &'static str> {
    let bytes = Limited::new(req.into_body(), BODY_LIMIT).collect().await.map_err(|_| "the body is too long or was cut short")?.to_bytes();
    serde_json::from_slice(&bytes).map_err(|_| "the body is not JSON")
}

async fn handle(st: Arc<State>, req: Request<Incoming>) -> Result<Response<Full<Bytes>>, Infallible> {
    let method = req.method().as_str().to_string();
    let path = req.uri().path().to_string();
    let headers = req.headers().clone();
    let header = |name: &str| headers.get(name).and_then(|v| v.to_str().ok()).map(str::to_string);
    if let Err(why) = admit(&method, &path, &header, &st.hosts, &st.origins) {
        return Ok(refuse(StatusCode::FORBIDDEN, why));
    }
    let answer = match (method.as_str(), path.as_str()) {
        ("GET", "/api/tree") => say(
            StatusCode::OK,
            json!({
                "helper": env!("CARGO_PKG_NAME"),
                "root": st.tree.root().display().to_string(),
                "commit": head_commit(&st.tree).await,
                "opa": opa(&st.tree).await,
                "checks": CHECKS,
                "writes": false,
            }),
        ),
        ("POST", "/api/bundle") => match body(req).await {
            Err(why) => refuse(StatusCode::BAD_REQUEST, why),
            Ok(v) => match bundle(&st.tree, v.get("dir").and_then(Value::as_str).unwrap_or("")) {
                Ok(b) => say(StatusCode::OK, serde_json::to_value(b).expect("serializable")),
                Err(why) => refuse(StatusCode::BAD_REQUEST, &why),
            },
        },
        ("POST", "/api/check") => match body(req).await.and_then(|v| serde_json::from_value::<Ask>(v).map_err(|_| "the body names a check and a dir")) {
            Err(why) => refuse(StatusCode::BAD_REQUEST, why),
            Ok(ask) => match st.busy.try_lock() {
                Err(_) => refuse(StatusCode::CONFLICT, "a check is running, and one runs at a time"),
                Ok(_held) => say(StatusCode::OK, serde_json::to_value(run(&st.tree, &ask, &st.scratch).await).expect("serializable")),
            },
        },
        (_, p) if p.starts_with("/api/") => refuse(StatusCode::NOT_FOUND, "no such request"),
        _ => page(&st.dist, &path),
    };
    Ok(answer)
}

fn usage() -> ! {
    eprintln!("usage: topak-editor-helper --root <working tree> --dist <built page> [--port 4174]");
    std::process::exit(2)
}

#[tokio::main(flavor = "current_thread")]
async fn main() {
    let (mut root, mut dist, mut port) = (None, None, 4174u16);
    let mut args = std::env::args().skip(1);
    while let Some(a) = args.next() {
        let mut value = || args.next().unwrap_or_else(|| usage());
        match a.as_str() {
            "--root" => root = Some(PathBuf::from(value())),
            "--dist" => dist = Some(PathBuf::from(value())),
            "--port" => port = value().parse().unwrap_or_else(|_| usage()),
            _ => usage(),
        }
    }
    let (Some(root), Some(dist)) = (root, dist) else { usage() };
    let tree = Tree::open(&root).unwrap_or_else(|e| {
        eprintln!("the working tree: {e}");
        std::process::exit(1)
    });
    let dist = dist.canonicalize().unwrap_or_else(|e| {
        eprintln!("the built page, {}: {e}. Build it with `npm run build`", dist.display());
        std::process::exit(1)
    });
    // A directory of the helper's own for what the programs write, removed when it stops.
    let scratch = std::env::temp_dir().canonicalize().expect("a temporary directory").join(format!("topak-editor-helper-{}", std::process::id()));
    std::fs::create_dir_all(&scratch).expect("a scratch directory");

    let listener = TcpListener::bind(("127.0.0.1", port)).await.unwrap_or_else(|e| {
        eprintln!("127.0.0.1:{port}: {e}");
        std::process::exit(1)
    });
    let port = listener.local_addr().expect("bound").port();
    let hosts = vec![format!("127.0.0.1:{port}"), format!("localhost:{port}")];
    let origins: Vec<String> = hosts.iter().map(|h| format!("http://{h}")).collect();
    println!("helper  http://127.0.0.1:{port}/  ·  tree {}  ·  page {}", tree.root().display(), dist.display());
    let st = Arc::new(State { tree, dist, hosts, origins, scratch: scratch.clone(), busy: Mutex::new(()) });

    let serve = async {
        loop {
            let Ok((stream, _)) = listener.accept().await else { continue };
            let st = st.clone();
            tokio::spawn(async move {
                let _ = http1::Builder::new().serve_connection(TokioIo::new(stream), service_fn(move |req| handle(st.clone(), req))).await;
            });
        }
    };
    tokio::select! {
        _ = serve => {}
        _ = tokio::signal::ctrl_c() => {}
    }
    let _ = std::fs::remove_dir_all(&scratch);
}
