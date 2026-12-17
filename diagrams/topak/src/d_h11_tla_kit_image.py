"""H11 — TLA+ checks run in the tla-kit image (ADR-0077, Proposed, at its R3): the image is a TOPAK pin by its
published digest, the `tlc` job runs in it, a `proofs` job reruns every proof module in it and refuses a count that
differs, and the prover pin moves by its own pull request, to a build that is open again (Q4). §1 to §4 and §6 are
built and on main; §5 is not begun.

Drawn 2026.11.17 from the record's first draft of 2026.11.16, when nothing it proposed was built. Redrawn 2026.12.17
from the record at R3: R1 (the custodian's answers to Q1 to Q3), R2 (tla-kit's v0.4.0, and §1 to §4 and §6 built) and
R3 (CI's runs, the third unsound case, the fixes `ff40755` lacks, and Q4). The revisions between were not drawn: H2's
tile had R2's and this diagram had none of them. The footer's state line is lib.STATE_H11.

What is drawn is compared with the files at the pin when the diagram is built (`_check`): the record's sentences in
MUST_SAY, the last tag of its History, each §7 condition's state, the files it cites by digest (CITED), the two pin
files' fields, the jobs of results.yml, and the counts of proof modules, results files and `pr`-tier rows. A failure
names what to re-read."""
import re

import lib
import modules as M
from lib import Canvas, STATUS, text_width

ID, SLUG = "H11", "tla-kit-image"
RECORDS = ('ADR-0077',)   # the records this diagram draws in full: a name of one opens it

W = 3600
S = 14
ADR = "decisions/ADR-0077.md"

# ---------------------------------------------------------------------------------------------- expectations
LAST_TAG = "R3"
HISTORY_TAGS = ["—", "—", "—", "R1", "R2", "R3"]
# §7's nine conditions, in order: the bold words each opens with, and whether the record marks it met
CONDITIONS = [
    ("tla-kit has published an attested release.", True),
    ("`TLA-KIT-PIN` names that release by digest, and `tools/check-pins.sh` checks it", True),
    ("`tlc` runs in the image on a pull request, with 0 differences on every module of the `pr` tier", True),
    ("`proofs` runs on a pull request and passes, counts only", True),
    ("`tools/TLAPS-PIN` carries `binary_sha256`, and the skill's setup check reports the prover pinned", True),
    ("§6's two corrections.", True),
    ("The dependent entries in Annex A are drafted", False),
    ("A reader who is not the drafter", False),
    ("The custodian's reading of every drafter's choice and recommendation", False),
]
# files the record cites by digest, as they are at the pin: each digest must be in the record and be the file's
CITED = {
    "tools/TLA-KIT-PIN": "4ace3f8f7ed0b0ae",
    "tools/TLA-PIN": "3413293630da647c",
    "tools/TLAPS-PIN": "598359e5f0fc9790",
    "tools/check-pins.sh": "c56eca6a0441e48b",
    "tools/check-proofs.sh": "f06a9c27b401b513",
    "tools/ci-plan.sh": "d54c1c2097276a90",
    "tools/install-tlaps.sh": "ecfe58a234df192e",
    "tools/tlapm": "3f392b5be2c9e85d",
    ".github/workflows/results.yml": "f8dc33e2f3e352d0",
    "spec/proof-results.sh": "5476b45862cf54b9",
    "spec/proof-cert.sh": "315fa3d07b7a42de",
    "spec/proof-scan.sh": "9ab9e2019300ee40",
    "spec/smt-checked": "d949be509c5e44d6",
    "spec/proof-certification.md": "29c944ce328590cd",
    "spec/defects/defects-run.sh": "3fb3d21fefddfbec",
    "spec/defects/CaseOverlap.tla": "a7a957e322235f44",
    "spec/defects/defects-results-2026.10.22.txt": "692d74d63b6bbec4",
    "spec/defects/defects-results-2026.12.15.txt": "12475f95c9915b1c",
}
KIT_PIN = {
    "release": "v0.4.0",
    "image": "ghcr.io/scottcochran/tla-kit@sha256:6c27b7a007d723b55c126eedd4a6f295ecefdfb98a1c27c34580eaab862b8f2f",
    "commit": "ada119b7db96089bc7b2bc6a3b774b92fab28fe1",
    "jar_sha256": "936a262061c914694dfd669a543be24573c45d5aa0ff20a8b96b23d01e050e88",
    "tlapm_sha256": "6182df63c4513b09c31c8de12c37f8045ace9cab2517c017a2fa75f466685bb2",
    "cvc5_sha256": "d4c534360e602f07adcbb2aafbe833e73ce1e7c6f2572cb7eee03de73d6e2e5b",
    "ethos_sha256": "97e95d36dcb596e6439d935af68e9005a508620f667af546d92d6d3700f26538",
    "pinned": "2026.11.18",
}
TLAPS_PIN = {
    "version": "1.6.0-pre", "commit": "7824dab",
    "binary_sha256": "e150fb793fb285922801252ddf96a227b060be293c2604e87be23935ef371e93",
    "binary_sha256_16": "e150fb793fb28592", "platform": "arm64-darwin",
    "backends": "Z3 4.8.9; Zenon 0.8.4 [a268]; Isabelle2025; LS4", "pinned": "2026.10.03",
}
JOBS = ["plan", "image", "tlc", "proofs", "reference", "lean", "floor"]
N_PROOFS, N_TIER = 39, 19
# sentences of the record the diagram restates or quotes; whitespace is folded before the comparison
MUST_SAY = [
    "*§1 to §4 and §6 are built and on `main`, by pull request #91, merged 2026.11.18 as `2c16bdb`, and both jobs run "
    "on GitHub (§7), with one clause of §3 not built, the scan on dispatch. §5 is not begun.*",
    "**The custodian settled nothing new.** One question is opened, Q4 (§5)",
    "**The custodian settled a second thing**, marked ⟨K2⟩: that `TLA-KIT-PIN` names `v0.4.0`.",
    "Q1, the move is made; Q2, it waits for cvc5 and ethos; Q3, strict.",
    "There are now 39 proof modules, whose results files count 18,015 obligations, and 19 modules in the tier.",
    "\"39 proof modules in 710s: every outcome as committed\"",
    "1 of 1,265 obligations of `NormFold_proof.tla` failed under `ff40755`, and `7824dab` had proved and certified all "
    "of them.",
    "It is tlaplus/tlapm#304, fixed by #308, merged 2026.11.09, which `ff40755` contains.",
    "By A4's scan, no result in the 39 proof modules rests on it.",
    "Of these, `9a52faf` has the last two rows only.",
    "**Which build the pin moves to is open again (Q4).**",
    "If no proof here could rest on a defect `ff40755` still has, take A. If one could, change the proof so that it "
    "cannot, or take C and wait for tla-kit to publish it.",
    "Until Q4 is answered, nothing below is started but (f) *(drafter's choice)*.",
    "There are now 39 certified results files, and 36 of them certify under `7824dab`.",
    "So 31 of the 34 certify under `ff40755`, as under `7824dab`.",
    "So under `ff40755` or any later build it would print \"no difference\" whatever the names in the inputs.",
    "**§5 is not a condition of this record.**",
    "No build is free of known soundness defects.",
]


