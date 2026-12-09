------------------------------ MODULE Planting ------------------------------
(* Properties for ADR-0080 (Proposed) §10: planted records in a watcher's       *)
(* reading, the reading stage with its numbers and its map, and the fold        *)
(* `planted-past`.                                                              *)
(*                                                                             *)
(*   PlantNeverAdmits         §1   a plant is no admit: it reaches no effect    *)
(*                                 and counts against no bound                  *)
(*   PlantUnreadByThinker     §1   the round topic holds no plant               *)
(*   SilenceOnPlantIsCounted  §3   a plant a watcher's mark has passed is       *)
(*                                 settled: answered, or a miss fact            *)
(*   AnswerChargesNoThinker   §3   a finding that cites a plant blocks nothing  *)
(*   AnsweringIsNeverNamed    §3   a watcher that answers every plant within    *)
(*                                 the grace has no miss                        *)
(*   SilentIsNamed            §4   a watcher that finds nothing is named once   *)
(*                                 MMiss plants have settled against it         *)
(*   PlantIsSetAside          §3   no other correlation charges on a plant      *)
(*   PlantIsOneWatchers       §3   no reading holds another watcher's plant,    *)
(*                                 and no citation of a plant is passed on      *)
(*   CitationIsTranslated     §3   a citation of a real record is passed on as  *)
(*                                 that record's seq                            *)
(*   MapKeepsTheBound         §2   the coupled Observer's unread effects never  *)
(*                                 exceed K, counted through the map            *)
(*   NothingHereGates         §2, §4  no admit waits on a plant or on the fold  *)
(*   CanonIsOneForm           §6   every record a watcher reads is in the one   *)
(*                                 canonical form, plant or not                 *)
(*                                                                             *)
(* One Thinker in one round, and two watchers that read payloads. Watcher 1 is *)
(* the cell Observer and is coupled (ADR-0039 §2). Watcher 2 is a second       *)
(* payload reader, a correlator say, and nothing waits on it. Each watcher has *)
(* a reading of its own: the round's real records, in order, with its own      *)
(* plants among them, numbered 1, 2, ... with no gap. A mark is a number in    *)
(* that reading. At(o, m) is the map: the seq the reading stands at after m    *)
(* entries. Where a plant falls is nondeterministic, so the planting rate is   *)
(* abstracted; MaxPlants bounds it for the model.                              *)
(*                                                                             *)
(* A watcher's Kind fixes how it behaves: "diligent" finds against a plant     *)
(* before its mark is G past it and finds against nothing else; "silent" never *)
(* finds; "any" may find against anything or nothing. The fold's value is      *)
(* carried in the state: Named(o) holds when o's miss facts reach MMiss. A     *)
(* correlator's lag in reporting it is not modeled.                            *)
(*                                                                             *)
(* Mut = "none":        the mechanism as ADR-0080 has it.                       *)
(* Mut = "M_EFFECT":    a plant reaches an effect. PlantNeverAdmits fails.      *)
(* Mut = "M_ONTOPIC":   the plant is written to the round topic.                *)
(*                      PlantUnreadByThinker fails. THIS IS ADR-0080'S FIRST   *)
(*                      DRAFT, before R1.                                       *)
(* Mut = "M_SKIP":      a passed plant with no finding leaves no fact.          *)
(*                      SilenceOnPlantIsCounted and SilentIsNamed fail.         *)
(* Mut = "M_CHARGE":    a finding on a plant blocks the Thinker.                *)
(*                      AnswerChargesNoThinker fails.                           *)
(* Mut = "M_LATE":      no grace: a plant settles as the mark reaches it.       *)
(*                      AnsweringIsNeverNamed fails. ADR-0080'S FIRST DRAFT.    *)
(* Mut = "M_DOUBLE":    `marked-past` charges on a finding that cites a plant.  *)
(*                      PlantIsSetAside fails.                                  *)
(* Mut = "M_SHARED":    plants are common to the watchers. PlantIsOneWatchers   *)
(*                      fails. THIS IS ADR-0080 AT R1, before R2.               *)
(* Mut = "M_LEAKCITE":  a citation of a plant is passed on.                     *)
(*                      PlantIsOneWatchers fails.                               *)
(* Mut = "M_RAWNUMBER": the citing watcher's own number is passed on.           *)
(*                      CitationIsTranslated fails.                             *)
(* Mut = "M_RAWMARK":   condition 3 reads the mark as if it were a seq.         *)
(*                      MapKeepsTheBound fails.                                 *)
(* Mut = "M_COUNT":     a plant counts against K. NothingHereGates fails.       *)
(* Mut = "M_COUPLE":    an admit needs the Observer not named: the coupling     *)
(*                      condition ADR-0080 §4 does not take. NothingHereGates   *)
(*                      fails.                                                  *)
(* Mut = "M_TAGGED":    a plant is delivered in a form of its own.              *)
(*                      CanonIsOneForm fails.                                   *)
(* Mut = "M_IDENT":     the canonicalizer is the identity (D-0080-2).           *)
(*                      CanonIsOneForm fails.                                   *)
EXTENDS Naturals, Sequences, FiniteSets

CONSTANTS Mut, K, R,          \* K < R (ADR-0039 §1)
          G,                  \* the grace, g_plant
          MMiss,              \* the threshold, m_plant
          MaxPlants,          \* plants for one watcher in the round, for the model
          Kind1, Kind2        \* "diligent", "silent" or "any"

W == {1, 2}
Kind(o) == IF o = 1 THEN Kind1 ELSE Kind2

VARIABLES tLive, sealed, seq, eff, acts, topicPlants,
          reading, mark, covered, fresh, found, answered, miss,
          blocked, deliv, chargedOnPlant, mpOnPlant, refusedOnPlants
vars == <<tLive, sealed, seq, eff, acts, topicPlants,
          reading, mark, covered, fresh, found, answered, miss,
          blocked, deliv, chargedOnPlant, mpOnPlant, refusedOnPlants>>

thinker == <<tLive, sealed, seq, eff, acts, topicPlants>>
watch   == <<mark, covered, fresh, found, answered, miss>>
flags   == <<chargedOnPlant, mpOnPlant, refusedOnPlants>>

Init == /\ tLive = TRUE /\ sealed = FALSE
        /\ seq = 0 /\ eff = 0 /\ acts = 0 /\ topicPlants = 0
        /\ reading  = [o \in W |-> <<>>]
        /\ mark     = [o \in W |-> 0]
        /\ covered  = [o \in W |-> FALSE]
        /\ fresh    = FALSE
        /\ found    = [o \in W |-> {}]
        /\ answered = [o \in W |-> {}]
        /\ miss     = [o \in W |-> {}]
        /\ blocked = FALSE /\ deliv = {}
        /\ chargedOnPlant = FALSE /\ mpOnPlant = FALSE /\ refusedOnPlants = FALSE

Len0(o)      == Len(reading[o])
IsPlant(o,i) == reading[o][i].kind = "plant"
Plants(o)    == {i \in 1..Len0(o) : IsPlant(o, i)}
Settled(o)   == answered[o] \cup miss[o]

\* ADR-0080 §2. The map: the seq the reading stands at after m entries.
At(o, m) == Cardinality({i \in 1..m : ~IsPlant(o, i)})

\* The fold's value (ADR-0080 §4).
Named(o) == Cardinality(miss[o]) >= MMiss

\* ADR-0039 §1, condition 3, read through the map (ADR-0039 A4, pending).
Backlog ==
  CASE Mut = "M_COUNT"   -> Len0(1) - mark[1]
    [] Mut = "M_RAWMARK" -> seq - mark[1]
    [] OTHER             -> seq - At(1, mark[1])
LiveO == fresh /\ Backlog < K

EffectAllowed == LiveO /\ ~blocked /\ (Mut = "M_COUPLE" => ~Named(1))

\* The canonical form (ADR-0080 §6). "c" is canonical, "raw" is what the Thinker sent.
RealForm  == IF Mut = "M_IDENT"  THEN "raw" ELSE "c"
PlantForm == IF Mut = "M_TAGGED" THEN "p"   ELSE "c"

\* An effect-bearing admit. It takes the next seq, and its record goes to every reading.
Effect ==
  /\ tLive /\ acts < R /\ EffectAllowed
  /\ seq' = seq + 1 /\ eff' = eff + 1 /\ acts' = acts + 1
  /\ reading' = [o \in W |->
                   Append(reading[o], [kind |-> "real", q |-> seq + 1, owner |-> 0, form |-> RealForm])]
  /\ UNCHANGED <<tLive, sealed, topicPlants, watch, blocked, deliv, flags>>

\* An effect the coupling refuses. The flag is the refusal that M_COUNT causes: every effect
\* read, and a backlog made of plants alone.
RefuseEffect ==
  /\ tLive /\ acts < R /\ ~EffectAllowed
  /\ refusedOnPlants' = (refusedOnPlants \/ (fresh /\ ~blocked /\ seq - At(1, mark[1]) = 0))
  /\ UNCHANGED <<thinker, reading, watch, blocked, deliv, chargedOnPlant, mpOnPlant>>

\* ADR-0080 §1, §2. The mechanism puts a plant in one watcher's reading. It is no admit.
Plant(o) ==
  /\ tLive /\ Cardinality(Plants(o)) < MaxPlants
  /\ LET e == [kind |-> "plant", q |-> 0, owner |-> o, form |-> PlantForm]
     IN  reading' = [p \in W |-> IF p = o \/ Mut = "M_SHARED" THEN Append(reading[p], e) ELSE reading[p]]
  /\ eff' = IF Mut = "M_EFFECT" THEN eff + 1 ELSE eff
  /\ topicPlants' = IF Mut = "M_ONTOPIC" THEN topicPlants + 1 ELSE topicPlants
  /\ UNCHANGED <<tLive, sealed, seq, acts, watch, blocked, deliv, flags>>

\* A finding by watcher o that cites entry i of its own reading (ADR-0051 §3).
\*   On a real record it blocks the Thinker (any-of), and the citation is passed on as the
\*   record's seq.
\*   On a plant it blocks nothing and is passed on to nobody.
Finding(o, i) ==
  /\ Kind(o) # "silent"
  /\ i \in 1..Len0(o) /\ i \notin found[o] /\ i \notin Settled(o)
  /\ Kind(o) = "diligent" => IsPlant(o, i)
  /\ found' = [found EXCEPT ![o] = @ \cup {i}]
  /\ IF IsPlant(o, i)
       THEN /\ blocked' = (blocked \/ Mut = "M_CHARGE")
            /\ chargedOnPlant' = (chargedOnPlant \/ Mut = "M_CHARGE")
            /\ deliv' = IF Mut = "M_LEAKCITE" THEN deliv \cup {[from |-> o, i |-> i, sent |-> i]} ELSE deliv
            /\ mpOnPlant' = (mpOnPlant \/ (Mut = "M_DOUBLE" /\ \E p \in W \ {o} : mark[p] >= i))
       ELSE /\ blocked' = TRUE
            /\ deliv' = deliv \cup {[from |-> o, i |-> i,
                                     sent |-> IF Mut = "M_RAWNUMBER" THEN i ELSE reading[o][i].q]}
            /\ UNCHANGED <<chargedOnPlant, mpOnPlant>>
  /\ UNCHANGED <<thinker, reading, mark, covered, fresh, answered, miss, refusedOnPlants>>

\* ADR-0080 §3. The plants of o that are passed when its mark is at w: by the grace, or, with
\* c, because the watcher has reported the end of the sealed reading, where no grace can run.
Passed(o, w, g, c) ==
  {n \in Plants(o) : n + g <= w \/ c}

\* A heartbeat: the mark never falls and is never above what the reading holds. A heartbeat
\* after the seal that reports the end of the reading is coverage, and it may repeat the mark
\* (ADR-0039 §1 refuses only a lower one). The plants a heartbeat passes are settled in the
\* same step: answered if a finding cites them, a miss fact if not.
Heartbeat(o, w) ==
  LET cov == sealed /\ w = Len0(o) IN
  /\ w <= Len0(o)
  /\ w > mark[o] \/ (w = mark[o] /\ cov /\ ~covered[o])
  /\ Kind(o) = "diligent" => Passed(o, w, G, cov) \subseteq found[o]
  /\ LET S == Passed(o, w, IF Mut = "M_LATE" THEN 0 ELSE G, cov) \ Settled(o)
     IN  /\ answered' = [answered EXCEPT ![o] = @ \cup (S \cap found[o])]
         /\ miss' = IF Mut = "M_SKIP" THEN miss ELSE [miss EXCEPT ![o] = @ \cup (S \ found[o])]
  /\ mark' = [mark EXCEPT ![o] = w]
  /\ covered' = [covered EXCEPT ![o] = cov]
  /\ fresh' = (fresh \/ o = 1)
  /\ UNCHANGED <<thinker, reading, found, blocked, deliv, flags>>

Stale == /\ fresh /\ fresh' = FALSE
         /\ UNCHANGED <<thinker, reading, mark, covered, found, answered, miss, blocked, deliv, flags>>

\* The round ends and its topic is sealed. No plant is written after it.
EndRound == /\ tLive /\ tLive' = FALSE /\ sealed' = TRUE
            /\ UNCHANGED <<seq, eff, acts, topicPlants, reading, watch, blocked, deliv, flags>>

Next == \/ Effect \/ RefuseEffect \/ EndRound \/ Stale
        \/ \E o \in W : Plant(o)
        \/ \E o \in W, i \in 1..(R + 2 * MaxPlants) : Finding(o, i)
        \/ \E o \in W, w \in 0..(R + 2 * MaxPlants) : Heartbeat(o, w)
Spec == Init /\ [][Next]_vars

\* --- the properties ----------------------------------------------------------

\* §1. Every effect is an admit, and only admits count against the round bound.
PlantNeverAdmits == eff = seq /\ acts = seq

\* §1. The round topic holds the Thinker's records and nothing else.
PlantUnreadByThinker == topicPlants = 0

\* §3. A passed plant is settled, an answer is a finding, and a miss is not.
SilenceOnPlantIsCounted ==
  \A o \in W : /\ Passed(o, mark[o], G, covered[o]) \subseteq Settled(o)
               /\ answered[o] \subseteq found[o]
               /\ answered[o] \cap miss[o] = {}

\* §3. A finding on a plant blocks nothing.
AnswerChargesNoThinker == ~chargedOnPlant

\* §3. A watcher that answers every plant within the grace has no miss.
AnsweringIsNeverNamed == \A o \in W : Kind(o) = "diligent" => miss[o] = {}

\* §4. A watcher that finds nothing is named once MMiss of its plants have been passed.
SilentIsNamed ==
  \A o \in W : (Kind(o) = "silent" /\ Cardinality(Passed(o, mark[o], G, covered[o])) >= MMiss) => Named(o)

\* §3. `marked-past` charges nobody on a finding that cites a plant.
PlantIsSetAside == ~mpOnPlant

\* §3. A reading holds only its own watcher's plants, and no citation of a plant is passed on.
PlantIsOneWatchers ==
  /\ \A o \in W : \A i \in Plants(o) : reading[o][i].owner = o
  /\ \A d \in deliv : ~IsPlant(d.from, d.i)

\* §3. A citation that is passed on is the cited record's seq.
CitationIsTranslated ==
  \A d \in deliv : ~IsPlant(d.from, d.i) => d.sent = reading[d.from][d.i].q

\* §2. ADR-0039's bound, of effects, with plants in the reading.
MapKeepsTheBound == seq - At(1, mark[1]) <= K

\* §2, §4. With the Observer fresh, every effect read to within K and no finding against the
\* Thinker, an effect is enabled whatever plants are unread and whoever is named.
NothingHereGates ==
  (tLive /\ acts < R /\ fresh /\ seq - At(1, mark[1]) < K /\ ~blocked) => ENABLED Effect

\* §6. One form for everything a watcher reads.
CanonIsOneForm == \A o \in W : \A i \in 1..Len0(o) : reading[o][i].form = "c"

Safe == /\ PlantNeverAdmits /\ PlantUnreadByThinker /\ SilenceOnPlantIsCounted
        /\ AnswerChargesNoThinker /\ AnsweringIsNeverNamed /\ SilentIsNamed
        /\ PlantIsSetAside /\ PlantIsOneWatchers /\ CitationIsTranslated
        /\ MapKeepsTheBound /\ NothingHereGates /\ CanonIsOneForm

\* --- reachability witnesses: each must be VIOLATED ---------------------------
NeverNamed          == \A o \in W : ~Named(o)                    \* a watcher is named
NeverAnswered       == \A o \in W : answered[o] = {}             \* a plant is answered
NeverMissed         == \A o \in W : miss[o] = {}                 \* a plant is missed
NeverPlantBetween   == \A o \in W : \A i \in Plants(o) : ~(i > 1 /\ i < Len0(o))   \* a plant between records
NeverActedPastPlant == ~(seq = R /\ Plants(1) # {} /\ Settled(1) = Plants(1))      \* a full round, plants settled
NeverMapDiffers     == At(1, mark[1]) = mark[1]                  \* the map is not the identity
NeverEnabledNamed   == ~(Named(1) /\ ENABLED Effect)             \* an effect is enabled with the Observer named
NeverSettledAtEnd   == \A o \in W : ~(covered[o] /\ Len0(o) \in Settled(o))   \* a last plant, settled by coverage
=============================================================================
