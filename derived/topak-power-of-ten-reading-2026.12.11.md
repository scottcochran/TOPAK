# Reading Holzmann's "Power of Ten" and reading TOPAK against it: the reference meets the rules Rust enforces and misses the ones that need a checkable bound, and the design makes the paper's move on agents and policy

> https://spinroot.com/gerard/pdf/P10.pdf
> Tell me about this paper. Influence? Utility? Counter arguments? Refutations?

> @"…/P10.pdf" here's the paper

> How does TOPAK read against the paper?

> write this session as a derived doc

(The custodian's prompts of 2026.12.11, in order. The second carried the paper as a six-page PDF, after the address in
the first could not be fetched. The fourth came after both answers had been given in the session.)

**2026.12.11** · derived · an answer, not a record · prepared by Claude at the custodian's request · basis: the tree
at `cf6df7e` (branch `claude/practical-albattani-gciltd`, level with `main`) · one paper, **read in full** as the PDF
the custodian supplied (sha256 `2217f41df961b9ed25cc072700b6332d6193799ed09d83be48bf791d05025f54`): Gerard J.
Holzmann, "The Power of Ten – Rules for Developing Safety Critical Code", NASA/JPL Laboratory for Reliable Software ·
**no other source was read**: what §2 says of the paper's influence and its critics comes from the summaries a web
search returned and from the author's memory, and is marked as one or the other · the reference was **measured in
the session**, by the script and the two lint runs kept in `derived/topak-power-of-ten-reading-annex-2026.12.11/` ·
the PDF is not in the repository · no source file was changed

Nothing here is ratified, and this document proposes no decision text. §4 states four findings, PT-1 to PT-4. §6 says
what was not checked.

---

## 0. Verdict

1. **The paper is six pages of argument with almost no evidence, and it is still among the most cited coding
   standards.** Its lasting idea is a rule set small enough to remember in which every rule can be checked by a tool.
   Several of its particular rules were softened afterwards, one of them by its author. §1, §2.
2. **The reference meets about half the rules, and mostly because the language does.** Rust gives it rules 6, 7, 8
   and the data half of 9 nearly for nothing. It misses the rules that ask for a bound a tool can check trivially:
   2 (loops), 3 (memory) and, in two functions, 1 (recursion). §3.
3. **Rule 10 passes by a small margin and nothing holds it there.** On the toolchain CI installs, clippy gives three
   warnings and `cargo fmt --check` gives 87 differences. No workflow runs either. PT-1.
4. **Reading for rule 7 found one discarded result that matters.** A contested appraisal at renewal is proposed and
   the outcome thrown away, where the same case at launch is checked. PT-2.
5. **Reading for rule 5 found that the reference asserts by panicking.** There is no `assert!` in production code. The
   invariants are `expect` calls inside `apply`, and what a replica does when one fails is written nowhere. PT-3.
6. **The design makes the paper's move, on a different object.** The paper restricts what C may express so that
   checking is easy. TOPAK restricts what an agent may do and what policy may say, for the same reason. §5.1.
7. **The design answers two of the paper's weaknesses and is exposed to its opening complaint.** It has evidence and
   it works at the level of the specification, where the paper has neither. But the paper begins by objecting to rule
   sets nobody can hold in their head, and the corpus is large and, by its own account, unread by anyone but its
   drafter. §5.2, §5.3.

## 1. What the paper says

The paper argues that existing coding guidelines do little. They run to more than a hundred rules, some justified
only by taste, and they "rarely allow for comprehensive tool-based compliance checks". Its proposal is at most ten
rules, each "specific enough that they can be checked mechanically". It grants that the result is "somewhat strict –
one might even say Draconian".

It targets C, and says the choice of language "is in itself a key consideration, but we will not debate it much
here". The reason given for C is its tools.

The rules, shortened, with the reason the paper gives for each:

