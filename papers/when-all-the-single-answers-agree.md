# When all the single answers agree

30 December 2026 · [Why ask](../agenda/field-of-view/catalogue-question.md) · [Scope](../agenda/visible-catalogues/design.md) · [Predictions](../agenda/visible-catalogues/bounds.md)

**Suppose a device has already worked out every route that a light from an earlier visible site could take. How much more must it retain if it is to reproduce exactly which routes could occur together?**

In a particular two-picture world the answer is at most six more binary places, no matter how large the pictures are. At some movement limits five are insufficient. The reason has to do with what can enter from beyond the picture. This result is conditional on the substantial record just granted. Neither the work involved in forming that record nor its own size is bounded by six.

## 1. Domain and meaning of the two bounds

Take a rectangle of w columns and h rows. Positions (x,y) start at the top left with (0,0). Each path has one step v with both components in {−1,0,1}. The whole film uses at most k distinct such steps, including rest when used. The earlier bright set X and the later bright set Y indicate occupancy. Each measured light must be supplied and measured darkness forbids all paths through it. Either endpoint can lie outside. Contributions may overlap freely, and all paths obeying these conditions can be included together if their velocities still fit the allowance. We consider **compatible** films only. The [previous study](how-much-of-the-picture.md) gives the answer for checking just the endpoints, without first determining all feasible individual routes.

A family prescribes a movement at each of some distinct earlier in-frame sites. A specified path may leave the frame. A yes answer means at least one realisation contains all these paths simultaneously. No family specifies an exterior source. Use the same index set of all possible prescriptions for every picture on a given camera. A dark source simply returns no, and the empty family returns yes. The order-d table supplies all answers on at most d distinct earlier sites. Call the order-one table M, identified with the set of paths it accepts. The full table supplies the answers on all families.

The next operation knows the law, camera and k. It has no access to the original pictures or later addresses apart from its stated record. We consider two measures of that record.

* The least order d whose table determines the full table.
* Given M, the least number b of additional binary places allowing exact recovery. The encoding and decoding rule may be fixed in advance. A single film must have the same retained state for every later use. No data can arrive in the timing, shape or labelling of the record.

For fixed camera and M, count how many **different full tables** are possible. If this number is n, at least n distinguishable records are needed. Otherwise two different tables would have identical records, giving the same output even where the correct answers differ. Conversely n labels suffice by enumeration in that class. We also give a direct encoding independent of such an enumeration of films.

**Theorem.** For fixed k the worst cases over all camera sizes are as follows.

| k | Least complete order d | Largest n with one M | Least b |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 43 | 6 |
| 3 | 3 | 47 | 6 |
| 4 | 4 | 47 | 6 |
| 5 | 5 | 16 | 4 |
| 6 | 6 | 16 | 4 |
| 7, 8 or 9 | 1 | 1 | 0 |

The positive b values are for fixed-length binary storage. The exact number of distinct residual answers is n in the worst case. Numerical labels, processing time and how the organisation was formed are outside this counting question.

## 2. What has a record organised by source omitted?

Every earlier light is the source of at least one member of M because the film is possible. Every in-frame destination of a path in M is later bright. Denote those later lights by Z. Some later lights can have **no possible visible supplier**. Each such light in Y outside Z must receive at least one path from the exterior. It is on the boundary. It may even have an earlier neighbour whose connection to it is impossible for reasons elsewhere.

For a site y write I(y) for the set of velocities which can enter it from outside. The following lists are enough.

1. For each earlier light list the velocities of its paths in M.
2. For each member of Z list the velocities of paths in M arriving there, together with I(y).
3. For each remaining later light retain a requirement to use some member of I(y).

**Reconstruction lemma.** A prescribed family is possible exactly if every requested path is in M and there is a set H of k velocities containing all its requested velocities and meeting every list.

Any realisation supplies such velocities. Pad the set to k if necessary. All its visible-source paths are in M. For the converse, each list has a member in H, hence a path covering that observation. Take those paths and add the prescribed paths. No path touches measured darkness. Their union gives a realisation. We have used the ability to combine positive contributions without displacing one another. This argument would need re-examination under capacity limits, occlusion or a restriction to one occupant.

Only item 3 needs a supplement to M. Duplicates do nothing. A requirement containing a smaller required set is redundant. No count or address is needed for the unrecovered sites after replacing them by these requirements. To see why, give the unknown sites whichever actual addresses made those lists. Each can be supplied separately by the same allowed step if necessary. The answer about visible sources is independent of its precise address. **Reproducing the later image would be a different operation.**

