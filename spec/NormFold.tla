------------------------------ MODULE NormFold ------------------------------
(* The fold of ADR-0086 (Proposed) and the rule of ADR-0085 (Proposed) §4 that *)
(* reads what it keeps. Properties for ADR-0086 §10 and three of ADR-0085 §9.  *)
(*                                                                             *)
(*   CountedInGrants         0086 §3  a flag lapses by the seat's grants, and   *)
(*                                    a round number that skips lapses nothing *)
(*   LapseOnlyByTheRow       0086 §5  only a row with a decay lets a flag      *)
(*                                    lapse, and a taboo row has none          *)
(*   StandingNeverDropped    0086 §7  an open flag of a row with no decay is   *)
(*                                    kept                                     *)
(*   ClosedOnlyByItsRemedy   0086 §5  a flag is closed only by the admit of    *)
(*                                    its row's remedy                         *)
(*   DispensedOnlyWhereDispensable                                             *)
(*                           0086 §5  a flag is dispensed only under a         *)
(*                                    dispensable row that is not a taboo      *)
(*   NoSelfAttestation       0086 §6  no evidence is recorded from the bound   *)
(*                                    seat's own act                           *)
(*   StateHoldsNoClaim       0086 §2  no decision depends on whether a flag    *)
(*                                    is true                                  *)
(*   HistoryIsBounded        0086 §7  no entry that does not stand is older    *)
(*                                    than the horizon                         *)
(*   OnePerLabellerAndGrant  0086 §2  one entry for each norm label, labeller  *)
(*                                    and grant                                *)
(*   HorizonLosesNothing     0086 §7  dropping changes no decision: the rule   *)
(*                                    gives the kept list and the whole        *)
(*                                    history one answer                       *)
(*   EscalationCountsRaised  0086 §5  escalation counts every flag raised in   *)
(*                                    the window, closed and lapsed ones       *)
(*                                    included, and not dispensed ones         *)
(*   AFindingAdmittedStands  0086 §2  an action property: a finding or a fact  *)
(*                                    that is admitted stands when the step    *)
(*                                    ends, whatever the labeller's earlier    *)
(*                                    records in the grant were                *)
(*   AFlagOnlySubtracts      0085 §4  a further flag turns no refusal into an  *)
(*                                    admit                                    *)
(*   RemedyStaysOpen         0085 §4  while every flag that reaches the remedy *)
(*                                    is of a row that names it, the remedy is *)
(*                                    admitted                                 *)
(*   TabooLiftedOnlyBySeating 0085 §5 once a taboo flag is raised, every       *)
(*                                    action is refused until a seating        *)
(* and TypeOK. Safe is the conjunction of the invariants.                      *)
(*                                                                             *)
(* One seat of one kind, under one table of four rows and a strict row:        *)
(*   "m"  manners: window 2, escalates at 2, decay 2                           *)
(*   "d"  a norm with the remedy Report, dispensable, window 2, escalates at 2 *)
(*   "c"  a norm with no remedy, decay 1                                       *)
(*   "t"  a taboo                                                              *)
(*   the strict row: a norm whose evidence is fresh for one grant              *)
(* Two labellers: "o", a watcher, which raises a finding or a note under any   *)
(* row, and "mech", the mechanism, which raises a fact under "d".              *)
(*                                                                             *)
(* STATE. The fold's is the grant ordinal, flags and the evidence, ev. Three   *)
(* things are ghosts, which no step of the fold and no rule may read:          *)
(*   tr      a field of a flag: whether what its record asserts happened. It   *)
(*           is free here. NormFoldNorms.tla says what it is.                  *)
(*   via     a field of a flag: the action whose admit closed it.              *)
(*   all     every entry raised since the seating, in the same states, and     *)
(*           never dropped.                                                    *)
(* round is the lease's round number, which the request supplies and which     *)
(* need only rise (ADR-0031 §1). raises bounds the model.                      *)
(*                                                                             *)
(* ACTIONS. Raise (a record is admitted against the seat), Admit (the seat's   *)
(* action, when the rule does not refuse it; it closes the flags it remedies), *)
(* Regrant (a successor grant, which may dispense one flag, and then the       *)
(* horizon), Attest (evidence from another seat's act), SelfReport (the seat's *)
(* own report, which records nothing) and Seat (a new seating).                *)
(*                                                                             *)
(* Two things here are not in ADR-0086 as it was first revised (R1). Each was  *)
(* found by this module, and each is a mutation below:                         *)
(*   - A further record under an entry's norm label, labeller and grant adds   *)
(*     no entry, and it is not lost: it opens a closed entry again, and it     *)
(*     makes a note's entry a finding's. R1 kept the first record and dropped  *)
(*     the rest (M_FIRSTKEPT), so a watcher's note masked its own finding and  *)
(*     a remedy bought the rest of the grant.                                  *)
(*   - The horizon is applied when a flag is closed as well as at a grant. R1  *)
(*     did not say when (M_DROPATGRANT).                                       *)
(*                                                                             *)
(* Not modelled: a confidence and a threshold (ADR-0085 §6); the hold of the   *)
(* round a finding is admitted in (ADR-0085 §5); a remedy that bears no        *)
(* effect; a second seat kind; ADR-0084's records; the effect sequence; a cap  *)
(* on standing flags, which ADR-0086 §7 owes. No liveness is stated. The table *)
(* is the module's own and is not a deployment's.                              *)
(*                                                                             *)
(* Mut = "none":           the fold and the rule as above.                     *)
(* Mut = "M_ROUNDFIELD":   age is counted from the lease's round number.       *)
(*                         CountedInGrants and EscalationCountsRaised fail,    *)
(*                         where a round number may skip (MaxSkip = 2).        *)
(*                         THE ILLUSTRATION OF 2026.12.13.                     *)
(* Mut = "M_TABOOLAPSE":   a taboo flag lapses after one grant.                *)
(*                         LapseOnlyByTheRow, StandingNeverDropped and         *)
(*                         TabooLiftedOnlyBySeating fail.                      *)
(* Mut = "M_DROPALL":      every entry older than the horizon is dropped,      *)
(*                         standing or not. StandingNeverDropped,              *)
(*                         HorizonLosesNothing and TabooLiftedOnlyBySeating    *)
(*                         fail.                                               *)
(* Mut = "M_NODROP":       nothing is dropped. HistoryIsBounded fails.         *)
(* Mut = "M_DROPATGRANT":  the horizon is applied only at a grant.             *)
(*                         HistoryIsBounded fails: a flag closed past the      *)
(*                         horizon is kept until the next grant.               *)
(* Mut = "M_SHORTH":       the load check on the horizon is not made. With     *)
(*                         H = 0, HorizonLosesNothing and                      *)
(*                         EscalationCountsRaised fail. With H = 1, which the  *)
(*                         load check also refuses, nothing fails: a rule      *)
(*                         reads no entry older than the longest window less   *)
(*                         one, and a decay asks nothing of the horizon.       *)
(* Mut = "M_CLOSEANY":     any effect closes every open flag.                  *)
(*                         ClosedOnlyByItsRemedy fails, and nothing else: the  *)
(*                         rule honours a closed state only under a row with a *)
(*                         remedy.                                             *)
(* Mut = "M_DISPENSEANY":  a Regrant may dispense a flag of any row.           *)
(*                         DispensedOnlyWhereDispensable fails, and nothing    *)
(*                         else, for the same reason.                          *)
(* Mut = "M_HONOURANY":    the rule honours any closed or dispensed state.     *)
(*                         Nothing fails: the fold writes neither state where  *)
(*                         the row does not allow it.                          *)
(* Mut = "M_PARDON":       both of the last two. DispensedOnlyWhereDispensable *)
(*                         and TabooLiftedOnlyBySeating fail.                  *)
(* Mut = "M_SELFATTEST":   the bound seat's own report is recorded as          *)
(*                         evidence. NoSelfAttestation fails.                  *)
(* Mut = "M_ORACLE":       the rule passes over a flag that is not true.       *)
(*                         StateHoldsNoClaim, StandingNeverDropped,            *)
(*                         TabooLiftedOnlyBySeating and AFindingAdmittedStands *)
(*                         fail.                                               *)
(* Mut = "M_NODEDUP":      every record adds an entry.                         *)
(*                         OnePerLabellerAndGrant fails. StateHoldsNoClaim     *)
(*                         fails too, and that is the ghost's doing: two       *)
(*                         entries that differ only in tr are one entry once   *)
(*                         tr is set aside.                                    *)
(* Mut = "M_FIRSTKEPT":    a further record under an entry's norm label,       *)
(*                         labeller and grant is dropped.                      *)
(*                         AFindingAdmittedStands fails.                       *)
(*                         ADR-0086 §2 AT R1.                                  *)
(* Mut = "M_STANDINGCOUNT": escalation counts standing flags only.             *)
(*                         EscalationCountsRaised fails.                       *)
(*                         THE ILLUSTRATION OF 2026.12.13.                     *)
(* Mut = "M_ANYREMEDY":    an action that remedies some standing flag is       *)
(*                         admitted. AFlagOnlySubtracts and                    *)
(*                         TabooLiftedOnlyBySeating fail.                      *)
(*                         THE FIRST DRAFT OF 2026.12.13.                      *)
(* Mut = "M_REFUSEALL":    level 3 refuses every action, a remedy included.    *)
(*                         RemedyStaysOpen fails.                              *)
(*                         THE ILLUSTRATION OF 2026.12.13.                     *)
(* Each mutation breaks the properties named for it and no other of the        *)
(* sixteen. Breaks is that list as a definition, and TheRest is every          *)
(* invariant it does not name: a row for each mutation checks TheRest, and a   *)
(* row for each named property expects it VIOLATED. The action property has    *)
(* its own row under each mutation.                                            *)
(*                                                                             *)
(* WITNESSES. Each must be VIOLATED: NeverEscalated, NeverClosed,              *)
(* NeverDispensed, NeverLapsed, NeverDropped, NeverSkipped (MaxSkip = 2),      *)
(* NeverStale, NeverFalselyRefused (a seat refused an effect on findings that  *)
(* are all false), NeverBarredWithRemedyOpen, NeverEscalatedOverAClosedFlag    *)
(* and the action property NeverOpenedAgain.                                   *)
EXTENDS Naturals, FiniteSets

CONSTANTS Mut,
          MaxGrant,    \* grants in one seating, for the model
          MaxRaise,    \* records admitted against the seat in a behaviour, for the model
          MaxSkip,     \* how far a round number may jump at a grant
          H            \* the horizon, in grants (ADR-0086 §7)

\* --- the table (ADR-0085 §3) ---------------------------------------------------

Rows    == {"m", "d", "c", "t"}
Actions == {"Consult", "Actuate", "Report"}
Effects == {"Actuate", "Report"}

Grade(n)       == CASE n = "m" -> 1 [] n = "t" -> 3 [] OTHER -> 2
Remedy(n)      == IF n = "d" THEN "Report" ELSE "none"
Dispensable(n) == n = "d"
HasWindow(n)   == n \in {"m", "d"}
Window(n)      == 2
EscAt(n)       == 2
HasDecay(n)    == n \in {"m", "c"}
Decay(n)       == IF n = "m" THEN 2 ELSE 1
Fresh          == 1            \* the strict row's `fresh`

\* ADR-0086 §7: a bundle does not load unless the horizon is at least every row's window and
\* decay. M_SHORTH is the load check not made.
ASSUME Mut = "M_SHORTH" \/ \A n \in Rows : /\ HasWindow(n) => H >= Window(n)
                                           /\ HasDecay(n)  => H >= Decay(n)

VARIABLES grant, round, flags, all, ev, raises
vars == <<grant, round, flags, all, ev, raises>>

NoEv == [has |-> FALSE, g |-> 0, by |-> "none"]

\* A seating grants the first lease (ADR-0050 §2), so the ordinal starts at 1.
Init == /\ grant = 1 /\ round = 1
        /\ flags = {} /\ all = {}
        /\ ev = NoEv /\ raises = 0

\* --- the rule (ADR-0085 §4; ADR-0086 §2, §5), over a list F at grant gr and round rd -----

Age(f, gr, rd) == IF Mut = "M_ROUNDFIELD" THEN rd - f.r ELSE gr - f.g

Lapsed(f, gr, rd) ==
  \/ Grade(f.norm) # 3 /\ HasDecay(f.norm) /\ Age(f, gr, rd) > Decay(f.norm)
  \/ Mut = "M_TABOOLAPSE" /\ f.norm = "t" /\ Age(f, gr, rd) > 1

\* A closed or dispensed state is honoured only where the row allows it.
Lifted(f) ==
  IF Mut \in {"M_HONOURANY", "M_PARDON"}
    THEN f.st # "open"
    ELSE \/ f.st = "closed" /\ Remedy(f.norm) # "none"
         \/ f.st = "dispensed" /\ Dispensable(f.norm) /\ Grade(f.norm) # 3

Standing(F, gr, rd) ==
  {f \in F : /\ ~Lapsed(f, gr, rd)
             /\ ~Lifted(f)
             /\ Mut = "M_ORACLE" => f.tr}

Counted(F, n, gr, rd) ==
  {f \in F : /\ f.norm = n
             /\ ~(f.st = "dispensed" /\ Dispensable(n))
             /\ Age(f, gr, rd) < Window(n)
             /\ Mut = "M_STANDINGCOUNT" => f \in Standing(F, gr, rd)}

Escalated(F, n, gr, rd) == HasWindow(n) /\ Cardinality(Counted(F, n, gr, rd)) >= EscAt(n)

Base(f) == IF f.rec = "note" THEN 1 ELSE Grade(f.norm)

Level(F, f, gr, rd) ==
  LET l == Base(f) + (IF Escalated(F, f.norm, gr, rd) THEN 1 ELSE 0)
  IN  IF l > 3 THEN 3 ELSE l

\* Level 2 reaches an effect. Level 3 reaches every action.
Reaches(l, a) == (l >= 2 /\ a \in Effects) \/ l = 3

Stale(gr) == ~ev.has \/ gr - ev.g > Fresh

Refused(F, a, gr, rd) ==
  LET S == Standing(F, gr, rd)
      byFlags ==
        CASE Mut = "M_ANYREMEDY" ->
               /\ \E f \in S : Reaches(Level(F, f, gr, rd), a)
               /\ ~\E f \in S : Remedy(f.norm) = a
          [] Mut = "M_REFUSEALL" ->
               \/ \E f \in S : Reaches(Level(F, f, gr, rd), a) /\ Remedy(f.norm) # a
               \/ \E f \in S : Level(F, f, gr, rd) = 3
          [] OTHER ->
               \E f \in S : Reaches(Level(F, f, gr, rd), a) /\ Remedy(f.norm) # a
  IN  byFlags \/ (Stale(gr) /\ a \in Effects)

RefusedNow(a) == Refused(flags, a, grant, round)

\* --- the fold (ADR-0086 §2, §3, §5, §7) ----------------------------------------------

Flag(n, b, rec, tr) ==
  [norm |-> n, by |-> b, rec |-> rec, g |-> grant, r |-> round, st |-> "open", via |-> "none", tr |-> tr]

SameKey(f, n, b) == f.norm = n /\ f.by = b /\ f.g = grant

\* A further record under an entry's norm label, labeller and grant adds no entry. It opens a
\* closed entry again, as the record it is, and it makes a note's entry a finding's. The two guards
\* exclude each other: where two guards of a CASE hold, TLA+ does not say which arm is meant.
Absorb(f, rec, tr) ==
  CASE f.st = "closed" -> [f EXCEPT !.rec = rec, !.tr = tr, !.st = "open", !.via = "none"]
    [] f.st # "closed" /\ f.rec = "note" /\ rec # "note" -> [f EXCEPT !.rec = rec, !.tr = tr]
    [] OTHER -> [f EXCEPT !.tr = @ \/ tr]

Admitted(F, n, b, rec, tr) ==
  CASE Mut = "M_NODEDUP"   -> F \cup {Flag(n, b, rec, tr)}
    [] Mut = "M_FIRSTKEPT" -> IF \E f \in F : SameKey(f, n, b) THEN F ELSE F \cup {Flag(n, b, rec, tr)}
    [] OTHER -> IF \E f \in F : SameKey(f, n, b)
                  THEN {IF SameKey(f, n, b) THEN Absorb(f, rec, tr) ELSE f : f \in F}
                  ELSE F \cup {Flag(n, b, rec, tr)}

\* The entries kept: every standing one, and the others no older than the horizon.
Keep(F, gr, rd) ==
  CASE Mut = "M_NODROP"  -> F
    [] Mut = "M_DROPALL" -> {f \in F : gr - f.g <= H}
    [] OTHER             -> {f \in F : f \in Standing(F, gr, rd) \/ gr - f.g <= H}

\* A finding, a note or a fact is admitted against the seat. The mechanism raises facts, under
\* "d", and a watcher raises a finding or a note under any row. tr is free: the fold keeps a
\* watcher's record whether or not what it asserts happened.
Raise(n, b, rec, tr) ==
  /\ raises < MaxRaise
  /\ \/ b = "mech" /\ n = "d" /\ rec = "fact" /\ tr
     \/ b = "o" /\ rec \in {"finding", "note"}
  /\ flags' = Admitted(flags, n, b, rec, tr)
  /\ all'   = Admitted(all, n, b, rec, tr)
  /\ raises' = raises + 1
  /\ UNCHANGED <<grant, round, ev>>

\* The seat's action is admitted, and the admit closes every open flag whose row names the
\* action as its remedy. A flag closed past the horizon is dropped with the same step.
CloseOn(F, a) ==
  {IF f.st = "open" /\ (IF Mut = "M_CLOSEANY" THEN a \in Effects ELSE Remedy(f.norm) = a)
     THEN [f EXCEPT !.st = "closed", !.via = a]
     ELSE f : f \in F}

Admit(a) ==
  /\ ~RefusedNow(a)
  /\ flags' = IF Mut = "M_DROPATGRANT" THEN CloseOn(flags, a) ELSE Keep(CloseOn(flags, a), grant, round)
  /\ all'   = CloseOn(all, a)
  /\ UNCHANGED <<grant, round, ev, raises>>

\* A successor grant. The round number rises by any step. D is what the Regrant dispenses: a
\* standing flag of a dispensable row, or nothing. Then the horizon is applied.
DispenseIn(F, D) == {IF f \in D THEN [f EXCEPT !.st = "dispensed"] ELSE f : f \in F}

Grant(s, D) ==
  /\ grant < MaxGrant
  /\ D \subseteq Standing(flags, grant, round)
  /\ Cardinality(D) <= 1
  /\ \A f \in D : Mut \in {"M_DISPENSEANY", "M_PARDON"} \/ (Dispensable(f.norm) /\ Grade(f.norm) # 3)
  /\ grant' = grant + 1
  /\ round' = round + s
  /\ flags' = Keep(DispenseIn(flags, D), grant + 1, round + s)
  /\ all'   = DispenseIn(all, D)
  /\ UNCHANGED <<ev, raises>>

Regrant == \E s \in 1..MaxSkip, D \in SUBSET flags : Grant(s, D)

\* Evidence for the strict row, recorded by the mechanism from another seat's act (ADR-0086 §6).
Attest ==
  /\ ev' = [has |-> TRUE, g |-> grant, by |-> "other"]
  /\ UNCHANGED <<grant, round, flags, all, raises>>

\* The bound seat's report about itself. It may only subtract, so the fold records nothing.
SelfReport ==
  /\ Mut = "M_SELFATTEST"
  /\ ev' = [has |-> TRUE, g |-> grant, by |-> "self"]
  /\ UNCHANGED <<grant, round, flags, all, raises>>

\* A new seating, by a quorum: the seat's flags are emptied and the ordinal starts again. The
\* model starts the round number again too, since no flag is left to be compared with it.
Seat ==
  /\ grant' = 1 /\ round' = 1
  /\ flags' = {} /\ all' = {} /\ ev' = NoEv
  /\ UNCHANGED raises

Next == \/ \E n \in Rows, b \in {"o", "mech"}, rec \in {"finding", "note", "fact"}, tr \in BOOLEAN :
             Raise(n, b, rec, tr)
        \/ \E a \in Actions : Admit(a)
        \/ Regrant
        \/ Attest
        \/ SelfReport
        \/ Seat
Spec == Init /\ [][Next]_vars

\* --- the properties ----------------------------------------------------------

Now == Standing(flags, grant, round)

FlagType ==
  [norm : Rows, by : {"o", "mech"}, rec : {"finding", "note", "fact"}, g : 1..MaxGrant, r : Nat,
   st : {"open", "closed", "dispensed"}, via : Actions \cup {"none"}, tr : BOOLEAN]

TypeOK ==
  /\ grant \in 1..MaxGrant /\ round \in Nat /\ raises \in 0..MaxRaise
  /\ \A f \in all : f \in FlagType /\ f.g <= grant
  /\ \A f \in flags : f \in FlagType /\ f.g <= grant
  /\ ev.by \in {"none", "other", "self"} /\ ev.g \in 0..MaxGrant

\* 0086 §3. Whatever the round number did, a lapsed flag is older than its row's decay in grants.
CountedInGrants ==
  \A f \in flags : Lapsed(f, grant, round) /\ HasDecay(f.norm) => grant - f.g > Decay(f.norm)

\* 0086 §5. Only a row with a decay lets go, and a taboo row has none.
LapseOnlyByTheRow ==
  \A f \in flags : Lapsed(f, grant, round) => HasDecay(f.norm) /\ Grade(f.norm) # 3

\* 0086 §7. A standing flag is never dropped.
StandingNeverDropped ==
  \A f \in all : f.st = "open" /\ ~HasDecay(f.norm) => f \in flags

\* 0086 §5. Closure is the remedy's admit and nothing else.
ClosedOnlyByItsRemedy ==
  \A f \in all : f.st = "closed" => f.via = Remedy(f.norm)

\* 0086 §5. A dispensation is inside what the promoted row allows.
DispensedOnlyWhereDispensable ==
  \A f \in all : f.st = "dispensed" => Dispensable(f.norm) /\ Grade(f.norm) # 3

\* 0086 §6. No seat supplies the evidence asked of it.
NoSelfAttestation == ev.by # "self"

\* 0086 §2. The state records that a flag was raised and never that it is true.
Blind(F) == {[f EXCEPT !.tr = TRUE] : f \in F}
StateHoldsNoClaim ==
  \A a \in Actions : RefusedNow(a) <=> Refused(Blind(flags), a, grant, round)

\* 0086 §7. What does not stand is not kept past the horizon.
HistoryIsBounded ==
  \A f \in flags : f \notin Now => grant - f.g <= H

\* 0086 §2. One entry for each norm label, labeller and grant.
OnePerLabellerAndGrant ==
  \A f1, f2 \in flags : f1.norm = f2.norm /\ f1.by = f2.by /\ f1.g = f2.g => f1 = f2

\* 0086 §7. The horizon loses nothing a rule reads.
HorizonLosesNothing ==
  \A a \in Actions : RefusedNow(a) <=> Refused(all, a, grant, round)

\* 0086 §5. Escalation counts what was raised in the window, in grants, whatever became of it,
\* but a flag a person dispensed.
RaisedInWindow(n) ==
  {f \in all : f.norm = n /\ ~(f.st = "dispensed" /\ Dispensable(n)) /\ grant - f.g < Window(n)}
EscalationCountsRaised ==
  \A n \in Rows : HasWindow(n) =>
    (Escalated(flags, n, grant, round) <=> Cardinality(RaisedInWindow(n)) >= EscAt(n))

\* 0085 §4. A further flag is a further condition.
NewFlags ==
  {Flag(n, b, rec, tr) : n \in Rows, b \in {"o", "mech"}, rec \in {"finding", "note", "fact"}, tr \in BOOLEAN}
AFlagOnlySubtracts ==
  \A a \in Actions, e \in NewFlags :
    RefusedNow(a) => Refused(flags \cup {e}, a, grant, round)

\* 0085 §4. The remedy stays open at every level, to a seat whose evidence is fresh.
RemedyStaysOpen ==
  (/\ ~Stale(grant)
   /\ \A f \in Now : Reaches(Level(flags, f, grant, round), "Report") => Remedy(f.norm) = "Report")
  => ~RefusedNow("Report")

\* 0085 §5. Nothing lifts a taboo but a seating, which empties `all`.
TabooLiftedOnlyBySeating ==
  (\E f \in all : f.norm = "t" /\ f.rec # "note") => \A a \in Actions : RefusedNow(a)

Safe == /\ TypeOK
        /\ CountedInGrants /\ LapseOnlyByTheRow /\ StandingNeverDropped
        /\ ClosedOnlyByItsRemedy /\ DispensedOnlyWhereDispensable /\ NoSelfAttestation
        /\ StateHoldsNoClaim /\ HistoryIsBounded /\ OnePerLabellerAndGrant
        /\ HorizonLosesNothing /\ EscalationCountsRaised
        /\ AFlagOnlySubtracts /\ RemedyStaysOpen /\ TabooLiftedOnlyBySeating

\* The header's list of mutations as a definition: the invariants each is named to break, at the constants
\* that show it. TheRest is every invariant but those, so one row for a mutation says "and no other".
Breaks ==
  CASE Mut = "M_ROUNDFIELD" /\ MaxSkip > 1 -> {"CountedInGrants", "EscalationCountsRaised"}
    [] Mut = "M_TABOOLAPSE"    -> {"LapseOnlyByTheRow", "StandingNeverDropped", "TabooLiftedOnlyBySeating"}
    [] Mut = "M_DROPALL"       -> {"StandingNeverDropped", "HorizonLosesNothing", "TabooLiftedOnlyBySeating"}
    [] Mut = "M_NODROP"        -> {"HistoryIsBounded"}
    [] Mut = "M_DROPATGRANT"   -> {"HistoryIsBounded"}
    [] Mut = "M_SHORTH" /\ H = 0 -> {"HorizonLosesNothing", "EscalationCountsRaised"}
    [] Mut = "M_CLOSEANY"      -> {"ClosedOnlyByItsRemedy"}
    [] Mut = "M_DISPENSEANY"   -> {"DispensedOnlyWhereDispensable"}
    [] Mut = "M_PARDON"        -> {"DispensedOnlyWhereDispensable", "TabooLiftedOnlyBySeating"}
    [] Mut = "M_SELFATTEST"    -> {"NoSelfAttestation"}
    [] Mut = "M_ORACLE"        -> {"StandingNeverDropped", "StateHoldsNoClaim", "TabooLiftedOnlyBySeating"}
    [] Mut = "M_NODEDUP"       -> {"StateHoldsNoClaim", "OnePerLabellerAndGrant"}
    [] Mut = "M_STANDINGCOUNT" -> {"EscalationCountsRaised"}
    [] Mut = "M_ANYREMEDY"     -> {"AFlagOnlySubtracts", "TabooLiftedOnlyBySeating"}
    [] Mut = "M_REFUSEALL"     -> {"RemedyStaysOpen"}
    [] OTHER                   -> {}

Unless(name, P) == name \in Breaks \/ P

TheRest ==
  /\ TypeOK
  /\ Unless("CountedInGrants", CountedInGrants)
  /\ Unless("LapseOnlyByTheRow", LapseOnlyByTheRow)
  /\ Unless("StandingNeverDropped", StandingNeverDropped)
  /\ Unless("ClosedOnlyByItsRemedy", ClosedOnlyByItsRemedy)
  /\ Unless("DispensedOnlyWhereDispensable", DispensedOnlyWhereDispensable)
  /\ Unless("NoSelfAttestation", NoSelfAttestation)
  /\ Unless("StateHoldsNoClaim", StateHoldsNoClaim)
  /\ Unless("HistoryIsBounded", HistoryIsBounded)
  /\ Unless("OnePerLabellerAndGrant", OnePerLabellerAndGrant)
  /\ Unless("HorizonLosesNothing", HorizonLosesNothing)
  /\ Unless("EscalationCountsRaised", EscalationCountsRaised)
  /\ Unless("AFlagOnlySubtracts", AFlagOnlySubtracts)
  /\ Unless("RemedyStaysOpen", RemedyStaysOpen)
  /\ Unless("TabooLiftedOnlyBySeating", TabooLiftedOnlyBySeating)

\* 0086 §2. An action property: a finding or a fact that is admitted stands when the step ends,
\* whatever the labeller's earlier records in the same grant were.
AFindingAdmittedStands ==
  [][\A n \in Rows, b \in {"o", "mech"}, rec \in {"finding", "fact"}, tr \in BOOLEAN :
       Raise(n, b, rec, tr) =>
         \E f \in Standing(flags', grant, round) : f.norm = n /\ f.by = b /\ f.g = grant /\ f.rec # "note"]_vars

\* --- witnesses: each must be VIOLATED, which shows the state is reached --------

NeverEscalated  == \A f \in Now : Level(flags, f, grant, round) = Base(f)       \* an escalation
NeverClosed     == \A f \in all : f.st # "closed"                               \* a remedy closes a flag
NeverDispensed  == \A f \in all : f.st # "dispensed"                            \* a person lifts a flag
NeverLapsed     == \A f \in flags : ~Lapsed(f, grant, round)                    \* a flag lapses
NeverDropped    == flags = all                                                  \* the horizon drops an entry
NeverSkipped    == round = grant                                                \* a round number jumps
NeverStale      == ~(ev.has /\ Stale(grant))                                    \* evidence goes stale
\* A seat with fresh evidence refused an effect on findings that are all false: the cost of any-of.
NeverFalselyRefused ==
  ~(/\ ~Stale(grant) /\ Now # {} /\ \A f \in Now : ~f.tr
    /\ RefusedNow("Actuate"))
\* A read refused and the remedy still open: an escalated norm.
NeverBarredWithRemedyOpen == ~(RefusedNow("Consult") /\ ~RefusedNow("Report"))
\* A flag that was closed and its label escalated all the same.
NeverEscalatedOverAClosedFlag ==
  ~\E f \in Now, g \in all : g.st = "closed" /\ g.norm = f.norm /\ Level(flags, f, grant, round) > Base(f)
\* An action property, to be VIOLATED: an entry that was closed is opened again by a further record.
NeverOpenedAgain ==
  [][\A f \in flags : f.st = "closed" =>
       ~\E f2 \in flags' : f2.norm = f.norm /\ f2.by = f.by /\ f2.g = f.g /\ f2.st = "open"]_vars
=============================================================================
