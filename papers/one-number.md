# One number at a place and one closure at a step

31 December 2026 · [Plain account](../reports/without-a-start/README.md) · [Diagrams](../reports/without-a-start/Routes.html) · [Record](../experiments/local-permissions/README.md)

## The claim

A movement of a finite set of lights between two pictures is a choice of steps using every occupied point exactly once. We allow arbitrary finite bipartite graphs. The two sides distinguish the earlier places and the later places. A possible step belongs to at least one movement. Take the graph, the two time roles and this rule of occupation as given. Assume there is at least one movement. A point may broadcast a number to every incident step. A step can read the two numbers and report one number to both ends. Repeated equal reports count separately.

Then the following three statements hold.

1. With a common size bound, **all individual permissions** can be made exact by a uniform local calculation using one retained integer per point and one retained bit per step. No step which belongs to any movement ever closes, even during the calculation. No closed step need be reconsidered while the input stays fixed. The number of bits needed for each integer grows at most logarithmically with the size bound.
2. Without a size bound there are finite films on which even unlimited local records cannot give an irrevocable yes on every possible step in finite time while being universally correct. There are also films on which an irrevocable no has the same problem. Growing storage does permit eventual correctness without a signal of completion.
3. Even with the bound there is a distinction between **the individual permissions** and **what uses can occur together**. Two connected square-grid films have the same populations of each local history, even when two steps are given the same special mark. In one film a movement using exactly one mark is possible. In the other this is impossible.

The first is a sufficient construction. The two limitations apply to the wider family of uniform deterministic local operations in the [conditions](../agenda/without-a-start/scope.md). Neither requires every machine to store these particular numbers. The findings depend on the absence of other inputs to the local decisions. In particular an examiner seeing all the wiring can list the movements.

## The construction

Supply K bounding the number of points on **each** side, and D bounding the degree, with \(1\le D\le K\). It suffices to give D = K. Take
\[
 M=KD,\qquad Q=8M^2,\qquad c=4M,\qquad T=2KQ^2/D .
\]
Every point begins at integer p = 0. Every step begins open. Repeat T times.

1. Each point sends its number to each step incident to it. An open step uv, early u first, forms \(y=p_u-p_v\). If \(y\le -KQ\), close the step for the rest of this calculation.
2. Every still open step reports \(X=\max(c,y)\) to each end. A closed step contributes zero. Each point obtains the sum S of its reports.
3. Update all the earlier numbers by adding \(\operatorname{trunc}((Q-S)/(2D))\) and all the later numbers by adding \(\operatorname{trunc}((S-Q)/(2D))\). Truncate towards zero.

A step which is still open at the read permits an earlier contribution. The colours used in testing that effect arrive through a separate path after the permissions are formed.

All constants, arithmetic, common timing and the ability to retain a closure are provisions. The rule itself never searches for a complete movement or identifies a position by tracing a passage back to its origin. The proof below uses a complete movement and a scalar function. Neither is included in the recipient.

## Why it cannot make a premature exclusion

Write \(z_v=p_v/Q\), \(s=z_u-z_v\) and \(\alpha=c/Q=1/(2M)\). For live steps let \(f(s)=\max(\alpha,s)\) on \(s\ge -K\). Extend it linearly from zero at −K−1 to \(\alpha\) at −K and make it zero farther left. No removed step contributes this extension to the dynamics. It lets us bound a change even on a round when the next s will be beyond the threshold.

Put \(F(s)=\int_{-K-1}^s f(t)\,dt\). It is nonnegative. For positive s it is at least \(s^2/2\). Hence \(F(s)-s\ge -1/2\) everywhere. Since the slopes of f lie in [0,1], for either sign of a,
\[
 F(s+a)\le F(s)+a f(s)+a^2/2.
\]
For the argument only, follow the quantity
\[
 V=\sum_{\rm open\ uv}F(z_u-z_v)-\sum_{\rm early}z_u+\sum_{\rm late}z_v .
\]

Initially \(V\le M\alpha(K+1/2)=K/2+1/4\). Suppose this bound still holds and no possible step has yet been lost. Choose any possible step e. Take a complete movement containing it. Every step of this movement is open. The last two sums together subtract exactly the sum of the s values on that movement. All terms outside that movement are nonnegative, and all other terms of the movement are at least −1/2. Therefore
\[
 -s_e \ \le\ V+(K-1)/2\ \le\ K-1/4.
\]
The threshold would require \(-s_e\ge K\). Thus none of the closures in this round can lose a possible movement. Removal itself subtracts only nonnegative F terms. Any complete movement gives \(V\ge -K/2\).

It remains to check that the update cannot raise V. At an earlier point let \(g_v=S/Q-1\) and at a later point let \(g_v=1-S/Q\). For \(h_v=\Delta p_v/Q\), truncation gives \(g_vh_v\le -2D h_v^2\). Apply the bound on F to each still open step. Then
\[
 \Delta V\le\sum_v g_v h_v+\tfrac12\sum_{\rm open\ uv}(h_u-h_v)^2
             \le -D\sum_v h_v^2 .
\]
The last inequality follows from \((h_u-h_v)^2\le2(h_u^2+h_v^2)\) and the degree bound. This completes the induction.