Conversely, M and the addresses of all later lights recover X and Y. So do M and all feasible exterior entry paths. In both cases the full table follows with no additional record. The omission arises from indexing only by visible earlier sources.

### Which entry requirements matter?

For h,w≥2 let N, E, S and W denote the four signs. A velocity can have two. An entry into a position on just the top side needs S. On the left it needs E. Either sign suffices at the top left. The other sides and corners are obtained by rotation. For each side requirement there are three eligible velocities, and for each corner there are five. Record a set of required individual signs and any remaining corner requirements not incident to those signs.

| Number of single signs required | Remaining possibilities, including which signs |
|---|---|
| 0 | Any of 16 corner selections |
| 1 | Four choices and two remaining corners each, giving 16 |
| 2 | Four adjacent pairs with one corner left, or two opposed pairs with none, giving 10 |
| 3 | Four choices with no corners left |
| 4 | One choice |

Thus at most 47 descriptions suffice. A camera with one row or column has at most three types of extra requirement, so even the unreduced set gives at most eight descriptions. In that case every requirement has at least six options.

At k≥5 a k-set cannot avoid all five members of any corner list, so at most 16 choices of single signs matter. At k≥7 it cannot avoid any triple, so no supplement is needed. At k=1 the requested velocities must agree. When they agree, any one feasible witness can receive all the others. An empty request always works.

### The stronger bound at two

Consider all the films sharing one M. If any step in M has zero horizontal component, no such film can require both E and W as individual exterior requirements. Its other step could not supply both. This removes four of the 47 descriptions, since the two opposite signs already meet all corners and the remaining single signs can be chosen freely. The same argument applies to zero vertical component. This includes rest.

If every supported movement is diagonal, any two **distinct** such movements meet every corner. Just one of the four diagonals can avoid both signs of a given corner. For two requested directions it therefore suffices to retain the individual signs. A family with one distinct velocity can be answered from M alone, and more than two cannot occur. This includes the vacuous case of empty M. The maximum is at most 43.

## 3. Which order of simultaneous observations suffices?

There is a general upper bound of k. Reject a family if it uses more than k movements or any path outside M. Otherwise take one representative per distinct requested velocity. Any realisation of the representatives can be extended by adding the remaining prescribed paths, since no endpoint is forbidden and no new velocity is needed. This argument concerns every family, including those using one velocity many times. Order zero is insufficient for every k since an empty and a stationary film can disagree.

For a matching lower bound at k=2 through 6 take **two rows of six**. At both times all six positions in columns 0 through 2 are bright. Add one more light at the second time only. Put it at the top of column 4 in the first film and at the bottom of that column in the second. No visible source is within one step of it. The endpoint permissions from visible sources are therefore the same.

Down alone supplies the whole first film. Top lights step down, bottom lights leave and new top lights enter. Up alone supplies the second. Any collection of at most k−1 eligible prescribed paths can add that step, so **all** answers of lower order agree. In fact the counts of measured lights agree, and no path is compulsory in either film. Rest plus an entering diagonal also suffices in each case and shares no path with the single vertical step used there.

Now take k different sources among the six old lights including the top and bottom of column 1. Send them all to the top of column 1. The displacements are distinct, include rest and up, and none points down. Rest can supply the entire original block. The bottom extra light can enter using up. The top extra light cannot enter using any of the k requested steps. There is no place left for another step. Thus the full tables differ.

Even the coincidence at the destination can be removed. On a six-by-six camera illuminate the top three rows throughout. Give one film a single extra late light at (5,4) and the other one at (0,4). Each film can be served by a single horizontal motion, west and east respectively. No visible old light can reach either extra light. Use the first k of the following, listed as (earlier position, direction).

```text
(1,2) rest     (2,2) E      (1,1) N
(4,1) NE       (2,1) S      (3,1) SE
```

Both the earlier positions and the later destinations are distinct. Rest covers the original field and east permits the extra light on the left. None of the steps permit the extra one on the right. This proves the lower bound even for prescriptions with distinct measured destinations while unrestricted contributions can still overlap.

## 4. Why fewer storage places will fail

For each claim we need many films with the **same** singleton table and different full tables. In the constructions below, choose one additional late light per selected side or corner requirement. Put it where only exterior contributions can reach it. This supplies an actual film with that requirement and no other extra light. We will show that each chosen pattern admits a realisation.

To read the selected pattern from full answers use two tests.

