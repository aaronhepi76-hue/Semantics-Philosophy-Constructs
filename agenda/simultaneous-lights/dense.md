# What if nearly everything is lit?

31 December 2026 · Analytic extension of [the window argument](range.md). No trials yet. Here the exact number k is given. The target places 0 and 1 are lit in the second picture. The radius of a window is measured outwards from that **pair**. Write \(q=\lfloor n/2\rfloor\).

## Proposed sharp limits

| Ring | Allowed films | Least radius for agreement or opposition |
| --- | --- | --- |
| Odd | 2≤k<n | min(k−2, q−1) |
| Odd | k=n | 0, always agree |
| Even | 2≤k≤q | k−2 |
| Even | 2≤k≤n−2, promised a unique matching | min(k−2, q−2) |
| Even | k≥q+1, no uniqueness promise | Sometimes impossible with the whole film |

The uniqueness promise in the fourth row is an extra grant. If an undetermined answer is allowed, the last row needs the entire ring for some films when q+1≤k≤n−2. At k=n−1 or n the answer for every eligible pair on an even ring is undetermined.

## A proof to try to defeat

Join old i to new i−1 and i+1. Each vertex has two neighbours. Two steps in this graph advance two columns, returning to the same row. There is one cycle of length 2n on an odd ring and two cycles of length n on an even ring. Delete the dark vertices. Every remaining path must have even size in a legal film, since it has to be paired. Its ends force its whole pairing. A completely lit cycle allows two pairings.

On an odd ring the only ambiguous assignment is the full ring. Both choices shift everything together. On an even ring the two new target places lie on different cycles. Reversing the assignment around one full cycle therefore changes their agreement. A full cycle consumes q lights, and at least one other light is needed for the other target. Above that threshold ambiguity is possible by filling a cycle and taking the remaining movements on the other one. With k≥n−1 at least one cycle has to be full.

For the upper bounds use the smaller [local rule](range.md) wherever it applies. On an odd ring the omission of one column can be repaired by the two known picture totals. On an even ring with a unique assignment, leave out two consecutive columns. Suppose the matching of a target could change while the visible readings stayed fixed. The change must continue on both sides to the ends of its alternating path through the window. A dark vertex would stop it and force the visible pairing. The visible path has even length in vertices. In one matching both ends would need partners outside. Those are the only two missing vertices of that cycle. The cycle would then be full, contradicting the promise.

For necessity, suppose the window has radius r below the claimed finite bound. Its width is 2h with h=r+1. Follow one target's alternating path all the way across this window. One end is old, the other new. Add one old vertex at the new end, and a new then an old vertex at the old end. Both exterior old vertices are outside the window. This is a path of 2h+3 vertices. Pair all but the first vertex, then all but the last. Each pairing supplies h+1 steps. It covers all the same new vertices, and the target arrival flips. On the other target use the same edge throughout.

There is room to keep **the entire final picture** unchanged and attain any required k in the stated range. On odd rings the remaining path has \(2n-2h-3\) vertices. It supplies up to n−h−2 disjoint edges including the fixed one. An odd path permits a maximum matching containing any specified edge by leaving either its first or its last vertex out. On even rings the rest of the first cycle supplies up to q−h−2 edges. Use up to q−1 edges on the other cycle including the other target. These films leave each cycle incomplete. Drop any surplus pairs except the fixed edge. In both cases \(k\ge h+2\) because r is strictly below the proposed bound. There are enough columns even at the last insufficient radius. This strengthens the necessity example in the earlier argument.

For the three-valued answer in the even case, omit two consecutive columns opposite the target. Light the entire visible path on the first cycle. On the other visible path choose k−q disjoint edges, including one supplying its target. Complete the first cycle with the two omitted vertices in one film. In the other film leave them out, match that visible path internally and light instead the two adjacent omitted vertices on the other cycle. Both films are legal with identical visible columns. Only the first has a full cycle. This forces the whole ring.

## What can be lost by combining the visits?

For an odd ring the totals \(h_i\) together with the separate information that **both targets** are currently lit, suffice at full range. The local rule has the same property in its stated range. A division at the positions that are lit now requires that additional eligibility information. With k unknown, all positions lit twice on an odd ring and all but one position lit twice can agree on every visible column while giving agreement and opposition. The latter film tiles the remaining even path with exchanges. The q−1 upper bound for known k cannot simply be transferred to an unknown count.

On eight places consider the five moves \(0→1,1→0,2→3,5→4,6→7\) against \(0→1,7→0,1→2,3→4,6→5\). Both visit 0 and 1 twice and everywhere else once. Neither fills a cycle. Yet the first requires opposition at 01 and the second requires agreement. Order loss can matter even for a present pair on a film with unique assignment.
