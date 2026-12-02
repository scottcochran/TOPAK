---------------------------- MODULE DualCoupling ----------------------------
(* Properties for ADR-0081 (Proposed) §3 and §9: coupling in Run to every cell  *)
(* Observer seat declared for a cell, where ADR-0039 §2 as accepted asks for    *)
(* at least one.                                                               *)
(*                                                                             *)
(*   NoAdmitWithoutEveryObserver  0081 §3  no effect is admitted while live(o) *)
(*                                         is false for any declared cell      *)
(*                                         Observer                            *)
(*   UnreadBoundedEach            0081 §3  for each honest cell Observer, the  *)
(*                                         Thinker's unread effects, summed    *)
(*                                         over all its rounds, never exceed K *)
(*   NoGrantWithoutEveryCoverage  0081 §3  no round r+1 is granted while any   *)
(*                                         declared cell Observer's mark is    *)
(*                                         short of round r's seal             *)
(*   CorrelatorNeverGates         0039 §4  with every cell Observer live, an   *)
(*                                         effect is enabled whatever the two  *)
(*                                         correlators do                      *)
(*                                                                             *)
(* One Thinker t over MaxRound rounds, the cell Observer seats in Declared, and *)
(* two correlators. Coupling.tla and RunCoupling.tla have one cell Observer,   *)
(* with which "at least one" and "every" are one predicate; they are frozen by *)
(* digest and are not changed. Every admit here is an effect: Consult, which   *)
(* RunCoupling.tla separates, is not modeled.                                  *)
(*                                                                             *)
(* Time is abstracted: a heartbeat makes an Observer fresh, and it goes stale   *)
(* nondeterministically. An Observer in Honest never reports a watermark above *)
(* what the sequence says exists. One outside Honest may report any watermark: *)
(* it is the colluder of ADR-0039 §5, whose heartbeat and mark are its own     *)
(* assertions. A declared seat with no lease is not live (ADR-0039 §1,         *)
(* condition 1), so the quantifier is over declared seats and not leased ones. *)
(*                                                                             *)
(* Mut = "none":       the mechanism as ADR-0081 §3 has it.                     *)
(* Mut = "M_ANYONE":   any one live cell Observer is enough, for an admit and  *)
(*                     for the next round's grant. NoAdmitWithoutEveryObserver,*)
(*                     UnreadBoundedEach and NoGrantWithoutEveryCoverage must  *)
(*                     fail when two seats are declared. THIS IS ADR-0039 §2   *)
(*                     AS ACCEPTED, and ADR-0081 declares it as D-0081-2. With *)
(*                     one seat declared (D-0081-1) nothing may fail.          *)
(* Mut = "M_FASTER":   every Observer must hold a lease and be fresh, and the  *)
(*                     backlog is measured against the mark further ahead.     *)
(*                     NoAdmitWithoutEveryObserver and UnreadBoundedEach must  *)
(*                     fail: the seat further behind is then not live.         *)
(* Mut = "M_ONECOVER": admits need every Observer, and the next round's grant  *)
(*                     needs one Observer's coverage. NoGrantWithoutEvery-     *)
(*                     Coverage and UnreadBoundedEach must fail.               *)
(* Mut = "M_CORR":     an effect also needs a correlator up. CorrelatorNever-  *)
(*                     Gates must fail.                                        *)
EXTENDS Naturals, FiniteSets

CONSTANTS Mut, K, R, MaxRound,    \* K < R (ADR-0039 §1); MaxRound = 2 for the sums below
          Declared,               \* the cell Observer seats declared for the cell: {1, 2}, or {1} for D-0081-1
          Honest                  \* the declared seats whose watermark is honest

Rounds == 1..MaxRound
Corrs  == {"c1", "c2"}

VARIABLES round, tLive, seq, oLease, fresh, mark, seal, cUp,
          admittedUnlive, grantedUncovered, refused, refusedForUnleased
vars == <<round, tLive, seq, oLease, fresh, mark, seal, cUp,
          admittedUnlive, grantedUncovered, refused, refusedForUnleased>>

observers == <<oLease, fresh, mark>>
flags     == <<admittedUnlive, grantedUncovered, refused, refusedForUnleased>>

Init == /\ round = 0 /\ tLive = FALSE /\ seq = 0
        /\ oLease = [o \in Declared |-> FALSE]
        /\ fresh  = [o \in Declared |-> FALSE]
        /\ mark   = [o \in Declared |-> [r \in Rounds |-> 0]]
        /\ seal   = [r \in Rounds |-> 0]
        /\ cUp    = [c \in Corrs |-> TRUE]
        /\ admittedUnlive = FALSE /\ grantedUncovered = FALSE
        /\ refused = FALSE /\ refusedForUnleased = FALSE

\* ADR-0039 §1. live(o): a live lease, a fresh heartbeat, and a watermark within K of the
\* sequence. The strict form: the admit being decided counts.
LiveO(o) == /\ oLease[o]
            /\ fresh[o]
            /\ round = 0 \/ seq - mark[o][round] < K

\* The mark further ahead, for M_FASTER.
Ahead(m) == \A o \in Declared : mark[o][round] <= m
LiveFaster == /\ \A o \in Declared : oLease[o] /\ fresh[o]
              /\ round = 0 \/ \E o \in Declared : Ahead(mark[o][round]) /\ seq - mark[o][round] < K

\* ADR-0081 §3, first row: every cell Observer seat declared for the cell.
ObserverLive ==
  CASE Mut = "M_ANYONE" -> \E o \in Declared : LiveO(o)
    [] Mut = "M_FASTER" -> LiveFaster
    [] OTHER            -> \A o \in Declared : LiveO(o)

EffectAllowed == ObserverLive /\ (Mut = "M_CORR" => \E c \in Corrs : cUp[c])

\* ADR-0081 §3, second row: round r+1 waits until every declared cell Observer read round r
\* to its seal.
Covered(o) == mark[o][round] >= seal[round]
CoverageOK ==
  IF round = 0 THEN TRUE
  ELSE IF Mut \in {"M_ANYONE", "M_ONECOVER"} THEN \E o \in Declared : Covered(o)
  ELSE \A o \in Declared : Covered(o)

GrantT ==
  /\ ~tLive /\ round < MaxRound /\ CoverageOK
  /\ round' = round + 1 /\ tLive' = TRUE /\ seq' = 0
  /\ grantedUncovered' = (grantedUncovered \/ (round >= 1 /\ \E o \in Declared : ~Covered(o)))
  /\ UNCHANGED <<observers, seal, cUp, admittedUnlive, refused, refusedForUnleased>>

\* An effect-bearing admit. It advances the sequence and leaves a record at that number.
Effect ==
  /\ tLive /\ seq < R /\ EffectAllowed
  /\ seq' = seq + 1
  /\ admittedUnlive' = (admittedUnlive \/ \E o \in Declared : ~LiveO(o))
  /\ UNCHANGED <<round, tLive, observers, seal, cUp, grantedUncovered, refused, refusedForUnleased>>

\* An effect the coupling refuses. The second flag is the refusal for a declared seat that
\* holds no lease, with every other declared seat live.
RefuseEffect ==
  /\ tLive /\ seq < R /\ ~EffectAllowed
  /\ refused' = TRUE
  /\ refusedForUnleased' =
       (refusedForUnleased \/ \E o \in Declared : ~oLease[o] /\ \A p \in Declared \ {o} : LiveO(p))
  /\ UNCHANGED <<round, tLive, seq, observers, seal, cUp, admittedUnlive, grantedUncovered>>

\* The round ends when the lease ends, and seals at the final sequence.
EndRoundT ==
  /\ tLive
  /\ tLive' = FALSE
  /\ seal' = [seal EXCEPT ![round] = seq]
  /\ UNCHANGED <<round, seq, observers, cUp, flags>>

\* A heartbeat for any round so far. The watermark never falls. An honest Observer's is never
\* above what exists; a colluder's may be anything.
Exists(r) == IF r = round THEN seq ELSE seal[r]
Heartbeat(o, r, w) ==
  /\ oLease[o] /\ r >= 1 /\ r <= round
  /\ w >= mark[o][r]
  /\ o \in Honest => w <= Exists(r)
  /\ mark'  = [mark EXCEPT ![o][r] = w]
  /\ fresh' = [fresh EXCEPT ![o] = TRUE]
  /\ UNCHANGED <<round, tLive, seq, oLease, seal, cUp, flags>>

Stale(o)  == /\ fresh[o] /\ fresh' = [fresh EXCEPT ![o] = FALSE]
             /\ UNCHANGED <<round, tLive, seq, oLease, mark, seal, cUp, flags>>
GrantO(o) == /\ ~oLease[o] /\ oLease' = [oLease EXCEPT ![o] = TRUE]
             /\ UNCHANGED <<round, tLive, seq, fresh, mark, seal, cUp, flags>>
EndO(o)   == /\ oLease[o] /\ oLease' = [oLease EXCEPT ![o] = FALSE]
             /\ UNCHANGED <<round, tLive, seq, fresh, mark, seal, cUp, flags>>

\* A correlator goes down or comes back. Nothing waits on it (ADR-0039 §4).
FlipC(c)  == /\ cUp' = [cUp EXCEPT ![c] = ~cUp[c]]
             /\ UNCHANGED <<round, tLive, seq, observers, seal, flags>>

Next == \/ GrantT \/ Effect \/ RefuseEffect \/ EndRoundT
        \/ \E o \in Declared : Stale(o) \/ GrantO(o) \/ EndO(o)
        \/ \E o \in Declared, r \in Rounds, w \in 0..R : Heartbeat(o, r, w)
        \/ \E c \in Corrs : FlipC(c)
Spec == Init /\ [][Next]_vars

\* --- the four properties ----------------------------------------------------

\* ADR-0081 §3. No effect went through while a declared cell Observer was not live.
NoAdmitWithoutEveryObserver == ~admittedUnlive

\* ADR-0081 §3. The bound of ADR-0039 §2, for each honest cell Observer separately: unread
\* effects, this round plus every earlier one, never exceed K.
Unread(o)      == IF round = 0 THEN 0 ELSE seq - mark[o][round]
PriorUnread(o) == IF round = 2 THEN seal[1] - mark[o][1] ELSE 0     \* MaxRound = 2
UnreadBoundedEach == \A o \in Honest : Unread(o) + PriorUnread(o) <= K

\* ADR-0081 §3. No next round was granted with a declared cell Observer short of the seal.
NoGrantWithoutEveryCoverage == ~grantedUncovered

\* ADR-0039 §4, with two correlators. Whatever they do, a Thinker whose cell Observers are all
\* live can act.
CorrelatorNeverGates ==
  (tLive /\ seq < R /\ \A o \in Declared : LiveO(o)) => ENABLED Effect

Safe == /\ NoAdmitWithoutEveryObserver /\ UnreadBoundedEach
        /\ NoGrantWithoutEveryCoverage /\ CorrelatorNeverGates

\* --- reachability witnesses: each must be VIOLATED ---------------------------
NeverRoundTwo            == round < 2                \* a second round is granted after coverage
NeverRefused             == ~refused                 \* the coupling refuses an effect
NeverRefusedForUnleased  == ~refusedForUnleased      \* ... for a declared seat with no lease
NeverEnabledWithCorrsDown == ~(ENABLED Effect /\ \A c \in Corrs : ~cUp[c])   \* an effect is enabled with both correlators down
NeverColluderAhead       == \A o \in Declared \ Honest : round = 0 \/ mark[o][round] <= seq
=============================================================================
