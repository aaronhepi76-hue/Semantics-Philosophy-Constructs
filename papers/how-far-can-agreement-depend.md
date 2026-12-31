# How far away can a change reverse the relation between two arrivals?

31 December 2026 · [Readable account](../reports/simultaneous-lights/README.md) · [Reproduction and exact counts](../experiments/simultaneous-lights/README.md) · [A physical use of this information](../agenda/simultaneous-lights/pass.md)

## The question

On a ring of \(n\ge7\) positions each of \(k\) lights moves by exactly one step. There is no loss, birth or simultaneous occupation of a position by two lights. Exchanges are allowed. The pictures record which positions are lit at two separate instants. A film is promised to obey the law. Suppose neighbouring positions 0 and 1 are both lit at the end. Did the two steps **ending there** go the same way?

Positions may be numbered in either direction. A reflection changes the sign of each step but preserves their agreement. Two independent lights can agree, and one object could give several readings. Neither objecthood nor a preferred direction follows.

We first ask what an investigator could deduce. A mathematical bound says nothing on its own about whether any particular machine makes that deduction.

## The number of crossings

Put \(A_i,B_i\) equal to the two readings at position i, each zero or one. Define \(h_i=A_i+B_i\). Let \(f_i\) count movements across the gap from position i to its successor, counting either direction. Each step contributes one registration at either end. Hence

\[
 h_i=f_{i-1}+f_i.
\]

If no step crosses 01, the arrivals at 0 and 1 come from opposite outsides. If two cross 01, the lights exchange places. If one crosses 01, the other arrival comes from outside on the same heading. **Agreement is exactly one crossing.** This is conditional on both endings being present.

On an odd ring delete gap 01 and colour the remaining path alternately, assigning +1 to 0. Position 1 also has colour +1. The signed sum of \(h_i\) is \(2f_0\) since each other gap cancels. Thus retaining totals can be enough even without counting k separately.

## A sharp local bound

Measure radius outwards from the two positions. Radius zero gives their four readings. With \(2\le k\le K\) and \(n\ge 2K-1\), the least worst case radius is **K−2**. It remains the same if the actual count and the whole final picture are also given. Radius measures where information comes from. It does not count machine operations.

To prove sufficiency, give each column at distance j from the nearer target the weight
\[
 w_j=(-1)^j\max(K-1-j,0).
\]
Take \(T=\sum_i w_{\mathrm{dist}(i,\{0,1\})} h_i\). A crossing of 01 contributes \(2(K-1)\). Each other step contributes at most one in magnitude because the weights reach zero before the two sides overlap. In the one-crossing case the remaining arrival at the pair must be across a gap of weight sum +1. Therefore

| Crossings | Range required |
| --- | --- |
| 0 | \(T\le K\) |
| 1 | \(K+1\le T\le3K-3\) |
| 2 | \(T\ge3K-2\) |

Without that one required neighbouring step the bounds would touch. For three lights the weights in order are −1, 2, 2, −1. Agreement requires a total in 4…6. The construction for the lower bound follows below.

## Why the size and parity of the ring matter

Draw one vertex per position per picture. Join each old position to the two new positions it could reach. Moving two edges along this graph advances two positions and restores the row. For odd n there is one cycle of length 2n. For even \(n=2q\) there are two cycles of length n. Delete the unlit vertices. Every path in a legal film pairs up from its ends in a unique way. Each completely lit cycle has two possible pairings.

On an odd ring a full cycle means that every light shifts the same way under either pairing. On an even ring the two new targets are on different cycles. Reversing just one full pairing reverses the relation. It takes q lights to fill that cycle and at least one more for the other target. On eight positions, two fully lit pictures are compatible both with a common shift and with four adjacent exchanges. Nothing receiving only these pictures can always choose the actual relation.

For **known k**, put \(q=\lfloor n/2\rfloor\). The exact bounds are as follows.

| Size and information supplied | Least radius on all eligible films |
| --- | --- |
| Odd, \(2\le k<n\) | \(\min(k-2,q-1)\) |
| Odd, \(k=n\) | 0. All agree |
| Even, \(2\le k\le q\) | \(k-2\) |
| Even, unique assignment promised, \(2\le k\le n-2\) | \(\min(k-2,q-2)\) |
| Even, \(k>q\), no such promise | Some physical answers are unavailable even with both complete pictures |

For odd n, radius q−1 leaves just one column. The two known totals restore it. For even n with uniqueness, radius q−2 leaves two consecutive columns. A changed pairing at a target would have to continue in each direction until the edge of the visible window. A dark vertex stops the change by forcing a path from its end. If that entire visible stretch of a cycle is lit, it has even length. One of its two pairings would need partners at both outer ends. Those are exactly the two unseen vertices of that cycle. Using both makes a full cycle, contrary to the promise.

### Necessity even with the same final picture

Let r be a nonnegative radius strictly smaller than the claimed finite bound. Write \(h=r+1\) for this paragraph. The visible part has 2h columns. Traverse one target's alternating path across them. One end is new and the other old. Extend the new end by one old vertex and the old end by a new then an old vertex, outside the window. The resulting path has \(2h+3\) vertices with old ends. Pair all but its first vertex in one history and all but its last in the other. This gives h+1 moves each, with identical new vertices. The selected arrival reverses. Fix one edge of the other target throughout. It lies outside the constructed path.

