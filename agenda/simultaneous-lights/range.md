# How far away could the answer change?

31 December 2026 · Proposed theory before trials · [Question](question.md) · [Scope](scope.md)

Fix two adjacent places, 0 and 1. Both are lit now. We want to know whether the two steps ending there went the same way. Assume that each of k lights moved exactly one place around a ring of n≥7, with no births, losses or collisions at either visit. Two lights may exchange places. The ring, the two visits and this law are given. Legality of the film is promised. The following observer has information about the pictures. No calculation in Ada follows just from the proof.

## A question with no need to find a particular light

Count each step across a gap, whichever way it went. Write f for the count at gap 01.

* Neither crossed. The lights must have arrived from the two outsides. They moved in opposite directions.
* One crossed. The other came from outside. They moved the same way.
* Two crossed. They exchanged places.

Write A for the first picture and B for the second. Put \(h_i=A_i+B_i\), counting both visits to a place. If \(f_i\) is the number of steps across i to i+1 in either direction, then \(h_i=f_{i-1}+f_i\). This uses one departure or arrival for every registration. Once we know which places are lit now, we can sometimes forget which visit contributed which registration for the calculation of agreement.

On an odd ring omit gap 01. Colour the resulting path alternately, giving 0 and 1 the same colour. Every step away from that gap contributes exactly one visit to the **other** colour. A crossing of the omitted gap contributes none. So the number across is the number of lights less the sum of visits to that other colour. Equivalently, give weight +1 to the colour of the endpoints and −1 to the other. The weighted sum of visits is twice f. This version needs no count of the lights.

On an even ring the two endpoints of the remaining path have different colours. There is a real ambiguity. With every position lit twice, a common shift and a collection of adjacent exchanges can produce the same readings and disagree about the two steps. The latter is possible because the ring can be divided into disjoint pairs. No extra calculation can select the right one on both histories from these pictures alone.

## A more local rule

Let K≥2 be an upper bound on the number of lights, with \(n\ge 2K-1\). Count visits at the two endpoints with weight \(K-1\). At distance j from the nearer endpoint use weight

\[
w_j=(-1)^j\max(K-1-j,0).
\]

In words, go one place further, reverse the sign and reduce the size by one. Stop at zero. Call the total T. The greatest distance used is \(K-2\). For three lights the four weights read **−1, 2, 2, −1** across the two pictures added together. A total of 4, 5 or 6 means the two steps agree, provided both endpoints are lit now.

Here is the reason. A step across the gap contributes \(2(K-1)\). Every other step contributes −1, 0 or 1, because the two sides of the pattern reach zero before they meet. With two lit endpoints the following ranges are disjoint.

| f | Constraint on T | Reason |
| --- | --- | --- |
| 0 | \(T\le K\) | All at most K contributions are at most one. |
| 1 | \(K+1\le T\le3K-3\) | The other arrival at the pair must use a neighbouring gap worth +1. The remaining at most K−2 steps each contribute at least −1. |
| 2 | \(T\ge3K-2\) | Two crossings contribute \(4(K-1)\). At most K−2 steps can subtract one. |

The lower bound for one crossing is the important part. Ignoring that second arrival would allow overlap of the predicted ranges. When \(K=2\) the neighbouring gap still contributes one. Its outer endpoint has weight zero. In general, merging two lit neighbours when this weighted total is in the middle range uses no orientation or matching of separate individuals.

## Why the window cannot always be smaller

For \(k=K\ge3\), use two rows of positions, one per picture. An old position is joined to the new positions one to either side. Take a path from column \(-(k-2)\) to \(k-2\), alternating between rows and including **new 0**. Give it one more vertex on the left in one film and one more on the right in the other. Pair consecutive vertices starting from the leftmost in each case. These are k−1 legal moves in each film, from old to new. Add the move old 0 to new 1 in both. Neither endpoint of this last move is used on the alternating path.

The move to new 0 reverses. The move to new 1 stays the same. The central pictures agree from \(-(k-3)\) through \(1+(k-3)\). The extra vertices in columns \(\pm(k-1)\) are distinct even at \(n=2k-1\). Every cut of radius \(k-3\) or less around the target therefore fails somewhere. For k=2 the stipulated radius starts at zero.

Together these arguments give an exact worst case radius \(K-2\) with at most K lights in the stated size range, even if the count is given and both visits are visible separately. It is a radius of **input information**, measured from a pair of positions. A prepared long connection need not take that many rounds.

The argument will be challenged by comparison with the allowed histories themselves. We need to check the limit cases at the ends of the ring, varying k below K, a fixed last picture, and regimes in which the complete history of brightness still fails.
