# How much of a picture could one movement depend on?

30 December 2026 · [What was asked](../agenda/field-of-view/scope.md) · [Initial proposals](../agenda/field-of-view/theory.md) · [Distance claim](../agenda/field-of-view/distance.md)

Consider an earlier square that is bright. The place one step to its right is bright in the next picture. Does that suffice to say that a contribution could have gone from one to the other? Can this be settled from nearby readings? If several such movements are individually possible, which of them could occur together?

We give exact answers for a particular physical rule. They set limits on what a detector of movement could usefully do under that rule. We then distinguish these answers from what an actual circuit has to compute.

## 1. What the pictures measure

Let F be a rectangle with positive integer side lengths h≤w. Use x for the column, y for the row, both starting at zero. Rotation exchanges the axes. X and Y are the bright sites at two times. Every other measured site is dark. The exterior of the rectangle is unobserved.

Each path runs from a square to itself or to any of its eight neighbours. Its **velocity** v is this displacement, including the possibility of zero. In a given history at most k different velocities are used anywhere, 1≤k≤9. Each light requires at least one path. Arbitrarily many contributions can coincide, divide between destinations from the same place, or enter and leave the field. A bright place can have several occupants. There is no stipulation that a particular occupant can split. Dark places have no occupants. There is no occlusion. A history can be empty. These assumptions are essential.

A request is for the possible inclusion of a particular path from an earlier measured light. It **passes the endpoint check** if its destination is later bright or outside. Requests are the investigator's way of specifying a property. The receiver need not pose or criticise questions.

For each old light list the velocities landing outside or on a later light. For each new light list the velocities bringing a path from outside or from an earlier light. Let C be this family of lists and let τ(C) be the smallest number of velocities meeting every list, zero when the family is empty and infinite if any member is empty.

**Cover rule.** The minimum number of velocities for a collection of requests passing the endpoint check is

`|G| + τ({A in C with A disjoint from G})`

where G contains the distinct requested velocities. This follows by taking the actual velocities of any history in one direction. Conversely, for every required light choose one permitted path using a chosen velocity. Add the requested paths. The union still fits. The same argument works when some readings are missing, by allowing the unmeasured sites as endpoints and imposing requirements just at measured lights. This is a two-picture use of the [prior path result](what-must-travel-with-a-moving-light.md).

In particular a possible movie can exclude one eligible movement only when τ(C)=k. With a spare place we could add that path. At equality the path fails precisely when no set of k velocities meeting C includes its velocity.

**Input domain.** Every pair of binary pictures is possible exactly when h=1 or both h=2 and k≥2. One step across a single row supplies arbitrary entries and departures. Two opposed steps across a double strip do likewise. For the exclusions take X full and Y empty. At h≥2 any one velocity leaves some earlier point inside. At h≥3 the centre of a three-by-three block cannot leave in one step at all. Restrict the remaining claims to possible pairs.

## 2. Can one movement ever be excluded despite its endpoints?

**Theorem 1.** The following conditions are necessary and sufficient for a possible film on which the endpoint check gives a false positive. In each positive case an example exists with the whole earlier field lit and **staying** excluded at a site still bright. For h≥3 put m=(h−2)(w−2), the number of interior positions.

| Allowed different velocities k | A counterexample exists exactly here |
|---|---|
| 1 | w≥2 |
| 2 | h≥2 and w≥3 |
| 3 | h≥3 |
| 4 | h≥3 and m≥2 |
| 5 | h≥3 and m≥4 |
| 6 | h≥3 and m≥5 |
| 7 | h≥3 and m≥7 |
| 8 | h≥3 and m≥8 except 4×6 |
| 9 | nowhere |

### Why the smaller fields suffice

On one square, rest works when both pictures are lit. Any nonzero velocity permits an entry and a departure. On one row add a transverse step to the desired movement. On a double strip add both opposed transverse steps if k≥3. On 2×2 at k=2 any nonzero movement and its opposite let all sites enter or leave. For rest at a lit q add the diagonal from the opposite corner to q. All other old sites can go to q or leave. Any new light other than q can enter. At k=9 add the path directly.

On a compatible pair cover all perimeter requirements with two opposed diagonals. At each interior position choose one movement if necessary. With two lit readings at that position use rest. With just one lit take an available path. Thus m+2 suffice for the film and m+3 for any additional movement. This settles the remaining small cases through k=4.

For k≥7 every set of k velocities meets all perimeter requirements because each has at least three exterior options. Start with the requested velocity and the m interior choices, then extend arbitrarily to k. This proves sufficiency for m≤k−1.

For k=5 or 6 and m≤k−2 do the same up to the extension. There are at least 10−k velocities still available. Choose exactly that many. To cover the perimeter it suffices to retain at least one of each of the four triples having a specified nonzero component on one of the axes. The selection has at most five elements. It cannot contain both opposite triples on either axis. Hence at most two complete triples occur, and if there are two they share a diagonal. Retain that diagonal, any member of the sole triple, or any one member in the absence of triples. Omit just the other 9−k selected movements. The resulting k satisfy the requirement.

### Why 4×6 is exceptional at eight

