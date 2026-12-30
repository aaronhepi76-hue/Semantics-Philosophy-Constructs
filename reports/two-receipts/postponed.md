# How long can a signal wait?

We can arrange for an extra signal to leave every pulse and increase of a recipient's first 37 complete activities unchanged and to determine whether the 38th occurs. We could have used any whole number in place of 37. There is no clock and nothing in the rule refers to 38.

## What are we counting?

Take a sender, any number of recipients from two upwards, and one further site C. A cycle gives the sender an opportunity to send. Use the preparation in which the sender does send on every cycle. We allow any subset of the recipients to respond alongside C. Next we can give each recipient any number of opportunities to act on further signals. A **complete activity** consists of several contacts kept together. Its recipient can respond at every one of its intermediate contacts or at none. The completed activity affects whether that recipient can respond again.

For a given recipient imagine we keep a tally outside the machine.

* Add one whenever it participates in the original receipt of a cycle.
* Deduct one each time it performs a complete activity successfully.
* At zero the activity fails and the tally stays at zero.

That is enough to predict every subsequent pulse of these complete cycles, including those at other sites if we keep their tallies too. The [proof](../../papers/what-the-recipients-retain.md) derives the tally from the changes to actual connections. The machine only has the current connections and the previous pulses. The examiner provides the sequence of contacts.

## How the delay arises

Allow A to participate on 37 occasions without offering it its own further activity. B has many opportunities in the meantime. Now compare giving A one further receipt with giving it none. Offer A the same activity 40 times on each history.

| A activity | Without the extra receipt | With it |
| --- | --- | --- |
| 1 through 37 | Responds | Responds |
| 38 | Quiet | Responds |
| 39 and 40 | Quiet | Quiet |

We checked two through five recipients. The first difference in these activity pulses was always at 38. The inputs already differ at the first activity. And what the 37th requires has changed. Without the extra receipt, losing any one of the earlier 37 stops the 37th activity. With it, losing any one of them still permits that activity. The additional receipt changes what matters before it changes what happens. This last comparison is a deduction from the tally. The timing follows from how much remained available before the last receipt. The site has no tag identifying individual occasions. We could exchange the order of some receipts and leave no trace at all of the exchange.

This is one answer to the question about time-dependent memory. **The number and kind of intervening activities can matter, independently of elapsed time.** For a construction in which the length of an interval can itself matter, see [the interval comparison](../gaps/position.md).

## What is actually necessary?

If we may give any number of these complete activities later, then after k cycles each recipient can have any tally between zero and k. Distinct tallies must remain distinguishable. Withhold new receipts and give each recipient k opportunities. The resulting pulses disclose every tally. For m recipients there are exactly **(k+1)ᵐ** distinguishable possibilities under these conditions.

Counting how often each site has taken part gives a different answer. In a short history this can work surprisingly well. In the two-recipient case it must work through two cycles. At three we found two histories with every total the same. In one, A can act three more times and B cannot. In the other it is the reverse. With the very same opportunities offered in each history, the first such difference is possible at four cycles. The [calculation of the two limits](../../papers/what-the-recipients-retain.md#when-do-totals-stop-sufficing) corrects an assumption one might draw from the four-cycle example alone.

## A missing part of an activity

The conditions matter. If we let the final pulses happen but prevent the last connection change, the machine can sometimes do **more** afterwards. From a single receipt at an initially empty recipient, interrupt its one activity in this way. In the two-recipient case it can do two further complete activities in the next cycle with no new receipt. The other recipient has gained nothing from this. If we give the first recipient one extra complete activity before closing the cycle, only one remains.

Withhold the first cue instead. A later contact still produces the final change. A fresh receipt in the next cycle now fails to enable the complete activity. The following receipt restores it. The rule we derived for whole activities cannot be applied across either interruption.

[Delayed activity](../../experiments/two-uses/evidence/defer.json) · [Independent calculation](../../experiments/two-uses/evidence/postponed_reference.json) · [What remains when all the tallies are zero?](who.md)
