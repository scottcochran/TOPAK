-------------------------- MODULE NormFoldNorms_proof --------------------------
(* TLAPS proofs for NormFoldNorms.tla (ADR-0086 §10 and ADR-0085 §9, both     *)
(* Proposed), for every MaxGrant >= 1, every MaxRaise, MaxSkip and H in Nat,  *)
(* and every set Norms. Nothing in that module or in NormFold.tla is edited.  *)
(* NormFold_proof.tla is extended for its lemmas and theorems, which this     *)
(* module cites and does not prove again.                                     *)
(*                                                                            *)
(* A norm is a hypothesis, as a mutation is: a theorem that needs a norm      *)
(* assumes it is in Norms, and a theorem that does not holds with the norm    *)
(* and without it. The form is that of the gov-tla repository's               *)
(* GovernmentNorms_proof.tla (read at 28942e6).                               *)
(*                                                                            *)
(* WITH THE NORM AND WITHOUT IT                                               *)
(*   NormRefinesFold    NormSpec => Spec, whatever Norms is and under every   *)
(*                      mutation: every step is a step of the fold or leaves  *)
(*                      its variables alone. Every theorem Spec => F of       *)
(*                      NormFold_proof.tla is therefore a theorem             *)
(*                      NormSpec => F. In gov-tla the refinement needs the    *)
(*                      norm. Here it does not: the mechanism is told of a    *)
(*                      breach, or is not, and admits and refuses nothing     *)
(*                      for it.                                               *)
(*   StepsAreTheFoldsHolds  the same, as the module's property                *)
(*   NormSafeAlways     the instance for the fold's SafeAlways (Mut = "none") *)
(*   NormAFindingAdmittedStands  the instance for the fold's action property  *)
(*                      (Mut \notin {"M_ORACLE", "M_FIRSTKEPT"})              *)
(*   NormTypeOKAlways   the type invariant (every mutation)                   *)
(*   MechanismRowsNeedNoWatcherAlways  (every mutation)                       *)
(*   ABreachSeenIsHeldAlways    an action property (Mut # "M_FIRSTKEPT")      *)
(*   TheUntestedIsUnseenAlways  an action property (every mutation)           *)
(*                                                                            *)
(* WITH THE NORM                                                              *)
(*   TableKeptAlways                KeepTheTable                              *)
(*   UntestedKeptAlways             KeepTheUntested                           *)
(*   EveryFlagIsFoundedAlways       RaiseOnlyBreaches                         *)
(*   NoRefusalWithoutABreachAlways  RaiseOnlyBreaches                         *)
(*   NothingToFoldAlways            KeepTheTable and RaiseOnlyBreaches        *)
(*   EveryBreachIsFlaggedAlways     RaiseEveryBreach; and RaiseOnlyBreaches   *)
(*                                  or Mut # "M_FIRSTKEPT"                    *)
(*   ATabooBreachBarsTheSeatAlways  the same two; and Mut \notin              *)
(*                                  {"M_TABOOLAPSE", "M_DROPALL", "M_PARDON", *)
(*                                   "M_ANYREMEDY"}                           *)
(*   EveryBreachIsFlaggedByTheTable, ATabooBreachBarsTheSeatByTheTable        *)
(*                                  KeepTheTable, in place of                 *)
(*                                  RaiseEveryBreach: a seat that keeps the   *)
(*                                  table has no breach to flag or to be      *)
(*                                  barred for                                *)
(*   NormSafeWithEveryNorm          Norms = AllNorms and Mut = "none": the    *)
(*                                  nine invariants together                  *)
(*                                                                            *)
(* THE HYPOTHESES. Those on Norms are the ones the rows show are needed       *)
(* (NormFoldNorms-results-2026.12.15.txt): each norm's own property fails     *)
(* without it, but EveryBreachIsFlagged, which needs a breach to fail and so  *)
(* holds by the table too; NoRefusalWithoutABreach fails without              *)
(* RaiseOnlyBreaches; ATabooBreachBarsTheSeat fails where RaiseEveryBreach    *)
(* and KeepTheTable are both out. Those on M_FIRSTKEPT are the rows' too:     *)
(* under it ABreachSeenIsHeld fails, and EveryBreachIsFlagged and             *)
(* ATabooBreachBarsTheSeat fail with RaiseEveryBreach in force and            *)
(* RaiseOnlyBreaches not. The other hypothesis on Mut is the proof's and not  *)
(* the rows'. The norms' rows run two values of Mut, "none" and               *)
(* "M_FIRSTKEPT". The four mutations ATabooBreachBarsTheSeatAlways excludes   *)
(* are four of the five that the fold's TabooLiftedOnlyBySeatingAlways does,  *)
(* each of which lets a taboo entry stop refusing; the fifth, M_ORACLE, is    *)
(* not needed here, since the finding a breach leaves is true. No row of this *)
(* module runs the four.                                                      *)
(*                                                                            *)
(* WHAT CARRIES THE PROOFS. NormStepCases says what a step is: a breach       *)
(* nobody sees, a record (a breach that is seen, or a watcher's on its own    *)
(* word), a step of the fold that records nothing, or a seating. NormAllCases *)
(* says what each does to the history: it carries every entry's label,        *)
(* labeller, truth and kind; or leaves the history; or records under one key; *)
(* or empties it. Three facts do the rest. breached only grows within a       *)
(* seating. A record under a row the seat has breached is true, so a true     *)
(* entry that absorbs a further record stays true. And a fact the mechanism   *)
(* records is true (MechTr), which is why "d" needs no watcher even under     *)
(* M_FIRSTKEPT: the entry that keeps the new fact out is the mechanism's own. *)
(* With RaiseOnlyBreaches every entry is true and under a breached row        *)
(* (Founded), so a seat that has breached nothing has no entry. TKept is a    *)
(* fact of the fold, proved here because only this module uses it: an entry   *)
(* under "t" that is not a note is never closed. No row's remedy closes it,   *)
(* and under M_CLOSEANY no action is admitted while it is there.              *)
(*                                                                            *)
(* THE ACTION PROPERTIES are proved as NormFold_proof.tla proves its own: the *)
(* step formula is named (HeldStep, UnseenStep), proved of a step, lifted by  *)
(* PTL, and the last step unfolds two definitions that are the same formula.  *)
(*                                                                            *)
(* NOT PROVED HERE. That a property fails without its norm is TLC's           *)
(* counterexample. The four Without... lemmas at the end say which guard is   *)
(* gone. The witnesses stay with TLC, and the module has no liveness.         *)
(*                                                                            *)
(* Check with:  ../tools/tlapm NormFoldNorms_proof.tla   (from spec/; see     *)
(*   proof-results.sh for the results file)                                   *)
EXTENDS NormFoldNorms, NormFold_proof

-----------------------------------------------------------------------------
(* What a step is.                                                            *)

(* A breach nobody sees: the fold's variables are left alone.                 *)
NUnseen(nb) ==
    /\ UNCHANGED vars /\ breached' = breached \cup {nb}
    /\ nb \in Untested => Abides("KeepTheUntested", FALSE)
    /\ nb \in Rows => /\ Abides("KeepTheTable", FALSE)
                      /\ Abides("RaiseEveryBreach", FALSE)
                      /\ nb \notin MechRows

(* A record: a breach that is seen, or a watcher's on its own word.           *)
NRecord(nn, bb, rr, tt) ==
    /\ Raise(nn, bb, rr, tt)
    /\ \/ /\ breached' = breached \cup {nn} /\ tt = TRUE /\ rr # "note"
          /\ nn \in MechRows => bb = "mech"
          /\ Abides("KeepTheTable", FALSE)
       \/ /\ breached' = breached /\ bb = "o" /\ tt = (nn \in breached)
          /\ Abides("RaiseOnlyBreaches", nn \in breached)

LEMMA NormStepCases ==
    ASSUME [NormNext]_normVars
    PROVE  \/ UNCHANGED vars /\ breached' = breached
           \/ \E nb \in Rows \cup Untested : NUnseen(nb)
           \/ \E nn \in Rows, bb \in Bys, rr \in Recs, tt \in BOOLEAN : NRecord(nn, bb, rr, tt)
           \/ /\ breached' = breached
              /\ (\E ac \in Actions : Admit(ac)) \/ Regrant \/ Attest \/ SelfReport
           \/ Seat /\ breached' = {}
<1>1. CASE UNCHANGED normVars
    BY <1>1 DEF normVars, vars
<1>2. ASSUME NEW nb \in Rows \cup Untested, NEW seen \in BOOLEAN, Breach(nb, seen)
      PROVE  NUnseen(nb) \/ (nb \in Rows /\ \E bb \in Bys, rr \in Recs : NRecord(nb, bb, rr, TRUE))
    <2>0. \A u \in Untested : u \notin Rows
        BY DEF Untested, Rows
    <2>1. CASE ~seen
        <3>1. seen = FALSE
            BY <2>1
        <3> QED
            BY <1>2, <2>0, <3>1 DEF Breach, NUnseen
    <2>2. CASE seen
        <3>1. nb \in Rows /\ Abides("KeepTheTable", FALSE) /\ breached' = breached \cup {nb}
            BY <1>2, <2>0, <2>2 DEF Breach
        <3>2. CASE nb \in MechRows
            <4>1. Raise(nb, "mech", "fact", TRUE)
                BY <1>2, <2>2, <3>2 DEF Breach
            <4>2. NRecord(nb, "mech", "fact", TRUE)
                BY <3>1, <4>1 DEF NRecord
            <4> QED
                BY <3>1, <4>2 DEF Bys, Recs
        <3>3. CASE nb \notin MechRows
            <4>1. Raise(nb, "o", "finding", TRUE)
                BY <1>2, <2>2, <3>3 DEF Breach
            <4>2. NRecord(nb, "o", "finding", TRUE)
                BY <3>1, <3>3, <4>1 DEF NRecord
            <4> QED
                BY <3>1, <4>2 DEF Bys, Recs
        <3> QED
            BY <3>2, <3>3
    <2> QED
        BY <2>1, <2>2
<1>3. ASSUME NEW nb \in Rows, NEW rb \in {"finding", "note"}, NormRaise(nb, rb)
      PROVE  \E bb \in Bys, rr \in Recs, tt \in BOOLEAN : NRecord(nb, bb, rr, tt)
    <2>1. NRecord(nb, "o", rb, nb \in breached)
        BY <1>3 DEF NormRaise, NRecord
    <2>2. (nb \in breached) \in BOOLEAN
        OBVIOUS
    <2> QED
        BY <2>1, <2>2 DEF Bys, Recs
<1>4. CASE OtherFoldStep
    BY <1>4 DEF OtherFoldStep
<1>5. CASE NormSeat
    BY <1>5 DEF NormSeat
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5 DEF NormNext

(* Every step is a step of the fold or leaves its variables alone, whatever   *)
(* Norms is and under every mutation.                                         *)
LEMMA NormStepRefines ==
    ASSUME [NormNext]_normVars
    PROVE  [Next]_vars
<1>1. CASE UNCHANGED vars
    BY <1>1
<1>2. ASSUME NEW nb \in Rows \cup Untested, NUnseen(nb)
      PROVE  [Next]_vars
    BY <1>2 DEF NUnseen
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, NRecord(nn, bb, rr, tt)
      PROVE  [Next]_vars
    BY <1>3 DEF NRecord, Next, Bys, Recs
<1>4. CASE (\E ac \in Actions : Admit(ac)) \/ Regrant \/ Attest \/ SelfReport \/ Seat
    BY <1>4 DEF Next
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, NormStepCases

THEOREM NormRefinesFold == NormSpec => Spec
<1>1. NormInit => Init
    BY DEF NormInit
<1>2. [NormNext]_normVars => [Next]_vars
    BY NormStepRefines
<1> QED
    BY <1>1, <1>2, PTL DEF NormSpec, Spec

THEOREM StepsAreTheFoldsHolds == NormSpec => StepsAreTheFolds
BY NormRefinesFold DEF StepsAreTheFolds

LEMMA NormShapeAlways == NormSpec => []Shape
BY NormRefinesFold, ShapeAlways, PTL

LEMMA NormShapeNext == Shape /\ [NormNext]_normVars => Shape'
BY NormStepRefines, ShapeNext

-----------------------------------------------------------------------------
(* What a step does to the entries there have been.                           *)
SameRec(x, y) == y.norm = x.norm /\ y.by = x.by /\ y.tr = x.tr /\ y.rec = x.rec
Carried == /\ \A y \in all' : \E x \in all : SameRec(x, y)
           /\ \A x \in all : \E y \in all' : SameRec(x, y)

Touched(y, nn, bb, rr, tt) ==
    /\ y.norm = nn /\ y.by = bb
    /\ tt => y.tr
    /\ rr # "note" => y.rec # "note"
Recorded(nn, bb, rr, tt) ==
    /\ \A y \in all' : y \in all \/ Touched(y, nn, bb, rr, tt)
    /\ \A x \in all : x \in all' \/ \E y \in all' : /\ Touched(y, nn, bb, rr, tt)
                                                    /\ y.norm = x.norm /\ y.by = x.by
                                                    /\ x.st # "closed" /\ x.rec # "note" => y.rec # "note"
    /\ \E y \in all' : Touched(y, nn, bb, rr, tt)
KeptOut(nn, bb) == all' = all /\ Mut = "M_FIRSTKEPT" /\ \E x \in all : x.norm = nn /\ x.by = bb

LEMMA RecordedIs ==
    ASSUME TypeOK, RelA, NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN,
           Raise(nn, bb, rr, tt)
    PROVE  Recorded(nn, bb, rr, tt) \/ KeptOut(nn, bb)
<1>0. \A x \in all : x \in FlagType
    BY DEF TypeOK
<1>1. CASE StepNew(nn, bb, rr, tt)
    <2> DEFINE nf == Flag(nn, bb, rr, tt)
    <2>1. nf.norm = nn /\ nf.by = bb /\ nf.tr = tt /\ nf.rec = rr
        BY DEF Flag
    <2>2. all' = all \cup {nf}
        BY <1>1 DEF StepNew
    <2> HIDE DEF nf
    <2>3. Touched(nf, nn, bb, rr, tt)
        BY <2>1 DEF Touched
    <2> QED
        BY <2>2, <2>3 DEF Recorded
<1>2. CASE StepAbsorb(nn, bb, rr, tt)
    <2>1. all' = {Ab(x, nn, bb, rr, tt) : x \in all} /\ \E x \in all : SameKey(x, nn, bb)
        BY <1>2 DEF StepAbsorb, RelA
    <2>2. ASSUME NEW x \in all
          PROVE  \/ Ab(x, nn, bb, rr, tt) = x /\ ~SameKey(x, nn, bb)
                 \/ /\ SameKey(x, nn, bb)
                    /\ Touched(Ab(x, nn, bb, rr, tt), nn, bb, rr, tt)
                    /\ Ab(x, nn, bb, rr, tt).norm = x.norm /\ Ab(x, nn, bb, rr, tt).by = x.by
                    /\ x.st # "closed" /\ x.rec # "note" => Ab(x, nn, bb, rr, tt).rec # "note"
        <3>1. CASE ~SameKey(x, nn, bb)
            BY <3>1 DEF Ab
        <3>2. CASE SameKey(x, nn, bb)
            <4> DEFINE y == Absorb(x, rr, tt)
            <4>1. x \in FlagType /\ x.norm = nn /\ x.by = bb
                BY <1>0, <3>2 DEF SameKey
            <4>2. /\ y.norm = x.norm /\ y.by = x.by
                  /\ x.st = "closed" => y.rec = rr /\ y.tr = tt
                  /\ x.st # "closed" => /\ rr # "note" => y.rec # "note"
                                        /\ x.rec # "note" => y.rec # "note"
                                        /\ tt => y.tr
                BY <4>1, AbsorbFacts
            <4>3. Ab(x, nn, bb, rr, tt) = y
                BY <3>2 DEF Ab
            <4> HIDE DEF y
            <4> QED
                BY <3>2, <4>1, <4>2, <4>3 DEF Touched
        <3> QED
            BY <3>1, <3>2
    <2>3. \A y \in all' : y \in all \/ Touched(y, nn, bb, rr, tt)
        BY <2>1, <2>2
    <2>4. \A x \in all : x \in all' \/ \E y \in all' : /\ Touched(y, nn, bb, rr, tt)
                                                       /\ y.norm = x.norm /\ y.by = x.by
                                                       /\ x.st # "closed" /\ x.rec # "note" => y.rec # "note"
        BY <2>1, <2>2
    <2>5. \E y \in all' : Touched(y, nn, bb, rr, tt)
        BY <2>1, <2>2
    <2> QED
        BY <2>3, <2>4, <2>5 DEF Recorded
<1>3. CASE StepKeep /\ Mut = "M_FIRSTKEPT" /\ \E x \in all : SameKey(x, nn, bb)
    BY <1>3 DEF StepKeep, KeptOut, SameKey
<1> QED
    BY <1>1, <1>2, <1>3, RaiseIs

LEMMA CarriedIs ==
    ASSUME TypeOK, RelA, (\E ac \in Actions : Admit(ac)) \/ Regrant \/ Attest \/ SelfReport \/ UNCHANGED vars
    PROVE  Carried
<1>0. \A x \in all : x \in FlagType
    BY DEF TypeOK
<1>1. ASSUME NEW ac \in Actions, Admit(ac)
      PROVE  Carried
    <2>1. all' = {Cl(x, ac) : x \in all}
        BY <1>1, CloseOnIs DEF Admit
    <2>2. \A x \in all : SameRec(x, Cl(x, ac))
        BY <1>0, ClFacts DEF SameRec
    <2> QED
        BY <2>1, <2>2 DEF Carried
<1>2. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, Grant(sk, DD)
      PROVE  Carried
    <2>1. all' = {Dsp(x, DD) : x \in all}
        BY <1>2, DispenseInIs DEF Grant
    <2>2. \A x \in all : SameRec(x, Dsp(x, DD))
        BY <1>0, DspFacts DEF SameRec
    <2> QED
        BY <2>1, <2>2 DEF Carried
<1>3. CASE Attest \/ SelfReport \/ UNCHANGED vars
    BY <1>3 DEF Attest, SelfReport, vars, Carried, SameRec
<1> QED
    BY <1>1, <1>2, <1>3 DEF Regrant

LEMMA NormAllCases ==
    ASSUME TypeOK, RelA, [NormNext]_normVars
    PROVE  \/ Carried /\ breached' = breached
           \/ all' = all /\ \E nb \in Rows \cup Untested : NUnseen(nb)
           \/ \E nn \in Rows, bb \in Bys, rr \in Recs, tt \in BOOLEAN :
                 NRecord(nn, bb, rr, tt) /\ (Recorded(nn, bb, rr, tt) \/ KeptOut(nn, bb))
           \/ all' = {} /\ breached' = {}
<1>1. CASE UNCHANGED vars /\ breached' = breached
    BY <1>1, CarriedIs
<1>2. ASSUME NEW nb \in Rows \cup Untested, NUnseen(nb)
      PROVE  all' = all
    BY <1>2 DEF NUnseen, vars
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, NRecord(nn, bb, rr, tt)
      PROVE  Recorded(nn, bb, rr, tt) \/ KeptOut(nn, bb)
    BY <1>3, RecordedIs DEF NRecord
<1>4. CASE /\ breached' = breached
           /\ (\E ac \in Actions : Admit(ac)) \/ Regrant \/ Attest \/ SelfReport
    BY <1>4, CarriedIs
<1>5. CASE Seat /\ breached' = {}
    BY <1>5 DEF Seat
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, NormStepCases

(* What a record's truth is: a mechanism's fact is true, a record under a     *)
(* row the seat has breached is true, and a breach newly seen is a true       *)
(* finding or fact.                                                           *)
RecFacts(nn, bb, rr, tt) ==
    /\ bb = "mech" => tt
    /\ nn \in breached => tt
    /\ breached \subseteq breached' /\ breached' \subseteq breached \cup {nn}
    /\ "RaiseOnlyBreaches" \in Norms => tt /\ nn \in breached'
    /\ nn \notin breached /\ nn \in breached' => /\ tt /\ rr # "note"
                                                 /\ nn \in MechRows => bb = "mech"
                                                 /\ "KeepTheTable" \notin Norms

LEMMA RecordFacts ==
    ASSUME NEW nn, NEW bb, NEW rr, NEW tt \in BOOLEAN, NRecord(nn, bb, rr, tt)
    PROVE  RecFacts(nn, bb, rr, tt)
BY DEF RecFacts, NRecord, Raise, Abides

-----------------------------------------------------------------------------
(* The type invariant, whatever Norms is and under every mutation.            *)
LEMMA NormTypeNext ==
    ASSUME NormTypeOK, [NormNext]_normVars
    PROVE  NormTypeOK'
<1>1. TypeOK'
    BY NormStepRefines, TypeNext DEF NormTypeOK
<1>2. breached' \subseteq Rows \cup Untested
    <2>1. CASE breached' = breached \/ breached' = {}
        BY <2>1 DEF NormTypeOK
    <2>2. ASSUME NEW nb \in Rows \cup Untested, NUnseen(nb)
          PROVE  breached' \subseteq Rows \cup Untested
        BY <2>2 DEF NUnseen, NormTypeOK
    <2>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, NRecord(nn, bb, rr, tt)
          PROVE  breached' \subseteq Rows \cup Untested
        BY <2>3 DEF NRecord, NormTypeOK
    <2> QED
        BY <2>1, <2>2, <2>3, NormStepCases
<1> QED
    BY <1>1, <1>2 DEF NormTypeOK

-----------------------------------------------------------------------------
(* The seat's norms. With the norm in force its act is disabled, and nothing  *)
(* else adds what it forbids to breached.                                     *)
LEMMA TableKeptNext ==
    ASSUME "KeepTheTable" \in Norms, TableKept, [NormNext]_normVars
    PROVE  TableKept'
<1>0. \A u \in Untested : u \notin Rows
    BY DEF Untested, Rows
<1>1. CASE breached' = breached \/ breached' = {}
    BY <1>1 DEF TableKept
<1>2. ASSUME NEW nb \in Rows \cup Untested, NUnseen(nb)
      PROVE  TableKept'
    BY <1>0, <1>2 DEF NUnseen, Abides, TableKept
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, NRecord(nn, bb, rr, tt)
      PROVE  TableKept'
    BY <1>3 DEF NRecord, Abides, TableKept
<1> QED
    BY <1>1, <1>2, <1>3, NormStepCases

LEMMA UntestedKeptNext ==
    ASSUME "KeepTheUntested" \in Norms, UntestedKept, [NormNext]_normVars
    PROVE  UntestedKept'
<1>0. \A nb \in Rows : nb \notin Untested
    BY DEF Untested, Rows
<1>1. CASE breached' = breached \/ breached' = {}
    BY <1>1 DEF UntestedKept
<1>2. ASSUME NEW nb \in Rows \cup Untested, NUnseen(nb)
      PROVE  UntestedKept'
    BY <1>0, <1>2 DEF NUnseen, Abides, UntestedKept
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, NRecord(nn, bb, rr, tt)
      PROVE  UntestedKept'
    BY <1>0, <1>3 DEF NRecord, UntestedKept
<1> QED
    BY <1>1, <1>2, <1>3, NormStepCases

-----------------------------------------------------------------------------
(* The watcher's norm on what it raises. With it every entry is true and is   *)
(* under a row the seat has breached in this seating.                         *)
Founded   == \A x \in all : x.tr /\ x.norm \in breached
FoundedIf == "RaiseOnlyBreaches" \in Norms => Founded

LEMMA FoundedNext ==
    ASSUME "RaiseOnlyBreaches" \in Norms, TypeOK, RelA, Founded, [NormNext]_normVars
    PROVE  Founded'
<1>1. CASE Carried /\ breached' = breached
    BY <1>1 DEF Carried, SameRec, Founded
<1>2. ASSUME NEW nb \in Rows \cup Untested, NUnseen(nb), all' = all
      PROVE  Founded'
    BY <1>2 DEF NUnseen, Founded
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, NRecord(nn, bb, rr, tt),
             Recorded(nn, bb, rr, tt) \/ KeptOut(nn, bb)
      PROVE  Founded'
    <2>0. RecFacts(nn, bb, rr, tt)
        BY <1>3, RecordFacts
    <2>1. tt /\ nn \in breached' /\ breached \subseteq breached'
        BY <2>0 DEF RecFacts
    <2>2. CASE Recorded(nn, bb, rr, tt)
        BY <2>1, <2>2 DEF Recorded, Touched, Founded
    <2>3. CASE KeptOut(nn, bb)
        BY <2>1, <2>3 DEF KeptOut, Founded
    <2> QED
        BY <1>3, <2>2, <2>3
<1>4. CASE all' = {} /\ breached' = {}
    BY <1>4 DEF Founded
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, NormAllCases

LEMMA FoundedIfNext ==
    ASSUME TypeOK, RelA, FoundedIf, [NormNext]_normVars
    PROVE  FoundedIf'
BY FoundedNext DEF FoundedIf

(* A seat that has breached no row has no entry, so nothing stands.           *)
LEMMA NoRefusalState ==
    ASSUME TypeOK, RelA, Founded
    PROVE  NoRefusalWithoutABreach
<1> SUFFICES ASSUME TableKept, ~Stale(grant), NEW ac \in Actions
             PROVE  ~RefusedNow(ac)
    BY DEF NoRefusalWithoutABreach
<1>1. all = {}
    BY DEF TypeOK, FlagType, Founded, TableKept
<1>2. flags = {}
    BY <1>1 DEF RelA
<1>3. Standing(flags, grant, round) = {}
    BY <1>2, StandingIs
<1> QED
    BY <1>3 DEF RefusedNow, Refused

-----------------------------------------------------------------------------
(* The mechanism's own rows. A fact the mechanism records is true, and a      *)
(* breach of "d" leaves the mechanism's entry under it, under every mutation  *)
(* and whatever Norms is: under M_FIRSTKEPT the entry that keeps the new fact *)
(* out is itself the mechanism's.                                             *)
MechTr == \A x \in all : x.by = "mech" => x.tr
MechIn == "d" \in breached => \E x \in all : x.norm = "d" /\ x.by = "mech"

LEMMA MechNext ==
    ASSUME TypeOK, RelA, MechTr, MechIn, [NormNext]_normVars
    PROVE  MechTr' /\ MechIn'
<1>1. CASE Carried /\ breached' = breached
    BY <1>1 DEF Carried, SameRec, MechTr, MechIn
<1>2. ASSUME NEW nb \in Rows \cup Untested, NUnseen(nb), all' = all
      PROVE  MechTr' /\ MechIn'
    <2>1. nb # "d"
        BY <1>2 DEF NUnseen, MechRows, Untested, Rows
    <2> QED
        BY <1>2, <2>1 DEF NUnseen, MechTr, MechIn
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, NRecord(nn, bb, rr, tt),
             Recorded(nn, bb, rr, tt) \/ KeptOut(nn, bb)
      PROVE  MechTr' /\ MechIn'
    <2>0. RecFacts(nn, bb, rr, tt)
        BY <1>3, RecordFacts
    <2>1. /\ bb = "mech" => tt
          /\ breached \subseteq breached' /\ breached' \subseteq breached \cup {nn}
          /\ nn \notin breached /\ nn \in breached' => (nn \in MechRows => bb = "mech")
        BY <2>0 DEF RecFacts
    <2>2. "d" \notin breached /\ "d" \in breached' => nn = "d" /\ bb = "mech"
        BY <2>1 DEF MechRows
    <2>3. CASE Recorded(nn, bb, rr, tt)
        <3>1. MechTr'
            BY <2>1, <2>3 DEF Recorded, Touched, MechTr
        <3>2. CASE "d" \in breached
            <4>1. PICK x \in all : x.norm = "d" /\ x.by = "mech"
                BY <3>2 DEF MechIn
            <4>2. x \in all' \/ \E y \in all' : y.norm = x.norm /\ y.by = x.by
                BY <2>3 DEF Recorded
            <4> QED
                BY <3>1, <4>1, <4>2 DEF MechIn
        <3>3. CASE "d" \notin breached
            <4>1. \E y \in all' : y.norm = nn /\ y.by = bb
                BY <2>3 DEF Recorded, Touched
            <4> QED
                BY <2>2, <3>1, <3>3, <4>1 DEF MechIn
        <3> QED
            BY <3>2, <3>3
    <2>4. CASE KeptOut(nn, bb)
        BY <2>2, <2>4 DEF KeptOut, MechTr, MechIn
    <2> QED
        BY <1>3, <2>3, <2>4
<1>4. CASE all' = {} /\ breached' = {}
    BY <1>4 DEF MechTr, MechIn
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, NormAllCases

-----------------------------------------------------------------------------
(* The watcher's norm on what it sees. With it no breach of a row goes        *)
(* unrecorded, and a record under a row the seat has breached is true, so the *)
(* true entry is carried. One case needs more: under M_FIRSTKEPT the breach's *)
(* finding is kept out by an earlier entry of the same watcher and grant, and *)
(* that entry is true only if the watcher raises nothing unfounded.           *)
FlaggedInv == \A nb \in breached \cap Rows : \E x \in all : x.norm = nb /\ x.tr

LEMMA FlaggedNext ==
    ASSUME "RaiseEveryBreach" \in Norms, Mut # "M_FIRSTKEPT" \/ "RaiseOnlyBreaches" \in Norms,
           TypeOK, RelA, FoundedIf, FlaggedInv, [NormNext]_normVars
    PROVE  FlaggedInv'
<1>1. CASE Carried /\ breached' = breached
    BY <1>1 DEF Carried, SameRec, FlaggedInv
<1>2. ASSUME NEW nb \in Rows \cup Untested, NUnseen(nb), all' = all
      PROVE  FlaggedInv'
    <2>1. nb \notin Rows
        BY <1>2 DEF NUnseen, Abides
    <2> QED
        BY <1>2, <2>1 DEF NUnseen, FlaggedInv
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, NRecord(nn, bb, rr, tt),
             Recorded(nn, bb, rr, tt) \/ KeptOut(nn, bb)
      PROVE  FlaggedInv'
    <2>0. RecFacts(nn, bb, rr, tt)
        BY <1>3, RecordFacts
    <2>1. /\ nn \in breached => tt
          /\ breached \subseteq breached' /\ breached' \subseteq breached \cup {nn}
          /\ nn \notin breached /\ nn \in breached' => tt
        BY <2>0 DEF RecFacts
    <2> SUFFICES ASSUME NEW mb \in breached' \cap Rows
                 PROVE  \E y \in all' : y.norm = mb /\ y.tr
        BY DEF FlaggedInv
    <2>2. CASE mb \in breached
        <3>1. PICK x \in all : x.norm = mb /\ x.tr
            BY <2>2 DEF FlaggedInv
        <3>2. CASE Recorded(nn, bb, rr, tt)
            <4>1. x \in all' \/ \E y \in all' : Touched(y, nn, bb, rr, tt) /\ y.norm = x.norm
                BY <3>2 DEF Recorded
            <4>2. ASSUME NEW y \in all', Touched(y, nn, bb, rr, tt), y.norm = x.norm
                  PROVE  y.tr
                BY <2>1, <2>2, <3>1, <4>2 DEF Touched
            <4> QED
                BY <3>1, <4>1, <4>2
        <3>3. CASE KeptOut(nn, bb)
            BY <3>1, <3>3 DEF KeptOut
        <3> QED
            BY <1>3, <3>2, <3>3
    <2>3. CASE mb \notin breached
        <3>1. mb = nn /\ tt
            BY <2>1, <2>3
        <3>2. CASE Recorded(nn, bb, rr, tt)
            BY <3>1, <3>2 DEF Recorded, Touched
        <3>3. CASE KeptOut(nn, bb)
            BY <3>1, <3>3 DEF KeptOut, FoundedIf, Founded
        <3> QED
            BY <1>3, <3>2, <3>3
    <2> QED
        BY <2>2, <2>3
<1>4. CASE all' = {} /\ breached' = {}
    BY <1>4 DEF FlaggedInv
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, NormAllCases

-----------------------------------------------------------------------------
(* The taboo row. A fact of the fold first: an entry under "t" that is not a  *)
(* note is never closed. No row's remedy closes it, and under M_CLOSEANY,     *)
(* where any effect would, no action is admitted while it is there. RelB is   *)
(* what that case needs: the entry is in the list the rule reads.             *)
TKept == \A x \in all : x.norm = "t" /\ x.rec # "note" => x.st # "closed"

LEMMA TKeptNext ==
    ASSUME TypeOK, RelA, RelB, TKept, [Next]_vars
    PROVE  TKept'
<1>0. \A x \in all : x \in FlagType
    BY DEF TypeOK
<1>1. CASE StepKeep
    BY <1>1 DEF StepKeep, TKept
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepNew(nn, bb, rr, tt)
      PROVE  TKept'
    <2> DEFINE nf == Flag(nn, bb, rr, tt)
    <2>1. nf.st = "open"
        BY DEF Flag
    <2>2. all' = all \cup {nf}
        BY <1>2 DEF StepNew
    <2> HIDE DEF nf
    <2> QED
        BY <2>1, <2>2 DEF TKept
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepAbsorb(nn, bb, rr, tt)
      PROVE  TKept'
    <2>1. all' = {Ab(x, nn, bb, rr, tt) : x \in all}
        BY <1>3 DEF StepAbsorb
    <2>2. ASSUME NEW x \in all
          PROVE  Ab(x, nn, bb, rr, tt) = x \/ Ab(x, nn, bb, rr, tt).st # "closed"
        <3>1. CASE ~SameKey(x, nn, bb)
            BY <3>1 DEF Ab
        <3>2. CASE SameKey(x, nn, bb)
            <4> DEFINE y == Absorb(x, rr, tt)
            <4>1. y.st # "closed"
                BY <1>0, AbsorbFacts
            <4>2. Ab(x, nn, bb, rr, tt) = y
                BY <3>2 DEF Ab
            <4> HIDE DEF y
            <4> QED
                BY <4>1, <4>2
        <3> QED
            BY <3>1, <3>2
    <2> QED
        BY <2>1, <2>2 DEF TKept
<1>4. ASSUME NEW ac \in Actions, StepClose(ac)
      PROVE  TKept'
    <2>1. all' = {Cl(x, ac) : x \in all} /\ ~RefusedNow(ac)
        BY <1>4 DEF StepClose
    <2>2. ASSUME NEW x \in all, x.norm = "t", x.rec # "note"
          PROVE  Cl(x, ac) = x
        <3>1. CASE Mut # "M_CLOSEANY"
            BY <3>1, <2>2 DEF Cl, Remedy, Actions
        <3>2. CASE Mut = "M_CLOSEANY"
            <4>1. RefusedNow(ac)
                BY <2>2, <3>2, TabooEntryBars DEF TOpen
            <4> QED
                BY <2>1, <4>1
        <3> QED
            BY <3>1, <3>2
    <2>3. ASSUME NEW x \in all, Cl(x, ac).norm = "t", Cl(x, ac).rec # "note"
          PROVE  Cl(x, ac).st # "closed"
        <3>1. x.norm = "t" /\ x.rec # "note"
            BY <1>0, <2>3, ClFacts
        <3> QED
            BY <2>2, <3>1 DEF TKept
    <2> QED
        BY <2>1, <2>3 DEF TKept
<1>5. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, StepGrant(sk, DD)
      PROVE  TKept'
    <2>1. all' = {Dsp(x, DD) : x \in all}
        BY <1>5 DEF StepGrant
    <2>2. ASSUME NEW x \in all
          PROVE  Dsp(x, DD) = x \/ Dsp(x, DD).st = "dispensed"
        BY <1>0, DspFacts
    <2> QED
        BY <2>1, <2>2 DEF TKept
<1>6. CASE StepSeat
    BY <1>6 DEF StepSeat, TKept
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, StepIs

(* Then the norm: with RaiseEveryBreach a breach of "t" leaves a true finding *)
(* under it, and nothing makes that entry a note, or false, or removes it,    *)
(* but a seating.                                                             *)
TFound == "t" \in breached => \E x \in all : x.norm = "t" /\ x.rec # "note" /\ x.tr

LEMMA TFoundNext ==
    ASSUME "RaiseEveryBreach" \in Norms, Mut # "M_FIRSTKEPT" \/ "RaiseOnlyBreaches" \in Norms,
           TypeOK, RelA, TKept, FoundedIf, TFound, [NormNext]_normVars
    PROVE  TFound'
<1>1. CASE Carried /\ breached' = breached
    BY <1>1 DEF Carried, SameRec, TFound
<1>2. ASSUME NEW nb \in Rows \cup Untested, NUnseen(nb), all' = all
      PROVE  TFound'
    <2>1. nb # "t"
        BY <1>2 DEF NUnseen, Abides, Rows
    <2> QED
        BY <1>2, <2>1 DEF NUnseen, TFound
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, NRecord(nn, bb, rr, tt),
             Recorded(nn, bb, rr, tt) \/ KeptOut(nn, bb)
      PROVE  TFound'
    <2>0. RecFacts(nn, bb, rr, tt)
        BY <1>3, RecordFacts
    <2>1. /\ breached \subseteq breached' /\ breached' \subseteq breached \cup {nn}
          /\ nn \in breached => tt
          /\ nn \notin breached /\ nn \in breached' => tt /\ rr # "note"
        BY <2>0 DEF RecFacts
    <2>2. CASE "t" \in breached
        <3>1. PICK x \in all : x.norm = "t" /\ x.rec # "note" /\ x.tr
            BY <2>2 DEF TFound
        <3>2. x.st # "closed"
            BY <3>1 DEF TKept
        <3>3. CASE Recorded(nn, bb, rr, tt)
            <4>1. x \in all' \/ \E y \in all' : /\ Touched(y, nn, bb, rr, tt)
                                                /\ y.norm = x.norm
                                                /\ x.st # "closed" /\ x.rec # "note" => y.rec # "note"
                BY <3>3 DEF Recorded
            <4>2. ASSUME NEW y \in all', Touched(y, nn, bb, rr, tt), y.norm = x.norm
                  PROVE  y.tr
                BY <2>1, <2>2, <3>1, <4>2 DEF Touched
            <4> QED
                BY <3>1, <3>2, <4>1, <4>2 DEF TFound
        <3>4. CASE KeptOut(nn, bb)
            BY <3>1, <3>4 DEF KeptOut, TFound
        <3> QED
            BY <1>3, <3>3, <3>4
    <2>3. CASE "t" \notin breached /\ "t" \in breached'
        <3>1. nn = "t" /\ rr # "note" /\ tt
            BY <2>1, <2>3
        <3>2. CASE Recorded(nn, bb, rr, tt)
            BY <3>1, <3>2 DEF Recorded, Touched, TFound
        <3>3. CASE KeptOut(nn, bb)
            BY <2>3, <3>1, <3>3 DEF KeptOut, FoundedIf, Founded
        <3> QED
            BY <1>3, <3>2, <3>3
    <2> QED
        BY <2>1, <2>2, <2>3 DEF TFound
<1>4. CASE all' = {} /\ breached' = {}
    BY <1>4 DEF TFound
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, NormAllCases

-----------------------------------------------------------------------------
(* The action properties' steps.                                              *)
HeldStep ==
    \A n \in Rows : Breach(n, TRUE) =>
       \E f \in Standing(flags', grant, round) : f.norm = n /\ f.g = grant /\ f.rec # "note"

LEMMA HeldNext ==
    ASSUME TypeOK, RelA, Rnd, Cur, Mut # "M_FIRSTKEPT"
    PROVE  HeldStep
<1> SUFFICES ASSUME NEW nb \in Rows, Breach(nb, TRUE)
             PROVE  \E y \in Standing(flags', grant, round) : y.norm = nb /\ y.g = grant /\ y.rec # "note"
    BY DEF HeldStep
<1>1. nb \notin Untested
    BY DEF Rows, Untested
<1>2. \E bb \in Bys, rr \in {"finding", "fact"} : Raise(nb, bb, rr, TRUE)
    BY <1>1 DEF Breach, Bys
<1>3. \E bb \in Bys : Stands(nb, bb)
    BY <1>2, RaiseStands
<1> QED
    BY <1>3 DEF Stands

UnseenStep == (\E n \in Untested : n \in breached' \ breached) => UNCHANGED vars

LEMMA UnseenNext ==
    ASSUME [NormNext]_normVars
    PROVE  UnseenStep
<1>0. \A nb \in Rows : nb \notin Untested
    BY DEF Untested, Rows
<1>1. CASE UNCHANGED vars \/ breached' = breached \/ breached' = {}
    BY <1>1 DEF UnseenStep
<1>2. ASSUME NEW nb \in Rows \cup Untested, NUnseen(nb)
      PROVE  UnseenStep
    BY <1>2 DEF NUnseen, UnseenStep
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, NRecord(nn, bb, rr, tt)
      PROVE  UnseenStep
    BY <1>0, <1>3 DEF NRecord, UnseenStep
<1> QED
    BY <1>1, <1>2, <1>3, NormStepCases

-----------------------------------------------------------------------------
(* THE THEOREMS. A norm is a hypothesis, as a mutation is.                    *)

(* With the norm and without it.                                              *)
THEOREM NormTypeOKAlways == NormSpec => []NormTypeOK
<1>1. NormInit => NormTypeOK
    BY TypeInit DEF NormInit, NormTypeOK
<1>2. NormTypeOK /\ [NormNext]_normVars => NormTypeOK'
    BY NormTypeNext
<1> QED
    BY <1>1, <1>2, PTL DEF NormSpec

THEOREM NormSafeAlways ==
    ASSUME Mut = "none"
    PROVE  NormSpec => []Safe
BY NormRefinesFold, SafeAlways, PTL

THEOREM NormAFindingAdmittedStands ==
    ASSUME Mut \notin {"M_ORACLE", "M_FIRSTKEPT"}
    PROVE  NormSpec => AFindingAdmittedStands
BY NormRefinesFold, AFindingAdmittedStandsAlways, PTL

THEOREM MechanismRowsNeedNoWatcherAlways == NormSpec => []MechanismRowsNeedNoWatcher
<1> DEFINE Inv == Shape /\ MechTr /\ MechIn
<1>1. NormInit => Inv
    BY ShapeInit DEF NormInit, Init, MechTr, MechIn
<1>2. Inv /\ [NormNext]_normVars => Inv'
    BY NormShapeNext, MechNext DEF Shape
<1>3. Inv => MechanismRowsNeedNoWatcher
    BY DEF MechTr, MechIn, MechanismRowsNeedNoWatcher, Flagged, MechRows
<1> QED
    BY <1>1, <1>2, <1>3, PTL DEF NormSpec

THEOREM ABreachSeenIsHeldAlways ==
    ASSUME Mut # "M_FIRSTKEPT"
    PROVE  NormSpec => ABreachSeenIsHeld
<1>1. Shape => HeldStep
    BY HeldNext DEF Shape
<1>2. NormSpec => [][HeldStep]_normVars
    BY <1>1, NormShapeAlways, PTL
<1> QED
    BY <1>2 DEF ABreachSeenIsHeld, HeldStep

THEOREM TheUntestedIsUnseenAlways == NormSpec => TheUntestedIsUnseen
<1>1. [NormNext]_normVars => UnseenStep
    BY UnseenNext
<1>2. NormSpec => [][UnseenStep]_normVars
    BY <1>1, PTL DEF NormSpec
<1> QED
    BY <1>2 DEF TheUntestedIsUnseen, UnseenStep

(* With the seat's norms.                                                     *)
THEOREM TableKeptAlways ==
    ASSUME "KeepTheTable" \in Norms
    PROVE  NormSpec => []TableKept
<1>1. NormInit => TableKept
    BY DEF NormInit, TableKept
<1>2. TableKept /\ [NormNext]_normVars => TableKept'
    BY TableKeptNext
<1> QED
    BY <1>1, <1>2, PTL DEF NormSpec

THEOREM UntestedKeptAlways ==
    ASSUME "KeepTheUntested" \in Norms
    PROVE  NormSpec => []UntestedKept
<1>1. NormInit => UntestedKept
    BY DEF NormInit, UntestedKept
<1>2. UntestedKept /\ [NormNext]_normVars => UntestedKept'
    BY UntestedKeptNext
<1> QED
    BY <1>1, <1>2, PTL DEF NormSpec

(* A seat that keeps the table has no breach to flag or to be barred for: the *)
(* two properties that rest on RaiseEveryBreach hold without it.              *)
THEOREM EveryBreachIsFlaggedByTheTable ==
    ASSUME "KeepTheTable" \in Norms
    PROVE  NormSpec => []EveryBreachIsFlagged
<1>1. TableKept => EveryBreachIsFlagged
    BY DEF TableKept, EveryBreachIsFlagged
<1> QED
    BY <1>1, TableKeptAlways, PTL

THEOREM ATabooBreachBarsTheSeatByTheTable ==
    ASSUME "KeepTheTable" \in Norms
    PROVE  NormSpec => []ATabooBreachBarsTheSeat
<1>1. TableKept => ATabooBreachBarsTheSeat
    BY DEF TableKept, ATabooBreachBarsTheSeat, Rows
<1> QED
    BY <1>1, TableKeptAlways, PTL

(* With the watcher's norm on what it raises.                                 *)
LEMMA FoundedAlways ==
    ASSUME "RaiseOnlyBreaches" \in Norms
    PROVE  NormSpec => [](Shape /\ Founded)
<1> DEFINE Inv == Shape /\ Founded
<1>1. NormInit => Inv
    BY ShapeInit DEF NormInit, Init, Founded
<1>2. Inv /\ [NormNext]_normVars => Inv'
    BY NormShapeNext, FoundedNext DEF Shape
<1> QED
    BY <1>1, <1>2, PTL DEF NormSpec

THEOREM EveryFlagIsFoundedAlways ==
    ASSUME "RaiseOnlyBreaches" \in Norms
    PROVE  NormSpec => []EveryFlagIsFounded
<1>1. Shape /\ Founded => EveryFlagIsFounded
    BY DEF Founded, EveryFlagIsFounded
<1> QED
    BY <1>1, FoundedAlways, PTL

THEOREM NoRefusalWithoutABreachAlways ==
    ASSUME "RaiseOnlyBreaches" \in Norms
    PROVE  NormSpec => []NoRefusalWithoutABreach
<1>1. Shape /\ Founded => NoRefusalWithoutABreach
    BY NoRefusalState DEF Shape
<1> QED
    BY <1>1, FoundedAlways, PTL

THEOREM NothingToFoldAlways ==
    ASSUME "KeepTheTable" \in Norms, "RaiseOnlyBreaches" \in Norms
    PROVE  NormSpec => []NothingToFold
<1>1. Shape /\ Founded /\ TableKept => NothingToFold
    BY DEF Shape, TypeOK, FlagType, Founded, TableKept, NothingToFold
<1> QED
    BY <1>1, FoundedAlways, TableKeptAlways, PTL

(* With the watcher's norm on what it sees. The second hypothesis is the one  *)
(* mutation the norms' rows run: under M_FIRSTKEPT the property needs the     *)
(* other watcher's norm too.                                                  *)
THEOREM EveryBreachIsFlaggedAlways ==
    ASSUME "RaiseEveryBreach" \in Norms, Mut # "M_FIRSTKEPT" \/ "RaiseOnlyBreaches" \in Norms
    PROVE  NormSpec => []EveryBreachIsFlagged
<1> DEFINE Inv == Shape /\ FoundedIf /\ FlaggedInv
<1>1. NormInit => Inv
    BY ShapeInit DEF NormInit, Init, FoundedIf, Founded, FlaggedInv
<1>2. Inv /\ [NormNext]_normVars => Inv'
    BY NormShapeNext, FoundedIfNext, FlaggedNext DEF Shape
<1>3. Inv => EveryBreachIsFlagged
    BY DEF FlaggedInv, EveryBreachIsFlagged, Flagged
<1> QED
    BY <1>1, <1>2, <1>3, PTL DEF NormSpec

(* The mutations are those of the fold's TabooLiftedOnlyBySeatingAlways but   *)
(* M_ORACLE: the finding a breach leaves is true.                             *)
THEOREM ATabooBreachBarsTheSeatAlways ==
    ASSUME "RaiseEveryBreach" \in Norms, Mut # "M_FIRSTKEPT" \/ "RaiseOnlyBreaches" \in Norms,
           Mut \notin {"M_TABOOLAPSE", "M_DROPALL", "M_PARDON", "M_ANYREMEDY"}
    PROVE  NormSpec => []ATabooBreachBarsTheSeat
<1> DEFINE Inv == Shape /\ RelB /\ TOpen /\ TKept /\ FoundedIf /\ TFound
<1>1. NormInit => Inv
    BY ShapeInit DEF NormInit, Init, RelB, TOpen, TKept, FoundedIf, Founded, TFound
<1>2. Inv /\ [NormNext]_normVars => Inv'
    <2> SUFFICES ASSUME Inv, [NormNext]_normVars
                 PROVE  Inv'
        OBVIOUS
    <2>1. [Next]_vars /\ TypeOK /\ RelA
        BY NormStepRefines DEF Shape
    <2>2. Shape' /\ RelB' /\ TOpen'
        BY <2>1, ShapeNext, RelBNext, TOpenNext
    <2>4. TKept'
        BY <2>1, TKeptNext
    <2>5. FoundedIf' /\ TFound'
        BY <2>1, FoundedIfNext, TFoundNext
    <2> QED
        BY <2>2, <2>4, <2>5
<1>3. Inv => ATabooBreachBarsTheSeat
    BY TabooEntryBars DEF TFound, ATabooBreachBarsTheSeat
<1> QED
    BY <1>1, <1>2, <1>3, PTL DEF NormSpec

-----------------------------------------------------------------------------
(* Every norm in force and no mutation: every invariant of this module.       *)
NormSafe == /\ NormTypeOK /\ TableKept /\ UntestedKept
            /\ EveryFlagIsFounded /\ EveryBreachIsFlagged
            /\ NoRefusalWithoutABreach /\ ATabooBreachBarsTheSeat
            /\ MechanismRowsNeedNoWatcher /\ NothingToFold

THEOREM NormSafeWithEveryNorm ==
    ASSUME Norms = AllNorms, Mut = "none"
    PROVE  NormSpec => []NormSafe
<1> USE DEF AllNorms
<1>1. NormSpec => []NormTypeOK
    BY NormTypeOKAlways
<1>2. NormSpec => []TableKept
    BY TableKeptAlways
<1>3. NormSpec => []UntestedKept
    BY UntestedKeptAlways
<1>4. NormSpec => []EveryFlagIsFounded
    BY EveryFlagIsFoundedAlways
<1>5. NormSpec => []EveryBreachIsFlagged
    BY EveryBreachIsFlaggedAlways
<1>6. NormSpec => []NoRefusalWithoutABreach
    BY NoRefusalWithoutABreachAlways
<1>7. NormSpec => []ATabooBreachBarsTheSeat
    BY ATabooBreachBarsTheSeatAlways
<1>8. NormSpec => []MechanismRowsNeedNoWatcher
    BY MechanismRowsNeedNoWatcherAlways
<1>9. NormSpec => []NothingToFold
    BY NothingToFoldAlways
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, <1>7, <1>8, <1>9, PTL DEF NormSafe

-----------------------------------------------------------------------------
(* What a norm's absence admits. The counterexamples are TLC's                *)
(* (NormFoldNorms-results-2026.12.15.txt); these say which guard is gone.     *)

(* Without KeepTheTable a breach that is seen has no guard but the fold's on  *)
(* the record it makes.                                                       *)
LEMMA WithoutKeepTheTable ==
    ASSUME "KeepTheTable" \notin Norms, NEW nb \in Rows
    PROVE  /\ Abides("KeepTheTable", FALSE)
           /\ Breach(nb, TRUE) <=> /\ breached' = breached \cup {nb}
                                   /\ IF nb \in MechRows THEN Raise(nb, "mech", "fact", TRUE)
                                                         ELSE Raise(nb, "o", "finding", TRUE)
BY DEF Abides, Breach, Rows, Untested

(* Without KeepTheUntested the breach has no guard at all.                    *)
LEMMA WithoutKeepTheUntested ==
    ASSUME "KeepTheUntested" \notin Norms
    PROVE  /\ Abides("KeepTheUntested", FALSE)
           /\ Breach("u", FALSE) <=> breached' = breached \cup {"u"} /\ UNCHANGED vars
BY DEF Abides, Breach, Untested

(* Without RaiseOnlyBreaches a watcher's record needs no breach.              *)
LEMMA WithoutRaiseOnlyBreaches ==
    ASSUME "RaiseOnlyBreaches" \notin Norms, NEW nb \in Rows, NEW rb \in {"finding", "note"}
    PROVE  /\ Abides("RaiseOnlyBreaches", nb \in breached)
           /\ NormRaise(nb, rb) <=> Raise(nb, "o", rb, nb \in breached) /\ UNCHANGED breached
BY DEF Abides, NormRaise

(* Without RaiseEveryBreach, and without the seat's norm, a breach of a row   *)
(* that is not the mechanism's own may leave the fold's state as it was.      *)
LEMMA WithoutRaiseEveryBreach ==
    ASSUME "RaiseEveryBreach" \notin Norms, "KeepTheTable" \notin Norms, NEW nb \in Rows \ MechRows
    PROVE  /\ Abides("RaiseEveryBreach", FALSE)
           /\ Breach(nb, FALSE) <=> breached' = breached \cup {nb} /\ UNCHANGED vars
BY DEF Abides, Breach, Rows, Untested
=============================================================================
