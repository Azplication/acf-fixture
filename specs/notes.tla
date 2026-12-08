---------------------------- MODULE notes ----------------------------
(* The note store's id rule: `add` gives each note the next id, so ids are distinct
   and increasing. The release fixture for the statechart job (ACF v2 Phase 8). *)
EXTENDS Naturals, Sequences

CONSTANT MaxNotes

VARIABLES notes

vars == << notes >>

Init == notes = << >>

Add == /\ Len(notes) < MaxNotes
       /\ notes' = Append(notes, Len(notes) + 1)

Next == Add

Spec == Init /\ [][Next]_vars

TypeOK == \A i \in 1..Len(notes) : notes[i] \in 1..MaxNotes

IdsIncrease == \A i, j \in 1..Len(notes) : i < j => notes[i] < notes[j]
=============================================================================
