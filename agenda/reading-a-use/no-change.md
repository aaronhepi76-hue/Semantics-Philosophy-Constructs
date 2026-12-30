# A response with no possible recipient

30 December 2026 · [Precise question](scope.md) · Before trials. Write N=m+1. A singleton cue j reaches site i with signed numerator dᵢ(j)=Tᵢ−N Qᵢⱼ, where Tᵢ is the sum of i's strengths. At an intermediate contact only strictly positive values cause a response. The site's own preceding pulse does not count.

## What can be read when every strength must stay exactly as it was?

Every gain is nonnegative. At least two pulses together increase at least one pair. Hence an insertion leaving the strengths unchanged must have at most one pulse per step. After a first step, it can only test the signs on singleton inputs. If two earlier histories have the same last singleton and the same positive signs for each ordered pair, no such insertion can distinguish them. If all sites have nonpositive input on A alone, no pulse of A in the insertion can affect anyone on the very next step. Intercepting A then replaces a nonpositive input by zero. With no joint firing and no other state, there can be no later effect either. Conversely, if some other site has positive input on A, an isolated A response followed by that site alone at intermediate contact can elicit the second response. The direction of that particular connection, the pulse at A and the offered contact are all necessary for this test.

## A common schedule for arbitrary numbers of sites

Fix K cycles. Use A as the only possible recipient at each receipt. Give A a total of s successes in its first s cycles when it receives each time. It receives on r further cycles with no activity there. Other sites never receive. Offer B one failed activity last in the last cycle. S is then the only last pulse. None of these preparations uses a readout of another history. For s fixed and r varying, the entire opportunity schedule can be common.

The [ordinary field calculation](../../papers/what-the-recipients-retain.md) just before restoration gives

| Connection | Strength |
| --- | --- |
| SA | K + 1/m + s |
| SJ, J a recipient other than A | K + 1/m |
| SC | K − 1 |
| Any two recipients | 1/m + mK/(m−1) |
| AC | r + ms |
| JC for the other recipients | 0 |

For example each successful use adds m−1 to AC and one to SA. All receipts at A add one each to AC. At site A, S, C and each other recipient J the row totals are NK+1+Ns+r, NK+s, K−1+ms+r and NK+1. The numerators depending on r are

| Receiver on cue | Numerator |
| --- | --- |
| A on S | r − 1/m |
| A on J | −NK/(m−1) − 1/m + Ns + r |
| A on C | NK + 1 − N(m−1)s − mr |
| C on A | K − 1 − m(ms+r) |
| C on S | ms + r − m(K−1) |
| C on J | K − 1 + ms + r |

Take K=m²l, s=l for any integer l≥1. Let r range from zero through (m²−1)l. Only the first line changes sign. For A on J the largest value is −mNl/(m−1)−1/m. For A on C the smallest is Nl+1. For C on A the largest is −1. For C on S the largest is m−(m−1)(m²−1)l, strictly negative. C on J is positive throughout. Moreover S on A is −ms−1−1/m, and J on A is −NK/(m−1)−1/m. Every other site is therefore silent on A alone.

Thus **A itself distinguishes zero from positive on S, yet nobody can respond to that difference** under exact preservation. The obstruction holds even for repeated attempts of arbitrary finite length at this insertion. The higher positive levels can differ by arbitrarily much while no insertion pulse at any site distinguishes them.

## A sharper fixed-horizon statement about one count

For any fixed m≥2 and K≥1, if the desired answer is a function of A's count alone and must be available from the insertion pulses on every allowed history, the sharp partition is zero versus positive. This concerns information in the insertion with no separate record of earlier receipts or successes. It is not a classification of every possible function of the whole state.

The positive claim follows from S followed by A alone at intermediate contact. To prove the limit, K=1 has just one positive value. For K≥2 take s=0 in the preceding table. For 1≤r≤K the A-on-J number is negative, A on C positive, C on J positive and C on S nonpositive. Of all the remaining signs only C on A can change its positivity. Put h=ceil((K−1)/m). The positive counts 1,…,h−1 therefore give the same insertion pulses, as do h,…,K.

If h≥2, compare h−1 with h using **s=1**. These counts are feasible and K≥m+2. At both counts C on A is negative, C on S negative and C on J positive. A on J is negative since h≤(K+m−2)/m and N(K−m+1)/(m−1) is already larger at K=m+2 and grows faster. A on C is positive since N(K−m+1)+1−mh≥N(K−m+1)+1−(K+m−2)>0. So these two count values also require the same answer. The two comparisons overlap **in count values**, which suffices for a function of the count alone. Equal pulses between preparations with different s are unnecessary. The argument allows the decoding rule to know m, K and the insertion it chose.

A failure of any sign above, a legal joint change of zero strength or a use of A on any of the stated no-recipient histories would refute the corresponding step. A change followed by compensation on other pairs instead changes the preservation condition.
