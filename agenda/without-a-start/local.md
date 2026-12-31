# What can be settled without settling a return?

31 December 2026 · Independent structural argument before testing [the integer mechanism](levels.md). [Which contacts are available?](scope.md)

## What can never differ

For a fixed film label every point at first only by its time role. For this paragraph a step can also have a supplied kind if we are explicitly considering marked movements. Now replace the label of each point by its old label together with the multiset of pairs consisting of the step kind and the neighbour's old label. This is a mathematical description of the richest local records available after repeated broadcasts. At each stage a step knows its own kind and the old labels at both ends. A point can keep its full old label. It can count equal reports separately. There is never a test of whether two appearances in these nested records are appearances of the same distant place.

Two places with corresponding labels will make the same reports in any uniform deterministic mechanism of the stated kind for the corresponding number of rounds. Induct on the updates, retaining the histories at the steps as well as at the points. The nested labels retain the earlier labels at both ends as needed. This statement uses a round long enough for a step to read both endpoint reports and then send its current report back. It does not bound the arithmetic in a round. A signal from outside this network, a residual gain from an earlier film, a different initial order of neighbours or extra messages from dark points could invalidate the induction.

## Why such records suffice for individual questions

There is a separate calculation by an investigator. It also explains why the [proposed local mechanism](levels.md) does not conflict with limitations on what local activity can determine.

After at most N refinements on an N-point graph there is no further division into different classes. The strings themselves may keep growing. What is unchanged is the partition into equal strings. All points of one class i have the same number \(d_{ijr}\) of neighbours of each class j by each kind of step r. A common bound N on the number of points suffices in place of the exact size. In an additional N rounds each point can obtain the class records and their neighbour counts throughout its component. Each point is within N−1 steps, and the record of depth N+1 from each can be recovered by truncating occurrences at the ends of walks. There is no need to detect which walks ended at the same point. Deduplicate equal class descriptions only after preserving the local counts.

Put one nonnegative weight \(x_{ijr}=x_{jir}\) on each such type of step, requiring
\[
 \sum_{j,r} d_{ijr}x_{ijr}=1
\]
at every class i. A particular step can be used in some complete movement exactly when some solution assigns positive weight to its type.

* Starting with a complete movement, give each step of a type the fraction of that type's members used. The sum at every place remains one. For each class, each member has equal incident counts of the various types, and the original class total is its size. Thus any used step belongs to a type which can have positive weight.
* Conversely place a feasible weight on each actual step of its type. If a positive step were impossible, a group of earlier points excluding its source would require all its own destinations, including that step's destination. This contradicts the sums of one at the ends. Equivalently, for rational weights scale to a common denominator, make that many copies of each step as its scaled value and decompose the resulting regular bipartite multigraph into complete movements. Each round a complete movement exists by Hall's theorem, and removing it preserves regularity until no copies remain.

This is also a finite prescription. It is enough to use fractions with denominator \((N!)^2\), since the number of steps of a nonempty type is the product of a class size and a neighbour count, both at most N. This bound comes from the first direction of the proof. Searching the resulting table may be enormous. The alternative [integer rule](levels.md) never constructs class records or performs that search. The two arguments concern existence. Neither proves storage minimality.

The same argument works if all identically marked steps have to be used, or if none may be used, by requiring that type's weight to be one or zero respectively for every marked type. The decomposition then preserves the requirement in every component movement. This is a question about a connected component. Agreement across disconnected components would need an additional receiver. An intermediate number of uses is a different matter.

## Return and joint use can still be inaccessible

Compare two four-step cycles with one cycle of length eight. All points on both sides have degree two. The same local history is repeated at every place of a given time role. Four consecutive steps without immediately reversing arrive back at the start on a square but not on the longer cycle. That fact is unavailable by any number of these local operations. Every individual step is possible in both arrangements.

Consider a stronger **connected** comparison. Begin with this occupied shape, read from top to bottom, with y increasing downwards.

```
##.....
#####..
..#.#..
..#####
.....##
```

Equivalently take the eight points on the perimeter of [0,2] by [0,2]. Add the unit squares on [−2,−1] by [−1,0] and [3,4] by [2,3]. All axial contacts count. The extra links between the parts join (−1,0) to (0,0) and (2,2) to (3,2). Each is impossible. The terminal squares each need their own corner. Every movement is one choice on each square and one choice on the central cycle.

* In film A odd coordinate sum is early. Mark one horizontal step in each outer square, specifically the step at the corner touching the central region.
* In film B even coordinate sum is early. Mark the steps (0,0) to (1,0) and (2,2) to (1,2). Supply the identical mark on both, with no individual names.

For the following projection take two abstract four-cycles p and q, with a link from the early vertex p0 to the late vertex q0 and one mark on p0–p1. Count around each four-cycle so that the first step away from the link is horizontal. In A both outer squares project to p, with their attachment at p0. The central cycle, listed from (0,0) going first to (1,0), projects to q twice in order. In B the central cycle projects to p twice and both outer squares project to q. Each point sees exactly the kinds of incident contacts, markings and neighbour types seen at its image. Each type has two preimages in either film. Induction now gives exactly the same local histories at corresponding places and the same populations of those histories at every time.

In A it is possible to use exactly one marked step. In B the opposite central steps must be used together or not at all. Both marks separately possible, both together possible, both absent possible, even the total number of movements can be the same, yet the intermediate count can differ. A downstream reader given the entire pattern of incidence could reconstruct this difference. A single point in the stated uniform system cannot be guaranteed to indicate that difference. This does not show a joint relation is impossible to retain implicitly in the geometry itself.