Suppose some endpoint-admissible v failed. Every set of eight containing v would miss a list in C. For each u different from v, omit just u. Since the pair is possible, the missed list must be exactly {u}. Thus **eight distinct velocities must each be forced by a light with a single option**.

All these lights are interior. Two different singleton requirements cannot come from the two readings at one position, since both would permit rest. The eight interior positions therefore each supply one of the eight different requirements. Pick one such light at each position. Two neighbouring selected lights cannot belong to opposite times. The path connecting them would force the very same velocity for both. Connectivity puts all eight in the same picture. Reverse time and negate velocities if needed.

Now the two rows of four earlier interior lights must each reach a unique later target per light. For any later target, its earlier interior neighbours form a rectangle. Every light in that rectangle must go to that target. The nonempty rectangles partition the two rows of four, and a repeated velocity anywhere would be fatal.

In any one row a target covers either the extreme column alone, the first or last two columns, or three consecutive columns. A singleton and a two-column piece can only lie at an end. The only possible length patterns across four columns are therefore **1+3, 2+2, 3+1**.

If no target spans the two rows, every upper source must go to the outer row above, giving four steps with the same vertical component and only three choices of horizontal component. If any target spans both, its horizontal interval is one of the two pieces in each row. The other pieces must also line up. Each of the two resulting blocks has one common target for both rows or one target per row just outside those rows vertically. In the latter case the horizontal interval uniquely determines the target column.

In each block the horizontal components form an interval of length equal to the block's width. Both rows use this same interval. The vertical components are two distinct values, one per row. All combinations within the block occur. The horizontal intervals overlap because their lengths sum to four and there are only three possible values. The two sets of vertical components also overlap. A velocity therefore occurs in both blocks. This contradiction proves the exception.

### Counterexamples covering every remaining size

Set X full. For k=1 omit the leftmost column in Y and use right. Rest would require all earlier lights to stay. At k=2 use three rows and two columns with only the middle right lit later. Opposed horizontal steps work. With rest in use the old middle left must move right or exit leftward. Right strands the top left. A leftward step strands at least one of the two old right corners.

At k=3 use 3×3, retaining only the top centre in Y. Up and two opposite diagonals work. With rest in use the centre still needs up. Both bottom corners must exit using the one remaining motion, which therefore has to be downward. At least one middle side square has no continuation. At k=4 take 3×4 with the ends of the middle row bright in Y. Four axial steps work. Both horizontal steps are forced by the two interior lights. Rest would leave just one further step for the two middle positions in each of the outer rows. A single step cannot take both positions in a row to the two far-apart targets. It must permit both to leave, which cannot work in both outer rows simultaneously.

For the remaining cases use the following small certificates. The second column gives height by width and each digit pair xy gives a later bright column and row. The next columns specify a covering set. Use compass points with N upwards. The listed forced velocities come from earlier interior lights with just one option. In the three rows with a further step, the named earlier boundary light can only leave via a velocity having the sign indicated in parentheses. In every row the k places are taken and rest is excluded.

| k | Field | All of Y | Forced velocities | Further step and its necessity |
|---|---|---|---|---|
| 5 | 3×6 | 20 51 | NW N NE E | S at 12 (southward) |
| 5 | 4×4 | 10 13 | NW N SW S | E at 31 (eastward) |
| 6 | 3×7 | 30 01 61 | NW N NE W E | S at 22 (southward) |
| 6 | 4×5 | 20 23 | NW N NE SW S SE | — |
| 7 | 3×9 | 20 81 52 | NW N NE E SW S SE | — |
| 7 | 4×6 | 20 51 23 | NW N NE E SW S SE | — |
| 7 | 5×5 | 10 21 24 | NW N NE W SW S SE | — |
| 8 | 3×10 | 30 01 91 62 | all eight nonzero | — |
| 8 | 4×7 | 30 01 61 33 | all eight nonzero | — |
| 8 | 5×5 | 00 11 41 24 | all eight nonzero | — |

To check any row, draw the targets and inspect the three-by-three block around each interior light. For example on 3×10 the leftmost interior light can only go left. The next three all reach 30, the next three reach 62 and the last can only go right. These eight required velocities cover both border lights and all remaining perimeter needs. In every row Y has a supplier for any chosen motion since X is full or the supplier is exterior.

The listed fields are exactly the minimal rectangles satisfying the corresponding numerical conditions. Each example extends. Retain one actual history. Orient the example by reflections so that a velocity used by that history has both components nonnegative. Enlarge to the right and down. Add an old light at each newly measured site, moving with that velocity. Its destination cannot enter the old rectangle. The earlier field is full and the old readings are unchanged. A history with rest at the original mark would give one on the smaller field on restriction. This proves Theorem 1 on all sizes, including the full earlier image claim.

## 3. When can movements co-occur?

**Theorem 2.** A family specifies at most one path at each earlier bright position. Every such family passing the endpoint checks and using at most k distinct velocities fits every compatible pair exactly when

* k≥min(w,4) on a single row,
* k≥min(2w,7) on a double row,
* k=9 when both sides are at least three.

The quantifier means that the family passes the checks on the particular movie to which it is to be added. Repeated velocities are allowed. The restriction to distinct earlier positions matters.

