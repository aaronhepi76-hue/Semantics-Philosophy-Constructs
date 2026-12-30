# A place without a clock

30 December 2026 · [Question](../agenda/without-an-address.md) · [The delay result](which-arrival-can-still-have-reported.md) · [Proposed checks](../agenda/without-an-address-order.md)

## One earlier report, and a later difference

Suppose Ada registers two arrivals, one red and one green. These are examples of distinguishable signals. A separate inlet gives a zero. Either arrival could have supplied it.

A third arrival is red. The other inlet gives two ones.

* Each report comes from one earlier arrival, which cannot report twice.
* Each kind of signal can supply at most one **one**. No report carries a colour. They may arrive in either order or be omitted altogether.

The two ones need a red and a green between them. The only green arrival must therefore have supplied a one. The zero must have come from the first red arrival since it was already present before the third arrival. Either order of the two ones is still possible. If the third arrival had been green the zero would have belonged to the first green arrival.

This example has an easy shortcut. The new colour matches exactly one earlier colour. A rule copying that match would give both answers. It would act too early if it did so immediately. A second one might never arrive, and a further green could arrive first. We need a stronger comparison.

## Keep both sequences unchanged

A letter means an arrival with that signal. A digit means a report on the other inlet. Read each row from left to right. The same letter can recur on a different arrival.

| Case | Order available to one receiver | Arrival signals alone | Reports alone |
| --- | --- | --- | --- |
| First | U X Y Z 1 1 **0** X 1 1 Y | U X Y Z X Y | 1 1 0 1 1 |
| Second | U X 1 1 Y Z **0** X Y 1 1 | U X Y Z X Y | 1 1 0 1 1 |

Call the six arrival places A through F in their own order. Both zeros are third reports after the first **four** arrivals. In both cases the next new signal is X. Neither zero has a unique place when it arrives.

**First case.** By the fourth one there have been just five arrivals. Four ones require four different kinds. U, Y and Z have each occurred just once by then. Each must supply a one. Only X has occurred twice. The zero precedes the second X. It must concern **B**, the first X.

**Second case.** The first two ones must have come from A and B, in either order. The zero can still concern C or D. The last two ones require Y and Z. Only one Z has occurred. D must supply a one. The zero precedes the second Y. It must concern **C**, the first Y.

In each case all four individual ones can remain unlocated. A rule selecting the first repeated signal, or the nearest entry, fails. A device that kept **only** the two separate ordered lists, the positions of the zero in those lists and the final counts would have identical information on the two cases. No fixed response on that information can use the right earlier place in both. This result also covers arbitrary computations on those two separate lists and no other differing state.

At the fourth one the histories have had five and six arrivals respectively. A rule acting then could use that count. To isolate an earlier difference compare **U X Y Z 1 1 0 X Y 1 1** with the second case. Both now have identical contacts from the zero onwards. In the new case both B and C remain possible. In the second, B had already been taken before Y or Z arrived. This comparison concerns the difference between an open connection and a settled one.

The single recipient has access to **relative arrival order across the inlets**. It has no duration measure, shared sender clock, assigned pairing, record of actual senders, or requirement that neighbouring reports go together. Separated contacts and the ability to register the condition of one process when the other changes are substantial provisions. We keep them explicit.

## A general result

Consider any finite record with a single zero and any number of ones. A zero need not be designated in advance. This is a condition on the records for which we ask what can be computed. It may be applied with the two values exchanged under the corresponding provisions.

An arrival of kind g is available the instant after it has occurred. There is no expiry. A reading uses a different previously arrived place each time. At most b(g) ones can come from arrivals of kind g in total, where b(g) is a known nonnegative integer. Every earlier place is otherwise able to supply the zero. Every assignment respecting these conditions is possible. We impose no further obligations on missing, future or silent arrivals. No mark name has to be specified for a reading. The simple case b(g) = 1 for every g needs just equality of signals, with no advance list of kinds.

At each one, let j be its number among the ones so far. Count n(g), the arrivals of each kind **by then**. Compute

    C = sum over g of min(n(g), b(g)).

