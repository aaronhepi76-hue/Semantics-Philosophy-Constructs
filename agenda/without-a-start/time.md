# Without a bound on the size

31 December 2026 · [Locality assumptions](scope.md) · [A finite prescription](levels.md)

## When is it safe to stop?

1. With a supplied size bound and finite arithmetic depending on that bound, use the common read time of the proposed integer rule.
2. On an arbitrary finite film whose size is not supplied, with growing storage, try common bounds 1,2,4,8, and so on. Each stage starts a separate local calculation from zero and holds the **previous** output while working. Try the whole allotted duration for that bound even if it is too small. Use D = K. For undersized bounds, incident sums may exceed the proposed limits, so allow arbitrary integers or explicitly saturate at limits proven sufficient for valid bounds. Every stage is finite. All sufficiently late stages give the correct answer. The held values eventually stop changing. This is not an internal indication of the time past which the answers will remain correct.
3. Without a supplied bound there is no general uniform local procedure which irrevocably declares a correct answer at every step after some finite time on every film. Even with growing storage, both a yes and a no can be impossible to certify this way.

## Why a yes can be premature

On any filled even cycle all steps are possible. Suppose a step on a cycle gives an irrevocable yes after some finite number h of local rounds. An even path of 4k vertices with k sufficiently large has a middle step whose ends are farther from the path ends than the signal could have travelled. Put the same time roles at the compared ends. Its central step is number 2k from either end. Only odd-numbered steps occur in the unique complete movement. It is impossible. All locally visible records agree through h. Both a square and an arbitrarily long straight path are induced lattice examples. In particular a sufficient time can have to grow at least linearly with the size bound in this model.

## Why a no can be premature too

Use two eight-step perimeters connected by one step. Put the upper perimeter at x and y between −2 and 0, the lower at x between 0 and 2 and y between 1 and 3. Their sole crossing from (0,0) to (0,1) is impossible by balance. Use even sum early. Compare a finite ladder with a rung between (6j,0) and (6j,1) for each integer j between −m and m. Between successive rungs, trace the upper rail by these eight unit moves, and likewise for the lower. U decreases y, D increases it.

```
upper  RRURRRRD
lower  DRRRRURR
```

Include every axial contact. The occupied places along y=0 within a period have x residues 0,1,2 and along y=1 have residues 0,4,5. Thus only rungs meet across rows. The upper detour occupies row −1 at residues 2 through 6 inclusive and the lower detour row 2 at residues 0 through 4. Each connects only at its ends. The graph is induced.

Away from the end rungs each upper interval projects once around the upper perimeter from its attachment point, and each lower interval once around the lower perimeter. At each interior rung the junctions have the same three contacts as on the two perimeters. The step in the middle consequently has the same local records for as many rounds as desired by taking m sufficiently large. The projection preserves early and late roles because the period has even length.

Use the middle rung. Removing its two endpoints leaves four continuous rail segments each of 8m vertices. Pair along each, ignoring other rungs. This is a complete movement. Thus a finite irreversible no on the fixed two perimeters cannot be guaranteed correct on every film with those same local records up to that time. Nothing here rules out an explicit receipt of completion, additional boundary information, or other supplied distinctions.

## One limit on fixed storage

For arbitrary degrees even eventual correctness can fail with **one fixed finite collection of site states, step states, report alphabets and uniform local instructions**. The site may apply a rule to multiplicities of any size. It can only record and broadcast from fixed finite alphabets. A fixed finite schedule controller is allowed, as is any common sequence taken from a fixed finite set of operations. The latter sequence must coincide on the two compared films.

Let the total size per side be L. Divide early points into U of size a and X of size L−a, and late points into V of size b and Y of size L−b. Use every link between U and V, X and V, X and Y and no others. Take \(1\le a\le b<L\). Complete movements exist. Exactly b−a of the crossing links X to V must be used, so each is individually possible when a<b. None is possible at equality.

By symmetry each of the four classes has one current site state and each of the three link types one current step state. The two early classes can see multiplicities depending only on b and L. For the late classes, fix L and consider the table indexed by each available instruction, each possible internal state and each possible pair of incident report types, including equality. For each such input record the response of V to a copies of the U report and L−a copies of the X report. Also record the response of Y to L−a copies of its one report. These two tables take on only a fixed finite number of values, independent of L, since their index and value sets are finite. Thus for a sufficiently large common L there exist \(a_1<a_2\) with the same tables. Now set \(b=a_2\). Every step and every point evolves identically class by class in the two films by induction. This contradicts the required eventual distinction at a crossing.

This obstruction allows unbounded degree. It does not settle the case of fixed local storage on the axial grid, nor an unbounded clock that can select infinitely many different tests of multiplicity. It places no restriction on the finite storage growing with a bound in the [integer construction](levels.md).
