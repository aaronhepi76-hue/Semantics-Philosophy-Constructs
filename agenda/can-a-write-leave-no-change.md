# Is another entry necessarily a change of value?

1 January 2027 · Following [the interrupted comparison](../papers/which-change-was-entered.md), revision d3ab033 · [Earlier distinction between one registration and two](../papers/one-registration-or-two.md)

## Why this question is dangerous

Supplying a write bit and asking whether a process can tell if it was set would give us the answer at the outset. On the other hand, deciding that every change of content is an observation, and every unchanged content at most one observation, settles a question of mechanism by a choice of words.

The example that prompted this question was already seen on paper. Deliver 0101. Enter 0 at the first change and prevent the second entry. Enabling or suppressing the third entry leaves the same stored values throughout. The last change offers another 0. Calling this a second registration is precisely what needs scrutiny.

## Two separate claims

1. Given an independently specified operation, how many different uses of it can be hidden by **every** successive value of the register? Count an enabled transmission of a departure at a change as a write. Distinguish the requesting input, the transmission, a change of content and any later uptake. The object of this calculation is a history of transmissions under that definition. It cannot establish from the stored values that such a transmission exists.
2. What would distinguish the occurrence of a transmission from a device that simply keeps the value? Consider changing the value immediately before the offer and holding other causes fixed, then consider a rival which consults that value before transmitting. Can the receiver make a further contact with a consequence of a new transmission without being handed its name, its time or a report of success? If a contact can do so, can a different source of the same effect fool it?

## Scope and proposed objections before checking tables

Use a finite string of t ≥ 1 deliveries on n ≥ 2 symbols in order, with the earlier comparator and an initially empty entry. Each opportunity has independently specified permission. There is no access to those permissions in the record being considered. Allow the later party the entire ordered record of deliveries and successive stored values, a generous grant. No side effects are to be inferred merely from using the word write.

My initial conjecture is that writing the already stored symbol at a change can be independently hidden each time it is offered. Each free choice doubles the number of histories. The number of occasions which might be the last write need only grow in proportion to the record length. Try to refute this by finding a hidden choice that constrains another one, a pair of successive hidden choices, an earlier hidden write that can still be last after a later forced write, a shorter sufficient message than the number of possible answers for one record, or a single answer block that cannot be updated while the deliveries arrive.

Compare the operation with an alternative that suppresses every transmission whose result is already present. A content intervention distinguishes a fixed permission from a fixed refusal when no other condition changes. It may leave the alternative implementation completely indistinguishable. Require an account of the proposed cause of any extra accessible signal. If copying a value, a change of permission or the occurrence of an offer suffices to explain the signal, qualify the interpretation.

First derive the result. Then compare predictions with finite logical tables and have the completed claims independently reviewed. No experiment on Ada. No proposal to equip her with a named success detector.
