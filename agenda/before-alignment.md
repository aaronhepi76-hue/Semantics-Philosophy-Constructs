# What would make the intervals comparable?

28 December 2026 · Proposal for the next inquiry

[Current agenda](README.md) · [The marks and the lamp](../reports/passage/README.md#what-did-the-recipient-do-with-the-old-mark) · [Earlier question about a marker](receipt.md)

## What we already supplied

In the last study a recipient saved the tick on which a timer fired in one frame. It compared that position with a position in the following frame. We provided numbered places and a rule that compares corresponding places. The lamp therefore establishes a particular use of repeated **counts**. It cannot establish how a count in one activity comes to measure the same interval as a count in another.

Three claims come apart. Two clocks counted equally many ticks. Two intervals lasted equally long. Two readings came from the same opening. Only the first was required by the lamp. Even a successful comparison of durations need not settle the last.

## A small separating case

Keep the task precise. At the end of each of two successive episodes a mark records the number of local ticks from the start of an interval to its end. Can a specified automatic recipient respond differently to equal and unequal durations? The external comparison uses time in the construction, hidden from the recipient. Choose intervals whose endpoints lie on tick boundaries. Hold the length of a tick constant within each episode at first.

| Two local counts | Duration of each tick in the two episodes, in the investigator’s units | Actual durations | What this separates |
| --- | --- | --- | --- |
| 4 and 4 | 1 and 1 | 4 and 4 | Agreement of counts and durations |
| 4 and 4 | 1 and 2 | 4 and 8 | Equal counts with unequal durations |
| 4 and 2 | 1 and 2 | 4 and 4 | Unequal counts with equal durations |

The first two rows yield identical counts. Supplying just those counts to the same deterministic recipient in the same starting condition forces identical acts. This is a deduction from the stated access. A run that prints the same answer twice would add nothing to it. Check whether some other signal, including waiting time between deliveries, has already revealed the difference. Merely shifting the zero of either clock leaves elapsed counts unchanged.

## A comparison that could teach us something

1. Keep the two target counts. Allow an ordinary earlier event of fixed duration to leave a second count on each clock. Record what mechanism keeps that event stable across episodes, how its boundaries are registered, and what singles it out. Give neither a conversion factor nor a correct pairing.
2. Test a recipient that can use the two extra counts. For instance, compare the products of each target count with the other reference count. A fixed event and a stable tick duration per episode suffice mathematically. We supply that operation. Showing that it works under its premises alone would be a check of the construction.
3. Change what keeps the earlier event stable. Change a clock between the earlier event and the target. Vary these separately and together. Look for the smallest two histories in which **every available registration and its order** agree while actual durations disagree. Include the converse in which different local registrations describe equal durations. Predict the cases before running anything.
4. Check whether there is any remaining observation of the ordinary activity that separates the matched histories. If a new pulse is proposed, try to vary its source or travel time independently. Record which condition is now supplied by the environment. A label asserting which clocks correspond would settle the comparison in advance.

The particular result worth seeking is where the dependency on a stable relation has moved, which disturbance can expose it, and which disturbance can leave the recipient responding exactly as before. An animal or machine might use an invariant without representing a clock or asking any question. Where its operations came from and how it could criticise them remain distinct investigations.

This is a proposal. No comparison in this file has been run as an experiment.
