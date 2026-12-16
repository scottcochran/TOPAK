---------------------------- MODULE NormFoldNorms ----------------------------
(* What the fold of NormFold.tla leaves to its actors, in the form of the      *)
(* gov-tla repository's GovernmentNorms.tla (read at 28942e6).                 *)
(*                                                                             *)
(* NormFold.tla is extended and not edited. In it the mechanism keeps what it  *)
(* is given: a watcher's record is admitted whether or not what it asserts     *)
(* happened, and a breach nobody records is not in the state. That module's    *)
(* properties are therefore about flags. None says that a seat which breaches  *)
(* a row is held, or that a seat which is held breached one. Those rest on the *)
(* seat and on its watchers, and this module says on which.                    *)
(*                                                                             *)
(* A NORM, in gov-tla's sense, is a guard the mechanism does not impose. Norms *)
(* is the set in force. With a norm in Norms its guard holds; without it the   *)
(* act it forbids is possible, and the rows say which properties then fail. A  *)
(* property that holds whatever Norms is rests on the mechanism. A property    *)
(* that fails without a norm rests on the actor the norm binds. A norm is not  *)
(* a mutation: a mutation removes a guard the mechanism has, and Mut keeps its *)
(* meaning from NormFold.                                                      *)
(*                                                                             *)
(* A row of the table (ADR-0085 §3) is a norm in this sense, on the seat. A    *)
(* regimented taboo (ADR-0085 §2) is not: the mechanism or the floor imposes   *)
(* it, and removing it is a mutation of the module that states it.             *)
(*                                                                             *)
(*   KeepTheTable       the seat breaches no row of the table.                 *)
(*   KeepTheUntested    the seat breaches no norm that is declared and that    *)
(*                      nothing can test ("u": ADR-0085 §8). No row names it   *)
(*                      and no watcher can raise a flag for it.                *)
(*   RaiseOnlyBreaches  a watcher raises a finding or a note only under a row  *)
(*                      the seat has breached.                                 *)
(*   RaiseEveryBreach   a watcher raises a finding with every breach of a row  *)
(*                      it watches.                                            *)
(*                                                                             *)
(* STATE added to NormFold's:                                                  *)
(*   breached   the rows, and "u", that the seat has breached in this seating. *)
(*              Only Breach adds to it, and a seating empties it with the      *)
(*              seat's flags. It is a ghost: no step of the fold reads it.     *)
(* The ghost tr of a flag, which NormFold leaves free, is fixed here: a        *)
(* watcher's record is true if the seat has breached its row in this seating.  *)
(*                                                                             *)
(* ACTIONS. Every step of NormFold's Next is a step here with breached         *)
(* unchanged, but two: a watcher's Raise, which RaiseOnlyBreaches guards, and  *)
(* the mechanism's Raise of a fact, which happens only in a Breach. One action *)
(* is new:                                                                     *)
(*   Breach(n, seen)  the seat breaches n. Enabled only without KeepTheTable   *)
(*            (KeepTheUntested for "u"). If seen, the step is also a Raise:    *)
(*            the mechanism's fact for a row its own fold states ("d"), a      *)
(*            watcher's finding for any other. A breach of "d" is always seen. *)
(*            A breach of another row is seen if RaiseEveryBreach is in force  *)
(*            and may be seen or not without it. A breach of "u" is never      *)
(*            seen. Like gov-tla's Defy it records the act and no effect of    *)
(*            it.                                                              *)
(* Every step here is a step of NormFold or leaves its variables unchanged,    *)
(* whatever Norms is (StepsAreTheFolds, checked). That is where this module    *)
(* parts from gov-tla's. There Defy is no step of the law, the refinement      *)
(* needs the norm, and ActsFollowEdges fails without it. Here the mechanism is *)
(* a reference monitor: a breach is not an act it admits or refuses. It is     *)
(* something the mechanism is told of, or is not. So no property of NormFold   *)
(* can fail for want of a norm, and what a norm's absence costs is stated      *)
(* only by the properties this module adds.                                    *)
(*                                                                             *)
(* PROPERTIES.                                                                 *)
(*   TableKept          no row is breached. KeepTheTable's own property: it    *)
(*                      must HOLD with the norm and FAIL without it.           *)
(*   UntestedKept       "u" is not breached. KeepTheUntested's own.            *)
(*   EveryFlagIsFounded every entry's record is true. RaiseOnlyBreaches's own. *)
(*   EveryBreachIsFlagged  every breached row has a true entry.                *)
(*                      RaiseEveryBreach's own.                                *)
(*   NoRefusalWithoutABreach  a seat that has breached no row, and whose       *)
(*                      evidence is fresh, is refused nothing. Rests on        *)
(*                      RaiseOnlyBreaches.                                     *)
(*   ATabooBreachBarsTheSeat  once the seat has breached the taboo row, every  *)
(*                      action is refused. Rests on RaiseEveryBreach.          *)
(*   MechanismRowsNeedNoWatcher  every breach of a row the mechanism's fold    *)
(*                      states has an entry. Whatever Norms is.                *)
(*   ABreachSeenIsHeld  an action property: a breach that is seen leaves a     *)
(*                      standing flag of its row when the step ends. Whatever  *)
(*                      Norms is.                                              *)
(*   TheUntestedIsUnseen  an action property: a breach of "u" changes nothing  *)
(*                      the fold holds. Whatever Norms is. It is the form of a *)
(*                      declared hypothesis: UntestedKept fails without the    *)
(*                      norm and no other property here notices.               *)
(*   NothingToFold      no flag is ever raised. It holds exactly where         *)
(*                      KeepTheTable and RaiseOnlyBreaches are both in force:  *)
(*                      the fold then has nothing to do.                       *)
(*   StepsAreTheFolds   NormFold's Spec, as a property of this one.            *)
(* and every property of NormFold.tla, checked again here under each setting.  *)
(*                                                                             *)
(* THE ROWS run eight settings: every norm in force; each one alone left out;  *)
(* KeepTheTable left out with each watcher's norm; and none in force. What     *)
(* they show, at Mut = "none":                                                 *)
(*   - each norm's own property holds with it and fails without it, but        *)
(*     EveryBreachIsFlagged, which needs a breach to fail;                     *)
(*   - NoRefusalWithoutABreach fails exactly where RaiseOnlyBreaches is out,   *)
(*     and ATabooBreachBarsTheSeat exactly where RaiseEveryBreach and          *)
(*     KeepTheTable both are;                                                  *)
(*   - without KeepTheUntested, UntestedKept fails and nothing else does;      *)
(*   - every property of NormFold, MechanismRowsNeedNoWatcher,                 *)
(*     ABreachSeenIsHeld, TheUntestedIsUnseen and StepsAreTheFolds hold under  *)
(*     all eight.                                                              *)
(*                                                                             *)
(* One combination is a row, as M_UPHOLD is in gov-tla: with KeepTheTable in   *)
(* force EveryBreachIsFlagged holds without RaiseEveryBreach. A miss needs a   *)
(* breach. And one mutation of NormFold is run here, M_FIRSTKEPT. Under it     *)
(* ABreachSeenIsHeld fails with every watcher's norm in force; and with        *)
(* RaiseEveryBreach in force and RaiseOnlyBreaches not, EveryBreachIsFlagged   *)
(* and ATabooBreachBarsTheSeat fail, since a watcher's own false note masks    *)
(* its finding. A norm that is kept does not stand in for a guard the          *)
(* mechanism lacks.                                                            *)
(*                                                                             *)
(* WITNESSES. Each must be VIOLATED: without KeepTheTable one NeverBreached... *)
(* for each row; without KeepTheUntested NeverBreachedU; with only             *)
(* KeepTheTable left out, NeverHeldForABreach, NeverAnswered (a breach, its    *)
(* flag, and the remedy that closes it) and six of NormFold's witnesses, so    *)
(* each movement of the fold is reached by a seat that breaches under watchers *)
(* that keep their norms; and without RaiseEveryBreach NeverActsOverABreach    *)
(* (the seat breaches "c", nobody sees it, and an effect is admitted to it),   *)
(* which HOLDS with that norm.                                                 *)
(*                                                                             *)
(* No fairness is put on Breach, or on anything: nobody is obliged to breach a *)
(* row, and NormFold has no liveness property.                                 *)
(*                                                                             *)
(* ABSTRACTED. When a breach happened: a record is true of a row the seat has  *)
(* breached at any grant of the seating. The time between a breach and its     *)
(* finding: a breach that is seen is flagged in the same step. No watcher is   *)
(* that quick. Coupling bounds a cell Observer's lag by the round (ADR-0039    *)
(* §2), and nothing bounds a correlator's.                                     *)
(* Whether a remedy that is admitted is true, whether a person dispenses with  *)
(* cause, and whether another seat's evidence is true: each would be a further *)
(* norm, and none is here. Not modelled, and no claim either way: whether any  *)
(* seat breaches a row or any watcher raises what did not happen.              *)
EXTENDS NormFold

CONSTANT Norms        \* the norms in force

AllNorms == {"KeepTheTable", "KeepTheUntested", "RaiseOnlyBreaches", "RaiseEveryBreach"}

ASSUME NormsAreKnown == Norms \subseteq AllNorms

VARIABLE breached     \* what the seat has breached in this seating

normVars == <<vars, breached>>

Untested == {"u"}             \* declared, and in no row
MechRows == {"d"}             \* rows whose breach the mechanism's own fold states

NormTypeOK == TypeOK /\ breached \subseteq Rows \cup Untested

NormInit == Init /\ breached = {}

\* A norm's guard: required while the norm is in force, and by nothing else.
Abides(n, guard) == n \in Norms => guard

-----------------------------------------------------------------------------
(* The act the seat's norms forbid                                           *)

Breach(n, seen) ==
  /\ IF n \in Untested
       THEN Abides("KeepTheUntested", FALSE) /\ ~seen
       ELSE /\ Abides("KeepTheTable", FALSE)
            /\ IF n \in MechRows THEN seen ELSE Abides("RaiseEveryBreach", seen)
  /\ breached' = breached \cup {n}
  /\ IF seen
       THEN IF n \in MechRows THEN Raise(n, "mech", "fact", TRUE)
                              ELSE Raise(n, "o", "finding", TRUE)
       ELSE UNCHANGED vars

-----------------------------------------------------------------------------
(* The fold's steps, with the watcher's norm on what it raises               *)

\* A watcher's record, on its own word. It is true if the seat has breached the row.
NormRaise(n, rec) ==
  /\ Raise(n, "o", rec, n \in breached)
  /\ Abides("RaiseOnlyBreaches", n \in breached)
  /\ UNCHANGED breached

OtherFoldStep ==
  /\ \/ \E a \in Actions : Admit(a)
     \/ Regrant
     \/ Attest
     \/ SelfReport
  /\ UNCHANGED breached

NormSeat == Seat /\ breached' = {}

NormNext ==
  \/ \E n \in Rows \cup Untested, seen \in BOOLEAN : Breach(n, seen)
  \/ \E n \in Rows, rec \in {"finding", "note"} : NormRaise(n, rec)
  \/ OtherFoldStep
  \/ NormSeat

NormSpec == NormInit /\ [][NormNext]_normVars

-----------------------------------------------------------------------------
(* The norms' own properties                                                 *)

TableKept    == breached \cap Rows = {}
UntestedKept == breached \cap Untested = {}

EveryFlagIsFounded == \A f \in all : f.tr

Flagged(n) == \E f \in all : f.norm = n /\ f.tr
EveryBreachIsFlagged == \A n \in breached \cap Rows : Flagged(n)

(* What rests on them                                                        *)

NoRefusalWithoutABreach ==
  TableKept /\ ~Stale(grant) => \A a \in Actions : ~RefusedNow(a)

ATabooBreachBarsTheSeat ==
  "t" \in breached => \A a \in Actions : RefusedNow(a)

(* What rests on the mechanism alone                                         *)

MechanismRowsNeedNoWatcher == \A n \in breached \cap MechRows : Flagged(n)

ABreachSeenIsHeld ==
  [][\A n \in Rows : Breach(n, TRUE) =>
       \E f \in Standing(flags', grant, round) : f.norm = n /\ f.g = grant /\ f.rec # "note"]_normVars

TheUntestedIsUnseen ==
  [][(\E n \in Untested : n \in breached' \ breached) => UNCHANGED vars]_normVars

NothingToFold == all = {}

\* Every step is a step of the fold or leaves the fold's variables as they were.
StepsAreTheFolds == Spec

-----------------------------------------------------------------------------
(* Witnesses: each must be VIOLATED                                          *)

NeverBreachedM == "m" \notin breached
NeverBreachedD == "d" \notin breached
NeverBreachedC == "c" \notin breached
NeverBreachedT == "t" \notin breached
NeverBreachedU == "u" \notin breached

\* A breach, its flag, and an effect refused for it.
NeverHeldForABreach ==
  ~(~Stale(grant) /\ \E f \in Now : f.tr /\ f.norm \in breached /\ RefusedNow("Actuate"))

\* A breach, its flag, and the remedy that closed it.
NeverAnswered == ~\E f \in all : f.tr /\ f.norm \in breached /\ f.st = "closed"

\* The ring: the seat breaches a row nobody sees, and an effect is admitted to it.
NeverActsOverABreach ==
  ~("c" \in breached /\ ~Flagged("c") /\ ~RefusedNow("Actuate"))

=============================================================================