* For a single sign use k prescribed movements whose collective signs are exactly the other three. All other single requirements and every corner are met. If these k paths also serve, or can be supplemented at those same velocities to serve, the original film, they fail exactly when the omitted sign is required.
* Once the required individual signs are known, each remaining candidate corner joins two unrequired signs. Use k prescribed movements giving exactly the **opposite** two signs. Among remaining possibilities only that corner can prevent the original film from being supplemented.

These tests require distinct earlier sites and k distinct steps at the particular endpoints. Merely naming an abstract set of movements is insufficient.

### Two movements with a common M

Use a seven-by-seven field. In rows 3 and 4 light the even columns at the first time and the odd columns at the second. Add any selection of the four corners, column 3 on the top and bottom, and row 1 on the two lateral edges, in the second picture only. Use reduced descriptions, excluding selections requiring both N and S individually. This leaves 43 choices. None of the new lights is within one step of any earlier one.

Every visible path needs a nonzero horizontal component. A purely horizontal step to the right alone covers the base pattern. Each even column reaches an odd one or leaves, and every odd column receives a path. The leftward step works too. Also, two diagonals with opposite **vertical** components cover the pattern, regardless of their horizontal signs. One moves lights from the first active row to the second, the other in reverse. Each sends the even columns to all the odd ones with one exit.

Each diagonal can therefore be used with its opposite to meet all requirements. To use a horizontal axis, add a diagonal pointing the other way horizontally. Choose the diagonal's vertical sign to meet the sole vertical sign required, if any. Together these meet every corner. Thus all eligible visible paths remain feasible in every one of the 43 cases. In particular M is constant.

To omit a horizontal sign use two diagonals with the other horizontal sign and opposite vertical signs. To omit a vertical sign take a horizontal axis and a diagonal with opposite horizontal component and the desired vertical sign. For a corner take a horizontal axis and a diagonal with the same horizontal sign giving exactly the two required opposite signs. All these pairs cover the base pattern. Use the following wires, with xy giving column and row. All sources and destinations are distinct and inside the camera.

| Step | E | W | NE | NW | SE | SW |
|---|---|---|---|---|---|---|
| Earlier | 23 | 44 | 04 | 64 | 03 | 63 |
| Later | 33 | 34 | 13 | 53 | 14 | 54 |

This distinguishes all 43 patterns. A [second construction](../agenda/visible-catalogues/bounds.md) uses just three rows of seven with departures allowed.

### Three to six movements

On the same camera light **all** columns of rows 3 and 4 throughout, and use the same eight possible additional late positions. At k=3 or 4 take all 47 reduced descriptions. At k=5 or 6 take the 16 selections of individual signs. Two opposite diagonals cover both active rows and meet any exterior requirement. Thus any one endpoint-eligible path can be added, and M stays fixed.

To omit a sign use rest and the two diagonals pointing away from that sign, then pad to k among the six available steps omitting it. To omit a corner at k=3 use rest and the two opposite axial directions, one opposite each sign of the corner. At k=4 add their diagonal. Rest supplies the original band. Any of these tests uses a subset of the following fixed wires, again with distinct measured sources and destinations.

| Step | NW | N | NE | SW | S | SE | E | W | Rest |
|---|---|---|---|---|---|---|---|---|---|
| Earlier | 14 | 24 | 34 | 13 | 23 | 33 | 43 | 64 | 63 |
| Later | 03 | 23 | 43 | 04 | 24 | 44 | 53 | 54 | 63 |

Thus exactly the asserted maxima are attained. Since 32<43≤47≤64, six binary places are needed in the two through four cases. At five and six the exact maximum is 16, hence four places. This proves the table.

## 5. The part that generalises

The argument using one representative per movement needs only a common bound on labels, positive coexistence and permission to add any individually feasible path whose label is already used. It does not use spatial geometry.

For any two-exposure system with independent paths carrying one of finitely many labels, fixed path endpoints and known exterior options, the reconstruction lemma works with a list of eligible exterior labels at each unrecovered observation. Suppose a finite set of labels V is available and at most k≤|V| may be used. An exterior requirement with more than |V|−k labels is automatically met. After deleting duplicates, supersets and automatic requirements, the remaining collection suffices. The count of six binary places belongs to the specific nine-step rectangle. Other geometries can have other collections of entry requirements.

Here we have traced a particular omission to the source chosen for indexing information. A complete order-one record in **both** directions would identify the later lights immediately. The theorem by itself does not show that a particular physical arrangement forms or reads either kind of record. The [receiver tests](../experiments/joint-releases/README.md) address this last point for one construction. The [illustrated example](../reports/visible-catalogues/Together.html) lets a reader try the two-row case.