| | Rule | The paper's reason |
|---|---|---|
| 1 | No `goto`, no `setjmp` or `longjmp`, no direct or indirect recursion | An acyclic call graph, which analyzers can use to prove execution bounded |
| 2 | Every loop has a fixed upper bound that a tool can prove statically. A loop meant never to end must provably never end | No runaway code |
| 3 | No dynamic memory allocation after initialization | Allocators behave unpredictably; a class of errors goes away; with rule 1, stack use can be bounded |
| 4 | No function longer than one printed page, about 60 lines | A function should be understandable and verifiable as a unit |
| 5 | An average of at least two assertions per function, free of side effects, each with "an explicit recovery action" | "The odds of intercepting defects increase with assertion density" |
| 6 | Data declared at the smallest possible scope | What is not in scope cannot be corrupted, and a bad value has fewer places to come from |
| 7 | Every caller checks a non-void function's return value; every function checks its parameters | Errors must travel up the call chain |
| 8 | The preprocessor limited to header inclusion and simple macros; conditional compilation rare and justified | Ten conditional directives give up to 2^10 versions of the code to test |
| 9 | One level of pointer dereference; no function pointers | Pointers defeat data-flow analysis; function pointers defeat the proof that there is no recursion |
| 10 | All warnings on, at the most pedantic setting, from the first day; at least one static analyzer daily; zero warnings from both | Where a tool is confused, "the code causing the confusion should be rewritten so that it becomes more trivially valid" |

Three things in the text matter for what follows.

- **The rules are meant as a set.** Rules 1, 2, 3 and the function-pointer half of 9 together make the stack, the
  heap and the running time boundable by a tool. The paper says rules 4 to 7 are "fairly broadly accepted as
  standards for good coding style".
- **The paper's assertion is not C's `assert`.** Its example is a Boolean test whose failure returns an error to the
  caller. An assertion that aborts does not meet rule 5.
- **The paper concedes two rules in its own text.** Of rule 7 it says "possibly the most frequently violated rule,
  and therefore somewhat more suspect as a general rule", and it allows an explicit cast to `(void)` where the
  response to an error would be no different. Rule 9 says "Function pointers are not permitted", and its rationale
  says they "should only be used if there is a strong justification".

**Its evidence** is one sentence, "These ten rules are being used experimentally at JPL in the writing of mission
critical software, with encouraging results", and one uncited statistic in rule 5's rationale, that unit tests find
"at least one defect per 10 to 100 lines of code written". The paper has no reference list. Its only footnote of
substance points to a list of static analyzers.

## 2. Influence, utility, counterarguments, refutations

**How to read this section.** Nothing in it was read at its source. A statement marked *(search)* is from the summary
a web search returned in the session. A statement marked *(memory)* is the author's recollection and was not looked
up. Two page fetches that would have checked some of it were stopped before they returned.

### 2.1 Influence

- The paper was published in IEEE *Computer* in June 2006 *(memory; the search gave the year)*.
- The rules were taken into the JPL Institutional Coding Standard for C of March 2009, document D-60411 *(search)*.
  That standard was used for the flight software of the Mars Science Laboratory, and Holzmann described the work in
  "Mars Code", *Communications of the ACM*, February 2014 *(memory)*.
- NASA's study of Toyota's electronic throttle control for the unintended-acceleration inquiry read the firmware
  against these rules. One summary gives the count as at least 243 violations *(search)*.
- Static-analysis vendors ship checkers for the rules. One vendor's datasheet says its tool enforces seven of the ten
  *(search)*.
- TigerBeetle's style guide cites the paper for bounded loops, static allocation and assertion density *(memory)*.

### 2.2 Utility

This is the author's judgement, not a report. The parts that carry to other settings are rule 10 and the principle
under it: prefer code a tool can prove right without effort, and rewrite code the tool cannot follow. Rules 1 to 3
earn their cost where a hard bound on memory and time is the requirement, as in flight and real-time code, and cost
more than they return elsewhere. In a memory-safe language most of rule 3's second reason and the data half of rule
9 are done by the type system.

### 2.3 Counterarguments

- **No evidence.** §1. This one needs no source.
- **Coding is not where most safety failures start.** Lutz's 1993 study of Voyager and Galileo at JPL found that
  safety-critical software errors came mostly from requirements and interfaces *(memory)*. The ten rules also say
  nothing of concurrency, arithmetic overflow or units.
- **Complying with a rule can add faults.** Boogerd and Moonen studied MISRA C in an industrial project (ICSM 2008).
  The search confirmed the paper and its question, whether violations of a coding standard go with faults. That only
  a minority of rules did, and that any rewrite to comply carries its own risk, is the author's recollection of the
  result *(memory)*. If right, it cuts against rule 10's "rewrite it even when the analyzer is wrong".
