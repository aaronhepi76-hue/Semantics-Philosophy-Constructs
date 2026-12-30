# The previous light, the missing supplier and the far edge

30 December 2026 · Proposed derivation and checks for the [revised question](scope.md). Hand predictions before any new trials. Check the small cases directly before trusting the general statements.

## 1. A boundary that can appear in the absence of a new light

Take coordinates increasing right and down on the ordinary integer plane. Permit all nine velocities with each component in {−1,0,1}. At most two velocities may occur in the whole scene. Each bright path keeps its velocity. Any finite set of such paths is allowed. Images report positive union. At first use the interior of [−6,6] × [−5,6]. A contained comparison permits only paths which stay in the rectangle through times 0 to 4. An open comparison permits arbitrary paths in the plane. The camera measures every place inside at times 0,1,2 and only the indicated places at time 3.

Let the lit sites of M at time 1 be as follows.

| y | x |
| --- | --- |
| −1 | 0 |
| 0 | −2, −1, 0, 1 |
| 1 | −1, 0, 1 |
| 2 | 0, 1, 2 |
| 3 | 1, 2 |

Use adjacent a=(−1,0), q=(0,0), and p=(0,1), h=(1,1), z=(2,1).

* Start A with X=M minus q and h. Start B with X=M minus q. In each case use Y=M plus z at time 2.
* Withhold the sample at z at time 3. Prepare movement permissions for a and q, and routes from q at time 1 to time 4. Then deliver a fresh signal at the mark input and the chosen reading. The signal has no privileged knowledge of a path.
* Expect only S (stationary) with R (right), or S with U (up). The middle light at (−2,0) has to stay. Trace the light at q in the last image to X through M. The diagonal from (2,2) needs a contribution moving up-left. The same velocity could not supply q in M, since (−1,−1) in Y is dark. A stationary path at q fails at X. The other candidates are R and U. Check coverage as well as these exclusions.
* At a,q expect SR, RR, SU. At p,q expect SR, RR, SU, UU. A time-3 light at z is equivalent on these histories to a rightward contribution through p. Under darkness this contribution goes. In the rightward case Y(h) needs that path in A. In B it also has a stationary supplier. Thus A should require separation of a and q and allow only (0,−3) for the signal. B should still permit a shared movement there and allow (3,0) too. A common movement being possible does not require the two contributions to move together.
* A single later **light** at z should leave R in both. A history for each reading in each film is needed. Repeat the contrast under the eight rotations and reflections with the whole field transformed. A missing condition at a corner must not make a direction appear unique.

A failure of the initial equalities, availability of another compatible velocity case, inability to realise a promised sample or routing without the predicted difference defeats this example. If the common boundary decision and the route respond differently, keep the two results separate.

## 2. A genuine crossing that matters

In the open comparison move the left edge to x=−L, L≥6. Add the two lights (−L,−1) and (−L,0) in all three pictures and e=(−L,−2) in Y only. Predict that this keeps both earlier cases. U supplies e from the two new lights. R requires a path from (−L−2,−2) through (−L−1,−2). Both predecessors of this rightward entrant are outside.

In B, adding one measured zero at (−L−1,−2) at time 1 should make the remaining centre require separation after the dark sample at z. All other readings stay fixed. Compare lack of coverage to a single measured zero and separately to disallowing external paths. Also allow an isolated departure to test the opposite omission. A failed velocity case must remain excluded.

For an independent late test leave the exterior unmeasured. In B after the same three images, give z dark and measure b=(−L+1,−2) at time 3. R must continue through b. U cannot supply a light there. The two values of this one far reading should give different central permissions for a,q and opposite decisions at each of the two destinations of the mark. Check the claim for arbitrary L by derivation. A finite set of L cannot verify the quantifier.

There are two possible sources of influence. Within one fixed, still viable velocity case, a new zero removes just the paths through that place. A new positive can use all surviving paths together. Therefore at any marked site whose allowed paths miss the sample no positive movement permission there can change **within the surviving case**. A far influence in this scene should require loss of a whole case. Split the two clusters into independently governed scenes, or relax the velocity bound so S,R,U may be used together. Look for central rightward and upward accounts surviving under either remote value. Compare case failure with a local ray actually lost. A response from mere distance on the image is not our prediction.

If one nearest-neighbour link in a rectangular grid can be traversed in a round, a decision affected by this one reading requires at least the directed link distance to the affected output, after common preparation and absent copies of the reading. The output at q or the destination may differ in distance. We are not assuming the biological or computational cost of preparing the records. No timed implementation is necessary to check the mathematical lower bound.

## 3. A family that forces remembered differences even after many pictures

Here change the velocity grant deliberately. Let time 0 be the **new** exposure. Use m≥1 variable rows, numbered 0 through m−1, and two further fixed rows m and m+1. Each row has columns 0 and 1. Outside is unobserved. The law permits either S and R or S and J, where J=(1,1). Unused velocities are allowed. A single scene may not have both R and J.

Take any positive finite number of previous full in-camera exposures. All are full of light except possibly the last one at time −1. In that image vary the m left sites independently. Keep both last rows and every right site lit. Introduce a fresh mark for q=(0,m) of time −1. Its destinations at time 0 are q, (1,m), (1,m+1). No outside landing of the mark is needed.

