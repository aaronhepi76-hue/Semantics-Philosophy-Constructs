# When the same pixels call for opposite continuations

30 December 2026 · Proposed explanation and tests before construction. [Question and limits](scope.md) · [Existing causal problem](../../reports/coexisting-uses/pictures.md) · [Comparisons on a circle](../../reports/count-together/README.md)

## Claim

A difference in what could move together can be formed before a direction in the next view is available. The resulting restriction can determine which earlier intensity is compared with a new, otherwise ambiguous one. This would be a primitive perceptual contribution to understanding motion. It would leave open what is moving and why.

## Supplied

Three rows A, B, C have four cyclic columns 0,1,2,3 in a common horizontal frame. Each sensor reports 0,1,2 or 3. Zero means no light. Ordered simultaneous exposures are granted. Between exposures each row translates one step left or right. Dark sites stay dark on their paths. Positive values stay positive, and may change by at most one. The rows form at most two contiguous horizontal bands. If there is a division its location is fixed throughout the movie. Within one band all rows translate together on each transition. Different bands can choose different displacements or the same one. Reversal between transitions is allowed. This is a severe restriction on the family, including where a possible cut can run. The input consists only of the arrays. The law, locations, neighbourhood, rate, orientations, possible partitions and arithmetic are given. The actual cut, direction and earlier operand are withheld.

A row's allowed shifts are precisely those preserving darkness and the positive change bound at all positions. A band must take the intersection of the shift sets for its rows. A proposed division survives exactly if each band's intersection was nonempty at every transition. Necessity follows from the law. For sufficiency choose a member of each such intersection independently in each band on each transition. Its sequence transports the earlier positions and respects all observations. Nothing links those choices across transitions other than the fixed cut and the observed intensities at the shared exposure.

A recipient can therefore keep just the latest image and the surviving possibilities for the division. For the next comparison, within each surviving division use every joint shift still possible at that transition. Keep distinct alternatives until their effects agree. No interpretation as enduring surface or as complete understanding is built into the state.

## The prediction

Two initial movies differ only outside B. A and C each have a single lit position, of intensity one. Entries in their rows below are **indices**. Entries for B are the four readings in column order.

| Row | First in one movie | First in the other | Second in both | Third in both |
| --- | --- | --- | --- | --- |
| A | 1 | 3 | 2 | 3 |
| B | 1030 | 1030 | 0103 | 2020 |
| C | 3 | 1 | 2 | 1 |

B initially moved right. Left would have required a change between 1 and 3. A and C initially moved in opposite directions. In the first movie A and B can continue together while B and C cannot. The only permitted division is AB|C. In the second the reverse holds, giving A|BC.

The second and third views are identical between copies. B in isolation can now go either way. A moves right, C moves left. At B's column 2 the same new intensity 2 must be compared with 1 from column 1 in the first movie, and 3 from column 3 in the second. One increases, the other decreases. The direction given by the first change in B is insufficient. The division is not itself a direction.

## What to build and what could defeat it

Build an automatic recipient that carries the admissible divisions forward and uses them on the new readings. The operation should route an arbitrary earlier quantity alongside the intensity, so that merely emitting a sign fails. Give all earlier places independent payloads without using those quantities to determine the boundary. Drop any older picture before the last transition. A second implementation should reconstruct the answer from the full image history without reading the retained division. Check the ordinary result first. On two copies exchange only the retained alternatives just before the identical third view. Require the actual selected source, its payload and the sign in the first implementation to exchange. The direct reconstruction should ignore a swap of an unused record. Restore and check. An unexplained difference between the implementations in ordinary use, failure of the first swap or a change in the rival's recomputation defeats the respective claims. The experimenter intervenes on the route. Neither recipient performs that comparison.

Independently reverse the outer displacements of the last transition. Independently exchange 1 and 3 throughout B's first two rows. Change only the earlier payload amounts. Test aligned views with the same first B and both outer positions initially at 1. The first transition leaves both cuts permissible. The third view then forces separation of the outside rows while still allowing either B origin. Give contradictory displacements requiring two cuts. Distinguish a missing origin from different possible origins of equal effect. Let the boundary vary with each new view as a rival law. This removes the unique link in the main comparison. Allow a brightness difference of two in the first step as a second rival. Check whether either division still has to be excluded.

A further view should test continuing use of a selected earlier effect or alternatives. Previously unknown reversals must be permitted under the stated law. Never resolve a tie by choosing one direction. In an independent check, enumerate cut and shift histories literally and reject those contradicting the arrays. Include all meaningful local shift-set combinations. This quantifies a claim under the granted band law. A method that must discover what counts as a band, orientation or brightness is outside that claim.
