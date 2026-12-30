# One interval, the same amount of change, different positions of the activity

Additional theory before trials · [Question](question.md) · [Fixed choices of future intervals](intervals.md) · [One specified use](fixed.md)

The ordinary operations can be separated by chosen gaps. Here permit **any** continuous positioning of finitely many ordinary frames in a fixed elapsed interval. Between these frames strengths decrease proportionally by a positive factor. Require the same total factor C strictly between zero and one in every comparison. For example, an exponential change gives each frame a weight equal to exp(−remaining duration/time constant). These weights are in [C,1], ordered from small to large, and every such choice is possible. Allow coincident successive frames in a specified order. Gaps leave the pulse set unchanged. The remaining time after any last frame can be positive. Do not grant elapsed-time observations or a timing choice to the field itself.

## A first test

Choose again one versus two 12s, padded to equal length and cleared before the interval. Use C=1/4. At a specified point inside the interval give just one more forced 12. Let its remaining weight be w. At the end, force 13 then read 1 on 3. This is exactly the earlier test. The two contrasts after 13 are

`1/4+w−1,         1/2+w−1.`

Thus at w≤1/2 neither fires. At 1/2<w≤3/4 only the second fires. At later w both fire. Include the exact endpoints and w=5/8 for strictly opposite drives. A later site 3 with two fresh 23s provided just before the test can receive the difference as in [the ordered-gap trial](intervals.md). With the common factor unchanged, the difference can show up or disappear with just the position of one common exercise. Neither the timing within the separating region nor the contacts need differ between the two pasts.

## How general is that comparison?

For any two arbitrary tables whose difference is nonuniform some row and proper singleton cue have unequal contrasts. Let their normalised starting values in [the earlier units](intervals.md) be x<y. A series of forced operations can add any signed integer to this contrast. Give the same operations adding a sufficiently large positive integer k at one interior instant and adding −l at the very end. Choose integer l strictly between Ck+Cy and k+Cx. Such an integer exists for k large enough. Then the open interval

`( (l−Cy)/k, (l−Cx)/k )`

lies inside (C,1). For any w in it the two final contrasts Cx+wk−l and Cy+wk−l have strictly opposite signs. Force the proper cue without its recipient and let the recipient respond. This exposes any nonuniform difference with just **one independently placed interior instant**, even when the total decrease is fixed in advance. There can be many forced contacts at that instant. The width is C(y−x)/k. A contrast difference which is arbitrarily small need not tolerate a fixed uncertainty in placement.

At the midpoint the absolute contrasts are C(y−x)/2. Holding labels fixed, moving other high and low contacts by sufficiently little preserves strict separation. If exact equality fails on an endpoint, that concerns a different and less robust test. Timing can only enter through the relative weights of earlier and later changes. The two cases receive precisely the same timing.

A single interior instant is sometimes necessary under this convention. With C=1/4 take x=1/4 and 1/2 after an earlier preparation and use only forced frames at the ends before reading at the final time. With the contact and gap stages specified like this, all effective thresholds in original units are integers. The identical-pulse case of [the fixed interval calculation](intervals.md) applies. If allowed to move a new 12 with k=1 the two contrasts can instead straddle zero after an ordinary 13 for w strictly between 7/8 and 15/16.

## A separate bound for exact rearrangement

Let m be the number of unordered pairs of sites. At a common total C it seems possible to impose **any specified additive displacement** X on the final table C Q, modulo a uniform offset, using forced contacts at no more than m−1 distinct interior instants plus contacts at the ends. To reach a prescribed final pulse set P subtract its final increment M(P) from X first and force P at the end.

Subtract the smallest coordinate of the desired displacement from all coordinates. There are at most m−1 positive residuals v. For each choose a positive integer k with k(1−C)>v. Realise −k on its edge modulo uniformity by forcing all other pairs k times when the remaining factor is w=1−v/k. Realise +k on that edge at the end. The net shift modulo uniformity is k(1−w)=v. Sort all the selected w so the frames have these remaining weights. All actual entries stay nonnegative.

Fewer than m−1 separate interior instants cannot suffice **for every real displacement**. For any fixed finite sequence of pulse masks, times grouped into r interior instants and a specified assignment to endpoints, the displacement lies in an affine subspace of dimension at most r in the m−1 dimensional space of tables modulo uniform values. There are only countably many such finite choices. A countable union of lower-dimensional affine subspaces cannot cover the full space, since each has zero volume. Allowing intermediate contacts would still give at most countably many pulse words. This lower bound concerns exact physical displacements with continuously chosen weights. It does not count the instants needed to elicit one bit, allow a finite precision approximation or distinguish one unknown member of a finite list.

Given the asserted displacement construction, apply X=−C Q. One of a pair of arbitrary starting tables becomes uniform. A nonuniform difference survives in the other. In that case a singleton comparison can distinguish them. After this interval the [proposed extension of the fixed-test theorem](fixed.md) should carry the distinction to any pulse test which varies on ordinary reachable states, using further forced steps and at most one conditional step. The procedure uses knowledge of the histories. It is neither a change Ada selects nor a simultaneous test of every unknown pair.

## Attempts to refute these deductions

* Try exactly the same labelled contact sequence with just the weight of the intervening exercise changed. Verify the two drive inequalities and both tie endpoints. Use contact controls at both ends and in the middle. Stop the arrival only at the later recipient, then restore it. Compare the same result when only the timing weights of later increments vary in a representation with no decay.
* Try nonintegral tables at three to at least five sites, unequal cue sizes and common factors including one close to one. Generate actual pulse groups carrying the intended translations and independently verify physical and uniform-offset effects and signs. Check that weights multiply to the intended total. An accidental lower count for special targets would not refute the claim for all targets.
* Include a strictly positive minimum separation of ordinary frames as a change of permissions in interpreting the result. Then the number of allowed frames in a fixed interval is limited, and the construction with arbitrarily many coincident contacts is unavailable. Do not present a count on ideal continuous weights as a finite capacity claim about human memories.
* If no common future time can be chosen by the investigator, the witness does not supply an internal procedure. If the pasts are identical up to a uniform offset and have the same mask, the timing changes can never create a difference. Keep a matched example of this kind.