## Why every impossible step eventually disappears

Summing the changes gives
\[
 \sum_{\text{rounds},v}(\Delta p_v)^2\le (K+1/4)Q^2/D<T.
\]
Every changing round contributes at least one. A round with all increments zero fixes the calculation, even if a step closed just before the increments. The same numbers and the same remaining steps repeat. Therefore T rounds suffice. The sum also bounds the absolute value of every p, since each absolute integer increment is bounded by its square. Reports do not exceed \(\max(c,2T)\) and the sums do not exceed D times that. These are polynomial bounds in K, including the clock. They give the claimed bit bound. No individual point tests for the absence of all changes elsewhere.

At rest \(|g_v|<2D/Q\) at each point, so the sum of these absolute discrepancies over both sides is strictly less than \(4KD/Q=\alpha\).

Suppose a step uv which occurs in no complete movement remains open. Delete its two ends in the **original** graph. The remainder has no complete movement. By Hall's theorem some set A of the remaining earlier points has fewer than its own number of neighbours in this remainder. Restoring the two ends can give A at most one additional neighbour v. Originally a movement existed, so in the original graph A has exactly its own number of neighbours and v is among them. The [direct argument by following earlier reservations](../reports/count-together/reservation.md) gives the same set without invoking the theorem by name.

All current contributions from A still go to these neighbours. The total received by the neighbours exceeds the total from A by at least the contribution of uv. In scaled units this is at least \(\alpha\). The two sets have equal size. Their totals cannot differ by that much, since even the entire sum of absolute discrepancies is smaller. This is the contradiction. No impossible step remains. The empty graph satisfies the claim vacuously.

