---------------------------- MODULE NormFold_proof ----------------------------
(* TLAPS proofs of the fifteen invariants (TypeOK and fourteen more) and the *)
(* action property that NormFold.tla states (ADR-0086 §10 and ADR-0085 §9,   *)
(* both Proposed), for every MaxGrant >= 1 and every MaxRaise, MaxSkip and H *)
(* in Nat, at the module's own table of four rows:                           *)
(*                                                                           *)
(*   THEOREM TypeOKAlways                    (every mutation)                *)
(*   THEOREM CountedInGrantsAlways           (Mut # "M_ROUNDFIELD")          *)
(*   THEOREM LapseOnlyByTheRowAlways         (Mut # "M_TABOOLAPSE")          *)
(*   THEOREM StandingNeverDroppedAlways      (Mut \notin {"M_TABOOLAPSE",    *)
(*                                             "M_DROPALL", "M_ORACLE"})     *)
(*   THEOREM ClosedOnlyByItsRemedyAlways     (Mut # "M_CLOSEANY")            *)
(*   THEOREM DispensedOnlyWhereDispensableAlways                             *)
(*                                           (Mut \notin {"M_DISPENSEANY",   *)
(*                                             "M_PARDON"})                  *)
(*   THEOREM NoSelfAttestationAlways         (Mut # "M_SELFATTEST")          *)
(*   THEOREM OnePerLabellerAndGrantAlways    (Mut # "M_NODEDUP")             *)
(*   THEOREM StateHoldsNoClaimAlways         (Mut \notin {"M_ORACLE",        *)
(*                                             "M_NODEDUP"})                 *)
(*   THEOREM HistoryIsBoundedAlways          (Mut \notin {"M_NODROP",        *)
(*                                             "M_DROPATGRANT"})             *)
(*   THEOREM HorizonLosesNothingAlways       (Mut \notin {"M_DROPALL",       *)
(*                                             "M_SHORTH"})                  *)
(*   THEOREM EscalationCountsRaisedAlways    (Mut \notin {"M_ROUNDFIELD",    *)
(*                                             "M_STANDINGCOUNT",            *)
(*                                             "M_SHORTH"})                  *)
(*   THEOREM AFlagOnlySubtractsAlways        (Mut # "M_ANYREMEDY")           *)
(*   THEOREM RemedyStaysOpenAlways           (Mut # "M_REFUSEALL")           *)
(*   THEOREM TabooLiftedOnlyBySeatingAlways  (Mut \notin {"M_TABOOLAPSE",    *)
(*                                             "M_DROPALL", "M_PARDON",      *)
(*                                             "M_ORACLE", "M_ANYREMEDY"})   *)
(*   THEOREM AFindingAdmittedStandsAlways    (Mut \notin {"M_ORACLE",        *)
(*                                             "M_FIRSTKEPT"})               *)
(*   THEOREM SafeAlways                      (Mut = "none")                  *)
(*   THEOREM ShapeAlways                     (every mutation; see below)     *)
(*                                                                           *)
(* Each takes as hypothesis the mutations that break its property, as the    *)
(* TLC rows record them (NormFold-results-2026.12.15.txt, the module's       *)
(* Breaks), and no other. Two of those rows are at particular constants, and *)
(* the theorems are not: M_ROUNDFIELD breaks its two properties where a      *)
(* round number may skip (MaxSkip > 1), and M_SHORTH breaks its two at H =   *)
(* 0. That the properties hold under M_ROUNDFIELD with MaxSkip = 1, or under *)
(* M_SHORTH with H = 1, is TLC's and is not proved here.                     *)
(*                                                                           *)
(* ASSUMPTIONS. MaxGrant is a positive natural number: Init sets grant to 1  *)
(* and TypeOK asks that it be in 1..MaxGrant, so TypeOK is false at MaxGrant *)
(* = 0, which the module does not rule out. MaxRaise, MaxSkip and H are in   *)
(* Nat. LoadCheck is the module's own assumption on the horizon, restated    *)
(* under a name so that a proof can cite it.                                 *)
(*                                                                           *)
(* WHAT CARRIES THE PROOFS. Shape, an invariant under every mutation:        *)
(*   TypeOK, Fin  both lists are finite sets of well-typed entries;          *)
(*   RelA   the kept list is part of the history, and an entry the list has  *)
(*          lost is older than the horizon;                                  *)
(*   Rnd    an entry's round is not past the lease's, the rounds since are   *)
(*          at least the grants since, and an entry of this grant is of      *)
(*          this round;                                                      *)
(*   Cur    a dispensed entry is of an earlier grant.                        *)
(* Two more are invariants under the mutations they name:                    *)
(*   RelB   an entry the list has lost does not stand (Mut # "M_DROPALL");   *)
(*   TOpen  under M_HONOURANY every taboo entry is open.                     *)
(* RelA and RelB are how the horizon loses nothing: what the rule reads of   *)
(* the history is in the kept list. Rnd is how a count in grants and a count *)
(* in rounds agree where no round is skipped. StepIs says what a step does   *)
(* to the two lists (it leaves them, adds an entry, absorbs a record into an *)
(* entry, closes, dispenses and drops, or empties them), and every inductive *)
(* step goes through it. A record lands in both lists alike (RaiseIs)        *)
(* because an entry of this grant is never one the list has lost.            *)
(*                                                                           *)
(* Nine of the properties are state lemmas over these, lifted by PTL. Five   *)
(* are inductive on their own: closure, dispensation, the evidence's source, *)
(* one entry for each key, and HistoryIsBounded through its restatement HB.  *)
(*                                                                           *)
(* THE ACTION PROPERTY. AFindingAdmittedStands is [][A]_vars. Its step       *)
(* formula is named (StandsStep) so that the temporal step sees no           *)
(* quantifier: Shape => StandsStep is proved as a fact about a step, PTL     *)
(* lifts it to Spec => [][StandsStep]_vars, and the last step unfolds the    *)
(* two definitions, which are the same formula.                              *)
(*                                                                           *)
(* Two lemmas are stated wider than the theorems here need, for              *)
(* NormFoldNorms_proof.tla, where a breach that is seen is a true record:    *)
(* under M_ORACLE a record that is true still stands (RaiseStands), and one  *)
(* taboo entry that is true and not a note still refuses every action        *)
(* (TabooEntryBars).                                                         *)
(*                                                                           *)
(* A NOTE ON NAMES. Counted, and through it Escalated and Level, binds f. No *)
(* step here expands one of them at an argument that names an outer f        *)
(* (proof-certification.md §10): the lemmas bind x, y and z, and the three   *)
(* are left unexpanded wherever a property of the module binds f.            *)
(*                                                                           *)
(* NormFold.tla is cited by digest in ADR-0086 and is not edited; this       *)
(* module extends it. The mutations and the witnesses are behaviours and     *)
(* stay with TLC. The lemmas at the end (Mut...) say what each mutation      *)
(* admits.                                                                   *)
(*                                                                           *)
(* Check with:  ../tools/tlapm NormFold_proof.tla   (from spec/; see         *)
(*   proof-results.sh for the results file)                                  *)
EXTENDS NormFold, FiniteSetTheorems, TLAPS

ASSUME MaxGrantPos == MaxGrant \in Nat \ {0}
ASSUME MaxRaiseNat == MaxRaise \in Nat
ASSUME MaxSkipNat  == MaxSkip \in Nat
ASSUME HNat        == H \in Nat
ASSUME LoadCheck   == Mut = "M_SHORTH" \/ \A n \in Rows : (HasWindow(n) => H >= Window(n)) /\ (HasDecay(n) => H >= Decay(n))

Bys  == {"o", "mech"}
Recs == {"finding", "note", "fact"}

(* Standing, of one entry. *)
StandP(x, gr, rd) == /\ ~Lapsed(x, gr, rd)
                     /\ ~Lifted(x)
                     /\ Mut = "M_ORACLE" => x.tr

(* What the fold does to one entry. *)
Cl(x, ac) == IF x.st = "open" /\ (IF Mut = "M_CLOSEANY" THEN ac \in Effects ELSE Remedy(x.norm) = ac)
               THEN [x EXCEPT !.st = "closed", !.via = ac]
               ELSE x
Dsp(x, DD) == IF x \in DD THEN [x EXCEPT !.st = "dispensed"] ELSE x
Ab(x, nn, bb, rr, tt) == IF SameKey(x, nn, bb) THEN Absorb(x, rr, tt) ELSE x

-----------------------------------------------------------------------------
LEMMA HAtLeastTwo == Mut # "M_SHORTH" => H >= 2
<1>1. "m" \in Rows
    BY DEF Rows
<1> QED
    BY <1>1, LoadCheck DEF HasWindow, Window

LEMMA StandingIs ==
    ASSUME NEW FF, NEW gr, NEW rd
    PROVE  Standing(FF, gr, rd) = {x \in FF : StandP(x, gr, rd)}
BY DEF Standing, StandP

LEMMA CloseOnIs ==
    ASSUME NEW FF, NEW ac
    PROVE  CloseOn(FF, ac) = {Cl(x, ac) : x \in FF}
BY DEF CloseOn, Cl

LEMMA DispenseInIs ==
    ASSUME NEW FF, NEW DD
    PROVE  DispenseIn(FF, DD) = {Dsp(x, DD) : x \in FF}
BY DEF DispenseIn, Dsp

LEMMA AdmittedIs ==
    ASSUME NEW FF, NEW nn, NEW bb, NEW rr, NEW tt
    PROVE  \/ /\ Admitted(FF, nn, bb, rr, tt) = FF \cup {Flag(nn, bb, rr, tt)}
              /\ Mut = "M_NODEDUP" \/ ~\E x \in FF : SameKey(x, nn, bb)
           \/ /\ Admitted(FF, nn, bb, rr, tt) = FF
              /\ Mut = "M_FIRSTKEPT" /\ \E x \in FF : SameKey(x, nn, bb)
           \/ /\ Admitted(FF, nn, bb, rr, tt) = {Ab(x, nn, bb, rr, tt) : x \in FF}
              /\ Mut \notin {"M_NODEDUP", "M_FIRSTKEPT"} /\ \E x \in FF : SameKey(x, nn, bb)
BY DEF Admitted, Ab

LEMMA KeepIs ==
    ASSUME NEW FF, NEW gr, NEW rd
    PROVE  /\ Keep(FF, gr, rd) \subseteq FF
           /\ Mut = "M_NODROP" => Keep(FF, gr, rd) = FF
           /\ Mut = "M_DROPALL" => Keep(FF, gr, rd) = {x \in FF : gr - x.g <= H}
           /\ Mut \notin {"M_NODROP", "M_DROPALL"}
                => Keep(FF, gr, rd) = {x \in FF : StandP(x, gr, rd) \/ gr - x.g <= H}
BY DEF Keep, Standing, StandP

(* What each does to an entry's fields. *)
LEMMA AbsorbFacts ==
    ASSUME NEW x \in FlagType, NEW rr \in Recs, NEW tt \in BOOLEAN
    PROVE  /\ Absorb(x, rr, tt) \in FlagType
           /\ Absorb(x, rr, tt).norm = x.norm /\ Absorb(x, rr, tt).by = x.by
           /\ Absorb(x, rr, tt).g = x.g /\ Absorb(x, rr, tt).r = x.r
           /\ x.st = "closed" => /\ Absorb(x, rr, tt).st = "open" /\ Absorb(x, rr, tt).rec = rr
                                 /\ Absorb(x, rr, tt).tr = tt /\ Absorb(x, rr, tt).via = "none"
           /\ x.st # "closed" => /\ Absorb(x, rr, tt).st = x.st /\ Absorb(x, rr, tt).via = x.via
                                 /\ rr # "note" => Absorb(x, rr, tt).rec # "note"
                                 /\ x.rec # "note" => Absorb(x, rr, tt).rec # "note"
                                 /\ tt => Absorb(x, rr, tt).tr
<1>1. CASE x.st = "closed"
    <2>1. Absorb(x, rr, tt) = [x EXCEPT !.rec = rr, !.tr = tt, !.st = "open", !.via = "none"]
        BY <1>1 DEF Absorb
    <2> QED
        BY <1>1, <2>1 DEF FlagType, Recs
<1>2. CASE x.st # "closed" /\ x.rec = "note" /\ rr # "note"
    <2>1. Absorb(x, rr, tt) = [x EXCEPT !.rec = rr, !.tr = tt]
        BY <1>2 DEF Absorb
    <2> QED
        BY <1>2, <2>1 DEF FlagType, Recs
<1>3. CASE x.st # "closed" /\ ~(x.rec = "note" /\ rr # "note")
    <2>1. Absorb(x, rr, tt) = [x EXCEPT !.tr = @ \/ tt]
        BY <1>3 DEF Absorb
    <2> QED
        BY <1>3, <2>1 DEF FlagType, Recs
<1> QED
    BY <1>1, <1>2, <1>3

LEMMA ClFacts ==
    ASSUME NEW x \in FlagType, NEW ac \in Actions
    PROVE  /\ Cl(x, ac) \in FlagType
           /\ Cl(x, ac).norm = x.norm /\ Cl(x, ac).by = x.by /\ Cl(x, ac).rec = x.rec
           /\ Cl(x, ac).g = x.g /\ Cl(x, ac).r = x.r /\ Cl(x, ac).tr = x.tr
           /\ x.st # "open" => Cl(x, ac) = x
           /\ Cl(x, ac).st = x.st \/ (x.st = "open" /\ Cl(x, ac).st = "closed" /\ Cl(x, ac).via = ac)
           /\ Cl(x, ac).st = x.st => Cl(x, ac) = x
BY DEF Cl, FlagType, Actions

LEMMA DspFacts ==
    ASSUME NEW x \in FlagType, NEW DD
    PROVE  /\ Dsp(x, DD) \in FlagType
           /\ Dsp(x, DD).norm = x.norm /\ Dsp(x, DD).by = x.by /\ Dsp(x, DD).rec = x.rec
           /\ Dsp(x, DD).g = x.g /\ Dsp(x, DD).r = x.r /\ Dsp(x, DD).tr = x.tr
           /\ Dsp(x, DD).via = x.via
           /\ x \notin DD => Dsp(x, DD) = x
           /\ x \in DD => Dsp(x, DD).st = "dispensed"
BY DEF Dsp, FlagType

-----------------------------------------------------------------------------
(* The type invariant, under every mutation. *)
LEMMA TypeInit == Init => TypeOK
BY MaxGrantPos, MaxRaiseNat DEF Init, TypeOK, NoEv

LEMMA TypeNext ==
    ASSUME TypeOK, [Next]_vars
    PROVE  TypeOK'
<1> USE MaxGrantPos, MaxRaiseNat, MaxSkipNat
<1>1. CASE UNCHANGED vars
    BY <1>1 DEF vars, TypeOK
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, Raise(nn, bb, rr, tt)
      PROVE  TypeOK'
    <2>1. /\ flags' = Admitted(flags, nn, bb, rr, tt) /\ all' = Admitted(all, nn, bb, rr, tt)
          /\ raises' = raises + 1 /\ raises < MaxRaise
          /\ grant' = grant /\ round' = round /\ ev' = ev
        BY <1>2 DEF Raise
    <2>2. Flag(nn, bb, rr, tt) \in FlagType /\ Flag(nn, bb, rr, tt).g = grant
        BY DEF Flag, FlagType, TypeOK, Bys, Recs, Actions
    <2>3. ASSUME NEW FF, \A x \in FF : x \in FlagType /\ x.g <= grant
          PROVE  \A y \in Admitted(FF, nn, bb, rr, tt) : y \in FlagType /\ y.g <= grant
        <3>1. \A x \in FF : Ab(x, nn, bb, rr, tt) \in FlagType /\ Ab(x, nn, bb, rr, tt).g = x.g
            BY <2>3, AbsorbFacts DEF Ab
        <3> QED
            BY <2>2, <2>3, <3>1, AdmittedIs DEF TypeOK
    <2>4. \A y \in flags' : y \in FlagType /\ y.g <= grant
        BY <2>1, <2>3 DEF TypeOK
    <2>5. \A y \in all' : y \in FlagType /\ y.g <= grant
        BY <2>1, <2>3 DEF TypeOK
    <2> QED
        BY <2>1, <2>4, <2>5 DEF TypeOK
<1>3. ASSUME NEW ac \in Actions, Admit(ac)
      PROVE  TypeOK'
    <2>1. /\ all' = CloseOn(all, ac)
          /\ flags' \subseteq CloseOn(flags, ac)
          /\ grant' = grant /\ round' = round /\ ev' = ev /\ raises' = raises
        BY <1>3, KeepIs DEF Admit
    <2>2. ASSUME NEW FF, \A x \in FF : x \in FlagType /\ x.g <= grant
          PROVE  \A y \in CloseOn(FF, ac) : y \in FlagType /\ y.g <= grant
        BY <2>2, ClFacts, CloseOnIs
    <2>3. \A y \in flags' : y \in FlagType /\ y.g <= grant
        BY <2>1, <2>2 DEF TypeOK
    <2>4. \A y \in all' : y \in FlagType /\ y.g <= grant
        BY <2>1, <2>2 DEF TypeOK
    <2> QED
        BY <2>1, <2>3, <2>4 DEF TypeOK
<1>4. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, Grant(sk, DD)
      PROVE  TypeOK'
    <2>1. /\ all' = DispenseIn(all, DD)
          /\ flags' \subseteq DispenseIn(flags, DD)
          /\ grant' = grant + 1 /\ grant < MaxGrant /\ round' = round + sk
          /\ ev' = ev /\ raises' = raises
        BY <1>4, KeepIs DEF Grant
    <2>2. ASSUME NEW FF, \A x \in FF : x \in FlagType /\ x.g <= grant
          PROVE  \A y \in DispenseIn(FF, DD) : y \in FlagType /\ y.g <= grant
        BY <2>2, DspFacts, DispenseInIs
    <2>3. \A y \in flags' : y \in FlagType /\ y.g <= grant + 1
        BY <2>1, <2>2 DEF TypeOK, FlagType
    <2>4. \A y \in all' : y \in FlagType /\ y.g <= grant + 1
        BY <2>1, <2>2 DEF TypeOK, FlagType
    <2> QED
        BY <2>1, <2>3, <2>4 DEF TypeOK
<1>5. CASE Attest
    BY <1>5 DEF Attest, TypeOK
<1>6. CASE SelfReport
    BY <1>6 DEF SelfReport, TypeOK
<1>7. CASE Seat
    BY <1>7 DEF Seat, TypeOK, NoEv
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, <1>7 DEF Next, Regrant, Bys, Recs

-----------------------------------------------------------------------------
(* Structure that holds under every mutation.                                 *)
(*   Fin   both lists are finite.                                             *)
(*   RelA  the list a rule reads is a part of every entry there has been, and *)
(*         what it has lost is older than the horizon.                        *)
(*   Rnd   the round number has risen at least as far as the grant ordinal    *)
(*         since an entry was made, and an entry of this grant is of this     *)
(*         round.                                                             *)
(*   Cur   no entry of this grant is dispensed: a Regrant dispenses, and it   *)
(*         starts the next grant.                                             *)
Fin  == IsFiniteSet(flags) /\ IsFiniteSet(all)
RelA == /\ flags \subseteq all
        /\ \A x \in all : x \notin flags => grant - x.g > H
Rnd  == \A x \in all : /\ x.r <= round
                       /\ round - x.r >= grant - x.g
                       /\ x.g = grant => x.r = round
Cur  == \A x \in all : x.st = "dispensed" => x.g < grant
Shape == TypeOK /\ Fin /\ RelA /\ Rnd /\ Cur

(* The shapes a step has, for the two lists and the two counters.             *)
StepKeep == flags' = flags /\ all' = all /\ grant' = grant /\ round' = round
StepNew(nn, bb, rr, tt) ==
    /\ grant' = grant /\ round' = round
    /\ flags' = flags \cup {Flag(nn, bb, rr, tt)}
    /\ all' = all \cup {Flag(nn, bb, rr, tt)}
    /\ Mut = "M_NODEDUP" \/ ~\E x \in all : SameKey(x, nn, bb)
StepAbsorb(nn, bb, rr, tt) ==
    /\ grant' = grant /\ round' = round
    /\ flags' = {Ab(x, nn, bb, rr, tt) : x \in flags}
    /\ all' = {Ab(x, nn, bb, rr, tt) : x \in all}
    /\ Mut \notin {"M_NODEDUP", "M_FIRSTKEPT"}
    /\ \E x \in flags : SameKey(x, nn, bb)
StepClose(ac) ==
    /\ grant' = grant /\ round' = round
    /\ ~RefusedNow(ac)
    /\ all' = {Cl(x, ac) : x \in all}
    /\ flags' = IF Mut = "M_DROPATGRANT" THEN {Cl(x, ac) : x \in flags}
                                         ELSE Keep({Cl(x, ac) : x \in flags}, grant, round)
StepGrant(sk, DD) ==
    /\ grant' = grant + 1 /\ round' = round + sk /\ grant < MaxGrant
    /\ DD \subseteq Standing(flags, grant, round)
    /\ \A x \in DD : Mut \in {"M_DISPENSEANY", "M_PARDON"} \/ (Dispensable(x.norm) /\ Grade(x.norm) # 3)
    /\ all' = {Dsp(x, DD) : x \in all}
    /\ flags' = Keep({Dsp(x, DD) : x \in flags}, grant + 1, round + sk)
StepSeat == flags' = {} /\ all' = {} /\ grant' = 1 /\ round' = 1

(* A record admitted: a new entry in both lists, or the same entry absorbing  *)
(* it in both, or, under M_FIRSTKEPT, nothing. The two lists take the same    *)
(* branch because an entry of this grant is never one the list has lost.      *)
LEMMA RaiseIs ==
    ASSUME TypeOK, RelA, NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN,
           Raise(nn, bb, rr, tt)
    PROVE  \/ StepNew(nn, bb, rr, tt)
           \/ StepAbsorb(nn, bb, rr, tt)
           \/ StepKeep /\ Mut = "M_FIRSTKEPT" /\ \E x \in all : SameKey(x, nn, bb)
<1>1. /\ flags' = Admitted(flags, nn, bb, rr, tt) /\ all' = Admitted(all, nn, bb, rr, tt)
      /\ grant' = grant /\ round' = round
    BY DEF Raise
<1>2. ASSUME NEW y \in all, SameKey(y, nn, bb)
      PROVE  y \in flags
    <2>1. y.g = grant /\ grant - y.g = 0
        BY <1>2, MaxGrantPos DEF SameKey, TypeOK, FlagType
    <2> QED
        BY <2>1, HNat DEF RelA
<1>3. (\E x \in all : SameKey(x, nn, bb)) <=> (\E x \in flags : SameKey(x, nn, bb))
    BY <1>2 DEF RelA
<1>4. CASE Mut = "M_NODEDUP" \/ ~\E x \in all : SameKey(x, nn, bb)
    BY <1>1, <1>3, <1>4, AdmittedIs DEF StepNew
<1>5. CASE Mut = "M_FIRSTKEPT" /\ \E x \in all : SameKey(x, nn, bb)
    BY <1>1, <1>3, <1>5, AdmittedIs DEF StepKeep
<1>6. CASE Mut \notin {"M_NODEDUP", "M_FIRSTKEPT"} /\ \E x \in all : SameKey(x, nn, bb)
    BY <1>1, <1>3, <1>6, AdmittedIs DEF StepAbsorb
<1> QED
    BY <1>4, <1>5, <1>6

LEMMA StepIs ==
    ASSUME TypeOK, RelA, [Next]_vars
    PROVE  \/ StepKeep
           \/ \E nn \in Rows, bb \in Bys, rr \in Recs, tt \in BOOLEAN :
                 StepNew(nn, bb, rr, tt) \/ StepAbsorb(nn, bb, rr, tt)
           \/ \E ac \in Actions : StepClose(ac)
           \/ \E sk \in 1..MaxSkip, DD \in SUBSET flags : StepGrant(sk, DD)
           \/ StepSeat
<1>1. CASE UNCHANGED vars
    BY <1>1 DEF vars, StepKeep
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, Raise(nn, bb, rr, tt)
      PROVE  StepKeep \/ StepNew(nn, bb, rr, tt) \/ StepAbsorb(nn, bb, rr, tt)
    BY <1>2, RaiseIs
<1>3. ASSUME NEW ac \in Actions, Admit(ac)
      PROVE  StepClose(ac)
    BY <1>3, CloseOnIs DEF Admit, StepClose
<1>4. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, Grant(sk, DD)
      PROVE  StepGrant(sk, DD)
    <2>1. DispenseIn(flags, DD) = {Dsp(x, DD) : x \in flags} /\ DispenseIn(all, DD) = {Dsp(x, DD) : x \in all}
        BY DispenseInIs
    <2>2. flags' = Keep({Dsp(x, DD) : x \in flags}, grant + 1, round + sk) /\ all' = {Dsp(x, DD) : x \in all}
        BY <1>4, <2>1 DEF Grant
    <2>3. grant' = grant + 1 /\ round' = round + sk /\ grant < MaxGrant /\ DD \subseteq Standing(flags, grant, round)
        BY <1>4 DEF Grant
    <2>4. ASSUME NEW x \in DD
          PROVE  Mut \in {"M_DISPENSEANY", "M_PARDON"} \/ (Dispensable(x.norm) /\ Grade(x.norm) # 3)
        BY <1>4 DEF Grant
    <2> QED
        BY <2>2, <2>3, <2>4 DEF StepGrant
<1>5. CASE Attest \/ SelfReport
    BY <1>5 DEF Attest, SelfReport, StepKeep
<1>6. CASE Seat
    BY <1>6 DEF Seat, StepSeat
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6 DEF Next, Regrant, Bys, Recs

(* Finite. *)
LEMMA ImageFinite ==
    ASSUME NEW SS, IsFiniteSet(SS), NEW Op(_)
    PROVE  IsFiniteSet({Op(x) : x \in SS})
BY FS_Image, Isa

LEMMA SubsetFinite ==
    ASSUME NEW FF, IsFiniteSet(FF), NEW SS, SS \subseteq FF
    PROVE  IsFiniteSet(SS)
BY FS_Subset, Isa

LEMMA KeepFinite ==
    ASSUME NEW FF, IsFiniteSet(FF), NEW gr, NEW rd
    PROVE  IsFiniteSet(Keep(FF, gr, rd))
<1>1. Keep(FF, gr, rd) \subseteq FF
    BY KeepIs
<1> QED
    BY <1>1, SubsetFinite

LEMMA FinNext ==
    ASSUME TypeOK, RelA, Fin, [Next]_vars
    PROVE  Fin'
<1>1. CASE StepKeep
    BY <1>1 DEF StepKeep, Fin
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepNew(nn, bb, rr, tt)
      PROVE  Fin'
    BY <1>2, FS_AddElement DEF StepNew, Fin
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepAbsorb(nn, bb, rr, tt)
      PROVE  Fin'
    <2> DEFINE Op(x) == Ab(x, nn, bb, rr, tt)
    <2>1. IsFiniteSet({Op(x) : x \in flags}) /\ IsFiniteSet({Op(x) : x \in all})
        <3> HIDE DEF Op
        <3> QED
            BY ImageFinite DEF Fin
    <2> QED
        BY <1>3, <2>1 DEF StepAbsorb, Fin
<1>4. ASSUME NEW ac \in Actions, StepClose(ac)
      PROVE  Fin'
    <2> DEFINE Op(x) == Cl(x, ac)
    <2>1. IsFiniteSet({Op(x) : x \in flags}) /\ IsFiniteSet({Op(x) : x \in all})
        <3> HIDE DEF Op
        <3> QED
            BY ImageFinite DEF Fin
    <2>2. IsFiniteSet(Keep({Cl(x, ac) : x \in flags}, grant, round))
        <3> DEFINE FF == {Cl(x, ac) : x \in flags}
        <3>1. IsFiniteSet(FF)
            BY <2>1
        <3> HIDE DEF FF
        <3>2. IsFiniteSet(Keep(FF, grant, round))
            BY <3>1, KeepFinite
        <3> QED
            BY <3>2 DEF FF
    <2> QED
        BY <1>4, <2>1, <2>2 DEF StepClose, Fin
<1>5. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, StepGrant(sk, DD)
      PROVE  Fin'
    <2> DEFINE Op(x) == Dsp(x, DD)
    <2>1. IsFiniteSet({Op(x) : x \in flags}) /\ IsFiniteSet({Op(x) : x \in all})
        <3> HIDE DEF Op
        <3> QED
            BY ImageFinite DEF Fin
    <2>2. IsFiniteSet(Keep({Dsp(x, DD) : x \in flags}, grant + 1, round + sk))
        <3> DEFINE FF == {Dsp(x, DD) : x \in flags}
                   g1 == grant + 1
                   r1 == round + sk
        <3>1. IsFiniteSet(FF)
            BY <2>1
        <3> HIDE DEF FF, g1, r1
        <3>2. IsFiniteSet(Keep(FF, g1, r1))
            BY <3>1, KeepFinite
        <3> QED
            BY <3>2 DEF FF, g1, r1
    <2> QED
        BY <1>5, <2>1, <2>2 DEF StepGrant, Fin
<1>6. CASE StepSeat
    BY <1>6, FS_EmptySet DEF StepSeat, Fin
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, StepIs

(* What the list has lost is older than the horizon. *)
LEMMA RelANext ==
    ASSUME TypeOK, RelA, [Next]_vars
    PROVE  RelA'
<1> USE MaxGrantPos, HNat
<1>0. \A x \in all : x \in FlagType
    BY DEF TypeOK
<1>1. CASE StepKeep
    BY <1>1 DEF StepKeep, RelA
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepNew(nn, bb, rr, tt)
      PROVE  RelA'
    BY <1>2 DEF StepNew, RelA
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepAbsorb(nn, bb, rr, tt)
      PROVE  RelA'
    <2>1. flags' \subseteq all'
        BY <1>3 DEF StepAbsorb, RelA
    <2>2. ASSUME NEW y \in all', y \notin flags'
          PROVE  grant' - y.g > H
        <3>1. PICK x \in all : y = Ab(x, nn, bb, rr, tt)
            BY <1>3 DEF StepAbsorb
        <3>2. x \notin flags
            BY <1>3, <2>2, <3>1 DEF StepAbsorb
        <3>3. grant - x.g > H /\ x.g # grant
            BY <1>0, <3>2 DEF RelA, TypeOK, FlagType
        <3> QED
            BY <1>3, <3>1, <3>3 DEF StepAbsorb, Ab, SameKey
    <2> QED
        BY <2>1, <2>2 DEF RelA
<1>4. ASSUME NEW ac \in Actions, StepClose(ac)
      PROVE  RelA'
    <2>1. flags' \subseteq {Cl(x, ac) : x \in flags}
        BY <1>4, KeepIs DEF StepClose
    <2>2. flags' \subseteq all'
        BY <1>4, <2>1 DEF StepClose, RelA
    <2>3. ASSUME NEW y \in all', y \notin flags'
          PROVE  grant' - y.g > H
        <3>1. PICK x \in all : y = Cl(x, ac)
            BY <1>4 DEF StepClose
        <3>2. y.g = x.g /\ x.g \in 1..MaxGrant
            BY <1>0, <3>1, ClFacts DEF FlagType
        <3>3. CASE x \notin flags
            BY <1>4, <3>2, <3>3 DEF RelA, StepClose
        <3>4. CASE x \in flags
            <4>1. y \in {Cl(z, ac) : z \in flags}
                BY <3>1, <3>4
            <4>2. ~(grant - y.g <= H)
                BY <1>4, <2>3, <4>1, KeepIs DEF StepClose
            <4> QED
                BY <1>4, <3>2, <4>2 DEF StepClose, TypeOK
        <3> QED
            BY <3>3, <3>4
    <2> QED
        BY <2>2, <2>3 DEF RelA
<1>5. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, StepGrant(sk, DD)
      PROVE  RelA'
    <2>1. flags' \subseteq {Dsp(x, DD) : x \in flags}
        BY <1>5, KeepIs DEF StepGrant
    <2>2. flags' \subseteq all'
        BY <1>5, <2>1 DEF StepGrant, RelA
    <2>3. ASSUME NEW y \in all', y \notin flags'
          PROVE  grant' - y.g > H
        <3>1. PICK x \in all : y = Dsp(x, DD)
            BY <1>5 DEF StepGrant
        <3>2. y.g = x.g /\ x.g \in 1..MaxGrant
            BY <1>0, <3>1, DspFacts DEF FlagType
        <3>3. CASE x \notin flags
            BY <1>5, <3>2, <3>3 DEF RelA, StepGrant, TypeOK
        <3>4. CASE x \in flags
            <4>1. y \in {Dsp(z, DD) : z \in flags}
                BY <3>1, <3>4
            <4> DEFINE KK == {Dsp(z, DD) : z \in flags}
                       g1 == grant + 1
                       r1 == round + sk
            <4>2a. y \in KK /\ y \notin Keep(KK, g1, r1)
                BY <1>5, <2>3, <4>1 DEF StepGrant
            <4>2b. y \in KK /\ y \notin Keep(KK, g1, r1) => ~(g1 - y.g <= H)
                <5> HIDE DEF KK, g1, r1
                <5> QED
                    BY KeepIs
            <4>2. ~(g1 - y.g <= H)
                BY <4>2a, <4>2b
            <4> QED
                BY <1>5, <3>2, <4>2 DEF StepGrant, TypeOK
        <3> QED
            BY <3>3, <3>4
    <2> QED
        BY <2>2, <2>3 DEF RelA
<1>6. CASE StepSeat
    BY <1>6 DEF StepSeat, RelA
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, StepIs

(* The round number and the grant ordinal. *)
LEMMA RndNext ==
    ASSUME TypeOK, RelA, Rnd, [Next]_vars
    PROVE  Rnd'
<1> USE MaxGrantPos, MaxSkipNat
<1>0. /\ \A x \in all : x \in FlagType /\ x.g <= grant
      /\ grant \in 1..MaxGrant /\ round \in Nat
    BY DEF TypeOK
<1>1. CASE StepKeep
    BY <1>1 DEF StepKeep, Rnd
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepNew(nn, bb, rr, tt)
      PROVE  Rnd'
    <2>1. Flag(nn, bb, rr, tt).g = grant /\ Flag(nn, bb, rr, tt).r = round
        BY DEF Flag
    <2> QED
        BY <1>0, <1>2, <2>1 DEF StepNew, Rnd
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepAbsorb(nn, bb, rr, tt)
      PROVE  Rnd'
    <2>1. \A x \in all : Ab(x, nn, bb, rr, tt).g = x.g /\ Ab(x, nn, bb, rr, tt).r = x.r
        BY <1>0, AbsorbFacts DEF Ab
    <2> QED
        BY <1>3, <2>1 DEF StepAbsorb, Rnd
<1>4. ASSUME NEW ac \in Actions, StepClose(ac)
      PROVE  Rnd'
    <2>1. \A x \in all : Cl(x, ac).g = x.g /\ Cl(x, ac).r = x.r
        BY <1>0, ClFacts
    <2> QED
        BY <1>4, <2>1 DEF StepClose, Rnd
<1>5. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, StepGrant(sk, DD)
      PROVE  Rnd'
    <2>1. \A x \in all : /\ Dsp(x, DD).g = x.g /\ Dsp(x, DD).r = x.r
                         /\ x.g \in 1..MaxGrant /\ x.r \in Nat /\ x.g <= grant
        BY <1>0, DspFacts DEF FlagType
    <2>2. ASSUME NEW y \in all'
          PROVE  /\ y.r <= round'
                 /\ round' - y.r >= grant' - y.g
                 /\ y.g = grant' => y.r = round'
        <3>1. PICK x \in all : y = Dsp(x, DD)
            BY <1>5 DEF StepGrant
        <3>2. x.r <= round /\ round - x.r >= grant - x.g
            BY DEF Rnd
        <3> QED
            BY <1>0, <1>5, <2>1, <3>1, <3>2 DEF StepGrant
    <2> QED
        BY <2>2 DEF Rnd
<1>6. CASE StepSeat
    BY <1>6 DEF StepSeat, Rnd
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, StepIs

(* No entry of this grant is dispensed. *)
LEMMA CurNext ==
    ASSUME TypeOK, RelA, Cur, [Next]_vars
    PROVE  Cur'
<1> USE MaxGrantPos
<1>0. /\ \A x \in all : x \in FlagType /\ x.g <= grant
      /\ grant \in 1..MaxGrant
    BY DEF TypeOK
<1>1. CASE StepKeep
    BY <1>1 DEF StepKeep, Cur
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepNew(nn, bb, rr, tt)
      PROVE  Cur'
    <2>1. Flag(nn, bb, rr, tt).st = "open"
        BY DEF Flag
    <2> QED
        BY <1>2, <2>1 DEF StepNew, Cur
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepAbsorb(nn, bb, rr, tt)
      PROVE  Cur'
    <2>1. ASSUME NEW x \in all
          PROVE  Ab(x, nn, bb, rr, tt).st = "dispensed" => Ab(x, nn, bb, rr, tt).g < grant
        <3>1. x \in FlagType /\ (x.st = "dispensed" => x.g < grant)
            BY <1>0 DEF Cur
        <3> QED
            BY <3>1, AbsorbFacts DEF Ab
    <2> QED
        BY <1>3, <2>1 DEF StepAbsorb, Cur
<1>4. ASSUME NEW ac \in Actions, StepClose(ac)
      PROVE  Cur'
    <2>1. ASSUME NEW x \in all
          PROVE  Cl(x, ac).st = "dispensed" => Cl(x, ac).g < grant
        <3>1. x \in FlagType /\ (x.st = "dispensed" => x.g < grant)
            BY <1>0 DEF Cur
        <3> QED
            BY <3>1, ClFacts
    <2> QED
        BY <1>4, <2>1 DEF StepClose, Cur
<1>5. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, StepGrant(sk, DD)
      PROVE  Cur'
    <2>1. \A x \in all : Dsp(x, DD).g = x.g /\ x.g \in 1..MaxGrant /\ x.g <= grant
        BY <1>0, DspFacts DEF FlagType
    <2> QED
        BY <1>0, <1>5, <2>1 DEF StepGrant, Cur
<1>6. CASE StepSeat
    BY <1>6 DEF StepSeat, Cur
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, StepIs

LEMMA ShapeInit == Init => Shape
<1>1. Init => TypeOK
    BY TypeInit
<1>2. Init => Fin /\ RelA /\ Rnd /\ Cur
    BY FS_EmptySet DEF Init, Fin, RelA, Rnd, Cur
<1> QED
    BY <1>1, <1>2 DEF Shape

LEMMA ShapeNext == Shape /\ [Next]_vars => Shape'
BY TypeNext, FinNext, RelANext, RndNext, CurNext DEF Shape

THEOREM ShapeAlways == Spec => []Shape
BY ShapeInit, ShapeNext, PTL DEF Spec

-----------------------------------------------------------------------------
(* What the list has lost does not stand. It fails under M_DROPALL, which     *)
(* drops by age alone.                                                        *)
RelB == \A x \in all : x \notin flags => ~StandP(x, grant, round)

LEMMA ClNotStanding ==
    ASSUME NEW x \in FlagType, NEW ac \in Actions, NEW gr, NEW rd, ~StandP(x, gr, rd)
    PROVE  ~StandP(Cl(x, ac), gr, rd)
BY ClFacts DEF StandP, Lapsed, Lifted, Age

(* An entry that does not stand does not stand a grant later.                 *)
LEMMA StandMono ==
    ASSUME NEW x \in FlagType, NEW gr \in Nat, NEW rd \in Nat, NEW sk \in Nat \ {0},
           NEW g1, g1 = gr + 1, NEW r1, r1 = rd + sk,
           ~StandP(x, gr, rd)
    PROVE  ~StandP(x, g1, r1)
BY MaxGrantPos DEF StandP, Lapsed, Age, FlagType, Decay

LEMMA RelBNext ==
    ASSUME TypeOK, RelA, RelB, [Next]_vars, Mut # "M_DROPALL"
    PROVE  RelB'
<1> USE MaxGrantPos, MaxSkipNat, HNat
<1>0. /\ \A x \in all : x \in FlagType
      /\ grant \in 1..MaxGrant /\ round \in Nat
    BY DEF TypeOK
<1>1. CASE StepKeep
    BY <1>1 DEF StepKeep, RelB
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepNew(nn, bb, rr, tt)
      PROVE  RelB'
    BY <1>2 DEF StepNew, RelB
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepAbsorb(nn, bb, rr, tt)
      PROVE  RelB'
    <2>1. ASSUME NEW y \in all', y \notin flags'
          PROVE  ~StandP(y, grant', round')
        <3>1. PICK x \in all : y = Ab(x, nn, bb, rr, tt)
            BY <1>3 DEF StepAbsorb
        <3>2. x \notin flags
            BY <1>3, <2>1, <3>1 DEF StepAbsorb
        <3>3. grant - x.g > H /\ x.g # grant
            BY <1>0, <3>2 DEF RelA, FlagType
        <3>4. y = x
            BY <3>1, <3>3 DEF Ab, SameKey
        <3> QED
            BY <1>3, <3>2, <3>4 DEF StepAbsorb, RelB
    <2> QED
        BY <2>1 DEF RelB
<1>4. ASSUME NEW ac \in Actions, StepClose(ac)
      PROVE  RelB'
    <2>1. ASSUME NEW y \in all', y \notin flags'
          PROVE  ~StandP(y, grant', round')
        <3>1. PICK x \in all : y = Cl(x, ac)
            BY <1>4 DEF StepClose
        <3>2. CASE x \notin flags
            <4>1. ~StandP(x, grant, round)
                BY <3>2 DEF RelB
            <4>2. ~StandP(Cl(x, ac), grant, round)
                BY <1>0, <4>1, ClNotStanding
            <4> QED
                BY <1>4, <3>1, <4>2 DEF StepClose
        <3>3. CASE x \in flags
            <4> DEFINE KK == {Cl(z, ac) : z \in flags}
            <4>1. y \in KK /\ y \notin Keep(KK, grant, round)
                BY <1>4, <2>1, <3>1, <3>3 DEF StepClose
            <4>2. y \in KK /\ y \notin Keep(KK, grant, round) => ~StandP(y, grant, round)
                <5> HIDE DEF KK
                <5> QED
                    BY KeepIs
            <4> QED
                BY <1>4, <4>1, <4>2 DEF StepClose
        <3> QED
            BY <3>2, <3>3
    <2> QED
        BY <2>1 DEF RelB
<1>5. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, StepGrant(sk, DD)
      PROVE  RelB'
    <2> DEFINE g1 == grant + 1
               r1 == round + sk
    <2>0. grant' = g1 /\ round' = r1
        BY <1>5 DEF StepGrant
    <2>1. ASSUME NEW y \in all', y \notin flags'
          PROVE  ~StandP(y, g1, r1)
        <3>1. PICK x \in all : y = Dsp(x, DD)
            BY <1>5 DEF StepGrant
        <3>2. CASE x \notin flags
            <4>1. ~StandP(x, grant, round) /\ y = x
                BY <1>0, <3>1, <3>2, DspFacts DEF RelB
            <4>2. x \in FlagType /\ grant \in Nat /\ round \in Nat /\ sk \in Nat \ {0}
                BY <1>0
            <4>3. g1 = grant + 1 /\ r1 = round + sk
                OBVIOUS
            <4>4. ~StandP(x, g1, r1)
                <5> HIDE DEF g1, r1
                <5> QED
                    BY <4>1, <4>2, <4>3, StandMono
            <4> QED
                BY <4>1, <4>4
        <3>3. CASE x \in flags
            <4> DEFINE KK == {Dsp(z, DD) : z \in flags}
            <4>1. y \in KK /\ y \notin Keep(KK, g1, r1)
                BY <1>5, <2>1, <3>1, <3>3 DEF StepGrant
            <4>2. y \in KK /\ y \notin Keep(KK, g1, r1) => ~StandP(y, g1, r1)
                <5> HIDE DEF KK, g1, r1
                <5> QED
                    BY KeepIs
            <4> QED
                BY <4>1, <4>2
        <3> QED
            BY <3>2, <3>3
    <2>2. \A y \in all' : y \notin flags' => ~StandP(y, grant', round')
        <3> HIDE DEF g1, r1
        <3> QED
            BY <2>0, <2>1
    <2> QED
        BY <2>2 DEF RelB
<1>6. CASE StepSeat
    BY <1>6 DEF StepSeat, RelB
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, StepIs

LEMMA RelBAlways ==
    ASSUME Mut # "M_DROPALL"
    PROVE  Spec => [](Shape /\ RelB)
<1> DEFINE Inv == Shape /\ RelB
<1>1. Init => Inv
    BY ShapeInit DEF Init, RelB
<1>2. Inv /\ [Next]_vars => Inv'
    BY ShapeNext, RelBNext DEF Shape
<1> QED
    BY <1>1, <1>2, PTL DEF Spec

(* Under M_HONOURANY alone no taboo entry is ever closed or dispensed, so the *)
(* rule that honours any such state finds none to honour.                     *)
TOpen == Mut = "M_HONOURANY" => \A x \in all : x.norm = "t" => x.st = "open"

LEMMA TOpenNext ==
    ASSUME TypeOK, RelA, TOpen, [Next]_vars
    PROVE  TOpen'
<1>0. \A x \in all : x \in FlagType
    BY DEF TypeOK
<1>1. CASE StepKeep
    BY <1>1 DEF StepKeep, TOpen
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepNew(nn, bb, rr, tt)
      PROVE  TOpen'
    <2>1. Flag(nn, bb, rr, tt).st = "open"
        BY DEF Flag
    <2> QED
        BY <1>2, <2>1 DEF StepNew, TOpen
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepAbsorb(nn, bb, rr, tt)
      PROVE  TOpen'
    <2>1. \A x \in all : /\ Ab(x, nn, bb, rr, tt).norm = x.norm
                         /\ x.st = "open" => Ab(x, nn, bb, rr, tt).st = "open"
        BY <1>0, AbsorbFacts DEF Ab
    <2> QED
        BY <1>3, <2>1 DEF StepAbsorb, TOpen
<1>4. ASSUME NEW ac \in Actions, StepClose(ac)
      PROVE  TOpen'
    <2>1. Mut = "M_HONOURANY" => \A x \in all : x.norm = "t" => Cl(x, ac) = x
        BY DEF Cl, Remedy, Actions
    <2>2. \A x \in all : Cl(x, ac).norm = x.norm
        BY <1>0, ClFacts
    <2>3. all' = {Cl(x, ac) : x \in all}
        BY <1>4 DEF StepClose
    <2> QED
        BY <2>1, <2>2, <2>3 DEF TOpen
<1>5. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, StepGrant(sk, DD)
      PROVE  TOpen'
    <2>1. Mut = "M_HONOURANY" => \A x \in all : x.norm = "t" => x \notin DD
        BY <1>5 DEF StepGrant, Dispensable
    <2>2. \A x \in all : x \notin DD => Dsp(x, DD) = x
        BY <1>0, DspFacts
    <2>3. \A x \in all : Dsp(x, DD).norm = x.norm
        BY <1>0, DspFacts
    <2> QED
        BY <1>5, <2>1, <2>2, <2>3 DEF StepGrant, TOpen
<1>6. CASE StepSeat
    BY <1>6 DEF StepSeat, TOpen
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, StepIs

-----------------------------------------------------------------------------
(* Four properties are true of every state under their hypothesis.            *)
LEMMA CountedInGrantsState ==
    ASSUME Mut # "M_ROUNDFIELD"
    PROVE  CountedInGrants
BY DEF CountedInGrants, Lapsed, Age, HasDecay

LEMMA LapseOnlyByTheRowState ==
    ASSUME Mut # "M_TABOOLAPSE"
    PROVE  LapseOnlyByTheRow
BY DEF LapseOnlyByTheRow, Lapsed

LEMMA RemedyStaysOpenState ==
    ASSUME Mut # "M_REFUSEALL"
    PROVE  RemedyStaysOpen
BY DEF RemedyStaysOpen, RefusedNow, Refused, Now

(* A further flag is a further condition: a larger list counts no fewer, so   *)
(* no level falls.                                                            *)
LEMMA CountedSub ==
    ASSUME NEW FF, NEW GG, FF \subseteq GG, NEW nn, NEW gr, NEW rd
    PROVE  /\ Counted(FF, nn, gr, rd) \subseteq Counted(GG, nn, gr, rd)
           /\ Counted(GG, nn, gr, rd) \subseteq GG
BY DEF Counted, Standing

LEMMA EscMono ==
    ASSUME NEW FF, NEW GG, FF \subseteq GG, IsFiniteSet(GG), NEW nn, NEW gr, NEW rd,
           Escalated(FF, nn, gr, rd)
    PROVE  Escalated(GG, nn, gr, rd)
<1> DEFINE CF == Counted(FF, nn, gr, rd)
           CG == Counted(GG, nn, gr, rd)
<1>1. CF \subseteq CG /\ CG \subseteq GG
    BY CountedSub
<1> HIDE DEF CF, CG
<1>2. IsFiniteSet(CG)
    BY <1>1, FS_Subset
<1>3. IsFiniteSet(CF) /\ Cardinality(CF) <= Cardinality(CG)
    BY <1>1, <1>2, FS_Subset
<1>4. Cardinality(CF) \in Nat /\ Cardinality(CG) \in Nat
    BY <1>2, <1>3, FS_CardinalityType
<1> QED
    BY <1>3, <1>4 DEF Escalated, EscAt, CF, CG

LEMMA LevelRange ==
    ASSUME NEW FF, NEW y, NEW gr, NEW rd
    PROVE  Level(FF, y, gr, rd) \in {1, 2, 3}
BY DEF Level, Base, Grade

LEMMA LevelMono ==
    ASSUME NEW FF, NEW GG, FF \subseteq GG, IsFiniteSet(GG), NEW y, NEW gr, NEW rd
    PROVE  Level(FF, y, gr, rd) <= Level(GG, y, gr, rd)
<1>1. Escalated(FF, y.norm, gr, rd) => Escalated(GG, y.norm, gr, rd)
    BY EscMono
<1> QED
    BY <1>1 DEF Level, Base, Grade

LEMMA AFlagOnlySubtractsState ==
    ASSUME Fin, Mut # "M_ANYREMEDY"
    PROVE  AFlagOnlySubtracts
<1> SUFFICES ASSUME NEW ac \in Actions, NEW ee \in NewFlags, RefusedNow(ac)
             PROVE  Refused(flags \cup {ee}, ac, grant, round)
    BY DEF AFlagOnlySubtracts
<1> DEFINE GG == flags \cup {ee}
<1>1. IsFiniteSet(GG) /\ flags \subseteq GG
    BY FS_AddElement DEF Fin
<1>2. Standing(flags, grant, round) \subseteq Standing(GG, grant, round)
    BY StandingIs
<1>3. ASSUME NEW y
      PROVE  /\ Reaches(Level(flags, y, grant, round), ac) => Reaches(Level(GG, y, grant, round), ac)
             /\ Level(flags, y, grant, round) = 3 => Level(GG, y, grant, round) = 3
    <2>1. Level(flags, y, grant, round) <= Level(GG, y, grant, round)
        <3> HIDE DEF GG
        <3> QED
            BY <1>1, LevelMono
    <2>2. Level(flags, y, grant, round) \in {1, 2, 3} /\ Level(GG, y, grant, round) \in {1, 2, 3}
        BY LevelRange
    <2> QED
        BY <2>1, <2>2 DEF Reaches
<1>4. Refused(GG, ac, grant, round)
    <2> HIDE DEF GG
    <2> QED
        BY <1>2, <1>3 DEF RefusedNow, Refused
<1> QED
    BY <1>4

(* A standing entry that the list has lost would be a taboo lifted, and an    *)
(* open entry of a row with no decay stands.                                  *)
LEMMA StandingNeverDroppedState ==
    ASSUME RelB, Mut \notin {"M_TABOOLAPSE", "M_ORACLE"}
    PROVE  StandingNeverDropped
<1>1. \A x \in all : x.st = "open" /\ ~HasDecay(x.norm) => StandP(x, grant, round)
    BY DEF StandP, Lapsed, Lifted
<1> QED
    BY <1>1 DEF StandingNeverDropped, RelB

(* One taboo entry that is not a note refuses every action. Under M_ORACLE it *)
(* does so if it is true, which is the case NormFoldNorms_proof.tla uses.     *)
LEMMA TabooEntryBars ==
    ASSUME RelB, TOpen, Mut \notin {"M_TABOOLAPSE", "M_PARDON", "M_ANYREMEDY"},
           NEW y \in all, y.norm = "t", y.rec # "note", Mut = "M_ORACLE" => y.tr,
           NEW ac \in Actions
    PROVE  RefusedNow(ac)
<1>1. StandP(y, grant, round)
    BY DEF StandP, Lapsed, Lifted, Grade, Remedy, Dispensable, TOpen
<1>2. y \in Standing(flags, grant, round)
    BY <1>1, StandingIs DEF RelB
<1>3. Level(flags, y, grant, round) = 3
    BY DEF Level, Base, Grade
<1>4. Reaches(3, ac) /\ Remedy(y.norm) # ac
    BY DEF Reaches, Remedy, Actions
<1> QED
    BY <1>2, <1>3, <1>4 DEF RefusedNow, Refused

LEMMA TabooState ==
    ASSUME RelB, TOpen, Mut \notin {"M_TABOOLAPSE", "M_PARDON", "M_ORACLE", "M_ANYREMEDY"}
    PROVE  TabooLiftedOnlyBySeating
BY TabooEntryBars DEF TabooLiftedOnlyBySeating

(* The horizon loses nothing a rule reads: what stands is kept, and what is   *)
(* lost is older than every window.                                           *)
LEMMA HorizonState ==
    ASSUME TypeOK, RelA, RelB, Rnd, Mut # "M_SHORTH"
    PROVE  HorizonLosesNothing
<1>0. H \in Nat /\ H >= 2
    BY HNat, HAtLeastTwo
<1>1. Standing(flags, grant, round) = Standing(all, grant, round)
    <2>1. Standing(flags, grant, round) = {x \in flags : StandP(x, grant, round)}
        BY StandingIs
    <2>2. Standing(all, grant, round) = {x \in all : StandP(x, grant, round)}
        BY StandingIs
    <2>3. flags \subseteq all /\ \A x \in all : StandP(x, grant, round) => x \in flags
        BY DEF RelA, RelB
    <2>4. {x \in flags : StandP(x, grant, round)} = {x \in all : StandP(x, grant, round)}
        BY <2>3
    <2> QED
        BY <2>1, <2>2, <2>4
<1>2. \A x \in all : x \notin flags => ~(Age(x, grant, round) < 2)
    BY <1>0, MaxGrantPos DEF RelA, Rnd, Age, TypeOK, FlagType
<1>3. ASSUME NEW nn
      PROVE  Counted(flags, nn, grant, round) = Counted(all, nn, grant, round)
    BY <1>1, <1>2 DEF Counted, Window, RelA
<1>4. ASSUME NEW nn
      PROVE  Escalated(flags, nn, grant, round) <=> Escalated(all, nn, grant, round)
    BY <1>3 DEF Escalated
<1>5. ASSUME NEW y
      PROVE  Level(flags, y, grant, round) = Level(all, y, grant, round)
    BY <1>4 DEF Level
<1> QED
    BY <1>1, <1>5 DEF HorizonLosesNothing, RefusedNow, Refused

(* Escalation counts what was raised in the window, in grants.                *)
LEMMA EscalationState ==
    ASSUME TypeOK, RelA, Mut \notin {"M_ROUNDFIELD", "M_STANDINGCOUNT", "M_SHORTH"}
    PROVE  EscalationCountsRaised
<1> SUFFICES ASSUME NEW nn \in Rows, HasWindow(nn)
             PROVE  Escalated(flags, nn, grant, round) <=> Cardinality(RaisedInWindow(nn)) >= EscAt(nn)
    BY DEF EscalationCountsRaised
<1>0. H \in Nat /\ H >= 2
    BY HNat, HAtLeastTwo
<1>1. \A x \in all : x \notin flags => ~(grant - x.g < 2)
    BY <1>0, MaxGrantPos DEF RelA, TypeOK, FlagType
<1>2. Counted(flags, nn, grant, round) = RaisedInWindow(nn)
    BY <1>1 DEF Counted, RaisedInWindow, Age, Window, RelA
<1> QED
    BY <1>2 DEF Escalated

(* The state holds no claim: setting every entry's truth aside moves no       *)
(* count, since no two entries differ only there.                             *)
Bl(x) == [x EXCEPT !.tr = TRUE]

LEMMA InjImageCard ==
    ASSUME NEW SS, IsFiniteSet(SS), NEW Op(_),
           \A a1, a2 \in SS : Op(a1) = Op(a2) => a1 = a2
    PROVE  Cardinality({Op(x) : x \in SS}) = Cardinality(SS)
<1> DEFINE TT == {Op(x) : x \in SS}
           MM == [x \in SS |-> Op(x)]
<1>1. MM \in Bijection(SS, TT)
    BY DEF Bijection, Injection, Surjection, IsInjective
<1>2. ExistsBijection(SS, TT)
    BY <1>1 DEF ExistsBijection
<1> HIDE DEF TT
<1>3. Cardinality(TT) = Cardinality(SS)
    BY <1>2, FS_Bijection
<1> QED
    BY <1>3 DEF TT

LEMMA NoClaimState ==
    ASSUME TypeOK, Fin, OnePerLabellerAndGrant, Mut # "M_ORACLE"
    PROVE  StateHoldsNoClaim
<1>0. \A x \in flags : x \in FlagType
    BY DEF TypeOK
<1>1. Blind(flags) = {Bl(x) : x \in flags}
    BY DEF Blind, Bl
<1>2. \A x \in flags : /\ Bl(x).norm = x.norm /\ Bl(x).by = x.by /\ Bl(x).g = x.g /\ Bl(x).r = x.r
                       /\ Bl(x).st = x.st /\ Bl(x).rec = x.rec /\ Bl(x).via = x.via
    BY <1>0 DEF Bl, FlagType
<1>3. \A x \in flags : StandP(Bl(x), grant, round) <=> StandP(x, grant, round)
    BY <1>2 DEF StandP, Lapsed, Lifted, Age
<1>4. Standing(Blind(flags), grant, round) = {Bl(x) : x \in Standing(flags, grant, round)}
    <2>1. Standing(Blind(flags), grant, round) = {z \in Blind(flags) : StandP(z, grant, round)}
        BY StandingIs
    <2>2. Standing(flags, grant, round) = {x \in flags : StandP(x, grant, round)}
        BY StandingIs
    <2> QED
        BY <1>1, <1>3, <2>1, <2>2
<1>5. \A x1, x2 \in flags : Bl(x1) = Bl(x2) => x1 = x2
    BY <1>2 DEF OnePerLabellerAndGrant
<1>6. ASSUME NEW nn
      PROVE  Escalated(Blind(flags), nn, grant, round) <=> Escalated(flags, nn, grant, round)
    <2> DEFINE SS == Counted(flags, nn, grant, round)
    <2>1. SS \subseteq flags
        BY DEF Counted
    <2>2. Counted(Blind(flags), nn, grant, round) = {Bl(x) : x \in SS}
        <3>1. \A x \in flags : Bl(x) \in Standing(Blind(flags), grant, round) <=> x \in Standing(flags, grant, round)
            BY <1>1, <1>3, StandingIs
        <3>2. \A x \in flags : Age(Bl(x), grant, round) = Age(x, grant, round)
            BY <1>2 DEF Age
        <3>3. \A x \in flags : Bl(x) \in Counted(Blind(flags), nn, grant, round) <=> x \in SS
            BY <1>1, <1>2, <3>1, <3>2 DEF Counted
        <3>4. Counted(Blind(flags), nn, grant, round) \subseteq Blind(flags)
            BY DEF Counted
        <3> HIDE DEF SS
        <3>5. ASSUME NEW y \in Counted(Blind(flags), nn, grant, round)
              PROVE  \E x \in SS : y = Bl(x)
            <4>1. y \in {Bl(x) : x \in flags}
                BY <1>1, <3>4
            <4>2. PICK x \in flags : y = Bl(x)
                BY <4>1
            <4>3. x \in SS
                BY <4>2, <3>3
            <4> QED
                BY <4>2, <4>3
        <3>6. ASSUME NEW x \in SS
              PROVE  Bl(x) \in Counted(Blind(flags), nn, grant, round)
            BY <2>1, <3>3
        <3>7. Counted(Blind(flags), nn, grant, round) \subseteq {Bl(x) : x \in SS}
            BY <3>5
        <3>8. {Bl(x) : x \in SS} \subseteq Counted(Blind(flags), nn, grant, round)
            BY <3>6
        <3> QED
            BY ONLY <3>7, <3>8, Isa
    <2>3. IsFiniteSet(SS)
        <3>1. IsFiniteSet(flags)
            BY DEF Fin
        <3> HIDE DEF SS
        <3> QED
            BY <2>1, <3>1, SubsetFinite
    <2>4. \A a1, a2 \in SS : Bl(a1) = Bl(a2) => a1 = a2
        BY <1>5, <2>1
    <2>5. Cardinality({Bl(x) : x \in SS}) = Cardinality(SS)
        <3> HIDE DEF SS
        <3> QED
            BY <2>3, <2>4, InjImageCard
    <2> QED
        BY <2>2, <2>5 DEF Escalated
<1>7. \A x \in flags : Level(Blind(flags), Bl(x), grant, round) = Level(flags, x, grant, round)
    BY <1>2, <1>6 DEF Level, Base
<1>8. Standing(flags, grant, round) \subseteq flags
    BY StandingIs
<1> SUFFICES ASSUME NEW ac \in Actions
             PROVE  RefusedNow(ac) <=> Refused(Blind(flags), ac, grant, round)
    BY DEF StateHoldsNoClaim
<1> DEFINE SF == Standing(flags, grant, round)
           BF == Blind(flags)
<1>9. /\ Standing(BF, grant, round) = {Bl(x) : x \in SF}
      /\ \A x \in SF : /\ Level(BF, Bl(x), grant, round) = Level(flags, x, grant, round)
                       /\ Bl(x).norm = x.norm
    BY <1>2, <1>4, <1>7, <1>8
<1> HIDE DEF SF, BF
<1>10. Refused(flags, ac, grant, round) <=> Refused(BF, ac, grant, round)
    BY <1>9 DEF Refused, SF
<1> QED
    BY <1>10 DEF RefusedNow, BF

-----------------------------------------------------------------------------
(* Five properties are inductive as stated, each over the step's shapes.      *)
LEMMA ClosedNext ==
    ASSUME TypeOK, RelA, ClosedOnlyByItsRemedy, [Next]_vars, Mut # "M_CLOSEANY"
    PROVE  ClosedOnlyByItsRemedy'
<1>0. /\ \A x \in all : x \in FlagType
      /\ \A x \in all : x.st = "closed" => x.via = Remedy(x.norm)
    BY DEF TypeOK, ClosedOnlyByItsRemedy
<1>1. CASE StepKeep
    BY <1>1 DEF StepKeep, ClosedOnlyByItsRemedy
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepNew(nn, bb, rr, tt)
      PROVE  ClosedOnlyByItsRemedy'
    <2>1. Flag(nn, bb, rr, tt).st = "open"
        BY DEF Flag
    <2>2. all' = all \cup {Flag(nn, bb, rr, tt)}
        BY <1>2 DEF StepNew
    <2> QED
        BY <1>0, <2>1, <2>2 DEF ClosedOnlyByItsRemedy
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepAbsorb(nn, bb, rr, tt)
      PROVE  ClosedOnlyByItsRemedy'
    <2>1. \A x \in all : Ab(x, nn, bb, rr, tt).st = "closed"
                           => Ab(x, nn, bb, rr, tt).via = Remedy(Ab(x, nn, bb, rr, tt).norm)
        BY <1>0, AbsorbFacts DEF Ab
    <2>2. all' = {Ab(x, nn, bb, rr, tt) : x \in all}
        BY <1>3 DEF StepAbsorb
    <2> QED
        BY <2>1, <2>2 DEF ClosedOnlyByItsRemedy
<1>4. ASSUME NEW ac \in Actions, StepClose(ac)
      PROVE  ClosedOnlyByItsRemedy'
    <2>1. ASSUME NEW x \in all
          PROVE  Cl(x, ac).st = "closed" => Cl(x, ac).via = Remedy(Cl(x, ac).norm)
        <3>1. x \in FlagType /\ (x.st = "closed" => x.via = Remedy(x.norm))
            BY <1>0
        <3>2. Cl(x, ac).norm = x.norm
            BY <3>1, ClFacts
        <3>3. Cl(x, ac) = x \/ (Cl(x, ac).via = ac /\ Remedy(x.norm) = ac)
            BY <3>1 DEF Cl, FlagType
        <3> QED
            BY <3>1, <3>2, <3>3
    <2>2. all' = {Cl(x, ac) : x \in all}
        BY <1>4 DEF StepClose
    <2> QED
        BY <2>1, <2>2 DEF ClosedOnlyByItsRemedy
<1>5. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, StepGrant(sk, DD)
      PROVE  ClosedOnlyByItsRemedy'
    <2>1. \A x \in all : Dsp(x, DD).st = "closed" => Dsp(x, DD).via = Remedy(Dsp(x, DD).norm)
        BY <1>0, DspFacts
    <2>2. all' = {Dsp(x, DD) : x \in all}
        BY <1>5 DEF StepGrant
    <2> QED
        BY <2>1, <2>2 DEF ClosedOnlyByItsRemedy
<1>6. CASE StepSeat
    BY <1>6 DEF StepSeat, ClosedOnlyByItsRemedy
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, StepIs

LEMMA DispensedNext ==
    ASSUME TypeOK, RelA, DispensedOnlyWhereDispensable, [Next]_vars,
           Mut \notin {"M_DISPENSEANY", "M_PARDON"}
    PROVE  DispensedOnlyWhereDispensable'
<1>0. /\ \A x \in all : x \in FlagType
      /\ \A x \in all : x.st = "dispensed" => Dispensable(x.norm) /\ Grade(x.norm) # 3
    <2>1. \A x \in all : x \in FlagType
        BY DEF TypeOK
    <2>2. ASSUME NEW x \in all, x.st = "dispensed"
          PROVE  Dispensable(x.norm) /\ Grade(x.norm) # 3
        BY <2>2 DEF DispensedOnlyWhereDispensable
    <2> QED
        BY <2>1, <2>2
<1>1. CASE StepKeep
    BY <1>1 DEF StepKeep, DispensedOnlyWhereDispensable
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepNew(nn, bb, rr, tt)
      PROVE  DispensedOnlyWhereDispensable'
    <2>1. Flag(nn, bb, rr, tt).st = "open"
        BY DEF Flag
    <2>2. all' = all \cup {Flag(nn, bb, rr, tt)}
        BY <1>2 DEF StepNew
    <2>3. ASSUME NEW x \in all', x.st = "dispensed"
          PROVE  Dispensable(x.norm) /\ Grade(x.norm) # 3
        <3>1. CASE x \in all
            BY <1>0, <2>3, <3>1
        <3>2. CASE x = Flag(nn, bb, rr, tt)
            BY <2>1, <2>3, <3>2
        <3> QED
            BY <2>2, <3>1, <3>2
    <2> QED
        BY ONLY <2>3, Isa DEF DispensedOnlyWhereDispensable
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepAbsorb(nn, bb, rr, tt)
      PROVE  DispensedOnlyWhereDispensable'
    <2>1. \A x \in all : Ab(x, nn, bb, rr, tt).st = "dispensed"
                           => /\ Dispensable(Ab(x, nn, bb, rr, tt).norm)
                              /\ Grade(Ab(x, nn, bb, rr, tt).norm) # 3
        BY <1>0, AbsorbFacts DEF Ab
    <2>2. all' = {Ab(x, nn, bb, rr, tt) : x \in all}
        BY <1>3 DEF StepAbsorb
    <2> QED
        BY <2>1, <2>2 DEF DispensedOnlyWhereDispensable
<1>4. ASSUME NEW ac \in Actions, StepClose(ac)
      PROVE  DispensedOnlyWhereDispensable'
    <2>1. \A x \in all : Cl(x, ac).st = "dispensed"
                           => Dispensable(Cl(x, ac).norm) /\ Grade(Cl(x, ac).norm) # 3
        BY <1>0, ClFacts
    <2>2. all' = {Cl(x, ac) : x \in all}
        BY <1>4 DEF StepClose
    <2> QED
        BY <2>1, <2>2 DEF DispensedOnlyWhereDispensable
<1>5. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, StepGrant(sk, DD)
      PROVE  DispensedOnlyWhereDispensable'
    <2>1. \A x \in DD : Dispensable(x.norm) /\ Grade(x.norm) # 3
        BY <1>5 DEF StepGrant
    <2>2. ASSUME NEW x \in all
          PROVE  Dsp(x, DD).st = "dispensed"
                   => Dispensable(Dsp(x, DD).norm) /\ Grade(Dsp(x, DD).norm) # 3
        <3>1. x \in FlagType /\ (x.st = "dispensed" => Dispensable(x.norm) /\ Grade(x.norm) # 3)
            BY <1>0
        <3>2. Dsp(x, DD).norm = x.norm /\ (x \notin DD => Dsp(x, DD) = x)
            BY <3>1, DspFacts
        <3> QED
            BY <2>1, <3>1, <3>2
    <2>3. all' = {Dsp(x, DD) : x \in all}
        BY <1>5 DEF StepGrant
    <2> QED
        BY <2>2, <2>3 DEF DispensedOnlyWhereDispensable
<1>6. CASE StepSeat
    BY <1>6 DEF StepSeat, DispensedOnlyWhereDispensable
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, StepIs

LEMMA NoSelfNext ==
    ASSUME NoSelfAttestation, [Next]_vars, Mut # "M_SELFATTEST"
    PROVE  NoSelfAttestation'
<1>1. CASE UNCHANGED vars
    BY <1>1 DEF vars, NoSelfAttestation
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, Raise(nn, bb, rr, tt)
      PROVE  NoSelfAttestation'
    BY <1>2 DEF Raise, NoSelfAttestation
<1>3. ASSUME NEW ac \in Actions, Admit(ac)
      PROVE  NoSelfAttestation'
    BY <1>3 DEF Admit, NoSelfAttestation
<1>4. CASE Regrant
    BY <1>4 DEF Regrant, Grant, NoSelfAttestation
<1>5. CASE Attest
    BY <1>5 DEF Attest, NoSelfAttestation
<1>6. CASE SelfReport
    BY <1>6 DEF SelfReport
<1>7. CASE Seat
    BY <1>7 DEF Seat, NoEv, NoSelfAttestation
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, <1>7 DEF Next, Bys, Recs

(* HistoryIsBounded, of one entry.                                            *)
HB == \A x \in flags : ~StandP(x, grant, round) => grant - x.g <= H

LEMMA HBIs == HB <=> HistoryIsBounded
BY StandingIs DEF HB, HistoryIsBounded, Now

LEMMA HBNext ==
    ASSUME TypeOK, RelA, HB, [Next]_vars, Mut \notin {"M_NODROP", "M_DROPATGRANT"}
    PROVE  HB'
<1> USE MaxGrantPos, HNat
<1>0. /\ \A x \in flags : x \in FlagType
      /\ grant \in 1..MaxGrant
    BY DEF TypeOK
<1>1. CASE StepKeep
    BY <1>1 DEF StepKeep, HB
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepNew(nn, bb, rr, tt)
      PROVE  HB'
    <2>1. Flag(nn, bb, rr, tt).g = grant /\ grant - grant = 0
        BY <1>0 DEF Flag
    <2>2. flags' = flags \cup {Flag(nn, bb, rr, tt)} /\ grant' = grant /\ round' = round
        BY <1>2 DEF StepNew
    <2> QED
        BY <2>1, <2>2 DEF HB
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepAbsorb(nn, bb, rr, tt)
      PROVE  HB'
    <2>1. ASSUME NEW x \in flags
          PROVE  ~StandP(Ab(x, nn, bb, rr, tt), grant, round) => grant - Ab(x, nn, bb, rr, tt).g <= H
        <3>1. x \in FlagType /\ (~StandP(x, grant, round) => grant - x.g <= H)
            BY <1>0 DEF HB
        <3>2. CASE SameKey(x, nn, bb)
            <4>1. Ab(x, nn, bb, rr, tt).g = grant /\ grant - grant = 0
                BY <1>0, <3>1, <3>2, AbsorbFacts DEF Ab, SameKey
            <4> QED
                BY <4>1
        <3>3. CASE ~SameKey(x, nn, bb)
            BY <3>1, <3>3 DEF Ab
        <3> QED
            BY <3>2, <3>3
    <2>2. flags' = {Ab(x, nn, bb, rr, tt) : x \in flags} /\ grant' = grant /\ round' = round
        BY <1>3 DEF StepAbsorb
    <2> QED
        BY <2>1, <2>2 DEF HB
<1>4. ASSUME NEW ac \in Actions, StepClose(ac)
      PROVE  HB'
    <2> DEFINE KK == {Cl(z, ac) : z \in flags}
    <2>1. flags' = Keep(KK, grant, round) /\ grant' = grant /\ round' = round
        BY <1>4 DEF StepClose
    <2>2. \A y \in Keep(KK, grant, round) : ~StandP(y, grant, round) => grant - y.g <= H
        <3> HIDE DEF KK
        <3> QED
            BY KeepIs
    <2> QED
        BY <2>1, <2>2 DEF HB
<1>5. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, StepGrant(sk, DD)
      PROVE  HB'
    <2> DEFINE KK == {Dsp(z, DD) : z \in flags}
               g1 == grant + 1
               r1 == round + sk
    <2>1. flags' = Keep(KK, g1, r1) /\ grant' = g1 /\ round' = r1
        BY <1>5 DEF StepGrant
    <2>2. \A y \in Keep(KK, g1, r1) : ~StandP(y, g1, r1) => g1 - y.g <= H
        <3> HIDE DEF KK, g1, r1
        <3> QED
            BY KeepIs
    <2> HIDE DEF KK, g1, r1
    <2> QED
        BY <2>1, <2>2 DEF HB
<1>6. CASE StepSeat
    BY <1>6 DEF StepSeat, HB
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, StepIs

LEMMA OnePerNext ==
    ASSUME TypeOK, RelA, OnePerLabellerAndGrant, [Next]_vars, Mut # "M_NODEDUP"
    PROVE  OnePerLabellerAndGrant'
<1>0. /\ \A x \in flags : x \in FlagType
      /\ \A x1, x2 \in flags : x1.norm = x2.norm /\ x1.by = x2.by /\ x1.g = x2.g => x1 = x2
      /\ flags \subseteq all
    BY DEF TypeOK, OnePerLabellerAndGrant, RelA
<1>1. CASE StepKeep
    BY <1>1 DEF StepKeep, OnePerLabellerAndGrant
<1>2. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepNew(nn, bb, rr, tt)
      PROVE  OnePerLabellerAndGrant'
    <2> DEFINE nf == Flag(nn, bb, rr, tt)
    <2>1. nf.norm = nn /\ nf.by = bb /\ nf.g = grant
        BY DEF Flag
    <2>2. \A x \in flags : ~(x.norm = nn /\ x.by = bb /\ x.g = grant)
        BY <1>0, <1>2 DEF StepNew, SameKey
    <2>3. flags' = flags \cup {nf}
        BY <1>2 DEF StepNew
    <2> HIDE DEF nf
    <2> QED
        BY <1>0, <2>1, <2>2, <2>3 DEF OnePerLabellerAndGrant
<1>3. ASSUME NEW nn \in Rows, NEW bb \in Bys, NEW rr \in Recs, NEW tt \in BOOLEAN, StepAbsorb(nn, bb, rr, tt)
      PROVE  OnePerLabellerAndGrant'
    <2>1. \A x \in flags : /\ Ab(x, nn, bb, rr, tt).norm = x.norm /\ Ab(x, nn, bb, rr, tt).by = x.by
                           /\ Ab(x, nn, bb, rr, tt).g = x.g
        BY <1>0, AbsorbFacts DEF Ab
    <2>2. flags' = {Ab(x, nn, bb, rr, tt) : x \in flags}
        BY <1>3 DEF StepAbsorb
    <2> QED
        BY <1>0, <2>1, <2>2 DEF OnePerLabellerAndGrant
<1>4. ASSUME NEW ac \in Actions, StepClose(ac)
      PROVE  OnePerLabellerAndGrant'
    <2>1. \A x \in flags : /\ Cl(x, ac).norm = x.norm /\ Cl(x, ac).by = x.by /\ Cl(x, ac).g = x.g
        BY <1>0, ClFacts
    <2>2. flags' \subseteq {Cl(x, ac) : x \in flags}
        BY <1>4, KeepIs DEF StepClose
    <2> QED
        BY <1>0, <2>1, <2>2 DEF OnePerLabellerAndGrant
<1>5. ASSUME NEW sk \in 1..MaxSkip, NEW DD \in SUBSET flags, StepGrant(sk, DD)
      PROVE  OnePerLabellerAndGrant'
    <2>1. \A x \in flags : /\ Dsp(x, DD).norm = x.norm /\ Dsp(x, DD).by = x.by /\ Dsp(x, DD).g = x.g
        BY <1>0, DspFacts
    <2> DEFINE KK == {Dsp(z, DD) : z \in flags}
               g1 == grant + 1
               r1 == round + sk
    <2>2. flags' = Keep(KK, g1, r1)
        BY <1>5 DEF StepGrant
    <2>3. Keep(KK, g1, r1) \subseteq KK
        <3> HIDE DEF KK, g1, r1
        <3> QED
            BY KeepIs
    <2>4. flags' \subseteq {Dsp(x, DD) : x \in flags}
        BY <2>2, <2>3
    <2> QED
        BY <1>0, <2>1, <2>4 DEF OnePerLabellerAndGrant
<1>6. CASE StepSeat
    BY <1>6 DEF StepSeat, OnePerLabellerAndGrant
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, StepIs

-----------------------------------------------------------------------------
(* The action property: a finding or a fact that is admitted stands when the  *)
(* step ends. The entry it makes or joins is of this grant and this round, so *)
(* it has not lapsed, and no entry of this grant is dispensed. Under M_ORACLE *)
(* it stands if the record is true, which is the case NormFoldNorms_proof.tla *)
(* uses: a breach that is seen is a true record.                              *)
Stands(nn, bb) ==
    \E y \in Standing(flags', grant, round) : y.norm = nn /\ y.by = bb /\ y.g = grant /\ y.rec # "note"

LEMMA RaiseStands ==
    ASSUME TypeOK, RelA, Rnd, Cur, Mut # "M_FIRSTKEPT",
           NEW nn \in Rows, NEW bb \in Bys, NEW rr \in {"finding", "fact"}, NEW tt \in BOOLEAN,
           Raise(nn, bb, rr, tt), Mut = "M_ORACLE" => tt
    PROVE  Stands(nn, bb)
<1> USE MaxGrantPos
<1>0. /\ \A x \in flags : x \in FlagType
      /\ grant \in 1..MaxGrant /\ round \in Nat
      /\ flags' = Admitted(flags, nn, bb, rr, tt)
      /\ rr \in Recs
    BY DEF TypeOK, Raise, Recs
<1>1. ASSUME NEW y \in flags', y.norm = nn, y.by = bb, y.g = grant, y.r = round, y.st = "open", y.rec # "note",
             Mut = "M_ORACLE" => y.tr
      PROVE  Stands(nn, bb)
    <2>1. grant - y.g = 0 /\ round - y.r = 0
        BY <1>0, <1>1
    <2>2. StandP(y, grant, round)
        BY <1>1, <2>1 DEF StandP, Lapsed, Lifted, Age, Decay
    <2>3. y \in Standing(flags', grant, round)
        BY <2>2, StandingIs
    <2> QED
        BY <1>1, <2>3 DEF Stands
<1>2. CASE flags' = flags \cup {Flag(nn, bb, rr, tt)}
    <2> DEFINE nf == Flag(nn, bb, rr, tt)
    <2>1. /\ nf.norm = nn /\ nf.by = bb /\ nf.g = grant /\ nf.r = round /\ nf.st = "open" /\ nf.rec # "note"
          /\ Mut = "M_ORACLE" => nf.tr
          /\ nf \in flags'
        BY <1>2 DEF Flag
    <2> HIDE DEF nf
    <2> QED
        BY <1>1, <2>1
<1>3. CASE /\ flags' = {Ab(x, nn, bb, rr, tt) : x \in flags}
           /\ \E x \in flags : SameKey(x, nn, bb)
    <2>1. PICK x \in flags : SameKey(x, nn, bb)
        BY <1>3
    <2> DEFINE y == Absorb(x, rr, tt)
    <2>2. x \in FlagType /\ x \in all /\ x.norm = nn /\ x.by = bb /\ x.g = grant
        BY <1>0, <2>1 DEF SameKey, RelA
    <2>3. x.r = round /\ x.st # "dispensed"
        BY <1>0, <2>2 DEF Rnd, Cur
    <2>4. x.st \in {"open", "closed"}
        BY <2>2, <2>3 DEF FlagType
    <2>5. /\ y.norm = nn /\ y.by = bb /\ y.g = grant /\ y.r = round /\ y.st = "open" /\ y.rec # "note"
          /\ Mut = "M_ORACLE" => y.tr
        BY <1>0, <2>2, <2>3, <2>4, AbsorbFacts
    <2>6. y \in flags'
        BY <1>3, <2>1 DEF Ab
    <2> HIDE DEF y
    <2> QED
        BY <1>1, <2>5, <2>6
<1> QED
    BY <1>0, <1>2, <1>3, AdmittedIs

LEMMA StandsNext ==
    ASSUME TypeOK, RelA, Rnd, Cur, Mut \notin {"M_ORACLE", "M_FIRSTKEPT"}
    PROVE  \A n \in Rows, b \in {"o", "mech"}, rec \in {"finding", "fact"}, tr \in BOOLEAN :
              Raise(n, b, rec, tr) => Stands(n, b)
BY RaiseStands DEF Bys

-----------------------------------------------------------------------------
(* The theorems. Each takes as hypothesis the mutations that break its        *)
(* property, as the rows of NormFold-results-2026.12.15.txt record them.      *)

THEOREM TypeOKAlways == Spec => []TypeOK
<1>1. Shape => TypeOK
    BY DEF Shape
<1> QED
    BY <1>1, ShapeAlways, PTL

THEOREM CountedInGrantsAlways ==
    ASSUME Mut # "M_ROUNDFIELD"
    PROVE  Spec => []CountedInGrants
<1>1. CountedInGrants
    BY CountedInGrantsState
<1> QED
    BY <1>1, PTL

THEOREM LapseOnlyByTheRowAlways ==
    ASSUME Mut # "M_TABOOLAPSE"
    PROVE  Spec => []LapseOnlyByTheRow
<1>1. LapseOnlyByTheRow
    BY LapseOnlyByTheRowState
<1> QED
    BY <1>1, PTL

THEOREM StandingNeverDroppedAlways ==
    ASSUME Mut \notin {"M_TABOOLAPSE", "M_DROPALL", "M_ORACLE"}
    PROVE  Spec => []StandingNeverDropped
<1>1. Spec => [](Shape /\ RelB)
    BY RelBAlways
<1>2. Shape /\ RelB => StandingNeverDropped
    BY StandingNeverDroppedState
<1> QED
    BY <1>1, <1>2, PTL

THEOREM ClosedOnlyByItsRemedyAlways ==
    ASSUME Mut # "M_CLOSEANY"
    PROVE  Spec => []ClosedOnlyByItsRemedy
<1> DEFINE Inv == Shape /\ ClosedOnlyByItsRemedy
<1>1. Init => Inv
    BY ShapeInit DEF Init, ClosedOnlyByItsRemedy
<1>2. Inv /\ [Next]_vars => Inv'
    BY ShapeNext, ClosedNext DEF Shape
<1>3. Inv => ClosedOnlyByItsRemedy
    OBVIOUS
<1> QED
    BY <1>1, <1>2, <1>3, PTL DEF Spec

THEOREM DispensedOnlyWhereDispensableAlways ==
    ASSUME Mut \notin {"M_DISPENSEANY", "M_PARDON"}
    PROVE  Spec => []DispensedOnlyWhereDispensable
<1> DEFINE Inv == Shape /\ DispensedOnlyWhereDispensable
<1>1. Init => Inv
    BY ShapeInit DEF Init, DispensedOnlyWhereDispensable
<1>2. Inv /\ [Next]_vars => Inv'
    BY ShapeNext, DispensedNext DEF Shape
<1>3. Inv => DispensedOnlyWhereDispensable
    OBVIOUS
<1> QED
    BY <1>1, <1>2, <1>3, PTL DEF Spec

THEOREM NoSelfAttestationAlways ==
    ASSUME Mut # "M_SELFATTEST"
    PROVE  Spec => []NoSelfAttestation
<1>1. Init => NoSelfAttestation
    BY DEF Init, NoEv, NoSelfAttestation
<1>2. NoSelfAttestation /\ [Next]_vars => NoSelfAttestation'
    BY NoSelfNext
<1> QED
    BY <1>1, <1>2, PTL DEF Spec

THEOREM OnePerLabellerAndGrantAlways ==
    ASSUME Mut # "M_NODEDUP"
    PROVE  Spec => []OnePerLabellerAndGrant
<1> DEFINE Inv == Shape /\ OnePerLabellerAndGrant
<1>1. Init => Inv
    BY ShapeInit DEF Init, OnePerLabellerAndGrant
<1>2. Inv /\ [Next]_vars => Inv'
    BY ShapeNext, OnePerNext DEF Shape
<1>3. Inv => OnePerLabellerAndGrant
    OBVIOUS
<1> QED
    BY <1>1, <1>2, <1>3, PTL DEF Spec

THEOREM StateHoldsNoClaimAlways ==
    ASSUME Mut \notin {"M_ORACLE", "M_NODEDUP"}
    PROVE  Spec => []StateHoldsNoClaim
<1>1. Spec => []OnePerLabellerAndGrant
    BY OnePerLabellerAndGrantAlways
<1>2. Shape /\ OnePerLabellerAndGrant => StateHoldsNoClaim
    BY NoClaimState DEF Shape
<1> QED
    BY <1>1, <1>2, ShapeAlways, PTL

THEOREM HistoryIsBoundedAlways ==
    ASSUME Mut \notin {"M_NODROP", "M_DROPATGRANT"}
    PROVE  Spec => []HistoryIsBounded
<1> DEFINE Inv == Shape /\ HB
<1>1. Init => Inv
    BY ShapeInit DEF Init, HB
<1>2. Inv /\ [Next]_vars => Inv'
    BY ShapeNext, HBNext DEF Shape
<1>3. Inv => HistoryIsBounded
    BY HBIs
<1> QED
    BY <1>1, <1>2, <1>3, PTL DEF Spec

THEOREM HorizonLosesNothingAlways ==
    ASSUME Mut \notin {"M_DROPALL", "M_SHORTH"}
    PROVE  Spec => []HorizonLosesNothing
<1>1. Spec => [](Shape /\ RelB)
    BY RelBAlways
<1>2. Shape /\ RelB => HorizonLosesNothing
    BY HorizonState DEF Shape
<1> QED
    BY <1>1, <1>2, PTL

THEOREM EscalationCountsRaisedAlways ==
    ASSUME Mut \notin {"M_ROUNDFIELD", "M_STANDINGCOUNT", "M_SHORTH"}
    PROVE  Spec => []EscalationCountsRaised
<1>1. Shape => EscalationCountsRaised
    BY EscalationState DEF Shape
<1> QED
    BY <1>1, ShapeAlways, PTL

THEOREM AFlagOnlySubtractsAlways ==
    ASSUME Mut # "M_ANYREMEDY"
    PROVE  Spec => []AFlagOnlySubtracts
<1>1. Shape => AFlagOnlySubtracts
    BY AFlagOnlySubtractsState DEF Shape
<1> QED
    BY <1>1, ShapeAlways, PTL

THEOREM RemedyStaysOpenAlways ==
    ASSUME Mut # "M_REFUSEALL"
    PROVE  Spec => []RemedyStaysOpen
<1>1. RemedyStaysOpen
    BY RemedyStaysOpenState
<1> QED
    BY <1>1, PTL

THEOREM TabooLiftedOnlyBySeatingAlways ==
    ASSUME Mut \notin {"M_TABOOLAPSE", "M_DROPALL", "M_PARDON", "M_ORACLE", "M_ANYREMEDY"}
    PROVE  Spec => []TabooLiftedOnlyBySeating
<1> DEFINE Inv == Shape /\ RelB /\ TOpen
<1>1. Init => Inv
    BY ShapeInit DEF Init, RelB, TOpen
<1>2. Inv /\ [Next]_vars => Inv'
    BY ShapeNext, RelBNext, TOpenNext DEF Shape
<1>3. Inv => TabooLiftedOnlyBySeating
    BY TabooState
<1> QED
    BY <1>1, <1>2, <1>3, PTL DEF Spec

(* The action property, with the step's formula named so that the temporal    *)
(* step sees no quantifier.                                                   *)
StandsStep ==
    \A n \in Rows, b \in {"o", "mech"}, rec \in {"finding", "fact"}, tr \in BOOLEAN :
       Raise(n, b, rec, tr) =>
         \E f \in Standing(flags', grant, round) : f.norm = n /\ f.by = b /\ f.g = grant /\ f.rec # "note"

THEOREM AFindingAdmittedStandsAlways ==
    ASSUME Mut \notin {"M_ORACLE", "M_FIRSTKEPT"}
    PROVE  Spec => AFindingAdmittedStands
<1>1. Shape => StandsStep
    BY StandsNext DEF Shape, StandsStep, Stands
<1>2. Spec => [][StandsStep]_vars
    BY <1>1, ShapeAlways, PTL
<1> QED
    BY <1>2 DEF AFindingAdmittedStands, StandsStep

-----------------------------------------------------------------------------
THEOREM SafeAlways ==
    ASSUME Mut = "none"
    PROVE  Spec => []Safe
<1>1. Spec => []TypeOK
    BY TypeOKAlways
<1>2. Spec => []CountedInGrants
    BY CountedInGrantsAlways
<1>3. Spec => []LapseOnlyByTheRow
    BY LapseOnlyByTheRowAlways
<1>4. Spec => []StandingNeverDropped
    BY StandingNeverDroppedAlways
<1>5. Spec => []ClosedOnlyByItsRemedy
    BY ClosedOnlyByItsRemedyAlways
<1>6. Spec => []DispensedOnlyWhereDispensable
    BY DispensedOnlyWhereDispensableAlways
<1>7. Spec => []NoSelfAttestation
    BY NoSelfAttestationAlways
<1>8. Spec => []StateHoldsNoClaim
    BY StateHoldsNoClaimAlways
<1>9. Spec => []HistoryIsBounded
    BY HistoryIsBoundedAlways
<1>10. Spec => []OnePerLabellerAndGrant
    BY OnePerLabellerAndGrantAlways
<1>11. Spec => []HorizonLosesNothing
    BY HorizonLosesNothingAlways
<1>12. Spec => []EscalationCountsRaised
    BY EscalationCountsRaisedAlways
<1>13. Spec => []AFlagOnlySubtracts
    BY AFlagOnlySubtractsAlways
<1>14. Spec => []RemedyStaysOpen
    BY RemedyStaysOpenAlways
<1>15. Spec => []TabooLiftedOnlyBySeating
    BY TabooLiftedOnlyBySeatingAlways
<1> QED
    BY <1>1, <1>2, <1>3, <1>4, <1>5, <1>6, <1>7, <1>8, <1>9, <1>10, <1>11, <1>12, <1>13, <1>14, <1>15,
       PTL DEF Safe

-----------------------------------------------------------------------------
(* Why each mutation must fail: what it admits. The counterexamples are       *)
(* TLC's, in NormFold-results-2026.12.15.txt.                                 *)

(* Age is read from the lease's round number.                                 *)
LEMMA MutRoundField ==
    ASSUME Mut = "M_ROUNDFIELD", NEW x, NEW gr, NEW rd
    PROVE  Age(x, gr, rd) = rd - x.r
BY DEF Age

(* A taboo entry more than a grant old has lapsed.                            *)
LEMMA MutTabooLapse ==
    ASSUME Mut = "M_TABOOLAPSE", NEW x, x.norm = "t", NEW gr, NEW rd, gr - x.g > 1
    PROVE  Lapsed(x, gr, rd)
BY DEF Lapsed, Age

(* The horizon drops by age alone, a standing entry included.                 *)
LEMMA MutDropAll ==
    ASSUME Mut = "M_DROPALL", NEW FF, NEW gr, NEW rd
    PROVE  Keep(FF, gr, rd) = {x \in FF : gr - x.g <= H}
BY DEF Keep

(* Nothing is dropped.                                                        *)
LEMMA MutNoDrop ==
    ASSUME Mut = "M_NODROP", NEW FF, NEW gr, NEW rd
    PROVE  Keep(FF, gr, rd) = FF
BY DEF Keep

(* A closure leaves the horizon unapplied until the next grant.               *)
LEMMA MutDropAtGrant ==
    ASSUME Mut = "M_DROPATGRANT", NEW ac, Admit(ac)
    PROVE  flags' = CloseOn(flags, ac)
BY DEF Admit

(* The load check passes a horizon of nothing.                                *)
LEMMA MutShortH ==
    ASSUME Mut = "M_SHORTH"
    PROVE  Mut = "M_SHORTH" \/ \A n \in Rows : (HasWindow(n) => 0 >= Window(n)) /\ (HasDecay(n) => 0 >= Decay(n))
OBVIOUS

(* Any effect closes an open entry of any row.                                *)
LEMMA MutCloseAny ==
    ASSUME Mut = "M_CLOSEANY", NEW x \in FlagType, x.st = "open", NEW ac \in Effects
    PROVE  Cl(x, ac).st = "closed"
BY DEF Cl, FlagType

(* A Regrant's guard on what it dispenses asks nothing of the row.            *)
LEMMA MutDispenseAny ==
    ASSUME Mut \in {"M_DISPENSEANY", "M_PARDON"}, NEW DD
    PROVE  \A x \in DD : Mut \in {"M_DISPENSEANY", "M_PARDON"} \/ (Dispensable(x.norm) /\ Grade(x.norm) # 3)
OBVIOUS

(* The rule honours any state but open, whatever the row allows.              *)
LEMMA MutHonourAny ==
    ASSUME Mut \in {"M_HONOURANY", "M_PARDON"}, NEW x
    PROVE  Lifted(x) <=> x.st # "open"
BY DEF Lifted

(* The seat's own report is recorded as evidence.                             *)
LEMMA MutSelfAttest ==
    ASSUME Mut = "M_SELFATTEST"
    PROVE  SelfReport <=> /\ ev' = [has |-> TRUE, g |-> grant, by |-> "self"]
                          /\ UNCHANGED <<grant, round, flags, all, raises>>
BY DEF SelfReport

(* The rule passes over every entry that is not true.                         *)
LEMMA MutOracle ==
    ASSUME Mut = "M_ORACLE", NEW FF, NEW gr, NEW rd
    PROVE  \A x \in Standing(FF, gr, rd) : x.tr
BY DEF Standing

(* Every record adds an entry.                                                *)
LEMMA MutNoDedup ==
    ASSUME Mut = "M_NODEDUP", NEW FF, NEW nn, NEW bb, NEW rr, NEW tt
    PROVE  Admitted(FF, nn, bb, rr, tt) = FF \cup {Flag(nn, bb, rr, tt)}
BY DEF Admitted

(* A further record under an entry's key changes nothing.                     *)
LEMMA MutFirstKept ==
    ASSUME Mut = "M_FIRSTKEPT", NEW FF, NEW nn, NEW bb, NEW rr, NEW tt,
           \E x \in FF : SameKey(x, nn, bb)
    PROVE  Admitted(FF, nn, bb, rr, tt) = FF
BY DEF Admitted

(* Escalation counts only what stands.                                        *)
LEMMA MutStandingCount ==
    ASSUME Mut = "M_STANDINGCOUNT", NEW FF, NEW nn, NEW gr, NEW rd
    PROVE  Counted(FF, nn, gr, rd) \subseteq Standing(FF, gr, rd)
BY DEF Counted

(* An action that remedies some standing flag is admitted, whatever else      *)
(* stands.                                                                    *)
LEMMA MutAnyRemedy ==
    ASSUME Mut = "M_ANYREMEDY", NEW FF, NEW ac, NEW gr, NEW rd,
           ~(Stale(gr) /\ ac \in Effects),
           \E x \in Standing(FF, gr, rd) : Remedy(x.norm) = ac
    PROVE  ~Refused(FF, ac, gr, rd)
BY DEF Refused

(* A standing flag at level 3 refuses every action, its remedy included.      *)
LEMMA MutRefuseAll ==
    ASSUME Mut = "M_REFUSEALL", NEW FF, NEW ac, NEW gr, NEW rd,
           \E x \in Standing(FF, gr, rd) : Level(FF, x, gr, rd) = 3
    PROVE  Refused(FF, ac, gr, rd)
BY DEF Refused
=============================================================================
