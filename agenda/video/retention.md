# How much of the second view can be discarded?

30 December 2026 · Before any new movie trials. [The model and general bound](paths.md) · [Earlier rival based on a tally](../../reports/sensing-reorganised/order.md).

## The task and what is already settled

Hold a camera fixed on a 4 by 4 cyclic grid. Allow the nine constant velocities (horizontal and vertical components independently −1,0,1) and the union of at most two arbitrary translating masks. After the first two exposures X,M, retain some information. Two neighbouring bright sites p,q in M are the target. After a third exposure Y, require the complete set of ordered displacement pairs possible together at p,q in the **middle** view. The appearance of the third image cannot change the position of the target in the second.

The full direction sets at every middle site suffice. They permit exact recovery of X. Given Y and the other grants, the later calculation is then possible. The complete record could give the same later answers as an earlier organisation. Even a favourable mathematical result about sufficiency would not settle which recipient used what.

## A smaller summary that fails by hand

Give the receiver M, the set of all viable global choices of one or two **nonempty** velocities, the possible direction sets at p,q and the division class of every grid neighbour pair that is lit at both ends in M. A class records whether the two can share a displacement and whether they can take different ones. The exact target relation before the new exposure already follows from the two sets and the viable global choices. For a specific global choice, both assigned velocities must be in it and each local path present. The maximal masks then realise both.

Here is a predicted failure. Rows 1 and 3 are always empty. Entries list the lit columns, indexed 0 through 3. Target p and q are respectively 0 and 1 on row 0 of M.

| Row | X in P | X in Q | Common M | Common Y |
| --- | --- | --- | --- | --- |
| 0 | 13 | 13 | 013 | 13 |
| 2 | 023 | 012 | 0123 | 123 |

No vertical translation can fit either prefix. A stationary part and a part moving right or left remain. Row 0 column 0 of M moves, 1 and 3 stay. At row 2 neighbouring sites can share a displacement or take different ones in either movie. The two summaries appear equal. Under Y, row 2 column 0 of M cannot stay. In P its path had to arrive from 3. In Q it had to arrive from 1. Thus the remote change is predicted to force opposite directions at p. The number of possible directions on row 2 at column 1 already differs between P and Q. Confirm each detail independently. Do not assume the figures have been proved by suggesting the example.

## A sharper conjecture

Add to that summary **the number of possible directions at every lit site**, recorded separately by position. Does this suffice uniformly for the prescribed later joint use? This is a conjecture for this finite family. Exclude neither overlaps nor directions initially silent elsewhere. It is plausible because each middle count is now a sum of previous brightness bits at known offsets using the same set of globally live velocities. The global choices also require that each viable pair cover every bright position in both views. These constraints can reconstruct part of what was thrown away. Yet distinct sets of equal size can still have different members. Which difference can a later view use?

For a counterexample require two distinct X with the same M and **exactly the same strengthened summary**, together with one common Y legal in both, and unequal joint possibilities at the target. Separately seek opposite unique displacements at p, forced sharing versus forced separation, and a difference between joint relations even when their two new individual direction sets are equal. Distinguish cases where only the legality of Y differs. If the summary already identifies X, say that directly. No statistics on natural videos are at stake.

## Why a wide comparison might help

Translation, quarter-turn symmetry and ordering let us fix p=(0,0), q=(1,0). M has 14 free bits. The first and last images each have 16. There are 2³⁰ ordered prefixes and 2⁴⁶ triples before feasibility. Work by **distinct images** to avoid counting the same movie repeatedly through hidden mask choices. For each M retain just the feasible X, group by exact agreement of the strengthened summary, then only the groups with at least two members require checking a common Y. A group is sufficient on legal inputs at a given Y if and only if all legal members give the same ordered relation. This checks a proposed quotient of the histories. One separating pair refutes sufficiency. Complete enumeration would delimit where stronger failures occur or rule out specific failures on this grid. It would not establish a law on arbitrary grids.

## Checks required

Require a small independent enumeration from hidden masks, a direct calculation using the maximal paths, and exact agreement on the tested data. Keep the full viable singleton and pair list, with no spurious empty second velocity. Count each adjacent edge once, including wrap edges. Keep masks, target labels, zero readings, ordered displacement pairs, unknown and conflict distinct. Verify computational witnesses independently by reconstructing both prefixes and both complete triples. Look for the hand failure, the missing-site example, the remote steady light, stationary and wholly dark frames, and an overlap giving a genuine alternative. Vary the assumptions before moving to stronger language.

If a wide comparison is implemented, count complete groups and distinguish those counts from prefixes, movies and generating histories. The single Colab cell must preserve its own independently inspectable results, restart without double counting and leave unrelated studies alone. A purely local reader using only the strengthened summary and a reader recomputing from all three images can be separated by this test if any such pair exists. A claim about an actual transfer through a retained relation still needs the distinct intervention comparison.