- **Rule 3 moves the problem.** A pool or a fixed buffer can still overflow, run out, and be used after it has been
  reused. Commenters in one public discussion made the point that pool allocators are now the usual answer *(search)*.
- **Rule 5 is at odds with itself.** It requires a recovery action on every failed assertion, and then says
  assertions "can be selectively disabled after testing in performance-critical code". Disabling one removes a branch
  that was tested. This is from the paper's own text.
- **The numbers are arbitrary.** Sixty lines and two assertions are given no support. Carmack has argued that a long
  function read straight through can be safer than the same code split up *(memory)*. Assertion density does have
  support of its own, in a 2006 study at Microsoft by Kudrjavets, Nagappan and Ball *(memory)*.
- **The wrong language.** Ada with SPARK, or Rust, enforce much of the list by construction. The paper declines the
  question in one sentence.

### 2.4 Refutations

There are none in the strict sense, because the paper makes a proposal and not a claim that could be tested. The
nearest things are the author's own retreats.

- In the paper: the two concessions in §1.
- Afterwards: a later experience report by Holzmann is summarized as saying that the original rules forbade function
  pointers under any circumstances, that this was too restrictive, and that the public response led to
  clarifications *(search; the wording is the summary's, not checked against the report)*. The 2009 JPL standard
  allows two levels of indirection where the paper allowed one, and bans only non-constant function pointers
  *(search)*.

## 3. The reference against the ten rules

**What was measured.** The 51 Rust files under `mechanism/crates/*/src`, which is the reference's production code:
about 11,500 lines that are not blank, comment or test, in 479 functions. Tests are excluded, both the `tests/`
directories and every item under `#[cfg(test)]`. The counts are from
`derived/topak-power-of-ten-reading-annex-2026.12.11/measure.py`, which matches text patterns and does not parse
Rust; its output is `derived/topak-power-of-ten-reading-annex-2026.12.11/measure-results.txt`. The lint runs are in
`derived/topak-power-of-ten-reading-annex-2026.12.11/lint-results.txt`. A count is a place to look. Each site named
below was opened and read.

The paper is about C. Where a rule names a C construct, the table reads it against the nearest Rust one and says
which.

| | Reading | What the reference has |
|---|---|---|
| 1 | Mostly met | No `unsafe`, and Rust has no `goto`. One labelled `break 'find`, in `workflow_advance`. Two functions call themselves: `sorted` (`types.rs:50`) and `walk` (`mechanism.rs:1643`) |
| 2 | Not met by the paper's test | 15 `loop` and 13 `while`. None of the four open loops in `topak-core` has an explicit bound |
| 3 | Not met, and not attempted | Heap allocation throughout. The four `mpsc` channels have fixed capacities. The log, the `chosen` map, the dedupe set and the WAL grow without bound, which `mechanism/GAPS-AND-ASSUMPTIONS.md` G14 records |
| 4 | Partly | 32 of 479 functions are over 60 lines (6.7%). The median is 7. The longest are on the decision path |
| 5 | Partly | No `assert!` or `debug_assert!`. 204 `Err(` sites refuse instead. `topak-core` has 31 sites that panic |
| 6 | Met | No `static mut`; one `static` |
| 7 | Mostly met | `Result` must be used, so every discard is written out: 31 `let _ =`, of which 28 discard a result |
| 8 | Met | One `macro_rules!`. One feature flag, `sim`, at six sites. Derive macros are not counted |
| 9 | Met for data | No raw pointers. 21 `dyn` sites, four of them `dyn Fn` parameters in `topak-core` |
| 10 | Passes, not enforced | `rustc`: no warnings. Clippy at its default level: three. `cargo fmt --check`: 87 differences in 17 files. No workflow runs clippy or the formatter |

### 3.1 Rule 1: control flow and recursion

`sorted` is under `canonical_json`. It recurses once for each level of nesting in the JSON value it is given. `walk`
lists a directory tree and recurses once for each level of directories. Neither has a depth counter. Both recurse on
a strictly smaller piece of their input, which
`derived/topak-refinable-code-and-externalization-2026.11.18.md` §1 calls the cheaper kind to reason about. The paper
bans that kind too, and its reason is the tool's, not the reader's: a call graph with a cycle in it cannot be used to
bound the stack.

The script reads recursion by name. It would not see two functions that call each other, and it would not see a call
through a trait object.

The paper says nothing of `async`. Most of `topak-node` and `topak-contain` is `async`, which the compiler turns into
state machines whose control flow is not the text's.

### 3.2 Rule 2: loop bounds

The 103 `for … in` loops run over a collection and end when it does.

The four open loops in `topak-core` are all in `workflow.rs`: a worklist over the nodes of a graph (line 443), and
three loops that repeat until nothing changes (lines 466, 763 and 1336). Each ends because the sets are finite and
every pass either adds to one or stops. That is an argument a reader can make. It is not a bound "trivially possible
for a checking tool to prove", which is the paper's test. `topak-paxos` has four `while let` loops that drain a queue.

The service loops in `topak-node` (the accept loops, the driver, the sweeper) are meant not to end. The paper's
reverse rule for those, that a tool can prove they cannot end, was not checked.

**One loop in the reference is written the paper's way.** `propose` (`mechanism.rs:284`) retries until the entry
commits or five seconds pass, and then returns an error to its caller. That is rule 2's own example: an explicit
bound, and an error return when it is exceeded.

### 3.3 Rule 3: allocation

Rule 3 is not a rule the reference could meet without being a different program, and nothing in the corpus asks it
to. What the rule is for is a memory bound, and the reference has none: G14's four structures grow for as long as a
replica runs, and `state.rs:631` marks the dedupe set `PROVISIONAL (dedupe growth)`. The corpus already says this of
itself. It is recorded here as the reading under rule 3, not as a finding.

### 3.4 Rule 4: function length

The ten longest, in lines of body:

| Lines | Function | File |
|---|---|---|
| 216 | `lift` | `topak-core`, `lift.rs` |
| 169 | `check_entry` | `topak-bundle`, `allowlist.rs` |
| 165 | `launch` | `topak-node`, `launch.rs` under `src/mechanism/` |
| 154 | `effect` | `topak-node`, `mechanism.rs` |
| 142 | `apply_admit` | `topak-core`, `state.rs` |
| 133 | `apply_grant` | `topak-core`, `state.rs` |
| 127 | `operate` | `topak-node`, `mechanism.rs` |
| 123 | `control` | `topak-node`, `mechanism.rs` |
| 119 | `workflow_advance` | `topak-core`, `workflow.rs` |
| 108 | `on_msg` | `topak-paxos`, `replica.rs` |

Most of the code is in short functions. The long ones are the functions that decide: the lift, the grant, the admit,
the effect. Several are a run of refusals read top to bottom, which is the shape §2.3's counterargument defends. The
paper's reason for the rule is that a function be "understandable and verifiable as a unit", and
`derived/topak-refinable-code-and-externalization-2026.11.18.md` §1 gives the estimate that follows from these
lengths: days to transcribe `admit.rs`, weeks for `State::apply`.

### 3.5 Rule 5: assertions

Read by the paper's definition, the reference's assertions are its refusals. A check that fails returns `Err`, and
the caller handles it: 204 `Err(` sites and 310 uses of `?`. That is the paper's form exactly.

What the reference also has is 137 sites in production code that panic: 80 `unwrap`, 53 `expect` and 4
`unreachable!`. About 68 are a lock taken with `.lock().unwrap()` or its read and write forms, in the three crates
that do I/O. In `topak-core`, which does none, there are 31:

- 10 serialize one of the crate's own types and expect it to succeed;
- 18 are `expect` on an invariant of the state, with messages such as "present", "checked", "granted" and "bound";
- 3 are `unreachable!`.

The 18 and the 3 are assertions in the paper's sense: conditions "that should never happen in real-life executions".
They do not meet rule 5, because a panic is not a recovery action. PT-3.

### 3.6 Rule 6: scope

Nothing to add to the table. The 11.18 document's point about `State::apply`, that the hard part is several places
writing one record, is about aliasing, which this rule does not reach.

### 3.7 Rule 7: return values

The compiler warns when a `Result` is dropped, so a discard has to be written as `let _ =`. That is the paper's
`(void)` cast, and it makes every discard findable. There are 31. Three in `config.rs` only name variables that one
feature arm does not use. The other 28, by what is discarded:

- a send on a channel whose other end may have gone, or a reply written to a socket that may have closed (12);
- cleanup that is best effort: a kill, a cancel, a file removed, a socket option (8);
- a line written to a trace, an archive or a file of evidence (5);
- a proposal to the log (3).

The first two groups are the case the paper allows: the response to failure would be the same as to success. The
proposals were read one by one.

- `mechanism.rs:428`: the sweeper proposes `EndRound(Expired)`. If it fails, the lease is still live and the sweeper
  proposes it again a quarter of a second later. The discard is sound.
- `launch.rs:391`: the launcher ends a round when the guest's channel closes. If it fails, the lease lapses on its
  TTL. The discard costs time and nothing else.
- `launch.rs:348`: the renewal loop proposes `Contested`. PT-2.

The trace writer is PT-4.

### 3.8 Rule 8: the preprocessor

The one `macro_rules!` is `seam!` in `topak-contain`, which stamps out backends that refuse. The feature `sim` has
five `#[cfg]` sites and one `cfg!`. The paper allows one or two conditional directives in a large project, so this is
within its spirit.

Two things the table does not show. Derive and attribute macros from dependencies (`serde`, `thiserror`, `clap`)
generate code no reader of the tree sees, and the script does not count them. And the hazard the paper names for
conditional compilation has already reached the reference by a route the paper could not have named: a dependency's
feature flag changed map ordering across the whole build, and `canonical_json` was not canonical in any build that
linked the floor (`mechanism/GAPS-AND-ASSUMPTIONS.md`, finding 15). Cargo unifies features across a build, so one
crate's flag is every crate's.

### 3.9 Rule 9: pointers

Rust's references carry the guarantees the paper wants from restricting pointers. The trait object is the function
pointer's counterpart. Of the 21 `dyn` sites, 15 are seams in the crates that do I/O (a backend, an appraiser, a
bundle decider, a peer), two are type aliases for boxed futures, and four are `dyn Fn` parameters in `topak-core`:
`state.rs:796` and `1542`, `workflow.rs:232` and `415`. Those four are the ones
`derived/topak-refinement-verification-options-2026.11.04.md` found would block a mechanical translation, as the
11.18 document reports. The paper's objection and the corpus's own are the same objection.

