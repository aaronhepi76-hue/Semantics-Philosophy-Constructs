# What can one missed delivery reverse?

30 December 2026 · Before trials. [Why four prescribed positions are necessary for a direct effect](which-positions.md) · [Local inputs and scope](third-site.md)

In the first construction [a single missing pulse can change a response](limits.md) while being unable to turn a valid record into the opposite valid record. Here we permit the missing pulse to alter a connection and thereby change which signals arrive **later**. We can reverse a three-position record with one actual omission on every positive complete history. Some of the effective omissions act at an earlier, unrecorded step. They need not remove a signal that carries the distinction x.

## Rules

Use S as the destination, A as the recipient now sending back to S. The earlier symbol B for this destination is replaced by S throughout. Write `a=r_A−1/m` and `y=T_S−(m+1)Q_SA` at the cut before restoration. Let `x=[a>0]` and `P=[y>0]`. These numbers cannot tie. In particular, on x=0 we know a=−1/m. Let J be another recipient. U is everyone. H excludes S, W excludes A, V excludes both. H raises a by one, W raises y by one, V and U change neither. For a forced AJ pair only a rises by one, for SJ only y. AS subtracts m from both. Thus one can lower a by one without changing y in total by forcing `AS, (AJ)^(m−1), (SJ)^m`. Exchange A and S for the other lowering. These lists do not consult a response.

First give `A, ?S` to record P. Then insert the following two blocks, completing each to uniform pair gains separately as in [the original construction](transfer.md#removing-all-later-effects-on-ordinary-pulses). Include every fixed group in the accounting. Only groups with at least two pulses matter. Each following block or continuation starts with a forced contact. The shifts between tests are supplied groups, never direct changes to a strength.

## The position carrying x when P is one

| Part | Contacts |
| --- | --- |
| 1 | `V, ?A, H?S` |
| 2 | `A, H?S` |
| 3 | `S, ?A, ?S`. Record the last response. |
| 4 | `S, ?A, H?S` |
| 5 | Twice give a fixed shift of y by −1 followed by `W, H?S`. |

If P=1, the last groups of parts 1, 2 and 4 are H,U,U for x=1 and U,U,H for x=0. The response in part 3 is x. If P=0 the three groups are H,H,H. These raise a, but S cannot respond to A alone at negative y. Part 5 uses W to restore y after each shift. On W the input to S is −y. The last group is therefore H on P=1, U otherwise, each time. There are always three H and two U among the five conditional groups. The recorded bit is xP.

On P=1,x=1 withhold the actual A delivery at the recorded S read. It becomes quiet. On P=1,x=0 withhold the forced A pulse at S in part 2. The group U becomes H, raising a by one. Part 3 gives a positive response at S. Part 4 now produces U in place of H. Thus the earlier intervention alters a joint increase, reverses the recorded response and restores the total gains before completion.

## The position carrying 1−x when P is zero

Use the original contrasts, restored by completion of the first block.

| Part | Contacts |
| --- | --- |
| 1 | `S, V?A` |
| 2 | Shift a up one, give `U, ?S, V?A`, then shift a down one. |
| 3 | Shift y down one, then give `S, W?A, ?S`. Record the last response. |
| 4 | `V, W?A` |
| 5 | `V, V?A` |

Part 1 raises a by one if x=1. The ordinary S in part 2 sees every neighbour, ties and stays quiet. The last group before the reverse shift is V. At the start of part 3 a has its original sign. If x=0 the middle group W restores y, so S gets −y. If x=1 the middle group U leaves y one lower and S sees a tie. Thus the recorded bit is (1−x)(1−P). Part 4 is the complementary test. The two groups in parts 3 and 4 comprise one U and one W, restoring y. In parts 1, 2 and 5 the conditional groups are one H and two V.

On P=0,x=1 withhold A at S's recorded read. The tie becomes −(y−1)>0. On P=0,x=0 withhold A at S in part 2. Its input becomes −y>0. This produces a pulse. A can respond on S at the temporarily raised level a+1. Part 2 now gives H in place of V. Parts 3 and 4 exchange W and U, flipping the recorded read to zero. Part 5 gives V in place of H. Again the total gains are recovered. At all the named interventions only reception by S is changed. In particular, the earlier coactivity that produced the signal remains intact.

## Consequence and limitation

The three recorded bits are `(P,xP,(1−x)(1−P))`. The following omissions change them to the ordinary record of the opposite x at fixed P.

| P | x | Intact | Omit A at S | Result |
| ---: | ---: | --- | --- | --- |
| 1 | 0 | 100 | First block, part 2 | 110 |
| 1 | 1 | 110 | First block, part 3 | 100 |
| 0 | 0 | 001 | Second block, part 2 | 000 |
| 0 | 1 | 000 | Second block, part 3 | 001 |

All gains can be made uniform on these exact altered histories as well as the intact ones. This is an existence claim for one omission **depending on the history**. Withholding any pulse in any position is a different claim. The investigator chooses the intervention on a copy. None of the sites can consult this table.

For zero remaining uses it is the loss of a **forced** A arrival that briefly changes a later opportunity to respond. This shows a causal effect of A on the recorded answer. It would be a mistake to use this case as evidence that the forced A pulse by itself indicated x. Neither an unrecorded prior effect nor a changed contact in the interim is allowed by the [direct four-position lower bound](which-positions.md).