**Proposed identical preparation under the earlier summary.** In each velocity case every in-frame site at 0 can light. Right sites have the stationary path. Left sites have an entrant. No individual site has to light. A light in any image before −1 can use a moving path landing outside, since the width is two. Such a path from column 0 one step before −1 goes through a lit right site or outside. Every last right light too can use a departing path. Each last left light can either stay or move. Every required contact can be covered at once. Mark paths are the same per case. Thus the possible and forced landing sets, viability and marked paths are identical for all films. This also implies identical final answers on silence and any one reading.

**Proposed separation.** Make both columns in variable row i dark at 0. In the R case exactly the old left light in row i, if present, loses its last supplier. In the J case that light can move down-right. The light above, if present, can stay. Every other old requirement can be met. Thus both movies remain possible. The fresh mark can reach (1,m) exactly when that earlier left light was absent. The other two destinations remain available. A case in which both R and J are allowed together should break this dependence.

There are 2^m earlier images. Any two differ on at least one newly selectable row. If the receiver can have no further access to the old images, any deterministic receiver exact for these uses must have at least 2^m distinguishable preparations across the whole apparatus. This is m bits in addition to anything constant on the family. Keeping the m bits suffices on this restricted family even for any combination of new readings, since the remaining history and law are fixed. This is a lower bound on distinctions in a preparation, not an assertion that they must be stored contiguously or that a table is the only way to form them. The family supplies a shared velocity permission and a spatial mapping. It would be circular to infer their acquisition from this outcome.

**General proposed record.** A light has at most one possible supplier per permitted velocity in a case. For each viable case keep every inclusion-minimal set of in-frame landings of all the candidates for an old light. Discard the entire requirement for this single upcoming picture if even one candidate will land outside. If a candidate does land there, ignoring just that candidate could convert a contingent light to a forced one. With two velocities the remaining requirements are singles and pairs. In general with k velocities the minimal destructive dark sets within the case have size at most k. Keep also the possible next light set and marked paths for each case. Compare to complete histories on *all* patterns of dark, light and unsampled sites in the smallest instances. The record is for one further exposure. Arbitrarily combining the results of different cases in advance is a separate question.

## 4. Could unlimited time alone recover the cyclic result?

For a further test remove entrances and departures as well. Take d≥1 prior complete exposures of a single finite scene on a line, observed against a dark background. A rectangle large enough to contain all the paths to be used will do. Only S,R are allowed. Specify positions by the place a path will reach at time 0. Let there be a stationary path at every integer in A=[−d,d] and a rightward path for every integer in B=[1−d,1+d]. In the second version remove the stationary path at 0 and the rightward path landing at 1. Expose the scene at times −d through −1.

The first images at time −k have lit set A ∪ (B−k)=[1−d−k,d]. In the second only time −1 changes, losing the point 0. The intersection over the images gives A exactly as the permitted stationary paths, and the intersection after shifting each image by k gives B as the moving ones. In the second version these intersections lose exactly the two removed paths.

At the next image both have the same possible sites A ∪ B. Predict forced sites [1−d,−1] and [2,d], with reversed intervals empty, in both. The reason is that stationary sites from 2 up lose a possible moving supplier looking back d steps. Moving landings at −1 or below lose a possible stationary supplier at that lag. In the second film losing A's 0 and B's 1 forces some of those same sites. The endpoints −d and 1+d have alternatives. At −1 mark site 1, which has both movements in each film.

Now only a joint dark report at 0,1 is needed for a difference. The first film becomes impossible and the second survives. This contrast uses a conflict output. It would be insufficient if all input had to be compatible in both. Section 3 supplies the stronger legal-use result under a different grant. This line family grows with d. It makes no claim about indefinitely increasing the number of earlier exposures in a **fixed** container.

## 5. What to run

* Derive admissible paths directly from readings, without the generator's hidden assignments. Compare the received decisions against independently constructed complete histories for tractable instances. Use a different check for the larger examples. Honour the real aperture at every exposure. Include entry at the last possible moment and a prior light whose only surviving supplier departs. Test blank images and impossible contacts.
* In the first example form the state before a time-3 reading and before a mark is switched on. Withhold both the identity of the sample site and its value during preparation. Check the effects of changing just a stored supplier condition, its restoration and an identical intervention on a control with access to the earlier images. A mere list of the predicted outputs never used by the machine would fail this test. Check whether moving a boundary itself is used, or movement and separation are both consequences of an earlier change.
* In the row family check every isolated contact and every two-site challenge of the named kind. Confirm every bit can matter. Compare the two columns jointly with two unrelated zeros. Exercise the receiver on the full set of light, dark and uncovered patterns in small cameras. Test the state under the changed shared-motion permission.
* In the finite line family vary the length and check all forced sites, including d=1. A single wrong endpoint defeats the proposed formula. Record any corrections before using a revised claim. The comparisons concern distinctions under these designs only. A GPU search is unnecessary to decide a hand construction if the independent checks are tractable on a CPU.
