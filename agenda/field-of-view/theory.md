# What is left for a remote reading to settle?

30 December 2026 · Proposed after the review of [the question](scope.md). All size claims are hand conjectures at this stage. Verify before relying on them.

## 1. Obligations of an individual movie

Write X,Y for the sets of lit sites at the two times in the rectangle F. Let V be the nine velocities. For every x in X take the set of v with x+v outside F or in Y. For every y in Y take the set of v with y−v outside F or in X. Call the combined family of sets C. Let τ(C) be the smallest size of a set of velocities meeting every member of C, infinity if some member is empty, zero if there are no obligations.

Any permitted film uses a set meeting all the obligations. Conversely, with any such set of allowed velocities choose a path for each light, using an exterior entry or departure if needed. The finite union is legal. The same argument permits any specified positive paths at these velocities when they pass the endpoint check. A family of requests for paths using velocity set G therefore needs exactly

`|G| + τ({A in C with A disjoint from G})`

permitted velocities. This is a number of distinct movements including rest when used. A movie is possible exactly if τ(C)≤k. A single eligible motion can fail on a possible movie **only if τ(C)=k** and the motion is in no size-k cover. If fewer velocities suffice, add the motion. A union of movement labels available at the end does not on its own show a mechanism consulted any other part of the picture.

## 2. Is every input legal?

Conjecture. This holds exactly for h=1, or h=2 and k≥2. A velocity normal to a single strip supplies arbitrary departures and entries. On a double strip use two opposed normal motions. If both sides are at least two a single step keeps at least one of the old points in view when X is full. If both sides are at least three the central point of a three-square block cannot leave in a step. A full picture followed by a blank one supplies the exclusions.

## 3. Does the local endpoint check suffice for an individual movement?

The following are conjectured to be all the failures at small k.

| k | Fails exactly in these rectangles, h≤w |
| --- | --- |
| 1 | w≥2 |
| 2 | h≥2, w≥3 |
| 3 | h≥3 |
| 4 | h≥3, w≥4 |
| 9 | never on a possible movie |

* On one site the stationary request is legal when both readings are lit. Any nonzero motion can enter and leave. For w≥2 take X full, Y full except the leftmost column. Right works, rest at any point shared by X,Y is impossible at k=1.
* On a single strip add any one requested motion to the transverse velocity. On two rows do likewise with two opposite transverse velocities. On 2×2 with k=2 a motion with a nonzero component has an opposite permitting arbitrary entrances and departures. For a request to stay at q take the diagonal from the opposite corner toward q as the other velocity. Every other old site can reach q or leave and every other new light can enter. The earlier [six-square example](../../reports/camera-edges/README.md) supplies a failure at 2×3.
* On 3×3 take X full and only the top centre bright at the second time. Use up and a pair of opposite diagonals. To permit rest, up would still be needed by the centre. Both bottom corners must leave. One remaining movement cannot be simultaneously left and right so it has to have a downward component. That leaves a middle side square without an exit or a lit destination. This gives a failure at k=3. Conversely two opposed diagonals cover all perimeter needs. At each interior position any old or new light can be covered by one extra movement if the movie is possible. When both are present, use rest. Thus τ≤2+(h−2)(w−2) for h≥2 on possible films. This gives sufficiency on 3×3 at k=4.
* Take width four, height three, X full and Y just the two ends of the middle row. The two old interior lights force left and right. Neither covers the old middle two positions of the top or bottom row. A single further motion cannot send both of one such row to the two widely spaced targets. It would have to let both leave, and cannot do that for both rows at once. Up and down together suffice. Thus rest at either lit end fails at k=4.
* At k=9 add any allowed path.

A failure persists under enlargement. Take one realising set of paths for the smaller movie and expose the additional field. The result is possible. Its restriction still forbids the request. An in-field endpoint remains available. If the requested destination was outside the smaller field, align a violated edge with the edge of the larger one so it stays outside. This proves upward closure for a single request, and for the special interior stay requests here. It is not automatically valid for many outside destinations on different sides.

For k=5 through 8 the area bound is not expected to give the full answer. A constructive finite upper limit on the width of a minimal failure is 3k+3 for every h≥3. Use height three, and put old isolated lights in the middle row at columns 1,4,…,3k−2 counting from zero. For each one place a new light one step away in a different nonzero direction. Include right among the k directions. Their 3×3 neighbourhoods are disjoint and within the field, so all k are needed. Finally give the middle row old lights at 3k and 3k+1 and new lights at 3k+1 and 3k+2. Right supplies both. Staying at 3k+1 would require a further velocity. A border, accidental overlap of neighbourhoods, or failure of the mark's own endpoints would defeat this construction.

This reduces a classification for every size to a bounded strip of open cases, since h≤w and the small widths are already handled. We plan to test which rectangles actually admit a failure for k=5 to 8 and prove the missing exclusions or explicitly mark them as unverified.

## 4. Joint requests

Conjecture. On every compatible film every jointly requested family at distinct earlier lights, individually passing the endpoint check and with at most k distinct requested velocities, can be realised together exactly at or above the following threshold.

