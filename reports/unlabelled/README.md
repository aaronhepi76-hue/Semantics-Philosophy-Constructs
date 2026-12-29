# Which signal means agreement?

29 December 2026 · [What we predicted](../../agenda/unlabelled-test.md) · [Proof for any number of sites](../../papers/which-mark-means-same.md) · [Run the apparatus](../../experiments/unlabelled/README.md)

Suppose a sense gives Ada one signal when two marks agree and another when they differ. Nobody tells her which signal means agreement. Could the difference become available for a further activity?

Here is a case where it does. **She can even act on one particular agreement while both meanings of the signals are still possible.** These are two different accomplishments.

## Before the signal has a meaning

Allow just two kinds of mark. Compare A with B and B with C. Both comparisons return 0.

* If 0 means agreement, A and C agree with B and hence with each other.
* If 0 means difference, they both have the only other kind of mark. Again A and C agree.

The relation of A to C is settled. Neither comparison she actually received is settled. When the supplied sequence ends after BC, the outlet for the relation of A to C is prepared to direct a further sense to the left. If the supplied sequence continues with CA, the controller receives the same intermediate result but proceeds directly to that contact without preparing the outlet yet. A different outlet intended for a future comparison cannot yet tell it which way to go.

Allow a third kind. Now two marks different from B needn't agree with each other. That same act no longer follows. On returns 0 and 1, however, exactly one mark agrees with B. A and C must differ, however many kinds there are. The outlet directs right.

## A comparison whose answer was still open

Keep three possible kinds and the earlier returns 0 and 0. Compare C with A. Suppose the return is 1. Could 0 have meant agreement? If so, all three marks agree, so the last return would also have been 0. That leaves just one possibility. **1 means agreement.** The alternative really is possible with A and C alike and B different.

If the return had been 0, all the marks could have been alike, or all different. Either meaning would remain possible. This last contact *could* settle the issue. There was no guarantee it would.

On some other arrangements there is a guarantee. With at most two kinds every triangle suffices. In that case the answer to its closing comparison already follows from the first two reports. It would be easy to overlook the difference between supplying a reference at the outset and supplying conditions from which one follows by the time it is used.

For any fixed bound on the kinds, draw a line for each comparison. Try to assign marks within the bound so that every line connects different marks. The [proof](../../papers/which-mark-means-same.md) shows that exactly when this is impossible the arrangement always settles which signal means agreement. It also shows why a serial procedure with such a guarantee cannot require **every** comparison to have a still open answer when made.

## Could a rule reading just the signals have done it?

Give the same six returns, **1 1 0 0 0 1**, in both cases. Use the same six pairs in two orders. Allow three kinds.

| Order of contacts | Returns on AB, BC, CD, DA | Agreement signal | Where an earlier, unrelated 0 directs |
| --- | --- | --- | --- |
| AE, AF, AB, BC, CD, DA | 0 0 0 1 | 1 | Right |
| AB, BC, CD, AE, AF, DA | 1 1 0 1 | 0 | Left |

In the first row, 0 for agreement would give three agreements in succession and a difference between the ends. In the second row, 1 for agreement would give three agreements around the other way and a difference between their ends. Both are impossible. The remaining readings work. For example use marks 0, 1, 2, 0 at A through D in the first row, and 0, 1, 2, 2 in the second. E and F agree with A in both rows.

Immediately before DA, **both** physical relations on DA were possible in **each** row. In the first archived order comparison the independent relations stayed fixed, so the first raw bit could have given away the convention. The matched comparison holds those raw bits fixed. For instance with fresh selection the controller's entire received sequence of raw signals is 001100011 in both rows. It directs the fresh exposure left and right respectively. With an earlier selection the first 0 instead directs as shown in the table. We also reversed the recurring signals at each fixed order. That reversed the established meaning while preserving the physical relations on the recurring sites. A rule reading only the order fails too.

We supplied the pairing and order through the mechanism which makes the contacts. The comparison establishes the importance of that provision. It does not explain how Ada could identify the places unaided. A specially constructed rule on order *and* signals could imitate every outward result.