This is the most ones that the arrivals could supply if no place had to be reserved for the zero. Dividing the number of ones between the kinds need never be performed by the receiver.

1. If j exceeds C, there is conflict. All conflict is permanent on extensions of this record. Suppress all candidates and the route once a conflict occurs, including after a zero with no surviving place.
2. Whenever j equals C, exclude every place **then present** of a kind with n(g) at most b(g) from the possible origins of a zero. Never restore a place once excluded. Do this even before a zero has arrived.
3. The possible places for the zero are exactly the places present when it came that survive all those exclusions. An empty set means conflict. A sole survivor gives the address. A subsequent arrival never becomes a candidate for an earlier receipt.

### Why is checking the counts enough?

Reserve one candidate i for the zero. No one, earlier or later, may use it. Before i arrives this changes nothing. Afterwards the supply of ones falls by one exactly when the kind of i has arrived no more often than its allowance. It stays unchanged when that kind has more arrivals than it can use for ones.

At every one we need at least j available in this revised count. This condition is necessary. It is also sufficient. In each kind remove the places already used from the available places and subtract the same number from the allowance. The smaller of the two remaining numbers falls by exactly the number used. Thus regardless of how the previous j − 1 ones were placed legally, a revised supply of at least j leaves space for this one, with i reserved throughout. Induction places all the ones and leaves i for the zero. This constructs a genuine history for every survivor.

In a feasible record a candidate can therefore be lost only at equality and under precisely the condition in step 2. An equality before the zero can do work that no total at the end recovers. In the second case the earlier X was already excluded when the first two ones had arrived. A later X cannot undo it. In the first case neither X was required by that early stage.

### When could a further receipt ever decide it?

Assume a feasible record with more than one candidate. Permit arbitrary further arrivals of the existing kinds and further ones under the same law. Do not add a second zero. There is no assumption that the device can make any particular continuation happen.

Call a surviving candidate *permanent* once its kind has more arrivals than its allowance for ones. It can no longer be removed by these contacts. The first equality after the zero removes every candidate that has not become permanent by that point. All survivors of this equality are permanent. Later ones can produce a conflict, but no later feasible report can narrow the group again.

* With two permanent candidates a sole address is already impossible.
* With exactly one, only that one could become the sole address. Add enough ones to reach the current supply without further arrivals. This is feasible with the permanent place reserved.
* With none, a candidate can become sole exactly when no other **surviving candidate** has its kind. Two current candidates of the same kind face identical further exclusions. For a kind represented once among the candidates, add arrivals of that kind alone until its count exceeds the allowance, then enough ones to reach equality. Only that candidate survives. New arrivals could not have supplied the earlier zero.

This result differs from the [delay-only law](which-arrival-can-still-have-reported.md). Start with r distinct arrivals followed by a zero, with r ≥ 2 and every allowance one. **Any of the r** could become sole. Repeat its kind once and present r ones. Through the first r − 1 ones there has been no equality and all r candidates still fit. The final one settles the zero. The r ones can still be permuted freely among their r places. A set of later contributions may locate an earlier one without any of those later contributions ever having its own unique place.

## Which properties of the arrangement have to survive?

For a concrete memory question take r fixed distinguishable signal names. Any permutation may be presented as the first r arrivals. The zero follows. No outside record of that order will remain available. At this point all r positions are possible. Yet a recipient required to route the zero to the correct local position under every continuation just described must be able to occupy at least **r factorial** distinguishable preparations. Pick any two permutations. Some signal name g occurs at different places. The identical continuation consisting of another g and r ones requires different positions. This separates every pair of preparations. Keeping the permutation suffices for this restricted family at this boundary. A stored association of a name with a local place is one way of doing it. A changed connection can also count as storage. The lower bound counts states and does not require a list of all permutations inside the device.

This last family reuses a signal that is different at each of the first r places. The grant is substantial. The two interleaved cases above make both inlet sequences identical and break simple matching to the next signal. Neither argument explains why a particular physical channel should respect the assumed limit on reports. A failure of the limit could leave an identical received record, with the actual source elsewhere.