There is room for k moves. We have \(k\ge h+2\). On odd rings the remaining path has \(2n-2h-3\) vertices and can supply n−h−2 edges including the fixed edge. A maximum pairing of an odd path can include any particular edge by omitting one end or the other. On even rings the first cycle has room for q−h−2 further edges, the second for q−1 including the fixed edge. Both cycles stay incomplete. Remove any surplus pairs except the fixed one. The two histories give opposite relations and agree everywhere visible as well as on the whole final picture. This proves sharpness, including the sparse claim by taking k=K.

### Giving the exact set of possibilities is a different task

On an even ring with \(q+1\le k\le n-2\), the exact set licensed by the complete pictures can itself require radius q−1. Omit two opposite columns consecutive to each other. Light the entire visible stretch of the first assignment cycle. On the other visible stretch choose k−q disjoint edges including the second target. In one film fill both missing vertices of the first cycle. In another, pair its visible stretch internally and instead light the two missing vertices of the second cycle as an edge. Only the first film allows both answers. If also given the entire last picture, q−2 suffices. The missing old count in each cycle is fixed by the corresponding new count. The preceding fixed-final construction gives necessity. At \(k=n-1,n\) at least one cycle must be full, so the set always contains both answers.

These bounds concern the family under consideration. For instance, on an odd ring, hiding a single column can hide the difference between every column lit twice and all but that column lit twice if k is unknown. The latter film can exchange all remaining pairs so that the target relation reverses when the omitted column is chosen appropriately.

## When retaining totals loses a decisive distinction

On an even ring, assume complete totals, two known final targets and a unique assignment for the actual film. On eight places consider these moves.

| History | Moves | At 01 |
| --- | --- | --- |
| First | 0→1, 1→0, 2→3, 5→4, 6→7 | Opposed |
| Second | 0→1, 7→0, 1→2, 3→4, 6→5 | Alike |

Each gives two visits to 0 and 1 and one to each other place. Each film separately forces its answer. Keeping the totals loses which answer is forced.

**Criterion.** Both answers remain possible across films with the retained information exactly when no column was dark twice, every run of double visits has even length, and at least one target was visited twice.

Indeed two solutions of the degree equations with different answers differ by alternating +1 and −1 around the ring, since the count at 01 changes by one. Their smaller count at each gap gives a common collection S pairing the double visits. What remains is one or the other alternating cover by adjacent pairs. This gives the first two conditions. If both targets are single visits known to be late, neither could have crossed to the other, which gives the third.

Conversely pair the doubles within each run to give S, and add either alternating cover. Doubled edges can be exchanges. Remaining components are paths of odd length between singles and can be directed either way. Assign each single a label according to its assignment cycle, one for old even and new odd, the other for old odd and new even. The ends of a path have the same label. Reversing a path changes both. A mixture of labels is equivalent to having both cycles incomplete. With \(d=n-k\ge2\) paths, either cover permits such a mixture and permits the one fixed single target if present. The gap counts at 01 differ by one. This proves sufficiency.

**Obtaining one bit.** Consecutive singles around the ring have opposite parity. The two covers pair successive singles starting on different parities of that list. A neighbouring pair of singles with identical time has unlike labels and excludes one pairing. Such a pair must exist by the mixture condition. One bit identifying the excluded pairing then suffices. The bit has to come from somewhere.

With adaptive access to individual single-visit times the sharp worst case on each ambiguous pattern is **d readings**, counting the known single target if any. Start with it if present. Read every other single, up to d−1 such entries. At the first difference in labels, read the intervening single. It matches one side, identifying the pairing. If no difference appeared, the last alternate entry must differ. Otherwise all labels would coincide under either pairing. Read the intervening entry as before. For necessity, fewer than d identical answers in labels leave at least one entire unseen pair under either pairing. Complete one such pair with the other label. This satisfies the known target and uniqueness and keeps both answers possible against any adaptive procedure.

For a contiguous window of time readings with totals everywhere, three or more hidden singles leave a pair unobserved in each pairing. With at most two hidden singles, compatibility with both would force every visible label equal along the visible stretch. At least one pairing then has no wholly hidden pair and forces uniformity everywhere. Thus q−2 suffices. At q−3, put the k−q edges of S into a tiling of the n−4 visible columns, one touching a target. The four remaining columns can all be singles. This witnesses necessity in the worst case for each ambiguous count.

## What the checks do and do not establish

The [film enumerations](../experiments/simultaneous-lights/README.md) separately generate steps and pair the remaining assignment vertices. The [time checks](../experiments/simultaneous-lights/evidence/forget.json) found 276 ambiguous groups in a collection of 35,908 eligible uniquely assigned films on 8, 10 and 12 places. A separate [count argument](../agenda/simultaneous-lights/balance.md) describes the balance of physical histories, which changes when the last picture is fixed. These figures give opportunities for counterexamples. The arguments above bear the general claims.

The result supplies a distinction between three losses. The world may fail to separate two histories in the pictures. A recipient may erase a distinction present in them by adding the visits. A later use may require very little of the distinction that an earlier operation had to obtain. We can only attribute those operations to an actual field by establishing its construction and use. See the [field comparisons](../reports/simultaneous-lights/README.md).