### 3.10 Rule 10: warnings

On toolchain 1.98.1, the one `.github/workflows/results.yml` installs:

- `cargo clippy --locked --workspace --all-targets` gives no compiler warning and three clippy warnings:
  `large_enum_variant` at `state.rs:367`, `field_reassign_with_default` at `allowlist.rs:229`, and `type_complexity`
  at `tests/e2e.rs:1959`. Two other enums carry `#[allow(clippy::large_enum_variant)]`.
- `cargo fmt --check` exits 1 with 87 differences in 17 files.

The same commands on 1.97.0 gave the same three warnings. Clippy ran at its default level, not at `pedantic`, which
is what "the compiler's most pedantic setting" would mean here. Code under the feature `sim` was not linted. PT-1.

## 4. Findings

Four, none graded. Each was read at `cf6df7e`. None was provoked: no test was written and no fault was injected.

**PT-1. Nothing keeps the reference's warnings at zero.** The workflow `.github/workflows/results.yml` installs the
toolchain with `--profile minimal`, which has neither clippy nor the formatter, and runs `cargo test`. No workflow
runs `cargo clippy` or `cargo fmt --check`, `mechanism/Cargo.toml` has no `[workspace.lints]` table, and no crate
denies warnings. At `cf6df7e` on toolchain 1.98.1, clippy reports three warnings and `cargo fmt --check` reports 87
differences in 17 files. `decisions/ADR-0033.md` A3, the addendum for its second run of 2026.09.29, recorded "`cargo
fmt` and `cargo clippy --all-targets` are clean". That sentence is dated and is a statement about its run; nothing
has held it true since.

**PT-2. A contested appraisal at renewal can be lost with no record.** In `renew_loop`, in
`mechanism/crates/topak-node/src/mechanism/launch.rs` at line 348, the result of proposing `Entry::Contested` is
discarded and the loop returns. `propose` returns an error when the driver has stopped or the entry has not committed
within five seconds. In that case the entry that revokes the principal is not in the log, nothing proposes it again,
and nothing is logged. The same verdict at launch, at lines 184 to 198 of the same file, logs a warning, checks the
result and refuses with "the revocation was not ordered". The arms beside it in the renewal loop, for an unattestable
guest, log a warning. The lease does still lapse on its TTL, because the loop has stopped renewing it. What is lost
is the revocation.

**PT-3. What a replica does when an invariant of `apply` fails is not stated.** The production code of `topak-core`
has 18 `expect` calls on invariants of the state and three `unreachable!`. Seventeen of the 18 are in
`mechanism/crates/topak-core/src/state.rs` and `mechanism/crates/topak-core/src/workflow.rs`, the files that hold
`State::apply` and what it calls. Each panics. The workspace has no `catch_unwind` and sets no panic strategy, and
`mechanism/GAPS-AND-ASSUMPTIONS.md` has no row on it. `apply` is deterministic, so every replica that applies the
same entry would be expected to reach the same panic, and to reach it again when the log is delivered after a
restart. That expectation is drawn from the shape of the code and was not tried.

**PT-4. The trace writer drops write errors.** In `mechanism/crates/topak-core/src/trace.rs`, lines 132 to 156, the
writer discards the result of creating the directory and of each `writeln!`, and returns silently if the file cannot
be opened. A trace cut short is a prefix of the run, and a prefix of a run that `spec/Mechanism.tla` accepts would be
expected to replay as accepted. The one sign of a lost line would be the step count that
`spec/mechanism-trace-results.sh` prints. The writer runs only where `TOPAK_TRACE_DIR` is set, so this bears on the
evidence the traces give and not on a running replica. Not tried.

**Which is cheapest to close.** PT-1: a lints table, a clippy step and a formatter step in the workflow, three
warnings to clear and one formatting pass. That is the author's suggestion and no more.

## 5. The design against the paper's argument

This section is the author's reading. It compares shapes, and a resemblance of shape is not a claim that one thing
was derived from the other.

### 5.1 The same move, on a different object

The paper's argument is that a checker is only as strong as the language it reads is weak, so the way to get strong
checking is to forbid what the checker cannot follow. TOPAK does this in three places, none of them C.

| The paper restricts | TOPAK restricts |
|---|---|
| Control flow, to what gives an acyclic call graph (rules 1, 9) | An agent's actions, to the alphabet its lease names |
| Loops, to those with a provable bound (rule 2) | A round, by the lease's TTL and by the bound `K` on effects no cell Observer has read |
| The response to an unchecked result (rule 7) | The admit decision: "A floor error is a deny. Anything but an affirmative bundle `true` … is a deny" (`mechanism/README.md`) |
| The language, to a subset tools can analyze | The floor, to Cedar, which has no loops and no recursion, and the bundle, to a tier that can only refuse |

The last row is §2.3's "wrong language" counterargument, taken up. Where the paper restricts C by rule and checks the
rule with a tool, the floor is written in a language where the restriction cannot be broken, and is small: 17
`permit` and `forbid` statements in `floor/genesis-floor.cedar`, by a count of lines that begin with either word. That
Cedar has neither loops nor recursion is from general knowledge and was not looked up.

### 5.2 Where the design goes past the paper

- **Evidence.** The paper offers one sentence. The corpus keeps dated results files, pins what the code follows by
  digest, and fails a test when a pinned file moves.
- **The layer.** §2.3's strongest counterargument is that coding rules do not reach requirements. The TLA+ modules,
  the proofs, the Lean transcriptions and the replay of the reference's traces through its specification work at that
  layer.

Neither is evidence that the design is right. Both are answers to objections the paper has no answer to.

### 5.3 Where the paper's complaint lands

The paper opens by objecting to guidelines of which "each new document tends to be longer than the one before it",
which therefore "tend to have little effect on what developers actually do". Its remedy is two things together: few
enough rules to remember, and a tool to check each.

At `cf6df7e`, `decisions/` holds 83 files and `narrative/theory-of-operation.md` is 3,277 lines. The corpus has the
second half of the remedy: compliance is held by pins, drift tests and results checks, not by anyone's memory. It
does not have the first half, and it says so of itself. The Theory of Operation's §0 says of the work since G11: "No
reader other than the drafter has read any of it".

Rule 4's reason is that a unit be understandable as a unit. The same reason applies to a corpus. Checks can stand in
for memory. They cannot stand in for a second reader, and the paper's whole argument assumes one.

### 5.4 An earlier document, now checked against the paper

`derived/topak-refinable-code-and-externalization-2026.11.18.md` §1 says that Holzmann's paper "goes further and bans
recursion outright", and that this was "cited from general knowledge and was not read". The paper has now been read,
and the sentence is correct: rule 1 bans "direct or indirect recursion". That document is frozen and is not revised
by this one.

## 6. What was not checked

- **Every secondary source.** §2 says so item by item. No page was read: not the journal version of the paper, not
  the JPL standard, not "Mars Code", not the Toyota study, not the experience report, not Boogerd and Moonen, not
  Lutz. The figures and quotations there are a search summary's or a recollection.
- **Whether the PDF is the published text.** The file is the author's copy on his own site and carries no date or
  journal reference. Whether it differs from what IEEE *Computer* printed was not checked.
- **Indirect recursion and dispatch.** §3.1.
- **Whether the service loops can end.** §3.2.
- **The script.** It matches text. It was checked against a second count by `grep` for `unwrap`, `expect`,
  `unreachable!`, `let _ =` and `dyn`, and every site named in this document was opened. Its function lengths and its
  count of functions were not checked against a parser.
- **Rust outside the reference.** `slm/occupant/`, `editor/wasm/` and the simulator engines under `derived/` and
  `.claude/skills/` were not measured. Neither were the Python and shell sources, which the paper's rules were not
  written for.
- **The feature `sim`.** Not built and not linted.
- **The findings' consequences.** PT-2, PT-3 and PT-4 each end with what would be expected to happen. None was made
  to happen.
- **Whether the comparison in §5 is fair.** A reader who knows the safety-critical C practice at first hand might
  draw it differently. The author has no standing there beyond having read the paper.

## Sources

- Gerard J. Holzmann, "The Power of Ten – Rules for Developing Safety Critical Code", NASA/JPL Laboratory for
  Reliable Software. Six pages, read in full as a PDF supplied by the custodian on 2026.12.11, sha256
  `2217f41df961b9ed25cc072700b6332d6193799ed09d83be48bf791d05025f54`. The address it was first asked for at:
  `https://spinroot.com/gerard/pdf/P10.pdf`, which returned a verification page to an automated fetch.