| Shorter side | Smallest k |
| --- | --- |
| 1 | min(w,4) |
| 2 | min(2w,7) |
| 3 or more | 9 |

**Single strip.** Orient it horizontally. A requested step with a transverse component already permits everything else to leave or enter. Otherwise at most three velocities have been requested. With a spare slot add the transverse step. If k is at least the number of sites and no slot remains, every old site must have been lit and requested. The requests continue all of them. Every new light has a predecessor from a full old field or an entry for any one of the requested velocities. For lower bounds take the old strip full. At k=1 use the individual example. At k=2 and length at least three request outward steps at both ends of a strip going entirely dark. A middle light cannot continue. At k=3 and length at least four let only site 0 remain bright. Request rest there, left from 1 to 0, and right from the final site to the exterior. Old site 2 cannot continue. The underlying movies are possible using a transverse move.

**Double strip.** Orient it vertically with columns 0 and 1. Opposite signs of horizontal step suffice for all further obligations. A family with at most one sign available has at most six different velocities. If it contains one such sign and has a spare slot, add the other. If there is no horizontal motion, at most three vertical velocities including rest are present and two further choices always suffice. For w≥3 the proposed threshold permits these additions unless the request uses all k slots, in which case either both signs occur or every site is requested with the old image full. On 2×2 at k≥4 use the same argument along either axis. When no movement has any nonzero component there is room for the two additions. With all four sites requested and four different velocities the full earlier field argument applies.

Use X full for the following counterexamples. All pairs are possible at k≥2. At k=1 use the earlier single example.

* On 2×2 let Y have just top right. At k=2 request rest there and right at bottom right. Old bottom left is stranded. At k=3 take Y just bottom right. Request rest there, down at bottom left and right at top right. The old top left cannot continue.
* On 2×3 at k=2 use the earlier six sites. At k=3,4,5 take Y just the middle right. Request k of the following five. Rest at middle right, up at top left, down at bottom left, up-right at top right, down-right at bottom right. Any such selection exhausts the available velocities. The old middle left can go right or leave in one of the three leftward directions. None of the five requests uses any of those four movements. For the individual k=2 case on this same film, request rest at the middle right. If the one other step goes right, the top left cannot continue. If it goes leftward, one or both right corners cannot continue. Left and right work without the request.
* On two columns and at least four rows number rows from 0. Let Y contain both columns at rows 3 and above in numerical order, so that the first three rows are dark. For 2≤k≤6 take any k of the following. In the left column use up at 0, down at 2, rest at 3. In the right column use right at 0, up-right at 1 and down-right at 2. The old left light in row 1 requires a leftward component. None is available.

**Both sides at least three.** On legal inputs k=9 admits every request by adding the rays. For 1,2 use single-request failures. For 3≤k≤8, use the full earlier field. Pick any 3×3 square. Make the eight sites surrounding its centre dark in the second film and everything else bright. This is possible by using rest and two opposite diagonals. Each old light in the ring has a diagonal step away from the ring into the rest of the field or out of view. The others can stay. At k distinct sites on the ring request the movement radially outwards from the centre, namely the site's offset from the centre. The endpoints pass. The centre requires rest, so the k requested motions cannot be realised together.

Two further checks make the issue sharper. On two columns and four rows with k=3 take X full, Y just the bottom row. Request rest at bottom left and down from one row above the bottom right. Every individual movement fitting its endpoints can be realised. The two requests use just two velocities. In row 1 counting from 0, both old lights have to leave horizontally. They need opposite signs. The remaining third slot cannot supply both.

On two columns and three rows with k=3 take X full, Y just the right column. Request down, rest and up at the three old right sites in row order. The three all reach the later middle right. Each pair is possible by adding left for exits through the left edge, entries on the right, and a destination for the remaining old right site via one of the vertical steps in the pair. All three together leave the old middle left with no way to continue. These are claims about overlapping positive paths only.

## Additional hand predictions after review, before execution

For the ring at each k from four through eight choose all four radial diagonal requests and any remaining nonzero radial steps. Every proper subfamily works. Enlarge it to k−1 requests from that selection. They still contain an opposed diagonal pair. Add rest to supply everything else.

Write m=(h−2)(w−2) when h,w≥2. For k=7,8 a single failure requires m≥k. Start with the candidate velocity and at most one further motion at each interior position. A doubly lit position can use rest for both requirements. A compatible singly lit one has some allowed path. With m≤k−1 extend to any k motions. No boundary requirement can be missed since each has at least three ways to leave or enter.

For k=5,6 a single failure requires m≥k−1. With m≤k−2 take any 10−k still unused velocities after the interior choices above. There are at most five in this selection. Each side of the rectangle gives a triple with one fixed nonzero component. Two complete triples in the selection cannot have opposite signs on the same axis. Thus at most two triples are present and if two they intersect at a diagonal. Keep their intersection, one member of a single complete triple, or any member if none. Omit only the other 9−k selected velocities. Every necessary exterior triple is met.