Two features matter. If we merely sought one complete movement, we could ignore contributions of other possible steps. And the numerical difference on a step is not itself a count of the movements through it. A negative difference can occur even where that step is possible. See the [five-point case](../agenda/without-a-start/difference.md#if-the-gate-insists-on-a-positive-difference).

## A different use of the number

The [first rule](../agenda/without-a-start/levels.md) uses **only the numbers** between rounds, apart from the shared clock. It continues contributions after a negative gate test and uses a different function for X. The threshold is read from the final numbers. The same argument bounds every possible step throughout this version by \(-s_e\le 3K/2-1/2\), with its own scale. Thus the closure bit is not a general requirement.

For the permanent rule, a retained closure can become decisive. On two rectangles with K=6 and D=3, the threshold is −15,552. The difference moves from −15,550 to −15,554, closing the crossing. Its contribution changes from 72 to zero. The two numbers then move back towards one another. The next difference is −15,534. At rest it is −15,496. Testing the threshold afresh would allow the crossing. A single read on a copy with that one closure erased actually passes red through it. Holding it open only at the original threshold instead allows the contribution to continue and it closes one round later. [Readings on the two designs](../experiments/local-permissions/evidence/cause.json)

This separates a cause which once acted, its continuing consequence and a fresh calculation on current numbers. The earlier threshold need no longer hold for its effect to be in use. Another implementation can attain the same correct final permissions without retaining this bit.

## What the clock gives

Compare a square to a path with 4k vertices. Every square step is possible. On the path only steps numbered 1,3,5 and so on from either end can occur. The middle step, numbered 2k, is impossible. If sites have no coordinates and receive only the common time roles and counted local reports, the middle has exactly the records of a square step through \(2k-1\) updates. The end of the path has had no opportunity to affect it. Any proposed finite time of declaring an irrevocable yes on the square fails against a long enough path.

For the other sign take two eight-step perimeters joined by one impossible step. A long ladder can give that crossing's two ends exactly the same records for an arbitrarily long finite time. Eight edges of each rail at a time have the contacts of a perimeter, and each interior rung has the contacts of the crossing. Yet the central rung can occur. It leaves four even paths that can be paired off. The [induced square-grid coordinates](../agenda/without-a-start/time.md#why-a-no-can-be-premature-too) ensure that no overlooked contact changes the comparison.

In a ladder with \(2m+1\) rungs, each rail has \(16m+1\) points. At least one rung is required. Consecutive used rungs would trap an odd number of points between them on each rail, with no used rung between. Thus exactly one rung is used. Each rung leaves even paths and determines one movement. At distance d from the nearest end, the first difference from the perimeter records occurs after d+1 updates of the richest records. A missing contact is first visible at the end on update one, then at each next point on the next update. Formally each walk maps to a walk of the same length on the perimeters with at most one lift from a given start. The first missing walk reaches an end and then asks for the missing continuation. This proves both equality up to d and a strict loss in the count at d+1. The same argument applies to the path. [Finite checks](../experiments/local-permissions/evidence/waiting.json)

Both examples can be extended beyond any proposed finite time of irrevocable response on the smaller graph. With increasing storage and common trials at bounds 1, 2, 4 and so on, holding the previous result during each calculation, **eventual** correctness follows instead. Every sufficiently large bound works. This need never give a recipient a signal that the last revision is behind it. A separate [finite memory obstruction](../agenda/without-a-start/time.md#one-limit-on-fixed-storage) applies when degrees are unbounded. It leaves fixed storage on bounded-degree grids undecided.

## How much of a combination survives?

Allow a step to have a given kind, such as a mark. At each point form the richest possible previous record together with the multiset of pairs consisting of the step kind and the neighbouring record. This is an examiner's account of everything uniform local broadcasting can distinguish. A step can also retain its earlier record. The endpoint records include their earlier records, so induction still gives identical step histories for corresponding kinds and endpoint histories.

The [stable classes argument](../agenda/without-a-start/local.md) gives a precise positive result. Equal records eventually separate no further on a fixed finite component. Each point in a class i has the same count \(d_{ijr}\) of contacts with class j by steps of kind r. A common size bound allows each point to recover the table for its component. No recognition of a repeated distant individual is needed.

For a type of step ijr put a nonnegative weight \(x_{ijr}=x_{jir}\) on each of its instances. Require \(\sum_{j,r}d_{ijr}x_{ijr}=1\) at each class. Averaging the indicator of any complete movement over each type satisfies these equations. Conversely a rational solution scales to an integer multigraph of equal degree at every point. Repeatedly remove a complete movement, possible by Hall's theorem until no edges remain. This decomposes the weights into complete movements. In particular any positive step occurs in one.

These arguments also apply if every step of certain types is required, or every step of certain types prohibited. Force the corresponding weights to one or to zero respectively. The condition holds in each decomposed movement. In a connected component the feasibility of **all** identically marked steps or **none** therefore survives this loss of information. A requirement for some number strictly between them need not.

Here is the discrepancy on the grid. Join one small square to each of two opposite corners of an eight-step perimeter, as in the [specified coordinates](../agenda/without-a-start/local.md#return-and-joint-use-can-still-be-inaccessible). Each link between parts is impossible. The movements are independent choices of one of two alternating sets on each of the three loops.

| Two identically marked steps | Neither | Exactly one | Both |
| --- | ---: | ---: | ---: |
| One on each small square | 2 | 4 | 2 |
| Opposite steps on the middle perimeter | 4 | 0 | 4 |

Swap the earlier and later roles between the two films. Place the two marks as specified. Both diagrams map onto the same pair of four-cycles joined by one link, with one marked step on the first cycle. In one film two separate small squares lie over the first cycle. In the other the middle perimeter goes twice around it. The mapping preserves the complete multiset of incident step kinds and neighbour types at every place, with two copies of each place and step. By induction every local history has the same population in both films. This includes the marked steps themselves. [Map and all sixteen movements](../experiments/local-permissions/evidence/projection.json)

This is a limit on extracting a joint distinction by these operations. It does not say that the arrangement has lost the relation. The positions of the open gates in the actual network still distinguish the films for an examiner given the wiring. Indeed the complete movements of any legal graph are exactly the complete movements of the graph of individually possible steps. Keeping that **incidence** and giving a local recipient the capacity to use the relation are different provisions.

## When the marks can be told apart

If two marked steps are given different kinds, the class equations already decide each prescribed pattern by fixing their two weights separately. There is also a more direct way of using the arithmetic construction. To test that one step can be used with the other absent, first compute individual permissions. At an endpoint of the step to omit, test whether another possible incident step remains. If none does, omission is impossible. If one does, some complete movement uses that other step, so deleting the marked step leaves a legal graph. On fresh state apply the individual procedure with the indicated step absent. Read the other marked step. Both possible orders give the two mixed patterns.

A signal reporting a failed omission can be relayed in the original connected network for the given bound. Keep those communication links available while masking a step from the calculation. This is a construction under the extra provision of distinct marks. It need not be available to a system receiving two identical marks. On the two connected pictures omission alone leaves four movements each. Two use the remaining mark on separate squares, none on the shared perimeter. This is a deduction from the [movement lists](../experiments/local-permissions/evidence/projection.json), independently of whether a field treats the two marks differently.

## Relation to the broader investigation

The result uses topology in a specific sense. Incidence, the two roles at the ends of a step, and the way in which unbranched paths join matter. A simple count of loops does not settle the case. In the last example even the entire unmarked spatial drawing is the same. The [earlier reduction](going-round.md) gives the relevant information to a global reader. This calculation establishes a means of acting on some of it locally and a limit on which further distinctions follow by the same means.

The occupation rule excludes births, losses and unseen entry or exit. No tracking result identifies an enduring external object by definition. No actual movement is handed to the apparatus. No learning, conjecture or criticism is attributed to the local rule. The formation and use of a condition under specified provisions is the part investigated here.
