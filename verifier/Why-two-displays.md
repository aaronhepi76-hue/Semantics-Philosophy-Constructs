# Why the third display can be left out of this record

[The distinction being preserved](Pairings.md) · [Earlier proof about separating by place](../reports/perception-agenda/journeys.md)

Here is a hand argument for a result first obtained by checking the file. Two lights occupy different sites on a six-site circle. They can stay or move to a neighbour at each step, including exchanging places. The light starting at the lower numbered site has level 1 and the other 3. At all three subsequent displays both have level 2.

Call the occupied pairs in order A, B, C and D. The two sets of final lists already give D. Suppose a reader has those sets together with A and B. Can varying C change which comparisons and visits are possible together while leaving everything given to the reader unchanged?

The answer is **no under these rules**. This does not mean that the third display has no effect. Its effect can already be present in the two final sets.

## Two facts about this circle

Each complete display consists of six adjacent sums, three on each channel. With only two lights some adjacent pair is dark. From that zero and the other sums we can recover each level in order.

Between two occupied pairs there can be two assignments of earlier lights to later sites only when **the same adjacent pair repeats**. Each of the two earlier lights would have to be able to reach both later sites. On this circle two distinct sites have two common destinations only when they are neighbours. In that case the common destinations are exactly the two sites themselves.

The final comparison at each place identifies the origin of the light there. The dim starter gives above its previous mean. The bright starter gives below. A visit is a return if that same light occupied the final site at least once before.

If the set on either side has just one member, there is only one way to combine the sets while preserving every member. So assume that both final assignments occur and more than one visit list occurs.

## If A to B permits just one assignment

An exchange must be possible later, so C equals B or D. If there is only one legal choice for C that allows both final assignments, the reader can recover C.

Suppose both choices work and B differs from D. Both pairs must be adjacent, and a movement must be possible directly from B to D. Up to rotating or reversing the circle they are 01 and 12. Here 01 denotes sites 0 and 1. Retain the real starting levels through any renaming. Disjoint adjacent pairs cannot be reached from one another in one step by both lights.

Whichever pair repeats, consider the assignment in which the light at 1 in B ends at 1 and the other moves from 0 to 2. It is possible in both cases. With C equal to B, the paths from B to D are 1–0–1 and 0–1–2. With C equal to D, they are 1–2–1 and 0–1–2. The comparisons agree between the two cases. The light at 1 is returning. The light arriving at 2 is new there, since it could not have come to 0 from 2 on the first step.

There are just two assignments in each case. They give two comparison lists and, by assumption, two visit lists. One pairing is now known to agree. The remaining one must agree too.

## If A to B permits an exchange

A and B are the same adjacent pair.

**D shares neither site with B.** Fix any continuation from B. Reversing the first assignment reverses the comparisons without affecting visits. Neither final site was occupied at A or B. Every visit list therefore goes with both comparison lists. In the actual file all 66 inputs with this opening exchange and disjoint final pair have only one visit list. The earlier one-member rule already covers them.

**D equals B.** Any C different from B forces a unique trip out and its inverse. Both lights then return to their sites at B. Variation in the visits requires C equal to B.

**D shares exactly one site with B.** Write B as {u, x} and D as {x, y}.

1. If the visit at y varies, y must be occupied at C. A and B never contained it. The light ending at y must sometimes be the one at y in C and sometimes the other one. This requires a last exchange, forcing C equal to D.
2. If y is always new, the visit at x varies by assumption. There is a continuation with both arrivals new. The paths from B to D on this continuation must go from u to x and from x to y. For two distinct sites reachable in two steps, there is just one possible intermediate site **excluding the destination**. For neighbours it is the departure site. At distance two it is the site between. Both intermediate sites, and hence C, are fixed.
3. If y is always a return, C must contain y. B to C is unique. A last exchange would let the other light arrive new at y, so C to D is unique as well. Since x can be new, the light reaching x did not occupy x in B or C. Its visit is a return precisely when it started at x. The final comparison tells us that origin.

This exhausts the cases. A reader who receives A, B and the two separate sets can therefore recover the joint answer without another copy of C.

## Why each of the first two can matter

In the following rows both comparison lists are possible. The visit lists say either both are returning, or the lower site has a new arrival while the other has a return.

| Line | A | B | C | D | Allowed combinations |
| --- | --- | --- | --- | --- | --- |
| 8 | 45 | 45 | 34 | 34 | All four |
| 51 | 45 | 34 | 34 | 34 | Three |
| 332 | 34 | 45 | 34 | 34 | Two |

Compare 8 with 51 for the omission of B and 8 with 332 for the omission of A. The two sets and even the other three displays coincide. Thus any fixed selection of whole displays added to those sets must include the first two. The file check examined all sixteen selections. No assumption is made about a reader given different derived summaries or about an earlier device that must record something before the final lists exist.
