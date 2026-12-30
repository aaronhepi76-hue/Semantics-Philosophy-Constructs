# Conjectured exact costs for a visible-source record

30 December 2026 · [Fixed record and questions](design.md). Hand derivation before trials. Use x for column starting at zero, y for row increasing downward. Label a side by the **inward** direction required of an entry across that side. A top-only light requiring entry needs S, one at the left side E, and the top left corner accepts either. A nonzero vertical component contributes N or S and a nonzero horizontal component E or W.

| k | Smallest complete order | Largest number of distinct full answers for a single order-one record | Extra binary places |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 43 | 6 |
| 3,4 | k | 47 | 6 |
| 5,6 | k | 16 | 4 |
| 7,8,9 | 1 | 1 | 0 |

## Reconstruction

Let M contain exactly the visible-source paths answered yes. It recovers the old lights as source positions and a subset of later lights as in-frame targets. Build the following lists of velocities. For each old light use all its steps in M. For each recovered later light use the velocities on incoming paths in M and all possible entries from outside. For every other later light in the actual picture retain just the requirement for an exterior entry. This last information is the proposed supplement to M.

A set of requested paths must lie in M. Extend their velocities to some k-set. There is a realisation exactly if at least one such k-set meets every list. For necessity all visible paths of a realisation are in M. For sufficiency take supporting paths, including entries as required, and add the requests. The exact addresses of the extra exterior requirements are immaterial once we know their types. A later light might have an endpoint-admissible visible predecessor but no such feasible one. Record the exterior requirement in that case too.

This gives at most 47 descriptions for ordinary fields as in [the design](design.md). With k≥5 every corner requirement can be dropped, leaving at most 16. At k≥7 every side requirement can also be dropped. Single rows have only two ends and the interior, and at most three types, so the upper bounds through six still hold. At k=1 one common velocity is enough if each requested path is possible and their velocities agree. More generally use one requested path per distinct velocity to obtain the order-k bound. An order zero record loses even the difference between the empty and a stationary film.

At k=2, if any velocity supported in M has zero vertical component no pair of velocities containing it can supply **both** required vertical signs. Remove all descriptions requiring both. These are four descriptions since all corner clauses are then redundant. Similarly for a zero horizontal component. If all supported steps are diagonal, every pair of distinct ones meets every corner requirement. A single distinct step is handled by singles alone. At most the 16 selections of individual sides matter. Thus 43 is the proposed upper bound.

Supplying all feasible exterior entry paths or the entire later picture instead should need zero extra places for every k, since the missing lights are then known or recoverable. Mere knowledge of the number of lights or all individually compulsory paths may not suffice.

## Proposed sharp constructions

### Two movements

Use seven columns and three rows. Earlier, light columns 3 and 4 in rows 0 and 2. Later, light those columns only in row 1. Add any selection of isolated later lights at the four corners or at side sites (1,0),(1,2),(0,1),(6,1). Choose one site for each required sign or corner clause, drop redundant corners, and exclude simultaneous E and W requirements. These are the proposed 43 examples.

The six velocities with nonzero vertical component should be the only ones with visible-source paths. Each vertical axis alone covers the base. Two diagonals with opposite horizontal signs cover it too. This includes diagonals in the same vertical direction. The two adjacent columns permit movement toward one another, and the edge permits movement away. Each diagonal pairs with its opposite to meet every exterior requirement. For a vertical step add a diagonal with opposite vertical sign and the required horizontal sign if any. Thus all eligible visible paths should work singly throughout. Adjacent old lights cannot reach any added position.

Use two different visible sources. To test a required single sign, take a pair providing the other three signs. When omitting an east or west sign use a vertical step with an opposite-vertical diagonal. To omit a north or south sign use two diagonals agreeing vertically. To test a remaining corner take a vertical axis and the diagonal giving precisely the two opposite signs. Check the corresponding visible requests exist and can be made on distinct earlier sources, allowing departures. These pairs cover the base. Each test therefore detects exactly its intended clause after recovering the single signs. This is a code for distinguishing the answers, not an assumption that any device has those answers in advance.

A separate construction to check the special geometry uses a seven-by-seven camera. Earlier light the even columns of rows 3 and 4, later the odd columns of the same rows. Add requirements at corners, column 3 of the top or bottom row or row 1 of either lateral edge. Now omit simultaneous N and S requirements. Horizontal travel alone can supply the whole undisturbed band with exits. A pair of diagonal steps with opposite vertical signs can cover via the neighbouring row when one is needed on each row. This time the singleton velocities should be the six with nonzero horizontal component. Check all 43 cases, including the two diagonals with a common horizontal sign.

### Three through six movements

Seven columns and seven rows, both pictures bright across rows 3 and 4 and nowhere else at first. Add lights only to the second picture as in the seven-square construction above. At k=3,4 use all 47 choices. At k=5,6 use all 16 selections of the individual sides. Opposed diagonals allow the band to reproduce itself and meet every exterior condition. Thus any additional visible path with suitable endpoints is possible singly.

To omit one sign, request rest and both diagonals pointing away from the omitted sign. Extend to k different velocities still avoiding that sign. There are six to choose from including rest. The other signs are all covered. To omit a corner, for k=3,4 request rest and both axial steps for the opposite signs, padding at four by their diagonal. In either case rest covers the base, and the k requests leave no spare movement. Use different earlier positions, chosen within the band so that every endpoint works. Verify placement. A lower bound based only on velocity sets that cannot be demanded at distinct earlier sites would be spurious.

## A separate lower bound for the order of a list

For k=2 through 6 take two rows of six. Both earlier and later pictures are bright throughout columns 0 through 2. In one film add a later bright point at (4,0) and in the other at (4,1). The extra points can be supplied only from outside. No visible source is within range of either. South alone covers the first, north alone the second. Every family using fewer than k requested velocities can add the corresponding vertical motion, so every lower-order table should agree. Compare a single vertical cover against rest with an appropriate entering diagonal. The individual compulsory lists should also be empty. The counts of lights agree.

Request any k of the six earlier sources including top 1 all aimed at later top 1. This requires k distinct movements including rest. The steps stay level or go up. The original six lights can be supplied by rest in both. To supply the additional bottom light at least one upward motion is necessary. Ensure that one of the selected sources is from the bottom row. All six together have no downward motion. Thus supplying the additional top light should be impossible. An accidental corner placement at column 4 on a five-column camera would allow some westward steps to supply it. Check this weaker version separately. Also test the original one-row warning.

A control without repeated destinations uses six columns and six rows. Light all sites in rows 0 through 2 in both images. Add later (5,4) in one. West alone supplies either film. Request k of these six, always including the first.

| Source xy | Step | Target xy |
|---|---|---|
| 12 | Rest | 12 |
| 22 | E | 32 |
| 11 | N | 10 |
| 41 | NE | 50 |
| 21 | S | 22 |
| 31 | SE | 42 |

Check the k movements exhaust the allowance while none can supply a light at 54. These are different sources and different destinations. Compare also with added later (0,4) in the other film, including at least E in the family.

