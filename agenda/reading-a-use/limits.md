# A signal that changes a response need not change the answer we read off

30 December 2026 · After review at a38094b, before new trials. [Four read positions](transfer.md)

## Check the claims separately

With two recipients, take K=4, one success at A, no others and r=0 or 1 as in [the exact obstruction](no-change.md). Set B in the transfer argument to be S, the original sender. This B is the destination of the new signal from A. Use the two empty shifts allowed for a strict test, with c=e=f=1. Then y=−7/2 and w=−3/2 on both histories. S gives 1000 for zero remaining uses and 0101 for one. On the latter history, withhold the final A transmission locally at read IV. The record becomes 0100. This is itself a possible ordinary positive record, for instance at y=−11/2 with the same number of uses left.

Every valid zero pattern is nonempty only among positions I and III. Every valid positive pattern is nonempty only among II and IV. Two opposite valid answers thus differ at least twice. A single interception of A at a read can change just that read, since it is followed by a forced step. It can never turn one valid record into the opposite valid record. This is compatible with a causal effect on the second site at a particular contact. It rules out a stronger claim about a single delivery reversing the full answer read by the investigator. A test changing several deliveries would ask a different question.

## Why one fixed response cannot do both jobs

Take B=X=S and insist on one predetermined binary response giving the bit x and changing when the **immediately preceding actual** A delivery at that response is withheld. The word must be independent of the earlier history, including its length.

Let sᵢ count past successes. In the complete cycles the input at S from A alone is

`y = sum of all sᵢ − (m+1)s_A − 1 − 1/m.`

One way to see this is to count the K contributions to each S–recipient link, one extra for each success at that recipient, and K−1 to SC. For K cycles give a receipt and an activity each cycle only at A, or instead only at another recipient. In both cases r_A=0. The two y values are −mK−1−1/m and K−1−1/m.

At most m units of absolute change in y are possible per contact. Hence for **any fixed length** the two signs can be forced to stay opposite throughout, by increasing K. On positive y the loss of A can only change S from active to quiet. On negative y it can only change S from quiet to active. The intact response cannot both be the very same answer on these two zero histories and be sensitive to A at that opportunity on both of them. This also handles additional simultaneous senders since the difference made by A to the input is exactly y. A fixed high or low response cannot change under the interception at all.

This proves a lower bound of two observed response positions under the stated joint demands. It does not rule out ordinary communication mediated by earlier sites, a history-dependent choice of time, or an effect in a different mechanism. The four supplied positions give an upper bound.

## What the forced restart does

With two recipients let A alone receive on cycle one. Give a successful A activity and an unsuccessful activity at the other recipient. Swap their order. The two tables agree, with AC=2, BC=SC=0. The last pulses are S or SA. On S alone C's numerator is 2. On S and A it is 2−4=−2. An immediate intermediate C distinguishes the two. An insertion beginning with a forced contact loses this difference. A common forced restart makes the comparison well-defined and is genuinely needed for the general promise. The ordinary end of a complete cycle supplies it.
