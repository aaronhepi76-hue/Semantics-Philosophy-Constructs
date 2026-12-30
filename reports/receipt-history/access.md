# Seeing the final arrangement can come too late

Suppose the investigator can be handed a perfect copy of all the connections. When is that most helpful?

In the [one-omission example](record.md) we need to follow what remains and the first arrival since the last zero. If the current count is always available, it tells us when to forget the earlier first arrival. If the count will only be supplied at the end, the previous decisions about what to forget have already been made.

One could object that an investigator might find a clever way of storing the two pieces of information together. That is why describing a particular recorder would have been insufficient. The [argument for a shared recorder](../../agenda/receipt-history/many-records.md) allows it to mix the records of **all** the recipients in any way it likes.

## What has to be remembered while the process runs?

Suppose the investigator sees which signals arrived and when there was an opportunity to respond. The investigator never gets a log of the responses. In the middle row of the table, only the final strengths and last pulses are supplied at the end. In the first row the field is available at each cycle boundary. The investigator has to be ready for any request after k cycles that withholds up to p actual deliveries. The investigator knows the cycle number. Fix the number m of recipients and the positive limit p.

| Access to the table | Growth of the number of internal alternatives required of the recorder |
| --- | --- |
| At every cycle | Proportional in order to k raised to mp |
| Only when the question is asked | Proportional in order to k raised to m(p+1) |
| Never | Proportional in order to k raised to m(p+1) |

This describes how the required number of alternatives grows as k increases. It leaves out constant factors, the temporary work of calculating an update, and any cost of maintaining the table itself. If a separate log of successes were supplied at the end, an investigator who knew that every delivery arrived could reconstruct every earlier count by subtracting the cumulative successes from the number of cycles. The lower bound on that family would then fail. The corresponding number of **binary digits** grows only as a multiple of the logarithm of k. At two recipients and one removal, the first count of alternatives grows roughly as the square of k. The other two grow as its fourth power.

## Why a clever combined record still has a limit

Imagine that two histories requiring different records are allowed to leave the recorder in the same condition because the different tables will later identify them. Now give the recorder the very same further inputs on those histories. It cannot split its condition again until the table arrives.

There is a continuation that keeps an early difference important in the history with more remaining uses, but makes the other history depend on a freely placed **new** arrival. To see why the combined record has to carry both, compare two different earlier arrangements that end at the same high count. Then compare two placements of the new arrival that end at the same low count. The table distinguishes high from low. It does not distinguish the histories within either of those pairs. The [proof for one recipient](../../agenda/receipt-history/late-table.md) counts the possibilities left. The [general proof](../../agenda/receipt-history/many-records.md) retains both comparisons through each added recipient. A single common budget of removals is enough.

The result applies in the worst case even when everyone receives every time and the opportunities vary. There also exists a single timetable of opportunities, fixed in advance across all the histories in the second construction, on which this much memory is required while only the receipts vary. We checked that both constructions use [ordinary contacts](../../experiments/receipt-history/evidence/steps.json). Two simple timetables give a very different result. If there are no opportunities at all or every recipient always has an immediate opportunity, the terminal table alone suffices for requests about actual receipts.

## Who got to see what?

For one possible removal, the recorder would need very little additional help to recognise a return to zero. The automatic field already allows an isolated response that makes zero distinguishable from positive just before the end of the cycle. The proof above does not give this response to the recorder. A further question concerns [what another site in Ada can actually do with that response](../../agenda/reading-a-use/scope.md).