## What the recipient actually did

Two unrelated comparisons occur first. Each of two recipients keeps its own raw bit. Then the recurring comparisons begin. A single operation is outstanding at a time. The external instrument returns a bit, without the pair or the meaning.

The internal procedure already has a part for each possible grouping of the recurring marks, under each possible convention. Rearranging the names of the same kinds gives just one grouping. Each part receives the actual pair and bit. If they conflict with its rule it drops out for the remainder of this episode. The parts still in use contribute to two separate reports, one for the possible conventions and one for the possible relations of A and C. Each can express either value, both open, or conflict.

On 0 0 1 in the three-kind triangle just one part remains. We changed only the last bit entering that part, restoring the forwarded bit in the next part’s inbox after delivery and before consumption. No grouping survived. In another trial we let the part for all equal with convention 0 survive alongside the original one. Now **the convention was open and A and C still agreed**. The actual reports and the subsequent directions changed accordingly. Conversely, letting the all-different part with convention 1 survive as well as the original part kept the convention settled but reopened AC. Only the fourth use changed. These interventions probe the calculation. They are not additional histories of the outside instrument.

What left the calculation mattered too.

* The two earlier recipients each received a separate copy of the convention report. With a settled report their entire local condition became either ready to direct left or ready to direct right. For example, raw 0 with agreement signal 0 and raw 1 with agreement signal 1 produced the very same state, empty tape and empty queue. There was no further access to the inputs for that operation.
* The fresh recipient received a copy before it had any new reading. It kept the means of interpreting **either** new bit. The comparison that furnished the new bit took place only after a later directive picked this recipient.
* A fourth recipient took the separate report about A and C.

The directive came after preparation. Each run exercised one use. Repeating the preparation allowed us to examine all four. Changing just one settled delivery reversed only its recipient's direction. Withholding it left a pending directive there. Other selections still worked. The examiner returned the withheld letter to that recipient and the pending operation then proceeded. No capacity for spontaneous repair was involved.

Two final sites can carry identical marks. Then the different directions give the same last reading. Following the operation to the site mattered. The last reading alone would have hidden the difference.

## Where a persisting individual matters again

Let A, B and C all carry the same mark and let 0 mean agreement. The instrument should return 0 0 0. On the last contact substitute a different place D for A without telling the receiver.

* With the same mark at D, the entire recipient activity in this example stays the same. We cannot infer identity of place from agreement of mark.
* With the other mark at D, the recipient gets 0 0 1. It prepares 1 for agreement. The next, genuinely different pair returns 1 under the original convention. The apparatus now directs left. The investigator knows the comparison would require right.
* Give two incompatible returns for the same declared pair instead. No stable arrangement survives. The apparatus registers conflict and directs neither way.

This is an exact way of predicting a misdirection. A change in the world can be indistinguishable at the inlet from an intact situation with the opposite convention. The apparatus can also encounter a different change which breaks every available interpretation. Only the second gives it this form of conflict. Neither amounts to Ada criticising her own way of identifying a place.

## What if an old observation is set aside?

With two kinds, the original two reports and the remaining list of comparisons suffice to determine how those reports should change. For three kinds the very same information can leave the update undecidable from those reports. In one record the agreement signal should stay fixed, in another it should become open. The [proof and counterexample](../../papers/which-mark-means-same.md#what-survives-a-withdrawal) concern exact observations. The active parts here have no operation for reinstating an excluded possibility. We must distinguish having enough information for a revision from carrying it out.

## What remains to explain

The designer supplied the possible meanings, a common law, the possible groupings, the ability to compare and eliminate, stable references in the ordinary cases and the subsequent uses. The receiver determined which alternatives survived, sent the reports and prepared particular acts before the directive. The investigator identifies the intended correspondence, its range of validity and the cases where it fails.

This explains one way of **settling which of two available relations applies**. It leaves a more basic question. When the machinery can register agreement or difference between two entries, does it already have the means of using that *result* as another entry in a further operation? Here we deliberately built in those means. Their presence in another system requires a separate argument.