On a single row any transverse step supplies all extra needs. There are only three non-transverse movements. On two rows two opposed transverse signs suffice. There are at most six movements using only one sign or zero, and at most three using zero. With k≥7 the extra choices are always available if needed. When k reaches the number of sites earlier, consider a family with no unused place. All sites must have been bright and requested. All earlier needs are met and a full earlier picture supplies every later light or permits an entry. With places to spare on two rows, add the missing sign. If neither sign occurs there are at most three distinct movements. There is space for two additions except possibly on 2×2 with k=4. There use the other axis if there is any nonzero motion, or simply add both signs if all requests are for rest.

For the lower bounds use Theorem 1 wherever applicable. For the rest, use X full.

* On one row at k=2 let Y be empty. Ask for the two outward movements at the ends. No interior light can continue. At k=3 leave just the first square bright. Request rest there, left to it from the second, and right from the last. The third old light has no continuation when the row has length at least four.
* On 2×2 at k=2 let Y be top right alone. Request rest there and right at bottom right. Bottom left is stranded. At k=3 let Y be bottom right alone. Ask for rest there, down at bottom left and right at top right. Top left is stranded.
* On two columns and three rows, light only the middle right later. At k=3,4,5 take k of the five requests for rest at middle right, up and down at the left corners respectively, and up-right and down-right at the right corners respectively. Middle left can only move right or leave through the left side. None of these is available.
* On two columns and at least four rows, leave only rows numbered 3 and above bright in Y. For 2≤k≤6 choose any k of the following. On the left take up from row 0, down from row 2 and rest at 3. On the right take right from row 0, up-right from 1 and down-right from 2. Left in row 1 needs a leftward step.

All these strip movies are possible by section 1. For any larger field choose a three-by-three block. Keep all later positions bright except the eight surrounding its centre. Two opposed diagonals let every earlier ring light leave the ring into brightness or the exterior. The rest of the field can stay. At 3≤k≤8 take k distinct ring positions and request a step at each directly away from the centre. All endpoints pass. These movements fill the k places. The centre can only stay. For 4≤k≤8 choose all four diagonals among the requests. Every proper subfamily then fits. Enlarge it to k−1 of the selected requests, still containing a pair of opposite diagonals, and add rest. At k=9 add any eligible paths. This proves Theorem 2.

Even a three-way obstruction can escape every two-way check. Take two columns and three rows with just the right column bright at the second reading. With k=3 request down, rest and up from the top, middle and bottom of the right column. Any two requests can be met by adding left. The three together leave middle left stranded. A procedure that accepts a family upon finding all its pairs feasible therefore fails. What information a complete catalogue of pairs plus the law could encode is a different question.

## 4. A single distant reading

**Theorem 3.** For every k=1 through 8 and every r≥4, there are possible films in a common three-row camera differing only in the later reading at column r of the middle row. Sites 1 and 2 of the middle row are bright at both times. In one film all contributions from old 1 must travel right and only they supply new 2. In the other all contributions from old 1 must stay, and only old 2 supplies new 2. Both outcomes fit their common restriction to columns 0 through 3. At k=9 such a reversal is impossible on compatible films with the endpoints preserved.

For k=1 use columns 0 through r+1. Light only the middle row from 0 to r−1 in the first picture. Light the same sites in the next, with or without r. With r lit it requires a path from r−1 and so a rightward shift. Let a path enter at 0. With r dark the earlier r−1 cannot move right and the later r−1 cannot be supplied from the right. Vertical motion cannot account for the interior row. Rest fits. On the common four-column crop take either rest or a shift with an entrance and an exit.

At k=2 take columns 0 through r+3. Only the middle row is lit. Use earlier sites {1,2,r,r+2}. Use later {1,2,r+1} in A and add r in B. The old r+2 must move left. Old r must move right in A. New r must be supplied by rest in B. Exchange 1 and 2 in A, keep them still in B. These movements and the remote ones realise the observations. The remaining choices at 1 and into 2 are unique. B can also include a contribution from 2 to 1. On the crop both rest and exchange work.

For each extra place up to k=8 place an isolated earlier middle-row light in a fresh block of three columns centred at r+5, r+8, and so on. End one column beyond the last centre. Each such light has exactly one later target in its block, chosen one step from it in a different direction with nonzero vertical component. No light at the centre can leave its block. The new mandatory velocities cannot serve an old light at 1,2,r,r+2 or supply a later light there, or at r+1. The extra paths give realisations and the same local alternatives. At k=9 any path passing its endpoints can be added on a compatible film by section 1.

Thus no fixed radius of access to **the measurements alone** settles that movement on every width for k<9. On a communication line with dependence extending by at most one column per round, equal initial preparations and just this late sample changing, a differing response at 1 or 2 needs at least r−1 or r−2 rounds respectively. Induct on the rounds for which inputs can still differ at that site. The observation about communication does not constrain a device that can receive a signal across the field in one step.

The source of this effect is the shared restriction on the number of velocities. It exemplifies a particular way separate events can constrain one another. A different physical law can sever this dependence. The pixels alone supply no reason to impose this law.
