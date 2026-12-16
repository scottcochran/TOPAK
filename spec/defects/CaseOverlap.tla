---- MODULE CaseOverlap ----
EXTENDS TLAPS
AB == CASE TRUE -> "a" [] TRUE -> "b"
BA == CASE TRUE -> "b" [] TRUE -> "a"
LEMMA FirstOfAB == AB = "a"
BY DEF AB
LEMMA FirstOfBA == BA = "b"
BY DEF BA
LEMMA OneChoice == AB = BA
BY Isa DEF AB, BA
LEMMA FalseByCase == FALSE
BY FirstOfAB, FirstOfBA, OneChoice
====
