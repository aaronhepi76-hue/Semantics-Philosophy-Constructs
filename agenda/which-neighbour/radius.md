# How far away can the earlier neighbour be determined?

31 December 2026 · Proposed result before trials. [Question](question.md) · [Prior two-arrival result](../../papers/how-far-can-agreement-depend.md)

## What the investigator is given

A ring with n≥7 positions. Every earlier light moves one place in either direction. There are k lights, no births, losses or collisions. A is the earlier, B the later picture. At 0 the old position is dark and the new one bright. Both earlier neighbours are bright. Count these four facts as already known. A radius r gives both pictures at all positions up to r from 0. We want the smallest r guaranteeing the **set of possible earlier neighbours** at the new light in every eligible film. Even an observer with both full pictures may be unable to recover which neighbour really moved there.

Write \(q=\lfloor n/2\rfloor\). Let \(o(s)\) be the largest odd integer at most s. In the last column replace every answer 1 by 0 since the two earlier neighbours are already given.

| Exact count | Both pictures locally | Also the entire final picture |
| --- | --- | --- |
| Odd n, \(2\le k\le n-2\) | \(\min(k,q)\) | \(\min(o(k),q)\) |
| Odd n, \(k=n-1\) | q | 0 |
| Even n, \(2\le k\le n-2\) | \(\min(k,q-1)\) | \(o(\min(k,q-1))\) |
| Even n, \(k=n-1\) | 0 | 0 |

If only \(2\le k\le K\) is given, take the maximum of the corresponding entries over that range. With no count use \(K=n-1\). Radii are distances in the picture, not the number of changes in a particular construction.

## Upper bounds

As in the earlier argument make two copies of the ring for the proof and connect every earlier vertex to its two possible later neighbours. The cycle containing the target can be followed at signed distances j by taking \(B_{j\bmod n}\) for even j and \(A_{j\bmod n}\) for odd j. Its length is 2n on an odd ring and n on an even ring. Delete dark vertices. The occupied paths must have even numbers of vertices because every light has to be paired. On each such path the pairing is forced by its endpoint. A whole cycle instead has two pairings.

The first dark vertex seen along the cycle in either direction determines the required neighbour. The run of occupied vertices before it on that side is forced to pair inwards. If no dark vertex is yet visible out to r in either direction, the \(2r+1\) occupied vertices require at least r+1 lights in each picture in total. Thus radius k suffices unless we already see the whole picture or have settled a cycle sooner. In the latter case on an even ring radius q−1 leaves just one vertex unseen on that cycle. Occupation of all others implies this one too must be occupied. On odd rings radius q already provides everything.

Given the final picture, an odd radius r supplies the two next vertices as well because \(r+1\) is even. This explains the reductions in the last column. When \(k=n-1\) the earlier picture is known from the missing position 0. On even rings every earlier position on the target cycle must then be occupied, so the whole cycle is full. With a range of counts use the same upper-bound argument with the maximum ordinary count. Where \(k=n-1\) allows a shorter deduction and the final picture is known, k itself is available by counting. With only local pictures, the bound from the smaller counts already reaches the ring limit.

## Lower bounds

For a positive proposed answer R let \(r=R-1\). Usually take s=r. When the full final picture is given round s **up** to even. On an odd ring with \(k=n-1\) and local pictures only, use the largest odd s≤q. In all these cases \(s\ge1\) and \(s+1\le k\).

In the target cycle take the positions from \(-s-1\) to \(s+1\) inclusive. Occupy all except the leftmost in one film and all except the rightmost in the other. Pair the occupied run consecutively. Its endpoints have shifted by one position along the cycle, so the forced source for 0 reverses. Both neighbours of 0 are present. The two changed vertices are outside radius r in the physical picture. On odd rings when s=q, distance q+1 along the cycle gives spatial distance q. When the final picture is granted the changed vertices are earlier ones.

Fill out the two films with the same additional disjoint pairs, never occupying \(A_0\). On odd rings the two outside stretches, after reserving both places where a vacancy can occur and leaving \(A_0\) vacant, have \(n-s-2\) vertices each. Along with the initial s+1 pairs this allows at least n−2 pairs, or n−1 when s is odd. On even rings the target cycle has room for q−s−2 extra pairs and the other cycle for q−1. This permits any total up to n−2. In each film a vacancy remains at one end of the original segment and forces the assignment even if we extend the other end. These witnesses have equal counts. They therefore apply when a count range is allowed.

## Risks to the claim

Reappearance of a spatial position on a cycle in a different temporal role could expose a supposedly hidden change. This is why the radius and the vacancy calculation use different distances. A pair of eligible films agreeing through a claimed sufficient radius yet allowing different sets refutes sufficiency. The absence of any witnessing pair one radius earlier in a complete finite class refutes sharpness for that class. Counts are descriptive. None of this calculation shows a way a receiving site has actually used a neighbour.
