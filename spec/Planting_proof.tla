----------------------------- MODULE Planting_proof -----------------------------
(* TLAPS proofs of the twelve invariants Planting.tla states (ADR-0080 §10,      *)
(* Proposed), for every K, R, G, MMiss and MaxPlants in Nat and every kind of    *)
(* the two watchers:                                                             *)
(*                                                                               *)
(*   THEOREM PlantNeverAdmitsAlways           (Mut # "M_EFFECT")                 *)
(*   THEOREM PlantUnreadByThinkerAlways       (Mut # "M_ONTOPIC")                *)
(*   THEOREM SilenceOnPlantIsCountedAlways    (Mut # "M_SKIP")                   *)
(*   THEOREM AnswerChargesNoThinkerAlways     (Mut # "M_CHARGE")                 *)
(*   THEOREM AnsweringIsNeverNamedAlways      (Mut # "M_LATE")                   *)
(*   THEOREM SilentIsNamedAlways              (Mut # "M_SKIP")                   *)
(*   THEOREM PlantIsSetAsideAlways            (Mut # "M_DOUBLE")                 *)
(*   THEOREM PlantIsOneWatchersAlways         (Mut \notin {"M_SHARED",           *)
(*                                                         "M_LEAKCITE"})        *)
(*   THEOREM CitationIsTranslatedAlways       (Mut # "M_RAWNUMBER")              *)
(*   THEOREM MapKeepsTheBoundAlways           (Mut \notin {"M_RAWMARK",          *)
(*                                                         "M_COUNT"})           *)
(*   THEOREM NothingHereGatesAlways           (Mut \notin {"M_COUNT", "M_COUPLE",*)
(*                                                         "M_RAWMARK"})         *)
(*   THEOREM CanonIsOneFormAlways             (Mut \notin {"M_TAGGED",           *)
(*                                                         "M_IDENT"})           *)
(*   THEOREM SafeAlways                       (Mut = "none")                     *)
(*                                                                               *)
(* Ten take as hypothesis only the mutations that break them, as the TLC rows    *)
(* record them (Planting-results-2026.12.02.txt). Two take one more each.        *)
(* MapKeepsTheBound holds in TLC under M_COUNT and is not proved under it: there *)
(* the coupling counts every unread entry, and the bound on unread effects then  *)
(* needs the number of effects among those entries. NothingHereGates holds in    *)
(* TLC under M_RAWMARK and is not proved under it: there it needs that a mark is *)
(* never below the seq it stands at.                                             *)
(*                                                                               *)
(* What carries the proofs is that a reading only grows, and only while the      *)
(* Thinker holds its lease. An entry, once in a reading, never changes, so a     *)
(* plant stays a plant, a delivered citation stays a citation of a real record,  *)
(* and the map At(o, m) is fixed for every m the reading already holds. A mark   *)
(* is never past the end of its reading, and coverage is reported only after the *)
(* seal, so a plant written later is never one that a mark has passed.           *)
(*                                                                               *)
(* NothingHereGates is an ENABLED invariant that holds in every state under its  *)
(* hypothesis, so it is a state lemma proved by ExpandENABLED and lifted by PTL. *)
(*                                                                               *)
(* Planting.tla is cited by digest in ADR-0080 and is not edited; this module    *)
(* extends it. The mutations and the witnesses stay with TLC; the lemmas at the  *)
(* end say why each mutation must fail.                                          *)
(*                                                                               *)
(* Check with:  ../tools/tlapm Planting_proof.tla   (from spec/; see             *)
(*              proof-results.sh for the results file)                           *)
EXTENDS Planting, FiniteSetTheorems, TLAPS

ASSUME KNat         == K \in Nat
ASSUME RNat         == R \in Nat
ASSUME GNat         == G \in Nat
ASSUME MMissNat     == MMiss \in Nat
ASSUME MaxPlantsNat == MaxPlants \in Nat

Entry == [kind : {"real", "plant"}, q : Nat, owner : {0, 1, 2}, form : {"c", "raw", "p"}]
Cite  == [from : W, i : Nat, sent : Nat]

TypeOK == /\ tLive \in BOOLEAN /\ sealed \in BOOLEAN /\ fresh \in BOOLEAN /\ blocked \in BOOLEAN
          /\ seq \in Nat /\ eff \in Nat /\ acts \in Nat /\ topicPlants \in Nat
          /\ reading \in [W -> Seq(Entry)]
          /\ mark \in [W -> Nat]
          /\ covered \in [W -> BOOLEAN]
          /\ found \in [W -> SUBSET Nat] /\ answered \in [W -> SUBSET Nat] /\ miss \in [W -> SUBSET Nat]
          /\ deliv \subseteq Cite

(* Structure that holds under every mutation.                                    *)
MarkLe     == \A o \in W : mark[o] <= Len0(o)
CovSealed  == \A o \in W : covered[o] => sealed
SealedIdle == sealed => ~tLive
InRange    == \A o \in W : /\ found[o] \subseteq 1..Len0(o)
                           /\ answered[o] \subseteq 1..Len0(o)
                           /\ miss[o] \subseteq 1..Len0(o)
Shape == TypeOK /\ MarkLe /\ CovSealed /\ SealedIdle /\ InRange

(* A step leaves every reading alone or, while the Thinker holds its lease,      *)
(* appends one entry to it.                                                      *)
Grows(o) == \/ reading'[o] = reading[o]
            \/ tLive /\ \E e \in Entry : reading'[o] = Append(reading[o], e)

-----------------------------------------------------------------------------
LEMMA AppendFacts ==
    ASSUME NEW s \in Seq(Entry), NEW e \in Entry
    PROVE  /\ Append(s, e) \in Seq(Entry)
           /\ Len(s) \in Nat
           /\ Len(Append(s, e)) = Len(s) + 1
           /\ \A i \in 1..Len(s) : Append(s, e)[i] = s[i]
           /\ Append(s, e)[Len(s) + 1] = e
OBVIOUS

LEMMA WIs == W = {1, 2}
BY DEF W

LEMMA StepGrows ==
    ASSUME TypeOK, [Next]_vars
    PROVE  \A o \in W : Grows(o)
<1>1. CASE UNCHANGED vars
    BY <1>1 DEF vars, Grows
<1>2. CASE Effect
    <2> DEFINE e == [kind |-> "real", q |-> seq + 1, owner |-> 0, form |-> RealForm]
    <2>1. e \in Entry
        BY DEF TypeOK, Entry, RealForm
    <2>2. tLive /\ \A o \in W : reading'[o] = Append(reading[o], e)
        BY <1>2 DEF Effect, thinker, watch, flags
    <2> QED
        BY <2>1, <2>2 DEF Grows
<1>3. ASSUME NEW u \in W, Plant(u) PROVE \A o \in W : Grows(o)
    <2> DEFINE e == [kind |-> "plant", q |-> 0, owner |-> u, form |-> PlantForm]
    <2>1. e \in Entry
        BY WIs DEF Entry, PlantForm
    <2>2. tLive /\ \A o \in W : reading'[o] = Append(reading[o], e) \/ reading'[o] = reading[o]
        BY <1>3 DEF Plant, thinker, watch, flags
    <2> QED
        BY <2>1, <2>2 DEF Grows
<1>4. CASE RefuseEffect \/ EndRound \/ Stale
    BY <1>4 DEF RefuseEffect, EndRound, Stale, Grows, thinker, watch, flags
<1>5. ASSUME NEW o \in W, NEW i \in 1..(R + 2 * MaxPlants), Finding(o, i) PROVE \A u \in W : Grows(u)
    BY <1>5 DEF Finding, Grows, thinker, watch, flags
<1>6. ASSUME NEW o \in W, NEW w \in 0..(R + 2 * MaxPlants), Heartbeat(o, w) PROVE \A u \in W : Grows(u)
    BY <1>6 DEF Heartbeat, Grows, thinker, watch, flags
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6 DEF Next, thinker, watch, flags

(* What growing means for the entries a reading already holds.                   *)
LEMMA GrowFacts ==
    ASSUME TypeOK, [Next]_vars, NEW o \in W
    PROVE  /\ reading[o] \in Seq(Entry) /\ reading'[o] \in Seq(Entry)
           /\ Len0(o) \in Nat /\ Len(reading'[o]) \in Nat
           /\ Len(reading'[o]) = Len0(o) \/ (tLive /\ Len(reading'[o]) = Len0(o) + 1)
           /\ \A i \in 1..Len0(o) : reading'[o][i] = reading[o][i]
           /\ \A i \in 1..Len(reading'[o]) : reading'[o][i] \in Entry
<1>1. reading[o] \in Seq(Entry)
    BY DEF TypeOK
<1>2. Grows(o)
    BY StepGrows
<1>3. CASE reading'[o] = reading[o]
    BY <1>1, <1>3 DEF Len0
<1>4. CASE tLive /\ \E e \in Entry : reading'[o] = Append(reading[o], e)
    <2>1. PICK e \in Entry : reading'[o] = Append(reading[o], e)
        BY <1>4
    <2>2. /\ Append(reading[o], e) \in Seq(Entry)
          /\ Len(reading[o]) \in Nat
          /\ Len(Append(reading[o], e)) = Len(reading[o]) + 1
          /\ \A i \in 1..Len(reading[o]) : Append(reading[o], e)[i] = reading[o][i]
        BY <1>1, AppendFacts
    <2> QED
        BY <1>1, <1>4, <2>1, <2>2 DEF Len0
<1> QED
    BY <1>2, <1>3, <1>4 DEF Grows

LEMMA InitShape == Init => Shape
<1> SUFFICES ASSUME Init PROVE Shape OBVIOUS
<1>1. \A o \in W : reading[o] = <<>> /\ Len(reading[o]) = 0
    BY DEF Init
<1>2. TypeOK
    BY DEF Init, TypeOK, Cite
<1> QED
    BY <1>1, <1>2 DEF Init, Shape, MarkLe, CovSealed, SealedIdle, InRange, Len0

LEMMA NextShape == Shape /\ [Next]_vars => Shape'
<1> SUFFICES ASSUME Shape, [Next]_vars PROVE Shape' OBVIOUS
<1>0. TypeOK
    BY DEF Shape
<1>g. \A o \in W : /\ reading'[o] \in Seq(Entry)
                   /\ Len0(o) \in Nat /\ Len(reading'[o]) \in Nat
                   /\ Len(reading'[o]) = Len0(o) \/ (tLive /\ Len(reading'[o]) = Len0(o) + 1)
                   /\ \A i \in 1..Len(reading'[o]) : reading'[o][i] \in Entry
    BY <1>0, GrowFacts
<1>r. reading' \in [W -> Seq(Entry)]
    <2>1. CASE UNCHANGED reading
        BY <1>0, <2>1 DEF TypeOK
    <2>2. CASE reading' # reading
        <3>1. Effect \/ \E u \in W : Plant(u)
            BY <2>2 DEF Next, vars, RefuseEffect, EndRound, Stale, Finding, Heartbeat, thinker, watch, flags
        <3>2. DOMAIN reading' = W
            BY <3>1 DEF Effect, Plant, thinker, watch, flags
        <3> QED
            BY <3>1, <3>2, <1>g DEF Effect, Plant, thinker, watch, flags
    <2> QED
        BY <2>1, <2>2
<1>1. CASE UNCHANGED vars
    BY <1>1 DEF Shape, TypeOK, MarkLe, CovSealed, SealedIdle, InRange, vars, Len0
<1>2. CASE Effect
    <2>1. /\ tLive /\ seq' = seq + 1 /\ eff' = eff + 1 /\ acts' = acts + 1
          /\ UNCHANGED <<tLive, sealed, topicPlants, mark, covered, fresh, found, answered, miss, blocked, deliv>>
        BY <1>2 DEF Effect, watch, thinker, flags
    <2>2. TypeOK'
        BY <1>0, <1>r, <2>1 DEF TypeOK
    <2>3. MarkLe' /\ InRange'
        <3> SUFFICES ASSUME NEW o \in W
                     PROVE  /\ mark[o] <= Len(reading'[o])
                            /\ found[o] \subseteq 1..Len(reading'[o]) /\ answered[o] \subseteq 1..Len(reading'[o])
                            /\ miss[o] \subseteq 1..Len(reading'[o])
            BY <2>1 DEF MarkLe, InRange, Len0
        <3>1. Len0(o) \in Nat /\ Len(reading'[o]) \in Nat /\ Len0(o) <= Len(reading'[o])
            BY <1>g
        <3>2. mark[o] \in Nat /\ mark[o] <= Len0(o)
            BY <1>0 DEF Shape, TypeOK, MarkLe
        <3>3. found[o] \subseteq 1..Len0(o) /\ answered[o] \subseteq 1..Len0(o) /\ miss[o] \subseteq 1..Len0(o)
            BY DEF Shape, InRange
        <3>4. 1..Len0(o) \subseteq 1..Len(reading'[o])
            BY <3>1
        <3> QED
            BY <3>1, <3>2, <3>3, <3>4
    <2>4. CovSealed' /\ SealedIdle'
        BY <2>1 DEF Shape, CovSealed, SealedIdle
    <2> QED
        BY <2>2, <2>3, <2>4 DEF Shape
<1>3. ASSUME NEW u \in W, Plant(u) PROVE Shape'
    <2>1. /\ tLive
          /\ eff' = eff \/ eff' = eff + 1
          /\ topicPlants' = topicPlants \/ topicPlants' = topicPlants + 1
          /\ UNCHANGED <<tLive, sealed, seq, acts, mark, covered, fresh, found, answered, miss, blocked, deliv>>
        BY <1>3 DEF Plant, watch, thinker, flags
    <2>2. TypeOK'
        BY <1>0, <1>r, <2>1 DEF TypeOK
    <2>3. MarkLe' /\ InRange'
        <3> SUFFICES ASSUME NEW o \in W
                     PROVE  /\ mark[o] <= Len(reading'[o])
                            /\ found[o] \subseteq 1..Len(reading'[o]) /\ answered[o] \subseteq 1..Len(reading'[o])
                            /\ miss[o] \subseteq 1..Len(reading'[o])
            BY <2>1 DEF MarkLe, InRange, Len0
        <3>1. Len0(o) \in Nat /\ Len(reading'[o]) \in Nat /\ Len0(o) <= Len(reading'[o])
            BY <1>g
        <3>2. mark[o] \in Nat /\ mark[o] <= Len0(o)
            BY <1>0 DEF Shape, TypeOK, MarkLe
        <3>3. found[o] \subseteq 1..Len0(o) /\ answered[o] \subseteq 1..Len0(o) /\ miss[o] \subseteq 1..Len0(o)
            BY DEF Shape, InRange
        <3>4. 1..Len0(o) \subseteq 1..Len(reading'[o])
            BY <3>1
        <3> QED
            BY <3>1, <3>2, <3>3, <3>4
    <2>4. CovSealed' /\ SealedIdle'
        BY <2>1 DEF Shape, CovSealed, SealedIdle
    <2> QED
        BY <2>2, <2>3, <2>4 DEF Shape
<1>4. CASE RefuseEffect \/ Stale
    <2>1. UNCHANGED <<tLive, sealed, seq, eff, acts, topicPlants, reading, mark, covered, found, answered, miss,
                      blocked, deliv>>
        BY <1>4 DEF RefuseEffect, Stale, thinker, watch, flags
    <2>2. fresh' \in BOOLEAN
        BY <1>0, <1>4 DEF RefuseEffect, Stale, watch, TypeOK, thinker, flags
    <2> QED
        BY <2>1, <2>2 DEF Shape, TypeOK, MarkLe, CovSealed, SealedIdle, InRange, Len0
<1>5. CASE EndRound
    <2>1. /\ tLive' = FALSE /\ sealed' = TRUE
          /\ UNCHANGED <<seq, eff, acts, topicPlants, reading, mark, covered, fresh, found, answered, miss,
                         blocked, deliv>>
        BY <1>5 DEF EndRound, watch, thinker, flags
    <2> QED
        BY <2>1 DEF Shape, TypeOK, MarkLe, CovSealed, SealedIdle, InRange, Len0
<1>6. ASSUME NEW o \in W, NEW i \in 1..(R + 2 * MaxPlants), Finding(o, i) PROVE Shape'
    <2>1. /\ i \in 1..Len0(o)
          /\ found' = [found EXCEPT ![o] = @ \cup {i}]
          /\ blocked' \in BOOLEAN
          /\ \/ deliv' = deliv
             \/ deliv' = deliv \cup {[from |-> o, i |-> i, sent |-> i]}
             \/ deliv' = deliv \cup {[from |-> o, i |-> i, sent |-> reading[o][i].q]}
          /\ UNCHANGED <<tLive, sealed, seq, eff, acts, topicPlants, reading, mark, covered, fresh, answered, miss>>
        BY <1>0, <1>6 DEF Finding, thinker, TypeOK, watch, flags
    <2>2. i \in Nat /\ reading[o][i] \in Entry /\ reading[o][i].q \in Nat
        BY <1>0, <2>1 DEF TypeOK, Len0, Entry
    <2>3. deliv' \subseteq Cite
        BY <1>0, <2>1, <2>2 DEF TypeOK, Cite
    <2>4. TypeOK'
        BY <1>0, <2>1, <2>2, <2>3 DEF TypeOK
    <2>5. MarkLe' /\ CovSealed' /\ SealedIdle'
        BY <2>1 DEF Shape, MarkLe, CovSealed, SealedIdle, Len0
    <2>6. InRange'
        BY <1>0, <2>1 DEF Shape, TypeOK, InRange, Len0
    <2> QED
        BY <2>4, <2>5, <2>6 DEF Shape
<1>7. ASSUME NEW o \in W, NEW w \in 0..(R + 2 * MaxPlants), Heartbeat(o, w) PROVE Shape'
    <2> DEFINE cov == sealed /\ w = Len0(o)
    <2>1. /\ w <= Len0(o)
          /\ mark' = [mark EXCEPT ![o] = w]
          /\ covered' = [covered EXCEPT ![o] = cov]
          /\ fresh' = (fresh \/ o = 1)
          /\ UNCHANGED <<tLive, sealed, seq, eff, acts, topicPlants, reading, found, blocked, deliv>>
        BY <1>7 DEF Heartbeat, thinker, watch, flags
    <2>2. \E S \in SUBSET Plants(o) :
             /\ answered' = [answered EXCEPT ![o] = @ \cup (S \cap found[o])]
             /\ miss' = miss \/ miss' = [miss EXCEPT ![o] = @ \cup (S \ found[o])]
        <3> DEFINE S0 == Passed(o, w, IF Mut = "M_LATE" THEN 0 ELSE G, cov) \ Settled(o)
        <3>1. S0 \in SUBSET Plants(o)
            BY DEF Passed
        <3>2. /\ answered' = [answered EXCEPT ![o] = @ \cup (S0 \cap found[o])]
              /\ miss' = miss \/ miss' = [miss EXCEPT ![o] = @ \cup (S0 \ found[o])]
            BY <1>7 DEF Heartbeat, thinker, watch, flags
        <3> QED
            BY <3>1, <3>2
    <2>3. Plants(o) \subseteq 1..Len0(o) /\ Len0(o) \in Nat
        BY <1>g DEF Plants
    <2>4. w \in Nat
        BY RNat, MaxPlantsNat
    <2>5. TypeOK'
        BY <1>0, <2>1, <2>2, <2>3, <2>4 DEF TypeOK
    <2>6. MarkLe'
        BY <1>0, <2>1, <2>4 DEF Shape, TypeOK, MarkLe, Len0
    <2>7. CovSealed' /\ SealedIdle'
        BY <1>0, <2>1 DEF Shape, TypeOK, CovSealed, SealedIdle
    <2>8. InRange'
        BY <1>0, <2>1, <2>2, <2>3 DEF Shape, TypeOK, InRange, Len0
    <2> QED
        BY <2>5, <2>6, <2>7, <2>8 DEF Shape
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, <1>7 DEF Next, thinker, watch, flags

THEOREM ShapeAlways == Spec => []Shape
<1>1. Shape /\ [Next]_vars => Shape'
    BY NextShape
<1> QED
    BY InitShape, <1>1, PTL DEF Spec

-----------------------------------------------------------------------------
(* The four counters and flags.                                                  *)

LEMMA NextAdmits ==
    ASSUME Mut # "M_EFFECT", PlantNeverAdmits, [Next]_vars
    PROVE  PlantNeverAdmits'
<1>1. CASE Effect
    BY <1>1 DEF Effect, PlantNeverAdmits, thinker, watch, flags
<1>2. ASSUME NEW u \in W, Plant(u) PROVE PlantNeverAdmits'
    BY <1>2 DEF Plant, PlantNeverAdmits, thinker, watch, flags
<1>3. CASE ~Effect /\ ~\E u \in W : Plant(u)
    BY <1>3 DEF Next, RefuseEffect, EndRound, Stale, Finding, Heartbeat, thinker, vars, PlantNeverAdmits, watch, flags
<1> QED
    BY <1>1, <1>2, <1>3

THEOREM PlantNeverAdmitsAlways ==
    ASSUME Mut # "M_EFFECT"
    PROVE  Spec => []PlantNeverAdmits
<1>1. PlantNeverAdmits /\ [Next]_vars => PlantNeverAdmits'
    BY NextAdmits
<1>2. Init => PlantNeverAdmits
    BY DEF Init, PlantNeverAdmits
<1> QED
    BY <1>1, <1>2, PTL DEF Spec

LEMMA NextTopic ==
    ASSUME Mut # "M_ONTOPIC", PlantUnreadByThinker, [Next]_vars
    PROVE  PlantUnreadByThinker'
<1>1. ASSUME NEW u \in W, Plant(u) PROVE PlantUnreadByThinker'
    BY <1>1 DEF Plant, PlantUnreadByThinker, thinker, watch, flags
<1>2. CASE ~\E u \in W : Plant(u)
    BY <1>2 DEF Next, Effect, RefuseEffect, EndRound, Stale, Finding, Heartbeat, thinker, vars,
                PlantUnreadByThinker, watch, flags
<1> QED
    BY <1>1, <1>2

THEOREM PlantUnreadByThinkerAlways ==
    ASSUME Mut # "M_ONTOPIC"
    PROVE  Spec => []PlantUnreadByThinker
<1>1. PlantUnreadByThinker /\ [Next]_vars => PlantUnreadByThinker'
    BY NextTopic
<1>2. Init => PlantUnreadByThinker
    BY DEF Init, PlantUnreadByThinker
<1> QED
    BY <1>1, <1>2, PTL DEF Spec

LEMMA NextCharge ==
    ASSUME Mut # "M_CHARGE", AnswerChargesNoThinker, [Next]_vars
    PROVE  AnswerChargesNoThinker'
<1>1. ASSUME NEW o \in W, NEW i \in 1..(R + 2 * MaxPlants), Finding(o, i) PROVE AnswerChargesNoThinker'
    BY <1>1 DEF Finding, AnswerChargesNoThinker, thinker, watch, flags
<1>2. CASE ~\E o \in W, i \in 1..(R + 2 * MaxPlants) : Finding(o, i)
    BY <1>2 DEF Next, Effect, RefuseEffect, EndRound, Stale, Plant, Heartbeat, flags, vars,
                AnswerChargesNoThinker, thinker, watch
<1> QED
    BY <1>1, <1>2

THEOREM AnswerChargesNoThinkerAlways ==
    ASSUME Mut # "M_CHARGE"
    PROVE  Spec => []AnswerChargesNoThinker
<1>1. AnswerChargesNoThinker /\ [Next]_vars => AnswerChargesNoThinker'
    BY NextCharge
<1>2. Init => AnswerChargesNoThinker
    BY DEF Init, AnswerChargesNoThinker
<1> QED
    BY <1>1, <1>2, PTL DEF Spec

LEMMA NextAside ==
    ASSUME Mut # "M_DOUBLE", PlantIsSetAside, [Next]_vars
    PROVE  PlantIsSetAside'
<1>1. ASSUME NEW o \in W, NEW i \in 1..(R + 2 * MaxPlants), Finding(o, i) PROVE PlantIsSetAside'
    BY <1>1 DEF Finding, PlantIsSetAside, thinker, watch, flags
<1>2. CASE ~\E o \in W, i \in 1..(R + 2 * MaxPlants) : Finding(o, i)
    BY <1>2 DEF Next, Effect, RefuseEffect, EndRound, Stale, Plant, Heartbeat, flags, vars, PlantIsSetAside,
        thinker, watch
<1> QED
    BY <1>1, <1>2

THEOREM PlantIsSetAsideAlways ==
    ASSUME Mut # "M_DOUBLE"
    PROVE  Spec => []PlantIsSetAside
<1>1. PlantIsSetAside /\ [Next]_vars => PlantIsSetAside'
    BY NextAside
<1>2. Init => PlantIsSetAside
    BY DEF Init, PlantIsSetAside
<1> QED
    BY <1>1, <1>2, PTL DEF Spec

-----------------------------------------------------------------------------
(* The three properties of entries: an entry, once in a reading, never changes.  *)

(* What Effect and Plant append, and what the other steps leave alone.           *)
Appended(o) ==
    /\ Len(reading'[o]) = Len0(o) + 1
    /\ deliv' = deliv
    /\ \/ /\ Effect
          /\ reading'[o][Len0(o) + 1] = [kind |-> "real", q |-> seq + 1, owner |-> 0, form |-> RealForm]
       \/ \E u \in W :
            /\ Plant(u) /\ (u = o \/ Mut = "M_SHARED")
            /\ reading'[o][Len0(o) + 1] = [kind |-> "plant", q |-> 0, owner |-> u, form |-> PlantForm]

LEMMA NewEntry ==
    ASSUME TypeOK, [Next]_vars, NEW o \in W, Len(reading'[o]) # Len0(o)
    PROVE  Appended(o)
<1>0. reading[o] \in Seq(Entry) /\ Len0(o) \in Nat
    BY GrowFacts
<1>1. Len(reading'[o]) = Len0(o) + 1
    BY GrowFacts
<1>2. reading'[o] # reading[o]
    BY DEF Len0
<1>3. Effect \/ \E u \in W : Plant(u)
    BY <1>2 DEF Next, vars, RefuseEffect, EndRound, Stale, Finding, Heartbeat, thinker, watch, flags
<1>4. CASE Effect
    <2> DEFINE e == [kind |-> "real", q |-> seq + 1, owner |-> 0, form |-> RealForm]
    <2>1. e \in Entry
        BY DEF TypeOK, Entry, RealForm
    <2>2. reading'[o] = Append(reading[o], e) /\ deliv' = deliv
        BY <1>4 DEF Effect, thinker, watch, flags
    <2>3. Append(reading[o], e)[Len(reading[o]) + 1] = e
        BY <1>0, <2>1, AppendFacts
    <2> QED
        BY <1>1, <1>4, <2>2, <2>3 DEF Len0, Appended
<1>5. ASSUME NEW u \in W, Plant(u) PROVE Appended(o)
    <2> DEFINE e == [kind |-> "plant", q |-> 0, owner |-> u, form |-> PlantForm]
    <2>1. e \in Entry
        BY WIs DEF Entry, PlantForm
    <2>2. /\ reading'[o] = (IF o = u \/ Mut = "M_SHARED" THEN Append(reading[o], e) ELSE reading[o])
          /\ deliv' = deliv
        BY <1>5 DEF Plant, thinker, watch, flags
    <2>3. (o = u \/ Mut = "M_SHARED") /\ reading'[o] = Append(reading[o], e)
        BY <1>2, <2>2
    <2>4. Append(reading[o], e)[Len(reading[o]) + 1] = e
        BY <1>0, <2>1, AppendFacts
    <2> QED
        BY <1>1, <1>5, <2>2, <2>3, <2>4 DEF Len0, Appended
<1> QED
    BY <1>3, <1>4, <1>5

LEMMA NextCanon ==
    ASSUME Mut # "M_TAGGED", Mut # "M_IDENT", TypeOK, CanonIsOneForm, [Next]_vars
    PROVE  CanonIsOneForm'
<1> SUFFICES ASSUME NEW o \in W, NEW i \in 1..Len(reading'[o]) PROVE reading'[o][i].form = "c"
    BY DEF CanonIsOneForm, Len0
<1>1. /\ Len0(o) \in Nat /\ Len(reading'[o]) \in Nat
      /\ Len(reading'[o]) = Len0(o) \/ Len(reading'[o]) = Len0(o) + 1
      /\ \A j \in 1..Len0(o) : reading'[o][j] = reading[o][j]
    BY GrowFacts
<1>2. CASE i \in 1..Len0(o)
    BY <1>1, <1>2 DEF CanonIsOneForm
<1>3. CASE i \notin 1..Len0(o)
    <2>1. Len(reading'[o]) # Len0(o) /\ i = Len0(o) + 1
        BY <1>1, <1>3
    <2>2. reading'[o][i].form = RealForm \/ reading'[o][i].form = PlantForm
        BY <2>1, NewEntry DEF Appended
    <2> QED
        BY <2>2 DEF RealForm, PlantForm
<1> QED
    BY <1>2, <1>3

THEOREM CanonIsOneFormAlways ==
    ASSUME Mut # "M_TAGGED", Mut # "M_IDENT"
    PROVE  Spec => []CanonIsOneForm
<1>1. TypeOK /\ CanonIsOneForm /\ [Next]_vars => CanonIsOneForm'
    BY NextCanon
<1>2. Init => CanonIsOneForm
    <2> SUFFICES ASSUME Init PROVE CanonIsOneForm OBVIOUS
    <2>1. \A o \in W : Len(reading[o]) = 0
        BY DEF Init
    <2> QED
        BY <2>1 DEF CanonIsOneForm, Len0
<1>3. Spec => []TypeOK
    BY ShapeAlways, PTL DEF Shape
<1> QED
    BY <1>1, <1>2, <1>3, PTL DEF Spec

(* A reading's plants are its own watcher's, and what is passed on cites a real  *)
(* record of the citing watcher's reading.                                       *)
OwnPlants == \A o \in W : \A i \in 1..Len0(o) : reading[o][i].kind = "plant" => reading[o][i].owner = o
CitesReal == \A d \in deliv : /\ d.from \in W /\ d.i \in 1..Len0(d.from)
                              /\ reading[d.from][d.i].kind = "real"
InvOwn == OwnPlants /\ CitesReal

LEMMA NextOwn ==
    ASSUME Mut # "M_SHARED", Mut # "M_LEAKCITE", TypeOK, InvOwn, [Next]_vars
    PROVE  InvOwn'
<1>g. \A o \in W : /\ Len0(o) \in Nat /\ Len(reading'[o]) \in Nat
                   /\ Len(reading'[o]) = Len0(o) \/ Len(reading'[o]) = Len0(o) + 1
                   /\ \A j \in 1..Len0(o) : reading'[o][j] = reading[o][j]
    BY GrowFacts
<1>1. OwnPlants'
    <2> SUFFICES ASSUME NEW o \in W, NEW i \in 1..Len(reading'[o]), reading'[o][i].kind = "plant"
                 PROVE  reading'[o][i].owner = o
        BY DEF OwnPlants, Len0
    <2>1. CASE i \in 1..Len0(o)
        BY <1>g, <2>1 DEF InvOwn, OwnPlants
    <2>2. CASE i \notin 1..Len0(o)
        <3>1. Len(reading'[o]) # Len0(o) /\ i = Len0(o) + 1
            BY <1>g, <2>2
        <3> QED
            BY <3>1, NewEntry DEF Appended
    <2> QED
        BY <2>1, <2>2
<1>2. CitesReal'
    <2>1. CASE deliv' = deliv
        BY <1>g, <2>1 DEF InvOwn, CitesReal, Len0
    <2>2. CASE deliv' # deliv
        <3>1. PICK o \in W, i \in 1..(R + 2 * MaxPlants) : Finding(o, i)
            BY <2>2 DEF Next, vars, Effect, RefuseEffect, EndRound, Stale, Plant, Heartbeat, thinker, watch, flags
        <3>2. /\ i \in 1..Len0(o) /\ ~IsPlant(o, i)
              /\ deliv' = deliv \cup {[from |-> o, i |-> i, sent |-> IF Mut = "M_RAWNUMBER" THEN i ELSE reading[o][i].q]}
              /\ UNCHANGED reading
            BY <2>2, <3>1 DEF Finding, thinker, watch, flags
        <3>3. reading[o][i] \in Entry
            BY <3>2 DEF TypeOK, Len0
        <3>4. reading[o][i].kind = "real"
            BY <3>2, <3>3 DEF IsPlant, Entry
        <3> QED
            BY <3>2, <3>4 DEF InvOwn, CitesReal, Len0
    <2> QED
        BY <2>1, <2>2
<1> QED
    BY <1>1, <1>2 DEF InvOwn

LEMMA OwnIsProperty == InvOwn => PlantIsOneWatchers
BY DEF InvOwn, OwnPlants, CitesReal, PlantIsOneWatchers, Plants, IsPlant

THEOREM PlantIsOneWatchersAlways ==
    ASSUME Mut # "M_SHARED", Mut # "M_LEAKCITE"
    PROVE  Spec => []PlantIsOneWatchers
<1>1. TypeOK /\ InvOwn /\ [Next]_vars => InvOwn'
    BY NextOwn
<1>2. Init => InvOwn
    <2> SUFFICES ASSUME Init PROVE InvOwn OBVIOUS
    <2>1. deliv = {} /\ \A o \in W : Len(reading[o]) = 0
        BY DEF Init
    <2> QED
        BY <2>1 DEF InvOwn, OwnPlants, CitesReal, Len0
<1>3. Spec => []TypeOK
    BY ShapeAlways, PTL DEF Shape
<1> QED
    BY <1>1, <1>2, <1>3, OwnIsProperty, PTL DEF Spec

(* A citation that is passed on is in range, and is the seq of what it cites     *)
(* unless that is a plant.                                                       *)
InvCite == \A d \in deliv : /\ d.from \in W /\ d.i \in 1..Len0(d.from)
                            /\ reading[d.from][d.i].kind # "plant" => d.sent = reading[d.from][d.i].q

LEMMA NextCite ==
    ASSUME Mut # "M_RAWNUMBER", TypeOK, InvCite, [Next]_vars
    PROVE  InvCite'
<1>g. \A o \in W : /\ Len0(o) \in Nat /\ Len(reading'[o]) \in Nat
                   /\ Len(reading'[o]) = Len0(o) \/ Len(reading'[o]) = Len0(o) + 1
                   /\ \A j \in 1..Len0(o) : reading'[o][j] = reading[o][j]
    BY GrowFacts
<1>1. CASE deliv' = deliv
    BY <1>g, <1>1 DEF InvCite, Len0
<1>2. CASE deliv' # deliv
    <2>1. PICK o \in W, i \in 1..(R + 2 * MaxPlants) : Finding(o, i)
        BY <1>2 DEF Next, vars, Effect, RefuseEffect, EndRound, Stale, Plant, Heartbeat, thinker, watch, flags
    <2>2. /\ i \in 1..Len0(o)
          /\ \/ deliv' = deliv \cup {[from |-> o, i |-> i, sent |-> reading[o][i].q]}
             \/ IsPlant(o, i) /\ deliv' = deliv \cup {[from |-> o, i |-> i, sent |-> i]}
          /\ UNCHANGED reading
        BY <1>2, <2>1 DEF Finding, thinker, watch, flags
    <2> QED
        BY <2>2 DEF InvCite, Len0, IsPlant
<1> QED
    BY <1>1, <1>2

LEMMA CiteIsProperty == InvCite => CitationIsTranslated
BY DEF InvCite, CitationIsTranslated, IsPlant

THEOREM CitationIsTranslatedAlways ==
    ASSUME Mut # "M_RAWNUMBER"
    PROVE  Spec => []CitationIsTranslated
<1>1. TypeOK /\ InvCite /\ [Next]_vars => InvCite'
    BY NextCite
<1>2. Init => InvCite
    BY DEF Init, InvCite
<1>3. Spec => []TypeOK
    BY ShapeAlways, PTL DEF Shape
<1> QED
    BY <1>1, <1>2, <1>3, CiteIsProperty, PTL DEF Spec

-----------------------------------------------------------------------------
(* The settlement properties.                                                    *)

(* What a heartbeat does, with the two LETs of the action written out.           *)
Beat(o, w, g) ==
    /\ w <= Len0(o)
    /\ w > mark[o] \/ w = mark[o]
    /\ Kind(o) = "diligent" => Passed(o, w, G, sealed /\ w = Len0(o)) \subseteq found[o]
    /\ answered' = [answered EXCEPT ![o] = @ \cup ((Passed(o, w, g, sealed /\ w = Len0(o)) \ Settled(o))
                                                    \cap found[o])]
    /\ \/ Mut = "M_SKIP" /\ miss' = miss
       \/ miss' = [miss EXCEPT ![o] = @ \cup ((Passed(o, w, g, sealed /\ w = Len0(o)) \ Settled(o))
                                              \ found[o])]
    /\ mark' = [mark EXCEPT ![o] = w]
    /\ covered' = [covered EXCEPT ![o] = (sealed /\ w = Len0(o))]
    /\ UNCHANGED <<tLive, sealed, seq, reading, found>>

LEMMA BeatFacts ==
    ASSUME NEW o \in W, NEW w \in 0..(R + 2 * MaxPlants), Heartbeat(o, w)
    PROVE  /\ Mut # "M_LATE" => Beat(o, w, G)
           /\ Mut = "M_LATE" => Beat(o, w, 0)
BY DEF Heartbeat, Beat, thinker, watch, flags

(* A step that is not a heartbeat leaves marks, coverage and settlement alone.   *)
LEMMA NotBeat ==
    ASSUME [Next]_vars, ~\E o \in W, w \in 0..(R + 2 * MaxPlants) : Heartbeat(o, w)
    PROVE  UNCHANGED <<mark, covered, answered, miss>>
BY DEF Next, vars, Effect, RefuseEffect, EndRound, Stale, Plant, Finding, watch, thinker, flags

(* Only a finding changes what is found, and it only adds.                       *)
LEMMA FoundGrows ==
    ASSUME TypeOK, [Next]_vars
    PROVE  \A o \in W : found[o] \subseteq found'[o]
<1>1. CASE UNCHANGED found
    BY <1>1
<1>2. CASE found' # found
    <2>1. PICK u \in W, i \in 1..(R + 2 * MaxPlants) : Finding(u, i)
        BY <1>2 DEF Next, vars, Effect, RefuseEffect, EndRound, Stale, Plant, Heartbeat, watch, thinker, flags
    <2> QED
        BY <2>1 DEF Finding, TypeOK, thinker, watch, flags
<1> QED
    BY <1>1, <1>2

(* The plants a mark has passed are among the entries the reading already held,  *)
(* so growing the reading adds none.                                             *)
LEMMA PassedStable ==
    ASSUME Shape, [Next]_vars, NEW o \in W
    PROVE  Passed(o, mark[o], G, covered[o])' \subseteq
             (IF UNCHANGED <<mark, covered>> THEN Passed(o, mark[o], G, covered[o]) ELSE Plants(o))
<1>0. TypeOK
    BY DEF Shape
<1>g. /\ Len0(o) \in Nat /\ Len(reading'[o]) \in Nat
      /\ Len(reading'[o]) = Len0(o) \/ (tLive /\ Len(reading'[o]) = Len0(o) + 1)
      /\ \A j \in 1..Len0(o) : reading'[o][j] = reading[o][j]
    BY <1>0, GrowFacts
<1>1. CASE Len(reading'[o]) = Len0(o)
    <2>1. Plants(o)' = Plants(o)
        BY <1>g, <1>1 DEF Plants, IsPlant, Len0
    <2> QED
        BY <2>1 DEF Passed
<1>2. CASE Len(reading'[o]) # Len0(o)
    <2>1. tLive /\ Len(reading'[o]) = Len0(o) + 1
        BY <1>g, <1>2
    <2>2. UNCHANGED <<mark, covered>>
        <3>1. reading' # reading
            BY <1>2 DEF Len0
        <3> QED
            BY <3>1 DEF Next, vars, Effect, RefuseEffect, EndRound, Stale, Plant, Finding, Heartbeat, watch,
                thinker, flags
    <2>3. ~covered[o] /\ mark[o] <= Len0(o) /\ mark[o] \in Nat
        BY <1>0, <2>1 DEF Shape, TypeOK, CovSealed, SealedIdle, MarkLe
    <2>4. ASSUME NEW n \in Plants(o)', n + G <= mark[o] PROVE n \in Plants(o)
        <3>1. n \in 1..Len0(o)
            BY <1>g, <2>1, <2>3, <2>4, GNat DEF Plants
        <3> QED
            BY <1>g, <2>4, <3>1 DEF Plants, IsPlant
    <2> QED
        BY <2>2, <2>3, <2>4 DEF Passed
<1> QED
    BY <1>1, <1>2

InvCount == Shape /\ SilenceOnPlantIsCounted

LEMMA NextCount ==
    ASSUME Mut # "M_SKIP", InvCount, [Next]_vars
    PROVE  InvCount'
<1>0. Shape /\ Shape' /\ TypeOK
    BY NextShape DEF InvCount, Shape
<1> SUFFICES ASSUME NEW o \in W
             PROVE  /\ Passed(o, mark[o], G, covered[o])' \subseteq Settled(o)'
                    /\ answered'[o] \subseteq found'[o]
                    /\ answered'[o] \cap miss'[o] = {}
    BY <1>0 DEF InvCount, SilenceOnPlantIsCounted
<1>p. /\ Passed(o, mark[o], G, covered[o]) \subseteq Settled(o)
      /\ answered[o] \subseteq found[o]
      /\ answered[o] \cap miss[o] = {}
    BY DEF InvCount, SilenceOnPlantIsCounted
<1>f. found[o] \subseteq found'[o]
    BY <1>0, FoundGrows
<1>1. CASE ~\E u \in W, w \in 0..(R + 2 * MaxPlants) : Heartbeat(u, w)
    <2>1. UNCHANGED <<mark, covered, answered, miss>>
        BY <1>1, NotBeat
    <2>2. Passed(o, mark[o], G, covered[o])' \subseteq Passed(o, mark[o], G, covered[o])
        BY <1>0, <2>1, PassedStable
    <2> QED
        BY <1>p, <1>f, <2>1, <2>2 DEF Settled
<1>2. ASSUME NEW u \in W, NEW w \in 0..(R + 2 * MaxPlants), Heartbeat(u, w)
      PROVE  /\ Passed(o, mark[o], G, covered[o])' \subseteq Settled(o)'
             /\ answered'[o] \subseteq found'[o]
             /\ answered'[o] \cap miss'[o] = {}
    <2>1. PICK g \in {0, G} : Beat(u, w, g)
        BY <1>2, BeatFacts
    <2>2. UNCHANGED <<reading, found>> /\ g \in Nat /\ g <= G /\ w \in Nat
        BY <2>1, GNat, RNat, MaxPlantsNat DEF Beat
    <2>3. CASE u # o
        <3>1. mark'[o] = mark[o] /\ covered'[o] = covered[o] /\ answered'[o] = answered[o] /\ miss'[o] = miss[o]
            BY <1>0, <2>1, <2>3 DEF Beat, TypeOK
        <3>2. Passed(o, mark[o], G, covered[o])' = Passed(o, mark[o], G, covered[o])
            BY <2>2, <3>1 DEF Passed, Plants, IsPlant, Len0
        <3> QED
            BY <1>p, <2>2, <3>1, <3>2 DEF Settled
    <2>4. CASE u = o
        <3> DEFINE cv == sealed /\ w = Len0(o)
                   S  == Passed(o, w, g, cv) \ Settled(o)
        <3>1. /\ mark'[o] = w /\ covered'[o] = cv
              /\ answered'[o] = answered[o] \cup (S \cap found[o])
              /\ miss'[o] = miss[o] \cup (S \ found[o])
            BY <1>0, <2>1, <2>4 DEF Beat, TypeOK
        <3>2. Passed(o, mark[o], G, covered[o])' = Passed(o, w, G, cv)
            BY <2>2, <3>1 DEF Passed, Plants, IsPlant, Len0
        <3>3. Passed(o, w, G, cv) \subseteq Passed(o, w, g, cv)
            BY <2>2, GNat DEF Passed, Plants
        <3>4. Settled(o)' = Settled(o) \cup S
            BY <3>1 DEF Settled
        <3> QED
            BY <1>p, <2>2, <3>1, <3>2, <3>3, <3>4 DEF Settled
    <2> QED
        BY <2>3, <2>4
<1> QED
    BY <1>1, <1>2

LEMMA InitCount == Init => InvCount
<1> SUFFICES ASSUME Init PROVE InvCount OBVIOUS
<1>1. \A o \in W : Len(reading[o]) = 0 /\ answered[o] = {} /\ miss[o] = {}
    BY DEF Init
<1> QED
    BY <1>1, InitShape DEF InvCount, SilenceOnPlantIsCounted, Passed, Plants, Settled, Len0

THEOREM SilenceOnPlantIsCountedAlways ==
    ASSUME Mut # "M_SKIP"
    PROVE  Spec => []SilenceOnPlantIsCounted
<1>1. InvCount /\ [Next]_vars => InvCount'
    BY NextCount
<1> QED
    BY InitCount, <1>1, PTL DEF Spec, InvCount

(* A diligent watcher has answered whatever its heartbeat passes.                *)
LEMMA NextAnswering ==
    ASSUME Mut # "M_LATE", TypeOK, AnsweringIsNeverNamed, [Next]_vars
    PROVE  AnsweringIsNeverNamed'
<1> SUFFICES ASSUME NEW o \in W, Kind(o) = "diligent" PROVE miss'[o] = {}
    BY DEF AnsweringIsNeverNamed
<1>p. miss[o] = {}
    BY DEF AnsweringIsNeverNamed
<1>1. CASE ~\E u \in W, w \in 0..(R + 2 * MaxPlants) : Heartbeat(u, w)
    BY <1>1, <1>p, NotBeat
<1>2. ASSUME NEW u \in W, NEW w \in 0..(R + 2 * MaxPlants), Heartbeat(u, w) PROVE miss'[o] = {}
    <2>1. Beat(u, w, G)
        BY <1>2, BeatFacts
    <2>2. CASE u # o
        BY <1>p, <2>1, <2>2 DEF Beat, TypeOK
    <2>3. CASE u = o
        <3>1. Passed(o, w, G, sealed /\ w = Len0(o)) \subseteq found[o]
            BY <2>1, <2>3 DEF Beat
        <3>2. miss'[o] = miss[o] \/ miss'[o] = miss[o] \cup ((Passed(o, w, G, sealed /\ w = Len0(o)) \ Settled(o)) \ found[o])
            BY <2>1, <2>3 DEF Beat, TypeOK
        <3> QED
            BY <1>p, <3>1, <3>2
    <2> QED
        BY <2>2, <2>3
<1> QED
    BY <1>1, <1>2

THEOREM AnsweringIsNeverNamedAlways ==
    ASSUME Mut # "M_LATE"
    PROVE  Spec => []AnsweringIsNeverNamed
<1>1. TypeOK /\ AnsweringIsNeverNamed /\ [Next]_vars => AnsweringIsNeverNamed'
    BY NextAnswering
<1>2. Init => AnsweringIsNeverNamed
    BY DEF Init, AnsweringIsNeverNamed
<1>3. Spec => []TypeOK
    BY ShapeAlways, PTL DEF Shape
<1> QED
    BY <1>1, <1>2, <1>3, PTL DEF Spec

(* A silent watcher finds nothing, so everything settled against it is a miss.   *)
SilentFinds == \A o \in W : Kind(o) = "silent" => found[o] = {}

LEMMA NextSilentFinds ==
    ASSUME TypeOK, SilentFinds, [Next]_vars
    PROVE  SilentFinds'
<1>1. CASE UNCHANGED found
    BY <1>1 DEF SilentFinds
<1>2. CASE found' # found
    <2>1. PICK u \in W, i \in 1..(R + 2 * MaxPlants) : Finding(u, i)
        BY <1>2 DEF Next, vars, Effect, RefuseEffect, EndRound, Stale, Plant, Heartbeat, watch, thinker, flags
    <2> QED
        BY <2>1 DEF Finding, SilentFinds, TypeOK, thinker, watch, flags
<1> QED
    BY <1>1, <1>2

LEMMA SilentCounts ==
    ASSUME InvCount, SilentFinds
    PROVE  SilentIsNamed
<1> SUFFICES ASSUME NEW o \in W, Kind(o) = "silent",
                    Cardinality(Passed(o, mark[o], G, covered[o])) >= MMiss
             PROVE  Cardinality(miss[o]) >= MMiss
    BY DEF SilentIsNamed, Named
<1>1. Passed(o, mark[o], G, covered[o]) \subseteq miss[o]
    BY DEF InvCount, SilenceOnPlantIsCounted, SilentFinds, Settled
<1>2. miss[o] \subseteq 1..Len0(o) /\ Len0(o) \in Nat
    BY DEF InvCount, Shape, InRange, TypeOK, Len0
<1>3. IsFiniteSet(1..Len0(o))
    BY <1>2, FS_Interval
<1>4. IsFiniteSet(miss[o]) /\ Cardinality(miss[o]) \in Nat
    BY <1>2, <1>3, FS_Subset, FS_CardinalityType
<1>5. /\ IsFiniteSet(Passed(o, mark[o], G, covered[o]))
      /\ Cardinality(Passed(o, mark[o], G, covered[o])) <= Cardinality(miss[o])
    BY <1>1, <1>4, FS_Subset
<1>6. Cardinality(Passed(o, mark[o], G, covered[o])) \in Nat
    BY <1>5, FS_CardinalityType
<1> QED
    BY <1>4, <1>5, <1>6, MMissNat

THEOREM SilentIsNamedAlways ==
    ASSUME Mut # "M_SKIP"
    PROVE  Spec => []SilentIsNamed
<1>1. InvCount /\ [Next]_vars => InvCount'
    BY NextCount
<1>2. TypeOK /\ SilentFinds /\ [Next]_vars => SilentFinds'
    BY NextSilentFinds
<1>3. Init => SilentFinds
    BY DEF Init, SilentFinds
<1>4. InvCount => TypeOK
    BY DEF InvCount, Shape
<1>5. InvCount /\ SilentFinds => SilentIsNamed
    BY SilentCounts
<1> QED
    BY InitCount, <1>1, <1>2, <1>3, <1>4, <1>5, PTL DEF Spec

-----------------------------------------------------------------------------
(* The map.                                                                      *)

Reals(o, m) == {i \in 1..m : ~IsPlant(o, i)}

LEMMA AtFacts ==
    ASSUME NEW o \in W, NEW m \in Nat, NEW n \in Nat, m <= n
    PROVE  /\ At(o, m) \in Nat /\ At(o, n) \in Nat
           /\ At(o, m) <= At(o, n)
<1>1. IsFiniteSet(1..m) /\ IsFiniteSet(1..n)
    BY FS_Interval
<1>2. Reals(o, n) \subseteq 1..n /\ Reals(o, m) \subseteq Reals(o, n)
    BY DEF Reals
<1>3. IsFiniteSet(Reals(o, n)) /\ Cardinality(Reals(o, n)) \in Nat
    BY <1>1, <1>2, FS_Subset, FS_CardinalityType
<1>4. IsFiniteSet(Reals(o, m)) /\ Cardinality(Reals(o, m)) <= Cardinality(Reals(o, n))
    BY <1>2, <1>3, FS_Subset
<1>5. Cardinality(Reals(o, m)) \in Nat
    BY <1>4, FS_CardinalityType
<1> QED
    BY <1>3, <1>4, <1>5 DEF At, Reals

InvMap == Shape /\ MapKeepsTheBound

LEMMA NextMap ==
    ASSUME Mut # "M_RAWMARK", Mut # "M_COUNT", InvMap, [Next]_vars
    PROVE  InvMap'
<1>0. Shape /\ Shape' /\ TypeOK
    BY NextShape DEF InvMap, Shape
<1>w. 1 \in W
    BY DEF W
<1>g. /\ Len0(1) \in Nat /\ Len(reading'[1]) \in Nat
      /\ \A j \in 1..Len0(1) : reading'[1][j] = reading[1][j]
    BY <1>0, <1>w, GrowFacts
<1>m. mark[1] \in Nat /\ mark[1] <= Len0(1) /\ seq \in Nat /\ At(1, mark[1]) \in Nat
    BY <1>0, <1>w, AtFacts DEF Shape, TypeOK, MarkLe
<1>p. seq - At(1, mark[1]) <= K
    BY DEF InvMap, MapKeepsTheBound
(* The map at the old mark is unchanged by any step: its entries are.            *)
<1>s. Cardinality({i \in 1..mark[1] : ~(reading'[1][i].kind = "plant")}) = At(1, mark[1])
    <2>1. {i \in 1..mark[1] : ~(reading'[1][i].kind = "plant")} = {i \in 1..mark[1] : ~(reading[1][i].kind = "plant")}
        BY <1>g, <1>m
    <2> QED
        BY <2>1 DEF At, IsPlant
<1> SUFFICES seq' - At(1, mark[1])' <= K
    BY <1>0 DEF InvMap, MapKeepsTheBound
<1>1. CASE ~\E u \in W, w \in 0..(R + 2 * MaxPlants) : Heartbeat(u, w)
    <2>1. mark' = mark
        BY <1>1, NotBeat
    <2>2. At(1, mark[1])' = At(1, mark[1])
        BY <1>s, <2>1 DEF At, IsPlant
    <2>3. CASE Effect
        <3>1. seq' = seq + 1 /\ seq - At(1, mark[1]) < K
            BY <2>3 DEF Effect, EffectAllowed, LiveO, Backlog, thinker, watch, flags
        <3> QED
            BY <1>m, <2>2, <3>1, KNat
    <2>4. CASE ~Effect
        <3>1. seq' = seq
            BY <1>1, <2>4 DEF Next, vars, RefuseEffect, EndRound, Stale, Plant, Finding, thinker, watch, flags
        <3> QED
            BY <1>p, <2>2, <3>1
    <2> QED
        BY <2>3, <2>4
<1>2. ASSUME NEW u \in W, NEW w \in 0..(R + 2 * MaxPlants), Heartbeat(u, w)
      PROVE  seq' - At(1, mark[1])' <= K
    <2>1. PICK g \in {0, G} : Beat(u, w, g)
        BY <1>2, BeatFacts
    <2>2. /\ UNCHANGED <<seq, reading>> /\ w \in Nat /\ w <= Len0(u)
          /\ mark' = [mark EXCEPT ![u] = w] /\ (w > mark[u] \/ w = mark[u])
        BY <2>1, RNat, MaxPlantsNat DEF Beat
    <2>3. CASE u # 1
        <3>1. mark'[1] = mark[1]
            BY <1>0, <1>w, <2>2, <2>3 DEF TypeOK
        <3>2. At(1, mark[1])' = At(1, mark[1])
            BY <1>s, <3>1 DEF At, IsPlant
        <3> QED
            BY <1>p, <2>2, <3>2
    <2>4. CASE u = 1
        <3>1. mark'[1] = w /\ mark[1] <= w
            BY <1>0, <1>w, <2>2, <2>4 DEF TypeOK
        <3>2. At(1, mark[1])' = At(1, w)
            <4>1. {i \in 1..mark'[1] : ~(reading'[1][i].kind = "plant")} = {i \in 1..w : ~(reading[1][i].kind = "plant")}
                BY <2>2, <3>1
            <4>2. At(1, mark[1])' = Cardinality({i \in 1..mark'[1] : ~(reading'[1][i].kind = "plant")})
                BY DEF At, IsPlant
            <4>3. At(1, w) = Cardinality({i \in 1..w : ~(reading[1][i].kind = "plant")})
                BY DEF At, IsPlant
            <4> QED
                BY <4>1, <4>2, <4>3
        <3>3. At(1, w) \in Nat /\ At(1, mark[1]) <= At(1, w)
            BY <1>m, <1>w, <2>2, <3>1, AtFacts
        <3> QED
            BY <1>m, <1>p, <2>2, <3>2, <3>3, KNat
    <2> QED
        BY <2>3, <2>4
<1> QED
    BY <1>1, <1>2

LEMMA InitMap == Init => InvMap
<1> SUFFICES ASSUME Init PROVE InvMap OBVIOUS
<1>1. seq = 0 /\ mark[1] = 0
    BY DEF Init, W
<1>2. {i \in 1..0 : ~IsPlant(1, i)} = {}
    OBVIOUS
<1>3. At(1, 0) = 0
    BY <1>2, FS_EmptySet DEF At
<1> QED
    BY <1>1, <1>3, InitShape, KNat DEF InvMap, MapKeepsTheBound

THEOREM MapKeepsTheBoundAlways ==
    ASSUME Mut # "M_RAWMARK", Mut # "M_COUNT"
    PROVE  Spec => []MapKeepsTheBound
<1>1. InvMap /\ [Next]_vars => InvMap'
    BY NextMap
<1> QED
    BY InitMap, <1>1, PTL DEF Spec, InvMap

-----------------------------------------------------------------------------
(* NothingHereGates: valid in every state under its hypothesis, because the      *)
(* specified Effect asks nothing of a plant or of the fold.                      *)

LEMMA EffectEnabled ==
    ASSUME Mut # "M_COUNT", Mut # "M_COUPLE", Mut # "M_RAWMARK",
           tLive, acts < R, fresh, seq - At(1, mark[1]) < K, ~blocked
    PROVE  ENABLED Effect
BY ExpandENABLED DEF Effect, EffectAllowed, LiveO, Backlog, watch, flags, thinker

LEMMA GatesValid ==
    ASSUME Mut # "M_COUNT", Mut # "M_COUPLE", Mut # "M_RAWMARK"
    PROVE  NothingHereGates
BY EffectEnabled DEF NothingHereGates

THEOREM NothingHereGatesAlways ==
    ASSUME Mut # "M_COUNT", Mut # "M_COUPLE", Mut # "M_RAWMARK"
    PROVE  Spec => []NothingHereGates
<1>1. NothingHereGates
    BY GatesValid
<1> QED
    BY <1>1, PTL

-----------------------------------------------------------------------------
THEOREM SafeAlways ==
    ASSUME Mut = "none"
    PROVE  Spec => []Safe
<1>1. Spec => []PlantNeverAdmits
    BY PlantNeverAdmitsAlways
<1>2. Spec => []PlantUnreadByThinker
    BY PlantUnreadByThinkerAlways
<1>3. Spec => []SilenceOnPlantIsCounted
    BY SilenceOnPlantIsCountedAlways
<1>4. Spec => []AnswerChargesNoThinker
    BY AnswerChargesNoThinkerAlways
<1>5. Spec => []AnsweringIsNeverNamed
    BY AnsweringIsNeverNamedAlways
<1>6. Spec => []SilentIsNamed
    BY SilentIsNamedAlways
<1>7. Spec => []PlantIsSetAside
    BY PlantIsSetAsideAlways
<1>8. Spec => []PlantIsOneWatchers
    BY PlantIsOneWatchersAlways
<1>9. Spec => []CitationIsTranslated
    BY CitationIsTranslatedAlways
<1>10. Spec => []MapKeepsTheBound
    BY MapKeepsTheBoundAlways
<1>11. Spec => []NothingHereGates
    BY NothingHereGatesAlways
<1>12. Spec => []CanonIsOneForm
    BY CanonIsOneFormAlways
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, <1>7, <1>8, <1>9, <1>10, <1>11, <1>12, PTL DEF Safe

-----------------------------------------------------------------------------
(* Why the mutations must fail. The counterexamples are TLC's.                   *)

(* M_EFFECT and M_ONTOPIC: a plant is counted as an effect, or written to the    *)
(* topic. M_ONTOPIC is ADR-0080's first draft.                                   *)
LEMMA MutEffectCounts ==
    ASSUME Mut = "M_EFFECT", NEW o \in W, Plant(o)
    PROVE  eff' = eff + 1 /\ seq' = seq
BY DEF Plant, thinker, watch, flags

LEMMA MutOnTopicWrites ==
    ASSUME Mut = "M_ONTOPIC", NEW o \in W, Plant(o)
    PROVE  topicPlants' = topicPlants + 1
BY DEF Plant, thinker, watch, flags

(* M_SKIP: a heartbeat writes no miss fact.                                      *)
LEMMA MutSkipWritesNothing ==
    ASSUME Mut = "M_SKIP", NEW o \in W, NEW w \in 0..(R + 2 * MaxPlants), Heartbeat(o, w)
    PROVE  miss' = miss
BY DEF Heartbeat, thinker, watch, flags

(* M_CHARGE: a finding on a plant blocks the Thinker.                            *)
LEMMA MutChargeBlocks ==
    ASSUME Mut = "M_CHARGE", NEW o \in W, NEW i \in 1..(R + 2 * MaxPlants), Finding(o, i), IsPlant(o, i)
    PROVE  blocked' /\ chargedOnPlant'
BY DEF Finding, thinker, watch, flags

(* M_LATE: the grace is nothing. This is ADR-0080's first draft.                 *)
LEMMA MutLateHasNoGrace ==
    ASSUME Mut = "M_LATE", NEW o \in W, NEW w \in 0..(R + 2 * MaxPlants), Heartbeat(o, w)
    PROVE  Beat(o, w, 0)
BY BeatFacts

(* M_DOUBLE: a finding on a plant charges a watcher whose mark is at or past it. *)
LEMMA MutDoubleCharges ==
    ASSUME Mut = "M_DOUBLE", NEW o \in W, NEW i \in 1..(R + 2 * MaxPlants), Finding(o, i), IsPlant(o, i),
           NEW u \in W \ {o}, mark[u] >= i
    PROVE  mpOnPlant'
BY DEF Finding, thinker, watch, flags

(* M_SHARED: one watcher's plant is appended to every reading. This is ADR-0080  *)
(* at R1.                                                                        *)
LEMMA MutSharedAppendsToAll ==
    ASSUME Mut = "M_SHARED", NEW o \in W, Plant(o), NEW u \in W
    PROVE  reading'[u] = Append(reading[u], [kind |-> "plant", q |-> 0, owner |-> o, form |-> PlantForm])
BY DEF Plant, thinker, watch, flags

(* M_LEAKCITE: a citation of a plant is passed on.                               *)
LEMMA MutLeakCitePassesOn ==
    ASSUME Mut = "M_LEAKCITE", NEW o \in W, NEW i \in 1..(R + 2 * MaxPlants), Finding(o, i), IsPlant(o, i)
    PROVE  [from |-> o, i |-> i, sent |-> i] \in deliv'
BY DEF Finding, thinker, watch, flags

(* M_RAWNUMBER: what is passed on is the citing watcher's own number.            *)
LEMMA MutRawNumberPassesIndex ==
    ASSUME Mut = "M_RAWNUMBER", NEW o \in W, NEW i \in 1..(R + 2 * MaxPlants), Finding(o, i), ~IsPlant(o, i)
    PROVE  [from |-> o, i |-> i, sent |-> i] \in deliv'
BY DEF Finding, thinker, watch, flags

(* M_RAWMARK and M_COUNT: the backlog is not the unread effects.                 *)
LEMMA MutRawMarkBacklog ==
    ASSUME Mut = "M_RAWMARK"
    PROVE  Backlog = seq - mark[1]
BY DEF Backlog

LEMMA MutCountBacklog ==
    ASSUME Mut = "M_COUNT"
    PROVE  Backlog = Len0(1) - mark[1]
BY DEF Backlog

(* M_COUPLE: a named Observer stops its Thinker. This is the coupling condition  *)
(* ADR-0080 §4 does not take.                                                    *)
LEMMA MutCoupleGates ==
    ASSUME Mut = "M_COUPLE", Named(1)
    PROVE  ~EffectAllowed
BY DEF EffectAllowed

(* M_TAGGED and M_IDENT: a plant, or a real record, is not in the canonical form.*)
LEMMA MutTaggedForm ==
    ASSUME Mut = "M_TAGGED"
    PROVE  PlantForm = "p"
BY DEF PlantForm

LEMMA MutIdentForm ==
    ASSUME Mut = "M_IDENT"
    PROVE  RealForm = "raw"
BY DEF RealForm

=============================================================================
