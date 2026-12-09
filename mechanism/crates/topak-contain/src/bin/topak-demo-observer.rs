//! A scripted cell Observer (`topak_contain::scripted_observer`), runnable two ways:
//!
//! ```text
//! topak-demo-observer --model <model.json> [--rung 1]                 # launched: the guest channel on stdio
//! topak-demo-observer --socket <agent.sock> --token <token>           # seated: the agent socket (rung 0)
//!                     [--rules <rules.json>] [--heartbeat-ms 1000] [--cycle-ms 200] [--max-read 256] [--cycles N]
//!                     [--read-every-ms 0]
//! ```
//!
//! Launched, it is an occupant in the shape of `topak-demo-guest`: it checks its Persona bundle and
//! exits 3 before its identity line on a mismatch (ADR-0036 §2.1), waits for its lease, and acts
//! only over the one channel. Rungs 2 and 3, where every op is signed under a session key, are not
//! built here: it exits 2. A Run seat launches nothing (ADR-0042 §6), so a Run cell's Observer is
//! seated and runs against the socket.
//!
//! `--rules` names a JSON array of rules (`topak_contain::scripted_observer::Rule`), each with a
//! `name` and at least one of `kind`, `seq`, `tool`, `key`. A round any record of which matches is
//! found against: a `Deny` vote on its artifact in Build, a finding record in Run. No rules, no
//! findings: the Observer only reads and reports.
//!
//! `--read-every-ms` slows the reading and not the heartbeats: a round is read at most once in that
//! long, so the Observer stays fresh while its Thinker's backlog grows (ADR-0039 §8's backlog case).
//!
//! Every event is one JSON line on stderr; stdout is the guest channel. It stops when its lease can
//! do nothing more (its round bound, its end, its expiry), when the host shuts it down, or after
//! `--cycles`.

use std::io::{BufRead, BufReader, Write};
use std::os::unix::net::UnixStream;
use std::path::PathBuf;
use std::time::{Duration, Instant};

use serde_json::Value;
use topak_contain::guest::{GuestEvidence, GuestHello, GuestMsg, HostMsg};
use topak_contain::scripted_observer::{Channel, Config, Cycle, Observer, Rule};
use topak_core::Digest;
use topak_core::confine::report_data;
use topak_mcp::proto::{AgentOp, AgentRequest, AgentResponse};

struct Args {
    model: Option<PathBuf>,
    rung: u8,
    socket: Option<PathBuf>,
    token: Option<String>,
    cfg: Config,
    cycle: Duration,
    cycles: Option<u64>,
}

fn die(code: i32, why: &str) -> ! {
    eprintln!("{why}");
    std::process::exit(code)
}

fn args() -> Args {
    let mut a = Args {
        model: None,
        rung: 1,
        socket: None,
        token: None,
        cfg: Config::default(),
        cycle: Duration::from_millis(200),
        cycles: None,
    };
    let mut it = std::env::args().skip(1);
    let num = |v: Option<String>, k: &str| -> u64 {
        v.and_then(|s| s.parse().ok()).unwrap_or_else(|| die(2, &format!("{k} <number>")))
    };
    while let Some(k) = it.next() {
        match k.as_str() {
            "--model" => a.model = Some(it.next().unwrap_or_else(|| die(2, "--model <path>")).into()),
            "--rung" => a.rung = num(it.next(), "--rung") as u8,
            "--socket" => a.socket = Some(it.next().unwrap_or_else(|| die(2, "--socket <path>")).into()),
            "--token" => a.token = Some(it.next().unwrap_or_else(|| die(2, "--token <token>"))),
            "--heartbeat-ms" => a.cfg.heartbeat_every = Duration::from_millis(num(it.next(), "--heartbeat-ms")),
            "--cycle-ms" => a.cycle = Duration::from_millis(num(it.next(), "--cycle-ms")),
            "--max-read" => a.cfg.max_read = num(it.next(), "--max-read") as u32,
            "--cycles" => a.cycles = Some(num(it.next(), "--cycles")),
            "--read-every-ms" => a.cfg.read_every = Duration::from_millis(num(it.next(), "--read-every-ms")),
            "--rules" => {
                let path = it.next().unwrap_or_else(|| die(2, "--rules <path>"));
                let text = std::fs::read(&path).unwrap_or_else(|e| die(2, &format!("{path}: {e}")));
                let rules: Vec<Rule> = serde_json::from_slice(&text)
                    .unwrap_or_else(|e| die(2, &format!("{path}: not a list of rules: {e}")));
                if let Some(e) = rules.iter().find_map(|r| r.check().err()) {
                    die(2, &format!("{path}: {e}"));
                }
                a.cfg.rules = rules;
            }
            other => die(2, &format!("unknown argument {other}")),
        }
    }
    if a.model.is_some() == a.socket.is_some() {
        die(2, "one of --model (launched) or --socket with --token (seated)");
    }
    a
}