def _need(ok, what):
    if not ok:
        raise M.CorpusError(f"H11: {what}: re-read ADR-0077 and redraw")


def _fields(rel):
    return dict(ln.split(" ", 1) for ln in M.text(rel).splitlines() if ln.strip() and not ln.startswith("#"))


def _check():
    """The record and the files it describes, at the pin, against what is drawn here."""
    raw = M.text(ADR)
    flat = " ".join(re.sub(r"^> ?", "", raw, flags=re.M).split())
    for said in MUST_SAY:
        _need(" ".join(said.split()) in flat, f"the record no longer says {said!r}")
    hist = raw.split("\n## History\n", 1)[1]
    tags = re.findall(r"^\| ([^|]+?) \| [^|]+ \| .* \|$", hist, re.M)
    tags = [t for t in tags if t != "Tag"]
    _need(tags == HISTORY_TAGS and tags[-1] == LAST_TAG, f"the History's tags are {tags}")
    sec = raw.split("\n### 7. Ratification condition\n", 1)[1].split("\n**No module is asked for**", 1)[0]
    items = [" ".join(i.split()) for i in re.split(r"\n- ", "\n" + sec.strip())[1:]]
    _need(len(items) == len(CONDITIONS), f"§7 has {len(items)} conditions")
    for item, (head, met) in zip(items, CONDITIONS):
        _need(item.startswith("**" + head), f"§7's condition {head!r} opens otherwise")
        live = re.sub(r"~~.*?~~", "", item)          # what R2 and R3 struck is not the state
        _need(("**Met" in live) == met and ("**Not met" in live) != met, f"§7's state of {head!r} has changed")
    for rel, want in CITED.items():
        _need(want in raw, f"the record does not cite {rel} at {want}")
        _need(M.sha16(rel) == want, f"{rel} is {M.sha16(rel)}, not the {want} the record cites")
    _need(_fields("tools/TLA-KIT-PIN") == KIT_PIN, "tools/TLA-KIT-PIN's fields have changed")
    _need(_fields("tools/TLAPS-PIN") == TLAPS_PIN, "tools/TLAPS-PIN's fields have changed")
    _need(KIT_PIN["jar_sha256"] in M.text("tools/TLA-PIN"), "tools/TLA-PIN names another jar than tools/TLA-KIT-PIN")
    wf = M.text(".github/workflows/results.yml").split("\njobs:\n", 1)[1]
    _need(re.findall(r"^  ([a-z]+):$", wf, re.M) == JOBS, "results.yml's jobs have changed")
    _need("container:" not in wf and "setup-java" not in wf, "results.yml runs tlc otherwise than by docker run")
    rows = [ln.split("\t") for ln in M.text("spec/modules.tsv").splitlines()[1:] if ln.strip()]
    _need(sum(r[3] == "pr" for r in rows) == N_TIER, "spec/modules.tsv has another number of `pr` rows")
    spec = M.ROOT / "spec"
    for pat in ("*_proof.tla", "*-proof-results-*.txt", "*-proof-cert-results-*.txt"):
        files = sorted(spec.glob(pat))
        _need(len(files) == N_PROOFS, f"spec/{pat} matches {len(files)} files")
        if pat.endswith(".txt"):
            _need(all("7824dab" in f.read_text(encoding="utf-8") for f in files), f"a spec/{pat} names another prover")


# ---------------------------------------------------------------------------------------------- layout helpers
def stack(c, x, y, w, specs, gap=16, size=S):
    """Cards one under another. specs: (title, body, accent, kwargs). Returns the bottom."""
    for t, b, acc, k in specs:
        y += c.card(x, y, w, t, b, accent=acc, size=size, **k) + gap
    return y - gap


def band(c, x, y, title, accent="ink", status=None, extra=""):
    c.text(x, y + 22, title, 22, accent, bold=True)
    if status:
        c.status(x + text_width(title, 22, True) + 20, y + 4, status, extra)
    return y + 54


def status_strip(c, x0, x1, y, items):
    """items: (label, key, extra). key is a lib STATUS key, or (label, accent, dash) for a pill the library lacks."""
    c.text(x0, y + 15, "Status", 15, "faint", bold=True)
    px0 = x0 + 80
    px = px0
    for lab, key, extra in items:
        lw = text_width(lab, 13.5, True) + 8
        if isinstance(key, tuple):
            plab, acc, dash = key
            pw = text_width(plab, 11.5, True) + 18
        else:
            pw = text_width(STATUS[key][0] + (f" · {extra}" if extra else ""), 11.5, True) + 18
        if px + lw + pw > x1:
            px = px0
            y += 34
        c.text(px, y + 15, lab, 13.5, "ink", bold=True)
        px += lw
        if isinstance(key, tuple):
            px += c.pill(px, y, plab, acc, 11.5, dash=dash) + 26
        else:
            px += c.status(px, y, key, extra) + 26
    return y + 42


BUILT = ("Built, on main since 2026.11.18", "green", None)
NOTBUILT = ("Not built", "red", "2 3")
NOTBEGUN = ("Not begun", "red", "2 3")
OPENQ = ("Open, the custodian's", "red", "6 4")

MET = "[[green|Met]]"
NOTMET = "[[red|Not met]]"
NOTDONE = "[[red|Not done]]"
TOREAD = "[[red|To be read]]"


