--------------------------- MODULE DualCoupling_proof ---------------------------
(* TLAPS proofs of the four invariants DualCoupling.tla states (ADR-0081 §9,     *)
(* Proposed), for every K, R and MaxRound in Nat, every set Declared of cell     *)
(* Observer seats and every Honest subset of it:                                 *)
(*                                                                               *)
(*   THEOREM NoAdmitWithoutEveryObserverAlways                                   *)
(*       (Mut \notin {"M_ANYONE", "M_FASTER"})                                   *)
(*   THEOREM UnreadBoundedEachAlways                                             *)
(*       (Mut \notin {"M_ANYONE", "M_FASTER", "M_ONECOVER"})                     *)
(*   THEOREM NoGrantWithoutEveryCoverageAlways                                   *)
(*       (Mut \notin {"M_ANYONE", "M_ONECOVER"})                                 *)
(*   THEOREM CorrelatorNeverGatesAlways                                          *)
(*       (Mut \notin {"M_CORR", "M_ANYONE", "M_FASTER"})                         *)
(*   THEOREM SafeAlways                         (Mut = "none")                   *)
(*                                                                               *)
(* The first three take as hypothesis only the mutations that break them, as the *)
(* TLC rows record them (DualCoupling-results-2026.12.02.txt). The fourth takes  *)
(* two more than the rows record. CorrelatorNeverGates holds in TLC under        *)
(* M_ANYONE and M_FASTER at two declared seats, and is not proved under either:  *)
(* under M_ANYONE it is false when no seat is declared, and under M_FASTER it    *)
(* needs a greatest mark among the declared seats, which the module does not     *)
(* give for an arbitrary set.                                                    *)
(*                                                                               *)
(* The proof is Coupling_proof with the Observer's state a function over the     *)
(* declared seats. The bound is carried for the honest seats only: a colluder's  *)
(* mark is whatever it reports, and no clause speaks of it. What makes the bound *)
(* hold for an honest seat is that every declared seat, the colluder included,   *)
(* has to be live for an admit, and has to have covered the seal for the next    *)
(* round. CorrelatorNeverGates is an ENABLED invariant that holds in every state *)
(* under its hypothesis, so it is a state lemma proved by ExpandENABLED and      *)
(* lifted by PTL.                                                                *)
(*                                                                               *)
(* UnreadBoundedEach is stated for MaxRound = 2, as Coupling.tla's is: its       *)
(* PriorUnread names round 1. The lemma PastMark says more, for every round.     *)
(*                                                                               *)
(* DualCoupling.tla is cited by digest in ADR-0081 and is not edited; this       *)
(* module extends it. The mutations and the witnesses stay with TLC; the lemmas  *)
(* at the end say why each mutation must fail.                                   *)
(*                                                                               *)
(* Check with:  ../tools/tlapm DualCoupling_proof.tla   (from spec/; see         *)
(*              proof-results.sh for the results file)                           *)
EXTENDS DualCoupling, TLAPS

ASSUME KNat        == K \in Nat
ASSUME RNat        == R \in Nat
ASSUME MaxRoundNat == MaxRound \in Nat
ASSUME HonestDecl  == Honest \subseteq Declared

TypeOK == /\ round \in 0..MaxRound
          /\ tLive \in BOOLEAN /\ seq \in Nat
          /\ oLease \in [Declared -> BOOLEAN] /\ fresh \in [Declared -> BOOLEAN]
          /\ mark \in [Declared -> [Rounds -> Nat]]
          /\ seal \in [Rounds -> Nat]
          /\ cUp \in [Corrs -> BOOLEAN]
          /\ tLive => round >= 1

(* Structure that holds under every mutation.                                    *)
Future     == \A r \in Rounds : r > round => seal[r] = 0 /\ \A o \in Declared : mark[o][r] = 0
MarkLeSeq  == round >= 1 => \A o \in Honest : mark[o][round] <= seq
SealedIdle == (round >= 1 /\ ~tLive) => seal[round] = seq
Shape == TypeOK /\ Future /\ MarkLeSeq /\ SealedIdle

(* The bound group, for the honest seats.                                        *)
PastMark == \A o \in Honest : \A r \in Rounds : r < round => mark[o][r] = seal[r]
Bound    == round >= 1 => \A o \in Honest : seq - mark[o][round] <= K
InvU == Shape /\ PastMark /\ Bound

-----------------------------------------------------------------------------
LEMMA InitShape == Init => Shape
BY MaxRoundNat DEF Init, Shape, TypeOK, Future, MarkLeSeq, SealedIdle, Rounds

LEMMA NextShape == Shape /\ [Next]_vars => Shape'
<1> SUFFICES ASSUME Shape, [Next]_vars PROVE Shape' OBVIOUS
<1>0. TypeOK
    BY DEF Shape
<1>1. CASE UNCHANGED vars
    BY <1>1, KNat, RNat, MaxRoundNat DEF Shape, TypeOK, Future, MarkLeSeq, SealedIdle, vars, Rounds
<1>2. CASE GrantT
    <2>1. /\ ~tLive /\ round < MaxRound /\ round' = round + 1 /\ tLive' = TRUE /\ seq' = 0
          /\ UNCHANGED <<oLease, fresh, mark, seal, cUp>>
        BY <1>2 DEF GrantT, observers, flags
    <2>2. round + 1 \in Rounds /\ seal[round + 1] = 0 /\ \A o \in Declared : mark[o][round + 1] = 0
        BY <1>0, <2>1, MaxRoundNat DEF TypeOK, Rounds, Shape, Future
    <2>3. TypeOK'
        BY <1>0, <2>1, MaxRoundNat DEF TypeOK, Rounds
    <2>4. Future'
        BY <1>0, <2>1, MaxRoundNat DEF Shape, TypeOK, Future, Rounds
    <2>5. MarkLeSeq'
        BY <1>0, <2>1, <2>2, HonestDecl, MaxRoundNat DEF TypeOK, MarkLeSeq, Rounds
    <2>6. SealedIdle'
        BY <2>1 DEF SealedIdle
    <2> QED
        BY <2>3, <2>4, <2>5, <2>6 DEF Shape
<1>3. CASE Effect
    <2>1. /\ tLive /\ seq' = seq + 1
          /\ UNCHANGED <<round, tLive, oLease, fresh, mark, seal, cUp>>
        BY <1>3 DEF Effect, observers, flags
    <2>2. TypeOK'
        BY <1>0, <2>1 DEF TypeOK
    <2>3. Future'
        BY <2>1 DEF Shape, Future
    <2>4. MarkLeSeq'
        BY <1>0, <2>1, HonestDecl, MaxRoundNat DEF Shape, TypeOK, MarkLeSeq, Rounds
    <2>5. SealedIdle'
        BY <2>1 DEF SealedIdle
    <2> QED
        BY <2>2, <2>3, <2>4, <2>5 DEF Shape
<1>4. CASE EndRoundT
    <2>1. /\ tLive /\ tLive' = FALSE /\ seal' = [seal EXCEPT ![round] = seq]
          /\ UNCHANGED <<round, seq, oLease, fresh, mark, cUp>>
        BY <1>4 DEF EndRoundT, observers, flags
    <2>2. round \in Rounds
        BY <1>0, <2>1, MaxRoundNat DEF TypeOK, Rounds
    <2>3. TypeOK'
        BY <1>0, <2>1, <2>2 DEF TypeOK
    <2>4. Future'
        BY <1>0, <2>1, <2>2, MaxRoundNat DEF Shape, TypeOK, Future, Rounds
    <2>5. MarkLeSeq'
        BY <2>1 DEF Shape, MarkLeSeq
    <2>6. SealedIdle'
        BY <1>0, <2>1, <2>2 DEF TypeOK, SealedIdle
    <2> QED
        BY <2>3, <2>4, <2>5, <2>6 DEF Shape
<1>5. ASSUME NEW o \in Declared, NEW r \in Rounds, NEW w \in 0..R, Heartbeat(o, r, w) PROVE Shape'
    <2>1. /\ r >= 1 /\ r <= round /\ w >= mark[o][r]
          /\ o \in Honest => w <= Exists(r)
          /\ mark' = [mark EXCEPT ![o][r] = w]
          /\ fresh' = [fresh EXCEPT ![o] = TRUE]
          /\ UNCHANGED <<round, tLive, seq, oLease, seal, cUp>>
        BY <1>5 DEF Heartbeat, observers, flags
    <2>2. w \in Nat
        BY RNat
    <2>3. TypeOK'
        BY <1>0, <2>1, <2>2 DEF TypeOK
    <2>4. Future'
        BY <1>0, <2>1, MaxRoundNat DEF Shape, TypeOK, Future, Rounds
    <2>5. MarkLeSeq'
        <3> SUFFICES ASSUME round >= 1, NEW p \in Honest PROVE mark'[p][round] <= seq
            BY <2>1 DEF MarkLeSeq
        <3>1. p \in Declared /\ round \in Rounds
            BY <1>0, HonestDecl, MaxRoundNat DEF TypeOK, Rounds
        <3>2. mark[p][round] <= seq
            BY DEF Shape, MarkLeSeq
        <3>3. CASE p = o /\ r = round
            BY <1>0, <2>1, <3>1, <3>3 DEF TypeOK, Exists
        <3>4. CASE ~(p = o /\ r = round)
            BY <1>0, <2>1, <3>1, <3>2, <3>4 DEF TypeOK
        <3> QED
            BY <3>3, <3>4
    <2>6. SealedIdle'
        BY <2>1 DEF Shape, SealedIdle
    <2> QED
        BY <2>3, <2>4, <2>5, <2>6 DEF Shape
<1>6. ASSUME NEW o \in Declared, Stale(o) \/ GrantO(o) \/ EndO(o) PROVE Shape'
    <2>1. UNCHANGED <<round, tLive, seq, mark, seal, cUp>>
        BY <1>6 DEF Stale, GrantO, EndO, observers, flags
    <2>2. TypeOK'
        BY <1>0, <1>6 DEF Stale, GrantO, EndO, TypeOK, observers, flags
    <2> QED
        BY <2>1, <2>2 DEF Shape, Future, MarkLeSeq, SealedIdle
<1>7. CASE RefuseEffect
    <2>1. UNCHANGED <<round, tLive, seq, oLease, fresh, mark, seal, cUp>>
        BY <1>7 DEF RefuseEffect, observers, flags
    <2> QED
        BY <2>1 DEF Shape, TypeOK, Future, MarkLeSeq, SealedIdle
<1>8. ASSUME NEW c \in Corrs, FlipC(c) PROVE Shape'
    <2>1. /\ cUp' = [cUp EXCEPT ![c] = ~cUp[c]]
          /\ UNCHANGED <<round, tLive, seq, oLease, fresh, mark, seal>>
        BY <1>8 DEF FlipC, observers, flags
    <2>2. TypeOK'
        BY <1>0, <2>1 DEF TypeOK
    <2> QED
        BY <2>1, <2>2 DEF Shape, Future, MarkLeSeq, SealedIdle
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, <1>7, <1>8 DEF Next, observers, flags

-----------------------------------------------------------------------------
(* UnreadBoundedEach                                                             *)

LEMMA InitInvU == Init => InvU
BY InitShape, KNat, MaxRoundNat DEF Init, InvU, PastMark, Bound, Rounds

LEMMA NextInvU ==
    ASSUME Mut # "M_ANYONE", Mut # "M_FASTER", Mut # "M_ONECOVER", InvU, [Next]_vars
    PROVE  InvU'
<1>0. Shape /\ Shape' /\ TypeOK /\ TypeOK'
    BY NextShape DEF InvU, Shape
<1>1. CASE UNCHANGED vars
    BY <1>0, <1>1 DEF InvU, PastMark, Bound, vars
<1>2. CASE GrantT
    <2>1. /\ ~tLive /\ round < MaxRound /\ CoverageOK
          /\ round' = round + 1 /\ seq' = 0 /\ UNCHANGED <<mark, seal>>
        BY <1>2 DEF GrantT, observers, flags
    <2>2. round + 1 \in Rounds /\ \A o \in Declared : mark[o][round + 1] = 0
        BY <1>0, <2>1, MaxRoundNat DEF TypeOK, Rounds, Shape, Future
    <2>3. ASSUME round >= 1, NEW o \in Honest PROVE mark[o][round] = seal[round]
        <3>1. o \in Declared /\ round \in Rounds
            BY <1>0, <2>3, HonestDecl, MaxRoundNat DEF TypeOK, Rounds
        <3>2. mark[o][round] >= seal[round]
            BY <2>1, <2>3, <3>1 DEF CoverageOK, Covered
        <3>3. mark[o][round] <= seq /\ seal[round] = seq
            BY <1>0, <2>1, <2>3 DEF Shape, MarkLeSeq, SealedIdle
        <3> QED
            BY <1>0, <3>1, <3>2, <3>3 DEF TypeOK
    <2>4. PastMark'
        <3> SUFFICES ASSUME NEW o \in Honest, NEW r \in Rounds, r < round + 1 PROVE mark[o][r] = seal[r]
            BY <2>1 DEF PastMark
        <3>1. CASE r < round
            BY <3>1 DEF InvU, PastMark
        <3>2. CASE r = round
            BY <2>3, <3>2, <1>0 DEF TypeOK, Rounds
        <3> QED
            BY <3>1, <3>2, <1>0, MaxRoundNat DEF TypeOK, Rounds
    <2>5. Bound'
        BY <1>0, <2>1, <2>2, HonestDecl, KNat DEF Bound, TypeOK
    <2> QED
        BY <1>0, <2>4, <2>5 DEF InvU
<1>3. CASE Effect
    <2>1. /\ tLive /\ EffectAllowed /\ seq' = seq + 1 /\ UNCHANGED <<round, mark, seal>>
        BY <1>3 DEF Effect, observers, flags
    <2>2. round >= 1 /\ round \in Rounds
        BY <1>0, <2>1, MaxRoundNat DEF TypeOK, Rounds
    <2>3. \A o \in Declared : seq - mark[o][round] < K
        BY <2>1, <2>2 DEF EffectAllowed, ObserverLive, LiveO
    <2>4. Bound'
        <3> SUFFICES ASSUME NEW p \in Honest PROVE seq' - mark'[p][round'] <= K
            BY DEF Bound
        <3>1. p \in Declared
            BY HonestDecl
        <3>2. mark[p][round] \in Nat /\ seq \in Nat
            BY <1>0, <2>2, <3>1 DEF TypeOK
        <3>3. seq - mark[p][round] < K
            BY <2>3, <3>1
        <3>4. seq' = seq + 1 /\ mark'[p][round'] = mark[p][round]
            BY <2>1
        <3> QED
            BY <3>2, <3>3, <3>4, KNat
    <2>5. PastMark'
        BY <2>1 DEF InvU, PastMark
    <2> QED
        BY <1>0, <2>4, <2>5 DEF InvU
<1>4. CASE EndRoundT
    <2>1. /\ tLive /\ seal' = [seal EXCEPT ![round] = seq] /\ UNCHANGED <<round, seq, mark>>
        BY <1>4 DEF EndRoundT, observers, flags
    <2>2. round \in Rounds
        BY <1>0, <2>1, MaxRoundNat DEF TypeOK, Rounds
    <2>3. PastMark'
        BY <1>0, <2>1, <2>2 DEF InvU, PastMark, TypeOK, Rounds
    <2>4. Bound'
        BY <2>1 DEF InvU, Bound
    <2> QED
        BY <1>0, <2>3, <2>4 DEF InvU
<1>5. ASSUME NEW o \in Declared, NEW r \in Rounds, NEW w \in 0..R, Heartbeat(o, r, w) PROVE InvU'
    <2>1. /\ r >= 1 /\ r <= round /\ w >= mark[o][r]
          /\ o \in Honest => w <= Exists(r)
          /\ mark' = [mark EXCEPT ![o][r] = w]
          /\ UNCHANGED <<round, seq, seal>>
        BY <1>5 DEF Heartbeat, observers, flags
    <2>2. w \in Nat
        BY RNat
    <2>3. PastMark'
        <3> SUFFICES ASSUME NEW p \in Honest, NEW q \in Rounds, q < round PROVE mark'[p][q] = seal[q]
            BY <2>1 DEF PastMark
        <3>1. p \in Declared /\ mark[p][q] = seal[q]
            BY HonestDecl DEF InvU, PastMark
        <3>2. CASE p = o /\ q = r
            BY <1>0, <2>1, <2>2, <3>1, <3>2 DEF TypeOK, Exists
        <3>3. CASE ~(p = o /\ q = r)
            BY <1>0, <2>1, <3>1, <3>3 DEF TypeOK
        <3> QED
            BY <3>2, <3>3
    <2>4. Bound'
        <3> SUFFICES ASSUME round >= 1, NEW p \in Honest PROVE seq - mark'[p][round] <= K
            BY <2>1 DEF Bound
        <3>1. p \in Declared /\ round \in Rounds /\ seq - mark[p][round] <= K
            BY <1>0, HonestDecl, MaxRoundNat DEF TypeOK, Rounds, InvU, Bound
        <3>2. CASE p = o /\ r = round
            <4>1. mark[o] \in [Rounds -> Nat] /\ mark[o][round] \in Nat /\ seq \in Nat
                BY <1>0, <3>1, <3>2 DEF TypeOK
            <4>2. mark'[o][round] = w
                BY <1>0, <2>1, <3>1, <3>2, <4>1 DEF TypeOK
            <4>3. w >= mark[o][round]
                BY <2>1, <3>2
            <4>4. seq - mark[o][round] <= K
                BY <3>1, <3>2
            <4> QED
                BY <2>2, <3>2, <4>1, <4>2, <4>3, <4>4, KNat
        <3>3. CASE ~(p = o /\ r = round)
            BY <1>0, <2>1, <3>1, <3>3 DEF TypeOK
        <3> QED
            BY <3>2, <3>3
    <2> QED
        BY <1>0, <2>3, <2>4 DEF InvU
<1>6. ASSUME NEW o \in Declared, Stale(o) \/ GrantO(o) \/ EndO(o) PROVE InvU'
    <2>1. UNCHANGED <<round, seq, mark, seal>>
        BY <1>6 DEF Stale, GrantO, EndO, observers, flags
    <2> QED
        BY <1>0, <2>1 DEF InvU, PastMark, Bound
<1>7. CASE RefuseEffect
    <2>1. UNCHANGED <<round, seq, mark, seal>>
        BY <1>7 DEF RefuseEffect, observers, flags
    <2> QED
        BY <1>0, <2>1 DEF InvU, PastMark, Bound
<1>8. ASSUME NEW c \in Corrs, FlipC(c) PROVE InvU'
    <2>1. UNCHANGED <<round, seq, mark, seal>>
        BY <1>8 DEF FlipC, observers, flags
    <2> QED
        BY <1>0, <2>1 DEF InvU, PastMark, Bound
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, <1>7, <1>8 DEF Next, observers, flags

LEMMA InvUBounded == InvU => UnreadBoundedEach
<1> SUFFICES ASSUME InvU, NEW o \in Honest PROVE Unread(o) + PriorUnread(o) <= K
    BY DEF UnreadBoundedEach
<1>0. TypeOK /\ o \in Declared
    BY HonestDecl DEF InvU, Shape
<1>1. round = 2 => 1 \in Rounds /\ mark[o][1] = seal[1]
    BY <1>0, MaxRoundNat DEF TypeOK, Rounds, InvU, PastMark
<1>2. round >= 1 => round \in Rounds /\ seq - mark[o][round] <= K
    BY <1>0, MaxRoundNat DEF TypeOK, Rounds, InvU, Bound
<1> QED
    BY <1>0, <1>1, <1>2, KNat DEF TypeOK, Unread, PriorUnread

THEOREM UnreadBoundedEachAlways ==
    ASSUME Mut # "M_ANYONE", Mut # "M_FASTER", Mut # "M_ONECOVER"
    PROVE  Spec => []UnreadBoundedEach
<1>1. InvU /\ [Next]_vars => InvU'
    BY NextInvU
<1> QED
    BY InitInvU, <1>1, InvUBounded, PTL DEF Spec

-----------------------------------------------------------------------------
(* The two flags.                                                                *)

LEMMA NextNoAdmit ==
    ASSUME Mut # "M_ANYONE", Mut # "M_FASTER", NoAdmitWithoutEveryObserver, [Next]_vars
    PROVE  NoAdmitWithoutEveryObserver'
<1>1. CASE Effect
    <2>1. \A o \in Declared : LiveO(o)
        BY <1>1 DEF Effect, EffectAllowed, ObserverLive, observers, flags
    <2> QED
        BY <1>1, <2>1 DEF Effect, NoAdmitWithoutEveryObserver, observers, flags
<1>2. CASE ~Effect
    BY <1>2 DEF Next, GrantT, RefuseEffect, EndRoundT, Stale, GrantO, EndO, Heartbeat, FlipC, flags, vars,
                NoAdmitWithoutEveryObserver, observers
<1> QED
    BY <1>1, <1>2

THEOREM NoAdmitWithoutEveryObserverAlways ==
    ASSUME Mut # "M_ANYONE", Mut # "M_FASTER"
    PROVE  Spec => []NoAdmitWithoutEveryObserver
<1>1. NoAdmitWithoutEveryObserver /\ [Next]_vars => NoAdmitWithoutEveryObserver'
    BY NextNoAdmit
<1>2. Init => NoAdmitWithoutEveryObserver
    BY DEF Init, NoAdmitWithoutEveryObserver
<1> QED
    BY <1>1, <1>2, PTL DEF Spec

LEMMA NextNoGrant ==
    ASSUME Mut # "M_ANYONE", Mut # "M_ONECOVER", NoGrantWithoutEveryCoverage, [Next]_vars
    PROVE  NoGrantWithoutEveryCoverage'
<1>1. CASE GrantT
    <2>1. round >= 1 => \A o \in Declared : Covered(o)
        BY <1>1 DEF GrantT, CoverageOK, observers, flags
    <2> QED
        BY <1>1, <2>1 DEF GrantT, NoGrantWithoutEveryCoverage, observers, flags
<1>2. CASE ~GrantT
    BY <1>2 DEF Next, Effect, RefuseEffect, EndRoundT, Stale, GrantO, EndO, Heartbeat, FlipC, flags, vars,
                NoGrantWithoutEveryCoverage, observers
<1> QED
    BY <1>1, <1>2

THEOREM NoGrantWithoutEveryCoverageAlways ==
    ASSUME Mut # "M_ANYONE", Mut # "M_ONECOVER"
    PROVE  Spec => []NoGrantWithoutEveryCoverage
<1>1. NoGrantWithoutEveryCoverage /\ [Next]_vars => NoGrantWithoutEveryCoverage'
    BY NextNoGrant
<1>2. Init => NoGrantWithoutEveryCoverage
    BY DEF Init, NoGrantWithoutEveryCoverage
<1> QED
    BY <1>1, <1>2, PTL DEF Spec

-----------------------------------------------------------------------------
(* CorrelatorNeverGates: valid in every state under its hypothesis, because the  *)
(* specified Effect asks nothing of a correlator.                                *)

LEMMA EffectEnabled ==
    ASSUME Mut # "M_CORR", Mut # "M_ANYONE", Mut # "M_FASTER",
           tLive, seq < R, \A o \in Declared : LiveO(o)
    PROVE  ENABLED Effect
BY ExpandENABLED DEF Effect, EffectAllowed, ObserverLive, observers, flags

LEMMA CorrValid ==
    ASSUME Mut # "M_CORR", Mut # "M_ANYONE", Mut # "M_FASTER"
    PROVE  CorrelatorNeverGates
BY EffectEnabled DEF CorrelatorNeverGates

THEOREM CorrelatorNeverGatesAlways ==
    ASSUME Mut # "M_CORR", Mut # "M_ANYONE", Mut # "M_FASTER"
    PROVE  Spec => []CorrelatorNeverGates
<1>1. CorrelatorNeverGates
    BY CorrValid
<1> QED
    BY <1>1, PTL

-----------------------------------------------------------------------------
THEOREM SafeAlways ==
    ASSUME Mut = "none"
    PROVE  Spec => []Safe
<1>1. Spec => []NoAdmitWithoutEveryObserver
    BY NoAdmitWithoutEveryObserverAlways
<1>2. Spec => []UnreadBoundedEach
    BY UnreadBoundedEachAlways
<1>3. Spec => []NoGrantWithoutEveryCoverage
    BY NoGrantWithoutEveryCoverageAlways
<1>4. Spec => []CorrelatorNeverGates
    BY CorrelatorNeverGatesAlways
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, PTL DEF Safe

-----------------------------------------------------------------------------
(* Why the mutations must fail. The counterexamples are TLC's.                   *)

(* M_ANYONE: one live seat allows an effect, whatever the others are. This is    *)
(* ADR-0039 §2 as accepted.                                                      *)
LEMMA MutAnyoneNeedsOne ==
    ASSUME Mut = "M_ANYONE", NEW o \in Declared, LiveO(o)
    PROVE  EffectAllowed
BY DEF EffectAllowed, ObserverLive

(* M_ANYONE and M_ONECOVER: one seat's coverage grants the next round.           *)
LEMMA MutOneCoverGrants ==
    ASSUME Mut \in {"M_ANYONE", "M_ONECOVER"}, NEW o \in Declared, Covered(o)
    PROVE  CoverageOK
BY DEF CoverageOK

(* M_FASTER: a seat within K of the sequence, ahead of the rest, stands for all  *)
(* of them.                                                                      *)
LEMMA MutFasterIgnoresSlower ==
    ASSUME Mut = "M_FASTER", round >= 1, \A p \in Declared : oLease[p] /\ fresh[p],
           NEW o \in Declared, Ahead(mark[o][round]), seq - mark[o][round] < K
    PROVE  ObserverLive
BY DEF ObserverLive, LiveFaster

(* M_CORR: with both correlators down, no effect is allowed.                     *)
LEMMA MutCorrGates ==
    ASSUME Mut = "M_CORR", \A c \in Corrs : ~cUp[c]
    PROVE  ~EffectAllowed
BY DEF EffectAllowed

=============================================================================