- Seen only as web-search summaries on 2026.12.11, none opened:
  `https://en.wikipedia.org/wiki/The_Power_of_10:_Rules_for_Developing_Safety-Critical_Code`;
  `https://spinroot.com/gerard/pdf/P10exp.pdf` (Holzmann's experience report);
  `https://cacm.acm.org/magazines/2014/2/171689-mars-code/abstract`;
  `https://www.slideshare.net/slideshow/jpl-coding-standardc/27790940` (a copy of JPL D-60411);
  `https://spinoff.nasa.gov/node/10698`; `https://www.perforce.com/nasa-power-10-klocwork-datasheet`;
  `https://news.ycombinator.com/item?id=36506013`;
  `https://repository.tudelft.nl/record/uuid:0146d7bd-cbb0-486f-8e4f-1adb128837d3` (Boogerd and Moonen).
- `mechanism/crates/*/src` at `cf6df7e`; `mechanism/README.md`; `mechanism/GAPS-AND-ASSUMPTIONS.md`, G14 and finding
  15; `mechanism/Cargo.toml`.
- `decisions/ADR-0033.md` A3; `narrative/theory-of-operation.md` §0; `floor/genesis-floor.cedar`.
- `derived/topak-refinable-code-and-externalization-2026.11.18.md` §1;
  `derived/topak-refinement-verification-options-2026.11.04.md`, as the former reports it.
- `derived/topak-power-of-ten-reading-annex-2026.12.11/`: `measure.py`, `measure-results.txt`, `lint-results.txt`.