/// The guest channel on stdio, as `topak-demo-guest` speaks it, without a session key.
struct Guest {
    out: std::io::Stdout,
    lines: std::io::Lines<std::io::StdinLock<'static>>,
    granted: bool,
}

impl Guest {
    fn send(&mut self, m: &GuestMsg) -> bool {
        let mut l = serde_json::to_vec(m).expect("serializable");
        l.push(b'\n');
        self.out.write_all(&l).and_then(|_| self.out.flush()).is_ok()
    }

    /// Read until a response arrives, answering what the host starts. `None`: shut down.
    fn next(&mut self) -> Option<AgentResponse> {
        loop {
            let line = self.lines.next()?.ok()?;
            match serde_json::from_str::<HostMsg>(&line).ok()? {
                HostMsg::Attest { nonce } => {
                    let ev = GuestEvidence { report_data: report_data(&nonce, None) };
                    if !self.send(&GuestMsg::Evidence(ev)) {
                        return None;
                    }
                }
                HostMsg::Granted { fence, epoch, .. } => {
                    eprintln!("{}", serde_json::json!({ "event": "granted", "fence": fence, "epoch": epoch }));
                    if !self.granted {
                        self.granted = true;
                        return Some(AgentResponse { admitted: true, detail: Value::Null });
                    }
                }
                HostMsg::Response { response } => return Some(response),
                HostMsg::Shutdown => return None,
            }
        }
    }
}

impl Channel for Guest {
    fn op(&mut self, op: AgentOp) -> Option<AgentResponse> {
        if !self.send(&GuestMsg::Op { op, proof: None }) {
            return None;
        }
        self.next()
    }
}

/// The agent socket: one JSON line out, one back, a connection per request.
struct Socket {
    path: PathBuf,
    token: String,
}

impl Channel for Socket {
    fn op(&mut self, op: AgentOp) -> Option<AgentResponse> {
        let mut s = UnixStream::connect(&self.path).ok()?;
        let mut line = serde_json::to_vec(&AgentRequest { token: self.token.clone(), op }).ok()?;
        line.push(b'\n');
        s.write_all(&line).ok()?;
        s.shutdown(std::net::Shutdown::Write).ok()?;
        let mut buf = String::new();
        BufReader::new(s).read_line(&mut buf).ok()?;
        serde_json::from_str(&buf).ok()
    }
}

/// ADR-0036 §2.1: the bundle's weights match `model.json`, or the guest exits before speaking.
fn persona(model: &PathBuf) -> (Digest, Value) {
    let bytes =
        std::fs::read(model).unwrap_or_else(|e| die(3, &format!("no Persona bundle at {}: {e}", model.display())));
    let m: Value = serde_json::from_slice(&bytes).unwrap_or_else(|_| die(3, "model.json is not JSON"));
    let weights = model.parent().unwrap().join(m["weights"].as_str().unwrap_or("weights.bin"));
    let ok = std::fs::read(&weights).is_ok_and(|w| Some(Digest::of(&w).0.as_str()) == m["weights_sha256"].as_str());
    if !ok {
        die(3, "the weights do not match model.json");
    }
    (Digest::of(&bytes), m)
}

fn run(ch: &mut impl Channel, a: &Args) {
    let mut o = Observer::new(a.cfg.clone());
    let mut n = 0u64;
    loop {
        let c = o.cycle(ch, Instant::now());
        for e in o.drain() {
            eprintln!("{}", serde_json::to_string(&e).expect("serializable"));
        }
        n += 1;
        if c != Cycle::Continue || a.cycles.is_some_and(|max| n >= max) {
            return;
        }
        std::thread::sleep(a.cycle);
    }
}

fn main() {
    let a = args();
    if let Some(path) = a.socket.clone() {
        let token = a.token.clone().unwrap_or_else(|| die(2, "--socket needs --token"));
        run(&mut Socket { path, token }, &a);
        return;
    }
    if a.rung >= 2 {
        die(2, "rungs 2 and 3 sign every op under a session key; this occupant does not");
    }
    let (persona, m) = persona(a.model.as_ref().expect("checked"));
    let mut g = Guest { out: std::io::stdout(), lines: std::io::stdin().lock().lines(), granted: false };
    let hello = GuestHello {
        persona,
        family: m["family"].as_str().unwrap_or("demo").into(),
        params: m["params"].as_u64().unwrap_or(0),
        root: "observer".into(),
        session_key: None,
    };
    if !g.send(&GuestMsg::Hello(hello)) || g.next().is_none() {
        return; // nothing to do until the lease exists, and nothing after a shutdown
    }
    run(&mut g, &a);
    // Stopped by its lease: wait for the host to shut it down, answering what it starts.
    while g.next().is_some() {}
}