# ---------------------------------------------------------------------------------------------- the diagram
def build():
    _check()
    c = Canvas(ID, "TLA+ checks run in the tla-kit image: the image is a pin by its published digest, CI reruns every "
               "proof module in it and refuses a count that differs, and the prover pin moves only by its own pull "
               "request, to a build that is open again",
               "ADR-0077 (Proposed, at R3 of 2026.12.15) answers tla-kit's Phase 2, which asks TOPAK to run the `tlc` job in "
               "the image, add a `proofs` job, fix the pin key the skill's scripts read, and record the pin. **Those are "
               "built and run in CI** (§1 to §4 and §6, pull request #91): `tools/TLA-KIT-PIN` names `v0.4.0`, whose "
               "attestations are verified before any job uses it. **The prover pin has not moved**: every results file "
               "still names `7824dab`, and CI reruns the proofs under the image's `ff40755`, comparing counts only. "
               "**That second build has earned its place**: it refused a proof `7824dab` had proved and certified, which "
               "led to a third unsound case of the pinned build. **The custodian has decided the move is made (Q1); which "
               "build it is to is open again (Q4)**, because upstream has fixed more since `ff40755`. §5's six steps are "
               "not begun.",
               W, "ADR-0077, whole: provenance note (⟨K1⟩, ⟨K2⟩, ⟨Q1⟩ to ⟨Q3⟩, Q4), Status and Status note (C2, C4), "
               "Depends on, Relates to, Carries a debt against, Context, §1 to §7 item by item, Options considered, "
               "Consequences, Open obligations, Annex A (six entries), History (six rows). Read at build and compared with "
               "the record: tools/TLA-KIT-PIN, tools/TLA-PIN and tools/TLAPS-PIN (every field), "
               ".github/workflows/results.yml (its jobs), spec/modules.tsv (its tiers), the proof modules and results files "
               "of spec/ as counted, and the digest of every file drawn with one. Read for the drawing: the headers of "
               "tools/check-pins.sh, tools/install-tlaps.sh and results.yml; ADR-0046 A4 and ADR-0045 A7 (pending); "
               "ADR-0069 §6 G-1, G-3, §9 C-2, §10.2, §10.3; G13 §2.6, §7 item 117. tla-kit's files and upstream's "
               "pull requests are drawn only as ADR-0077 reports them.",
               state=lib.STATE_H11)
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    g = 40
    y = c.y

    # ================================================================== status strip
    y = status_strip(c, X0, X1, y, [
        ("ADR-0077", "proposed", "C2, C4 · R3 of 2026.12.15, not reviewed"),
        ("`tools/TLA-KIT-PIN` (§1)", BUILT, ""),
        ("`tlc` in the image (§2)", BUILT, ""),
        ("the `proofs` job (§3)", BUILT, ""),
        ("the scan on dispatch (§3)", NOTBUILT, ""),
        ("`binary_sha256` in `tools/TLAPS-PIN` (§4)", BUILT, ""),
        ("§6's two corrections", BUILT, ""),
        ("the prover pin's move (§5)", NOTBEGUN, ""),
        ("Q4, which build", OPENQ, ""),
        ("Annex A", ("One of six entries drafted", "red", "2 3"), ""),
        ("ADR-0069 §6 G-3, §9 C-2, §10.2", "proposed", ""),
        ("ADR-0045 T-0045-29, T-0045-31; ADR-0046 §3, §4, A2, A3", "accepted", ""),
        ("ADR-0046 A4 and ADR-0045 A7, the third case", ("Pending", "amber", "6 4"), ""),
    ])
    y += c.para(X0, y, WW, "**Proposed and built are different things.** The files and jobs are on `main` and run; the record "
                "that asks for them is not ratified, and six of its nine conditions are met (§7). **The custodian has "
                "settled five things**: that a record is drafted ⟨K1⟩; that the move is made ⟨Q1⟩, waits for cvc5 and ethos "
                "⟨Q2⟩, and `proofs` is strict ⟨Q3⟩ (2026.11.17); and that the pin names `v0.4.0` ⟨K2⟩ (2026.11.18). "
                "R3 settled nothing new. Every other choice is the drafter's and unread. **C2** attaches because §3 claims "
                "to rerun every proof module in `spec/`; **C4** because §5 would resolve ADR-0046's open obligation "
                "\"Track or pin the prover\", and §4 pays the debt `tools/TLAPS-PIN` recorded against itself. C1 and C3 do "
                "not apply. Not a deployment matter (ADR-0069 §10.3). Closes nothing.", 14.5, "muted") + 34

    # ================================================================== band 1: the tree, the record, the image
    y = band(c, X0, y, "What runs today, what the record asks, and what the image supplies: four rows, three columns "
             "(§1 to §4; the pin files and workflows as they are)", status="proposed",
             extra="built, but for the scan on dispatch")
    GAP = 180
    CW = [960, 1360, WW - 960 - 1360 - 2 * GAP]
    CX = [X0, X0 + CW[0] + GAP, X0 + CW[0] + GAP + CW[1] + GAP]
    top = y + 40
    built = {"dash": None}

    rows = [
        # ---- row A: the image pin
        [("`tools/TLA-KIT-PIN` (`4ace3f8f7ed0b0ae`), and the `image` job that verifies it", [
            "`release v0.4.0`\n`image ghcr.io/scottcochran/tla-kit@sha256:6c27b7a007d723b55c126eedd4a6f295ecefdfb98a1c27c3"
            "4580eaab862b8f2f`\n`commit ada119b7db96089bc7b2bc6a3b774b92fab28fe1`\n`jar_sha256 936a2620…0e88` · "
            "`tlapm_sha256 6182df63…5bb2`\n`cvc5_sha256 d4c53436…2e5b` · `ethos_sha256 97e95d36…6538`\n`pinned 2026.11.18`",
            "**`results.yml`'s `image` job** reads the digest from the file and verifies both attestations, with the "
            "signing workflow and the tag named. `tlc` and `proofs` need it.",
            "**`tools/check-pins.sh`** (`c56eca6a0441e48b`), on every push: each field is well formed, the image is named "
            "by digest and not by tag, and the jar is the pinned one. It failed on each of five altered pins (§1). Since "
            "2026.12.04 it checks the OPA pin too.",
         ], "blue", {}),
         ("§1 · the tla-kit image is one of TOPAK's pins, by a published digest ⟨K1⟩ ⟨K2⟩", [
            "[[green|Built.]] **One line per field, `key value`**, in the form of `tools/TLAPS-PIN`; the digests are the "
            "ones the release's `PINS.json` gives for the installed files. cvc5's and ethos's are R2's (drafter's "
            "choice).",
            "**Only a digest tla-kit's release workflow published is pinned.** A local build of the image is working "
            "output.",
            "**The provenance is checked, not assumed.** Run against `v0.4.0`'s digest with `v0.3.0`'s tag, the "
            "verification fails, as it should. Each attestation is signed under GitHub's identity, not an issued key: "
            "under ADR-0069 §10.1 it meets C-2 and not G-2.",
            "**The prover's digests are compared and reported, not failed on**, while the two pins name different builds on "
            "purpose. The check becomes a failure once `tools/TLAPS-PIN` gains §5's `image` line.",
            "**One pull request moves the pin**, with evidence that fits what moved: a checker moved, the move waits on a "
            "record, as §5 is; no checker moved, `results` and `proofs` run green and no results file changes. By that "
            "rule `v0.5.0` could be taken on green runs, and `v0.6.0`, which moves the prover, waits on §5. **Neither is "
            "taken here.**",
            "**TOPAK decides its own moves.** tla-kit's log of them is kept by its custodian; this repository sends "
            "nothing there.",
         ], "amber", built),
         ("tla-kit's releases, each published by digest and attested (Context)", [
            "**`v0.1.0`** (2026.11.16): the jar and `tlapm` `ff40755`. **`v0.2.0` and `v0.3.0`** (the second 2026.11.17): "
            "an MCP server; no pin moves.",
            "**`v0.4.0`** (2026.11.18), **the one pinned**: adds cvc5 1.4.0, ethos 0.2.4 and the CPC signature, which end "
            "⟨Q2⟩'s wait.",
            "**`v0.5.0`** (2026.11.19): the skill's scripts; `v0.4.0`'s checkers.",
            "**`v0.6.0`** (2026.11.19, `sha256:494881db…a689`), the latest: `tlapm` moves to `9a52faf`, 13 commits after "
            "`ff40755`, and the base to Ubuntu 26.04.",
            "**No release has a later build.** Upstream's `1.6.0-pre` was at `186ed3c` on 2026.12.15, 152 commits after "
            "`9a52faf`, with Z3 5.4.1 for 4.8.9.",
         ], "grey", {})],
        # ---- row B: the jar
        [("The `tlc` job, in the image, and the jar it runs (T-0045-29)", [
            f"**One job per module of the tier: {N_TIER} modules** in `spec/modules.tsv` of tier `pr`, on a push or pull "
            "request that touches them. `tools/check-results.sh` regenerates each results file and compares it; one that "
            "differs is uploaded for reading, never committed.",
            "**`tools/TLA-PIN`** (`3413293630da647c`) names `v1.7.4` and `tools/tla2tools.jar`'s sha256, "
            "`936a2620…0e88`, which `tools/TLA-KIT-PIN` repeats and `tools/check-pins.sh` compares.",
            "**The latest run the record names**: all 19 passed on pull request #173 (run 49623768284, 2026.12.15).",
         ], "blue", {}),
         ("§2 · the `tlc` job runs in the image", [
            "[[green|Built.]] **By `docker run --user` on the runner, not as a `container:` job** (drafter's choice): the "
            "image's user is uid 1000 and the checkout is the runner's. `actions/setup-java` and `actions/setup-python` "
            "are gone.",
            "**The jar is the same bytes, so no results file should change**, and none did: 0 differences on all 15 modules "
            "the tier then had, on pull request #91. The script finds the jar through `TLA_JAR`, unchanged.",
            "**The JRE is now pinned too**: the image's Temurin 25 build, where `setup-java` gave whichever was current.",
            "**`tools/ci-plan.sh`** (`d54c1c2097276a90`) has `TLA-KIT-PIN` among the suite's inputs. The `reference`, "
            "`lean` and `floor` jobs are not changed: their tools are not in the image.",
         ], "amber", built),
         ("The image's jar is the same jar", [
            "**`tla2tools.jar` v1.7.4 at `936a262061c91469…`**, at `/opt/tla/tla2tools.jar`, with `TLA_JAR` set to it, in "
            "every release.",
            "**Before CI showed it**: tla-kit's spike found 490 rows and 0 differences on the 14 modules of the time (F-4), "
            "twice; `v0.4.0` gave 517 rows and 0 differences on 15.",
            "**What TLC checks is unchanged by where it runs**: small constants, each mutation failing the property it "
            "targets (H3).",
         ], "grey", {})],
        # ---- row C: the proofs job
        [("The `proofs` job: every proof module, rerun in the image", [
            f"**`tools/check-proofs.sh`** (`f06a9c27b401b513`) runs `spec/proof-results.sh` on every `spec/*_proof.tla`, "
            f"{N_PROOFS} of them, and compares the lines in which `tlapm` states the outcome with the newest committed "
            "results file. A difference fails the job.",
            "**Counts only.** The output is kept as an artifact named `proofs-working-output-not-the-pinned-prover`. No "
            "results file is written.",
            "**The latest run the record names**: \"39 proof modules in 710s: every outcome as committed\" (pull request #173, 2026.12.15).",
            "**Not in any workflow**: `spec/proof-scan.sh`, and the certified runs (`spec/proof-cert.sh`).",
         ], "blue", {}),
         ("§3 · a `proofs` job reruns every proof module in the image, and refuses a count that differs", [
            "[[green|Built]], [[red|but for one clause]]: **the scan on manual dispatch**. It takes 37 minutes for the 39 "
            "modules, and until §5 (d) it could not be read under the image's prover. Recommended with §5 (drafter's "
            "recommendation).",
            "**Strict** ⟨Q3⟩: the first run on `main` passed, so the job stays strict.",
            "**Until §5, counts only**, under a prover the results files do not name. **After §5, regenerated and "
            "compared**, as `tlc` is; CI still writes no results file (ADR-0069 §6 G-1).",
            "**The certified runs stay out until §5** (drafter's choice). `v0.4.0` carries cvc5 and ethos, so the "
            "alternative is live; they join when the files they are compared with name the pinned prover.",
            "**What a green job means**: a carrier's check under ADR-0069 §9 C-2. It refuses and never admits. The evidence "
            "is the committed results file and its digest, as before.",
            "**This reverses ADR-0069 §6 G-3 for this repository**: a proof is now rerun, until §5 under another build than "
            "the pin. ADR-0069 R4 says so; it still says the job has not run on GitHub (Annex A item 6).",
         ], "amber", built),
         ("The image's prover: `tlapm` 1.6.0-pre at `ff40755`, x86_64-linux", [
            "**Binary sha256 `6182df63c4513b09…`**, at `/opt/tlaps/bin/tlapm`, with `TLAPM` set to it. Its tarball is kept in "
            "a tla-kit release, `tlapm-ff40755`: the reproducibility of the install ADR-0046's open obligation asks about.",
            "**It has upstream's fixes** for the first case (#314), for collisions, the half of the second that #339 "
            "fixes, and for the third (#308). It lacks what was fixed after it (band 2).",
            "**tla-kit's Phase 2 is \"Done when a pull request in TOPAK shows its proofs rerun in CI\"**: pull request #91 "
            "does.",
         ], "grey", {})],
        # ---- row D: the prover pin
        [("The pinned prover: `tools/TLAPS-PIN` (`598359e5f0fc9790`) and the local build (T-0045-31)", [
            "**`tlapm` 1.6.0-pre, commit `7824dab`, arm64-darwin**, pinned 2026.10.03; backends Z3 4.8.9, Zenon 0.8.4 "
            "[a268], Isabelle2025, LS4.",
            "`binary_sha256 e150fb793fb285922801252ddf96a227b060be293c2604e87be23935ef371e93`\n`binary_sha256_16 "
            "e150fb793fb28592`",
            f"**All {N_PROOFS} proof results files and all {N_PROOFS} certified ones name it**, as counted in the tree at "
            "this diagram's pin. Upstream no longer serves it: the release tag floats.",
            "[[red|Known unsound in three ways]]: a term under a binder, and two terms with one name (ADR-0046 A2, A3); and "
            "a `CASE` with two true guards ([[amber|A4, pending]]).",
         ], "blue", {}),
         ("§4 · `tools/TLAPS-PIN` gains `binary_sha256` · §6 · two corrections made with it", [
            "[[green|Built.]] **The owed digest is paid**: measured 2026.11.16 on the machine that ran the proofs. The short "
            "key stays, as its first 16 hex (drafter's choice), since three scripts read it; `tools/check-pins.sh` "
            "checks that the two agree.",
            "**The skill's `setup_check.py --proofs` now reports the prover pinned**, with no change to the skill (F-9).",
            "**§6**: `spec/defects/defects-run.sh` prints NOT RUN, with the reason, when its certified step cannot run, and "
            "exits 2; `tools/install-tlaps.sh` (`ecfe58a234df192e`) states sizes as measured: the install 1.9 GB, the "
            "tarballs served now 41 MB (arm64-darwin) and 52 MB (x86_64-linux). \"1.1 GB compressed\" is removed as "
            "unverified, not as shown wrong.",
            "**The pin itself does not move here.** That is §5, by its own pull request (bands 2 and 3).",
         ], "amber", built),
         ("What the second build found (Context; Consequences)", [
            "**On pull request #173, 2026.12.15, `proofs` refused a module twice** (runs 49610039765 and 49611003077): 1 of "
            "1,265 obligations of `NormFold_proof.tla` (ADR-0086, Proposed) failed under `ff40755`, where `7824dab` had "
            "proved and certified all of them.",
            "**The fault was the proof's and the pinned prover's.** It led to the third case. The proof was changed, and all "
            "39 pass.",
            "**A worth §3 did not claim, and it ends when §5 makes the two builds one** (Consequences).",
         ], "grey", {})],
    ]
    arrows = [
        ("§1: the file and its checks", "by its published digest"),
        ("§2: where the job runs", "`TLA_JAR`; the same bytes"),
        ("§3: the job and what it compares", "`TLAPM`; not the pin's build"),
        ("§4: the full digest", "a failure read as one"),
    ]
    ry = top
    row_bottoms = []
    for specs, (lab_l, lab_r) in zip(rows, arrows):
        h = max(c.card(0, 0, CW[i], t, b, draw=False, size=S) for i, (t, b, _, k) in enumerate(specs))
        for i, (t, b, acc, k) in enumerate(specs):
            c.card(CX[i], ry, CW[i], t, b, accent=acc, h=h, size=S, **k)
        ay = ry + 44
        c.arrow([(CX[1] - 2, ay), (CX[0] + CW[0] + 3, ay)], "amber", sw=2.2, label=lab_l, lpos=0.5, lw=112)
        c.arrow([(CX[2] - 2, ay), (CX[1] + CW[1] + 3, ay)], "grey", sw=2.2, label=lab_r, lpos=0.5, lw=112)
        row_bottoms.append(ry + h)
        ry += h + 44
    pic_bot = row_bottoms[-1]
    c.region(CX[0] - 24, top - 50, CW[0] + 48, pic_bot - top + 50 + 28,
             "On `main` today: the tree and CI as they are", "blue", dash=None)
    c.region(CX[1] - 24, top - 50, CW[1] + 48, pic_bot - top + 50 + 28,
             "What ADR-0077 §1 to §4 and §6 ask · Proposed · built by pull request #91", "amber", dash="10 6")
    c.region(CX[2] - 24, top - 50, CW[2] + 48, pic_bot - top + 50 + 28,
             "tla-kit, outside the corpus, as ADR-0077 reports it; and what its prover found", "grey")
    lg = c.legend(X0, pic_bot + 60, [
        ("box", "blue", "in the tree, on main"),
        ("box", "amber", "what the record, Proposed, asks"),
        ("box", "grey", "outside the corpus, or a run, as the record reports it"),
        ("box", "red", "open, or not done (dotted)", "2 3"),
        ("arrow", "amber", "the clause that put it there"),
        ("arrow", "grey", "what the image supplies"),
    ])
    y = pic_bot + 60 + lg + 70

    # ================================================================== band 2: Q4
    y = band(c, X0, y, "§5: the move is decided ⟨Q1⟩, and which build it is to is open again (Q4)", status="proposed",
             extra="Q4 is the custodian's, opened by R3")
    y += c.para(X0, y, WW, "When the custodian answered Q1, \"the image's build\" was `ff40755`, the only one tla-kit had "
                "published. **Three reasons to leave `7824dab`**: it has the first two unsound cases, and the third, all "
                "addressed in `ff40755` but for the capture half of the second; and moving is the only route by which CI "
                "reruns the proofs under the pin. **No build is free of known soundness defects** (Consequences).",
                14.5, "ink") + 20
    cols = [("", 60, {"bold": True}), ("Target", 560), ("For", 1180), ("Against", WW - 60 - 560 - 1180)]
    t = c.table(X0, y, cols, [
        {"cells": ["A", "**`ff40755`, in `v0.4.0`**, as §5 is written. [[green|Recommended if (f) finds nothing]]",
                   "The image is pinned already. CI proves all 39 modules under it, and the certified runs of 34 were made "
                   "in it. It has the fixes for the first case, for collisions and for the third",
                   "It lacks every fix in the table below"], "accent": "amber"},
        {"cells": ["B", "**`9a52faf`, in `v0.6.0`**, tla-kit's latest",
                   "Published and attested. tla-kit ran the 34 proof modules of the time under it",
                   "Of those fixes it has only #340 and #336, and neither is on a temporal step, so it gains TOPAK little over "
                   "A. A new base image, so `tlc` is to be shown again"], "accent": "grey"},
        {"cells": ["C", "**A later build** that has #346, #350, #358 and #357",
                   "Fixes the temporal defects, which bear on the last step of every proof here",
                   "[[red|tla-kit has published none.]] Z3 moves to 5.4.1, so proofs may need work. Some defects stay open "
                   "in it"], "accent": "grey"},
    ], size=S, accent="amber")
    y += t + 30
    wl = 2180
    wr = WW - wl - g
    xr = X0 + wl + g
    c.text(X0, y + 16, "**What upstream fixed after `ff40755`**, with the search of the sources made for R3 (Context). `9a52faf` "
           "has the last two rows only", 15, "ink")
    cols = [("Fixed by", 220, {"bold": True}), ("What was unsound", 660), ("Merged", 120)]
    cols.append(("Can a proof here meet it?", wl - sum(cl[1] for cl in cols)))
    t = c.table(X0, y + 32, cols, [
        {"cells": ["#346", "PTL boxes a sequent after checking only its conclusion", "2026.12.01",
                   TOREAD + ". All 39 proof modules use `PTL`"], "accent": "red"},
        {"cells": ["#350", "Necessitation under a bounded `NEW`", "2026.12.01",
                   TOREAD + ". 35 of the 39 have a bounded `NEW`"], "accent": "red"},
        {"cells": ["#358 (issue #356)", "`[]` commutes with a quantifier over a variable set", "2026.12.03", TOREAD],
         "accent": "red"},
        {"cells": ["#357 (issue #355)", "Equality substituted into a temporal argument", "2026.12.05", TOREAD],
         "accent": "red"},
        {"cells": ["#148", "`ENABLED`: `ENABLEDaxioms`, `AutoUSE`, substitution under `INSTANCE`", "2026.11.26",
                   TOREAD + ". None of these is used; `ExpandENABLED` is, 23 times in 11 proof modules, and #148 changes "
                   "code near it"], "accent": "red"},
        ["#344", "Priming the bound parameter of a `LAMBDA`", "2026.11.24", "No `LAMBDA` in what the proofs read"],
        ["#348", "`LevelComparison` ignores a cited sequent's facts", "2026.12.01", "`LevelComparison` is not used"],
        ["#353", "`INSTANCE` distributes over `-+->`", "2026.12.02", "Neither is used"],
        ["#340", "Typing of `\\div` and `%` when arithmetic is disabled", "2026.11.16",
         "Only under a debug flag no script here passes"],
        ["#336", "An expression of ambiguous precedence was accepted, and read two ways", "2026.11.18",
         "Not by the 34 modules tla-kit ran under `9a52faf`, which refuses one; the five newer were not run under it"],
    ], size=S, accent="grey")
    bl = y + 32 + t
    br = stack(c, xr, y, wr, [
        ("The drafter's recommendation, and what waits on Q4 (§5)", [
            "**Do (f) first**, since it needs no run, and let it decide. If no proof here could rest on a defect `ff40755` "
            "still has, **take A**. If one could, change the proof so that it cannot, or **take C** and wait for tla-kit to "
            "publish it.",
            "**Waiting on `7824dab` has a cost of its own**: it has three known cases, and the scan and the `proofs` job are "
            "what keep a new proof from them.",
            "**Until Q4 is answered, nothing of §5 is started but (f)** (drafter's choice).",
        ], "amber", {"tint": False, "dash": "6 4"}),
        ("The third unsound case (ADR-0046 A4 and ADR-0045 A7, both pending)", [
            "**Where two guards of a `CASE` hold**, TLA+ leaves open which arm is taken, and `7824dab` gives SMT the first. "
            "With Isabelle's reading of the same `CASE`, a module that extends only `TLAPS` **proves `FALSE` and "
            "certifies** (`spec/proof-certification.md` §8).",
            "tlaplus/tlapm#304, fixed by #308, merged 2026.11.09, which `ff40755` contains. **By A4's scan, no result in "
            "the 39 proof modules rests on it.**",
        ], "red", {"tint": False}),
        ("Open upstream on 2026.12.15, so in no build", [
            "**The capture half of #310**, a bound variable and a constant of one name; #345, a false lemma Zenon proves; "
            "#354's tests of operators that hide a temporal formula; #373, functions of more than one argument (none found "
            "here); #376, of that day, a temporal fact used with its variables swapped.",
            "**What the search is not**: it did not cover the library modules the proofs extend, and it is not (f). Whether "
            "`7824dab` has each of these defects was not tested.",
        ], "grey", {"tint": False}),
    ], gap=18)
    y = max(bl, br) + 70

    # ================================================================== band 3: §5's six steps and the move
    y = band(c, X0, y, "§5: six things before the pull request that moves `tools/TLAPS-PIN`, then the move; `ff40755` reads "
             "as the build Q4 chooses", status="proposed", extra="not begun · not a condition of this record")
    cols = [("Step", 100, {"bold": True}), ("What §5 asks", 1500), ("What is known so far", 1340)]
    cols.append(("State", WW - sum(cl[1] for cl in cols)))
    t = c.table(X0, y, cols, [
        {"cells": ["(f), first", "**The soundness fixes the target lacks, and the defects open upstream, are read against the "
                   "proof modules** (drafter's choice, R3): for each, whether a proof here could rest on it, and where. "
                   "The five rows marked \"To be read\", #376 and #310 come first, because they bear on temporal steps and on "
                   "terms the prover hides, where the certified route does not help",
                   "Band 2's search says where to look. The list is read again from upstream on the day, since it was still "
                   "growing. ADR-0046 A4 states the same debt",
                   NOTDONE + ". The one step that does not wait on Q4"], "accent": "amber"},
        {"cells": ["(a)", "**The defect record is rerun under the new build, in the image, and read.** Every listing of "
                   "`spec/proof-certification.md` §8, under every route: tlapm, the certified run and TLC. A successor "
                   "script states its expectations for each build, so that a fixed case reads as expected and not as "
                   "\"DIFFERS\". The capture listings are read separately",
                   "In `v0.4.0` on 2026.11.18, the verdict was DIFFERS, as it must be: 13 lemmas the record of `7824dab` "
                   "expects to prove fail, the false statements among them. `CaseOverlap` (`a7a957e322235f44`) is new since: "
                   "its two false equalities should fail. `7824dab`'s record is now "
                   "`spec/defects/defects-results-2026.12.15.txt` (`12475f95c9915b1c`)",
                   NOTDONE + ": a run is not the reading"], "accent": "red"},
        {"cells": ["(b)", "**Every proof module is regenerated in the image**, with `spec/proof-results.sh` "
                   "(`5476b45862cf54b9`), as a new dated results file; every difference in a count is listed and explained",
                   "CI finds all 39 outcomes equal under `ff40755`, 18,015 obligations in the committed files. It keeps no "
                   "results file", NOTDONE], "accent": "red"},
        {"cells": ["(c)", "**The certified configuration is rerun** with `spec/proof-cert.sh` (`315fa3d07b7a42de`), for every "
                   "module with a certified results file. Without it, certified standing rests on `7824dab`'s files and not "
                   "on the pin. It waited for cvc5 and ethos ⟨Q2⟩; `v0.4.0` carries both",
                   "**39 certified files, of which 36 certify** under `7824dab`. Of the 34 of 2026.11.18, 31 certify in the "
                   "image too, the same ones. Eight needed `spec/smt-checked` to expand `let`, which `ff40755` writes for "
                   "`CASE` (pull request #90, wrapper `d949be509c5e44d6`). The five newer were not run under `ff40755`",
                   NOTDONE + ". The wait is over"], "accent": "red"},
        {"cells": ["(d)", "**`spec/proof-scan.sh` (`9ab9e2019300ee40`) is rerun under the new build, and read.** Whether it is "
                   "still needed after #339 is for ADR-0046 to say",
                   "[[red|The script has to change first.]] Its third section finds hashed names by their form, `h` and five "
                   "hexadecimal digits. Since #339 a name is `h` and 26 base32 characters, so under `ff40755` or any later "
                   "build it would print \"no difference\" whatever the names", NOTDONE], "accent": "red"},
        {"cells": ["(e)", "**The records that cite the cases are read**: ADR-0037, ADR-0045, ADR-0046, ADR-0053, ADR-0069 and, "
                   "since R3, ADR-0086; and `spec/proof-certification.md` §8 and §10. Their entries are drafted",
                   "ADR-0037 and ADR-0053 were not re-read for the record (provenance note)", NOTDONE], "accent": "red"},
        {"cells": ["The move", "**One pull request**: `tools/TLAPS-PIN` names the new build, x86_64-linux, with the image's "
                   "`tlapm_sha256` as `binary_sha256`, and gains `image`, naming `TLA-KIT-PIN`; (a)'s and (b)'s files are "
                   "committed; `proofs` switches to regenerate and compare. Under B or C, `TLA-KIT-PIN` moves in the same "
                   "pull request, with `tlc` shown again",
                   "**The files that name `7824dab` stay results of `7824dab`** (ADR-0046 A3), and the records that cite them "
                   "keep citing them (drafter's choice). Proof runs on the custodian's machine then go through the image, "
                   "under emulation and with Docker, by a new script in `tools/`",
                   "[[red|Not made]] · no date set"], "accent": "amber"},
    ], size=S, accent="amber")
    y += t + 70

    # ================================================================== band 4: the runs
    y = band(c, X0, y, "The evidence: what ran, where, and what it shows (Context; §7)", status="proposed",
             extra="CI's runs since 2026.11.18; before them, tla-kit's and the assistant's")
    cols = [("Run", 560, {"bold": True}), ("Where", 620), ("Result, as the record states it", 1500)]
    cols.append(("What it is evidence of", WW - sum(cl[1] for cl in cols)))
    t = c.table(X0, y, cols, [
        {"group": "In TOPAK's CI", "accent": "blue"},
        ["Pull request #91, 2026.11.18", "run 44317326611, `ff40755`", "`tlc` on the 15 modules the tier then had, and "
         "`proofs`: " + "[[green|passed]]", "§7's conditions 3 and 4, met"],
        ["`main`, at #91's merge", "run 44321595207", "\"34 proof modules in 438s: every outcome as committed\"",
         "The first run on `main` passed, so the job stays strict (§3)"],
        ["2026.12.02", "—", "[[red|The image could not be fetched from its registry]]: 10 `tlc` jobs and `proofs` failed; the "
         "next run passed", "CI depends on a registry (Consequences)"],
        ["Pull request #173, 2026.12.15", "runs 49610039765, 49611003077", "`proofs` [[red|refused]] `NormFold_proof.tla` "
         "twice: 1 of 1,265 obligations failed", "The first refusal was the proof's fault and the older prover's"],
        ["Pull request #173 at `c1d59c5`, 2026.12.15", "run 49623768284", "All 19 `tlc` modules [[green|passed]]; \"39 proof "
         "modules in 710s: every outcome as committed\"", "The tier and the proof modules as they are now"],
        {"group": "Not in CI: run by hand, before the jobs existed", "accent": "grey"},
        ["tla-kit's spike, F-3, F-4, F-7", "tla-kit, at TOPAK `0ad9f88`; repeated from `v0.1.0`", "34 of 34 proof modules, "
         "13,622 obligations, every count equal; 14 TLC modules, 490 rows, 0 differences; the defect run does not reproduce "
         "its record", "What the first draft rested on"],
        ["`v0.4.0` against TOPAK `0dfdfcd`, 2026.11.18", "the custodian's machine, under emulation", "15 TLC modules, 517 "
         "rows, 0 differences; 34 of 34 proof outcomes equal, in 493 s; 31 of 34 certified files certify, the same ones as "
         "under `7824dab`", "§5 (a) and (c) so far. Runs, not §5's readings"],
    ], size=S, accent="blue")
    y += t + 70

    # ================================================================== band 5: options, whole
    y = band(c, X0, y, "Options considered, whole", status="proposed")
    cols = [("Option", 940, {"bold": True}), ("Disposition", WW - 940)]
    t = c.table(X0, y, cols, [
        {"group": "The prover", "accent": "amber"},
        {"cells": ["**Move to `9a52faf` (`v0.6.0`), or to a later build** (R3)",
                   "[[red|Open, as Q4]] (§5). The drafter recommends `ff40755`, unless (f) finds a proof that could rest on a "
                   "defect it has, and then a later build"], "accent": "amber"},
        {"cells": ["**Read upstream's later fixes, §5 (f), after the move**, as a debt of ADR-0046 alone (R3)",
                   "Not taken (drafter's choice). Its result says which build to move to"], "accent": "grey"},
        {"cells": ["**Keep `7824dab` and host it**, on a macOS arm64 runner with the binary as a release asset (ADR-0069's "
                   "\"Hosting the pinned prover\")",
                   "Not taken ⟨Q1⟩. The pin would stay on a build with all three unsound cases. No tarball of it is kept "
                   "anywhere, and the 1.9 GB install would need its own licence check"], "accent": "grey"},
        {"cells": ["**Move the prover pin with the CI change**, in one step",
                   "Not taken. tla-kit's plan separates them, and the move needs §5's runs"], "accent": "grey"},
        {"cells": ["**Move the pin without the certified rerun** (§5 (c))",
                   "Not taken ⟨Q2⟩. It moves sooner, and leaves certified standing on a prover the pin no longer names"],
         "accent": "grey"},
        {"group": "The image and its pin", "accent": "amber"},
        {"cells": ["**`TLA-KIT-PIN` follows tla-kit's latest release now** (R3)",
                   "Not taken (drafter's choice). `v0.5.0` changes only scripts TOPAK's jobs do not run. `v0.6.0` would "
                   "change the prover `proofs` runs, which §1 makes wait on §5"], "accent": "grey"},
        {"cells": ["**`TLA-KIT-PIN` without `cvc5_sha256` and `ethos_sha256`**, as §1 first had it (R2)",
                   "Not taken (drafter's choice). §5 (c) runs the certified proofs with those binaries, so the file states "
                   "them as it states the prover's. No other pin is compared with them"], "accent": "grey"},
        {"cells": ["**Supply cvc5 and ethos to the container** from the runner",
                   "Not taken. Tools in the run that the image's digest does not name. `v0.4.0` has since come to carry "
                   "both"], "accent": "grey"},
        {"cells": ["**Pin the image by tag**",
                   "Not taken. A tag can move. tla-kit protects its tags, but a digest needs no trust in that"],
         "accent": "grey"},
        {"cells": ["**Print the image's digest in every results file**",
                   "Not taken (drafter's choice). An image cannot read its own digest. The binary's digest fixes the prover, "
                   "and `TLA-KIT-PIN` at the file's commit names the image. **The alternative is live**"], "accent": "grey"},
        {"cells": ["**A new T-0045 row for the image**",
                   "Not taken (drafter's choice). It carries T-0045-29's jar and T-0045-31's prover, which have rows, and a "
                   "runtime. A reviewer who counts the JRE and base as components may prefer a row"], "accent": "grey"},
        {"group": "The jobs", "accent": "amber"},
        {"cells": ["**`container:` jobs**, as §2 first said (R2)",
                   "Not taken (drafter's choice). The image runs as uid 1000 and a runner's checkout is uid 1001's. `docker "
                   "run --user` is how tla-kit's own workflow runs TOPAK's checks"], "accent": "grey"},
        {"cells": ["**The certified runs in `proofs` now**, since `v0.4.0` carries cvc5 and ethos (R2)",
                   "Not taken until §5 (drafter's choice). Their outcomes reproduce in the image, so **the alternative is "
                   "live**. Until §5 they would be compared with files made under another prover"], "accent": "grey"},
        {"cells": ["**`proofs` ratcheted from the start**", "Not taken ⟨Q3⟩. Strict, and the first run on `main` passed"],
         "accent": "grey"},
        {"cells": ["**`spec/proof-scan.sh` on every pull request**",
                   "Not taken (drafter's choice). 37 minutes, and under the image's prover its third section would check "
                   "nothing (§5 (d)). On dispatch, and as §5 (d)"], "accent": "grey"},
        {"cells": ["**Rename `binary_sha256_16` to `binary_sha256`** and change its three readers",
                   "Not taken (drafter's choice). §4 adds the full key and keeps the short one"], "accent": "grey"},
    ], size=S, accent="grey")
    y += t + 70

    # ================================================================== band 6: ratification, debts, obligations
    n_met = sum(m for _, m in CONDITIONS)
    y = band(c, X0, y, "Ratification condition item by item (§7), the entries owed (Annex A), what stays open, "
             "and the record's History", status="proposed", extra=f"{n_met} of {len(CONDITIONS)} conditions met")
    cols = [("", 50, {"bold": True}), ("Condition (§7)", 1120)]
    cols.append(("State, as the record marks it at R3", WW - sum(cl[1] for cl in cols)))
    t = c.table(X0, y, cols, [
        {"cells": ["1", "**tla-kit has published an attested release**", MET + " on 2026.11.16 by `v0.1.0`, and again by "
                   "`v0.3.0` and `v0.4.0`, the release §1 names ⟨K2⟩, whose attestations verify"], "accent": "green"},
        {"cells": ["2", "**`TLA-KIT-PIN` names that release by digest, and `tools/check-pins.sh` checks it** (§1)",
                   MET + " on `main` since `2c16bdb`"], "accent": "green"},
        {"cells": ["3", "**`tlc` runs in the image on a pull request, with 0 differences on every module of the `pr` tier** "
                   "(§2)", MET + " on 2026.11.18, on pull request #91: all 15. The 19 it has now passed on #173"],
         "accent": "green"},
        {"cells": ["4", "**`proofs` runs on a pull request and passes, counts only** (§3)", MET + " on 2026.11.18, on pull "
                   "request #91, and on `main` at the merge: 34 of 34"], "accent": "green"},
        {"cells": ["5", "**`tools/TLAPS-PIN` carries `binary_sha256`, and the skill's setup check reports the prover pinned** "
                   "(§4)", MET + " on `main`; the setup check was run there on 2026.12.15"], "accent": "green"},
        {"cells": ["6", "**§6's two corrections**", MET + " on `main`; the not-run path was exercised with cvc5 and ethos "
                   "withheld"], "accent": "green"},
        {"cells": ["7", "**The dependent entries in Annex A are drafted**, and the pins of the records they touch are moved",
                   NOTMET + ". Item 1 is on `main`, as ADR-0069 R4. The rest are not drafted; whether those that wait on §5 "
                   "must be, before ratification, is the custodian's to say"], "accent": "red"},
        {"cells": ["8", "**A reader who is not the drafter** (ADR-0029 A2)", NOTMET], "accent": "red"},
        {"cells": ["9", "**The custodian's reading of every drafter's choice and recommendation**",
                   NOTMET + ". Q1 to Q3 are answered; R2's and R3's choices are not read. [[red|Q4 is open]]: the drafter reads "
                   "an answer as needed before ratification, though the custodian may ratify with it left to §5"],
         "accent": "red"},
    ], size=S, accent="blue")
    y += t + 24
    w3 = (WW - 2 * g) / 3
    xs = [X0, X0 + w3 + g, X0 + 2 * (w3 + g)]
    b1 = stack(c, xs[0], y, w3, [
        ("Annex A: six dependent entries, one drafted", [
            "[[green|Drafted]] · **1. ADR-0069, R-revision**: on `main` as its R4. §6 G-3, §10.2, Consequences and Open "
            "obligations say the proofs are rerun in CI under the image's prover.",
            "[[red|Owed]] · **2. ADR-0045 Annex B, amendment, on §5.** T-0045-31 gains an instance at the build Q4 chooses, by "
            "its digest; its note gains the upstream state, the third case once A7 is ratified, and what (f) found. "
            "T-0045-29's instance names the image.",
            "[[red|Owed]] · **3. ADR-0046 Open obligations, amendment, on §5.** \"Track or pin the prover\" is discharged by "
            "tla-kit's kept tarball; the *Upstream* clause gains #314, #339 and, if A4 is ratified first, #308. Whether "
            "the scan is still required is decided there.",
            "[[red|Owed]] · **4. ADR-0037 and ADR-0053.** Read for what they say of the cases, and an entry drafted if one is "
            "owed.",
            "[[red|Owed]] · **5. ADR-0045 Annex B and ADR-0046, amendments, on §5 (c).** Both cite `spec/smt-checked` at "
            "`bb86642633822ae5`; the wrapper that expands `let` is `d949be509c5e44d6`.",
            "[[red|Owed]] · **6. ADR-0069, R-revision.** Its R4 says the `image` and `proofs` jobs are on a branch and have "
            "not run on GitHub. They are on `main` and have.",
        ], "red", {"tint": False, "dash": "2 3"}),
    ])
    b2 = stack(c, xs[1], y, w3, [
        ("Open obligations", [
            "[[red|Q4]], the build the pin moves to. The custodian's.",
            "**The reading of §5 (f)**, shared with ADR-0046 A4's open obligation.",
            "**`spec/proof-scan.sh` reads the names of builds since #339** (§5 (d)), and runs on dispatch (§3).",
            "**The capture half of tlaplus/tlapm#310**, still open on 2026.12.15.",
            "**A date for the move, or for deciding again**, which finding FL-0914 suggests. None is set.",
            "**`spec/proof-certification.md` §8 and §10, and `spec/README.md`**, revised with §5.",
            "**gov-tla** faces the same changes: its own repository's decision, out of scope.",
            "[[green|Done]]: tla-kit's Phase 6 (`v0.4.0`), and `spec/smt-checked` expands `let` (pull request #90).",
        ], "red", {"tint": False, "status": "open"}),
    ], gap=18)
    b3 = stack(c, xs[2], y, w3, [
        ("Consequences not drawn above", [
            "**Every pull request that touches a proof module reruns it.** Before, CI only checked that results files named "
            "the pinned prover and matched their modules' digests.",
            "**CI depends on a registry and on a repository with one custodian.** If tla-kit stops publishing, the pinned "
            "digest still resolves, but no new one comes. Each job pulls about 210 MB, 855 MB unpacked.",
            "**After §5 the corpus cites two prover builds**, the defect record has a successor and two expectations, and "
            "proving on the custodian's machine runs under emulation and needs Docker.",
            "**The next move will be like this one**: from known cases to a build whose known defects are band 2's.",
        ], "grey", {"tint": False}),
        ("Depends on, relates to; and no module is asked for", [
            "**Depends on**: ADR-0045 (T-0045-29 and T-0045-31, Annex A and B), ADR-0046 (§3, §4; A2, A3; A4, pending), "
            "ADR-0069 (§6 G-3, §9 C-2 and §10.2; Proposed). **Relates to**: ADR-0037, ADR-0053, ADR-0029 A2 and, since R3, "
            "ADR-0086 (Proposed).",
            "**No module** (drafter's choice): the record moves where tools run and adds checks that refuse. It states no "
            "property of the mechanism.",
        ], "blue", {"tint": False}),
    ], gap=18)
    y = max(b1, b2, b3) + 30

    # ---- History, whole
    c.text(X0, y + 16, "**History, whole** (six rows, each \"not reviewed\"; changes shortened)", 15, "ink")
    cols = [("Tag", 60, {"bold": True}), ("Date", 110), ("Change", 2260)]
    cols.append(("Source", WW - sum(cl[1] for cl in cols)))
    t = c.table(X0, y + 32, cols, [
        ["—", "2026.11.16", "Initial draft: the image as a pin, `tlc` and `proofs` in it, `binary_sha256`, the prover's move "
         "after its reruns, two corrections, four entries owed", "tla-kit `PLAN.md` Phase 2; its session record; "
         "tlaplus/tlapm through the GitHub API"],
        ["—", "2026.11.16", "Brought up to tla-kit's published state: `v0.1.0` is released and attested, so §7's first "
         "condition is met. No decision changes", "tla-kit `main` at `7b97bed`; TOPAK `main` at `5ade81e`"],
        ["—", "2026.11.16", "Citations made to pass the path check. No decision changes", "TOPAK pull request #58"],
        ["R1", "2026.11.17", "**The custodian's answers to Q1 to Q3**: the move is made; it waits for cvc5 and ethos; `proofs` "
         "is strict. §1's values name `v0.3.0`", "The custodian's instruction in session; tla-kit `v0.3.0`"],
        ["R2", "2026.11.18", "**tla-kit's `v0.4.0` ⟨K2⟩, and §1 to §4 and §6 built.** `docker run` in place of `container:`; "
         "`tools/check-proofs.sh`; §5 (c) needs the wrapper to expand `let`; Annex A item 1 drafted, item 5 added",
         "The custodian's instruction in session; tla-kit `v0.4.0`; runs in the image"],
        ["R3", "2026.12.15", "**CI's runs, the third unsound case, and which build §5 moves to.** §7's conditions 2 to 6 Met on "
         "`main`; Q4 opened; (d) finds that the scan's third section would pass without checking; (f) added; Annex A item 6. "
         "⟨Q1⟩ to ⟨Q3⟩, ⟨K1⟩ and ⟨K2⟩ unchanged", "The custodian's instruction in session; ADR-0046 A4; the `results` "
         "workflow's runs; tla-kit's releases and tlaplus/tlapm through the GitHub API"],
    ], size=S, accent="grey")
    y += 32 + t
    c.ymax = max(c.ymax, y)
    return c
