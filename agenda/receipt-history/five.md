# Four and five recipients before the small-length check

30 December 2026 · Hand argument subsequent to [735a648](checks.md) · [Previous bound](pairings.md)

**Prediction.** With four or five recipients the shortest ambiguity of the receipt multiset is still at six cycles. So the entire first-length sequence starting at two recipients should be never, six, six, six, then four from six recipients onward.

It suffices to treat five, since a fifth inactive recipient can be appended to an equality of G at four. Suppose there are two different multisets of at most five groups with equal G at the same k. Empty groups cancel by the trace argument. Cancel identical groups. Use signed integer differences z for the remaining multiplicities. Each side has length at most five, so the sum of absolute values is at most ten.

The coefficient of the five-member set is divisible by five. In a pair entry it is the only term whose denominator contains five. A nonzero coefficient would require all five groups on one side to be full, forcing the same by the row totals on the other side. Thus it vanishes.

* For each pair, the sum of the coefficients of triples containing it is divisible by three, as only triples have that denominator. Index the triples by their complementary pairs. The three labels on the edges of **each** triangle now sum to zero modulo three. For two fixed vertices a,b, the three differences ac−bc at the other vertices c sum in pairs to zero, by subtracting triangle equations. Consequently all three differences are zero. All edge labels are congruent. If nonzero modulo three, all ten triples would need to occur once with the same sign, which is impossible. So write the coefficients as 3b_T.
* Likewise at each pair the sum of coefficients of four-member sets containing it is even, by multiplying through by four after replacing triple coefficients. Index the four-member sets by their omitted vertex. Every sum of three of these five coefficients is even, forcing all even. Write them as 2q_i.

Write B and Q for the sums of b and q. The remaining signed pair coefficient at i,j must be
`−2 sum(b_T for T containing i,j) − sum(q_l for l outside i,j)`.
The singleton coefficient at i must be
`sum(b_T for T containing i) + sum(q_l for l different from i)`.
These follow from the pair and diagonal equations of H. The sums over the pairs and over the singletons are −6(B+Q) and 3B+4Q. If **every** pair coefficient vanishes, every q is even by reducing the pair equation modulo two and using the same three-out-of-five argument.

Write |b| and |q| for the sums of absolute values. Thus the total number of uncancelled occurrences on both sides is at least

`3|b| + 2|q| + 6|B+Q| + |3B+4Q|.`

No side can contain two positive triple units. There are just three cases up to sign.

1. **No triples.** If Q is nonzero the lower bound is at least twelve. Otherwise the singleton coefficients are −q_i and the pair coefficients q_i+q_j. For |q|≥4 the singleton and quadruple terms alone give twelve. For |q|=2 one +1 and one −1 give six nonzero pair terms, again twelve. With q zero there was no difference.
2. **One positive triple unit.** Here B=1. Unless Q=−1 the lower bound is at least twelve (Q≥0 or Q≤−2). For Q=−1 the bound is 4+2|q|. If |q|≥3 and the total at most ten, every pair term must vanish, impossible since Q is odd. Otherwise there is one negative quadruple unit. Its six pairs contribute +1 each and the triple's three pairs contribute −2 each. Their combined absolute sum is at least six even at maximum overlap. Together with three triples, two quadruples and at least one singleton this again requires twelve.
3. **Opposite triple units.** Now B=0. A nonzero Q is excluded by the bound. For |q|≥2 at most ten occurrences require exactly one positive and one negative quadruple unit and every pair term zero, again impossible. With q zero the distinct triples share at most one pair. The pair terms alone therefore contribute at least eight on top of the six triples.

This contradicts the limit of ten in every case. The six-cycle construction on three sites still works with extra inactive recipients. The planned exhaustive check can test this prediction independently using ordinary integer sums of the group contributions. A shorter collision at four or five recipients would directly refute this argument.
