# When the earlier colour gets through

31 December 2026 · [Readable account](../reports/which-neighbour/README.md) · [Interactive comparison](../reports/which-neighbour/Earlier-colours.html) · [Reproduction](../experiments/earlier-colour/README.md)

To distinguish a transfer across pictures from a visible sequence, allow an independently varying property only at the earlier contact. Keep the set of occupied positions fixed at both times. Which changes of that property affect a later position? How can a prior restriction change that dependence?

This paper gives three results for a particular rule of movement. The first is about the information in the pictures. The second bounds variation across several receiving places. The third concerns a changing arrangement in which a response at one earlier contact actually contributes to a later one.

## How much of the picture matters?

On a ring of n≥7 positions let k lights move by one place in either direction. Exchange is allowed. Birth, loss, collision and resting are excluded. The observed sets are A and X. To study one ambiguous-looking arrival fix a target 0 with an early vacancy, a late light and both earlier neighbours lit. Supply these facts. A radius r includes all readings within ring distance r of the target.

Make an early and late copy of every position. Connect each early position to both its later neighbours. This gives one cycle if n is odd, two if even. Removing every dark vertex leaves paths with even numbers of vertices or complete cycles. Each path must be paired from its ends, so the steps are forced. On an intact cycle both neighbouring sources are available. These are the only alternatives.

Without the count the least worst-case radius for determining the possible predecessors is \(\lfloor n/2\rfloor\) on odd rings and \(n/2-1\) on even ones. A vacancy encountered along the cycle forces the pairing back to the target. On an even ring all but one vertex suffice because the last cannot be vacant on its own. A long path whose vacancy is hidden in the last unseen part gives the lower bound. The [full calculation](../agenda/which-neighbour/radius.md) gives witnesses and sharp values when the count, a count range or a complete later picture is supplied. With three lights on eight places, even the complete later picture leaves the worst radius at three.

## Several uses can share a restriction

Keep the earlier picture fixed. Walk through the earlier places two positions at a time. A maximal run of l occupied places next to a vacancy has l+1 potential later destinations. No other run can supply any of these. The single hole in this list determines the entire movement in the run. On a full cycle the later picture is forced but the direction is unsettled.

Choose receiving positions that are new, have two earlier neighbours and stay occupied throughout the comparison. Delete the chosen positions from the list of destinations. If g nonempty stretches remain, there are exactly g ways in which the sources of those receiving positions can differ. Moving the vacancy within a stretch has no effect there. Moving it past any target reverses the required source at that target. Alternating the early colours in the order along the run can expose every such difference. Different runs give independent factors.

A factor g takes at least \(2g-2\) earlier places and \(g-1\) new ones. Thus \(\prod g\le2^{\sum(g-1)}\le2^{\lfloor n/3\rfloor}\). The [sharp count](../agenda/which-neighbour/vacancies.md) is achieved with one independent two-way use every three places for \(n=3b\) or \(3b+2\), with a gap of five instead of three at the end for the latter. At \(3b+1\) the maximum is \(3\cdot2^{b-2}\). The additional place would force one gap of four in a set of b independent uses. This puts two targets in the same run. The best alternative replaces two independent binary choices with one factor of three.

The count is a lower bound on distinguishable states **if** no further input can depend on the film and the whole pattern must still be produced. One index of the vacant stretch per run suffices with the earlier picture and targets fixed. This describes information. The following mechanism actually uses a larger collection of local marks.

## Using a route before signalling its necessity

The [specified construction](../agenda/which-neighbour/field.md) has \(13n+5\) sites in one changing field. Each potential step has a B site that can indicate a blockage and an F site that can prevent a competing step when one end requires this one. A helper guarantees a row increase at every firing of these types in the rounds. Another site t, never coactive with these sites during formation, can make a previous participant fire again. Its average strength has increased while its strength to t has stayed unchanged.

The initial B responses exclude each potential step with an unoccupied end. Every remaining step has two competitors in the supplied layout. If a competitor is blocked, one end needs the given step. Its F signal then blocks its other competitor as well. On a path of \(2h\) vertices the first and last of the \(2h-1\) steps are compulsory. Repeat from each end. After \(\lfloor h/2\rfloor\) rounds all the even steps have been blocked. Only the odd ones remain. On a full cycle all the candidates remain available.

The [provisional argument](../agenda/which-neighbour/field.md) predicted that the F responses would also be stable by then. This was [corrected before trials](../agenda/which-neighbour/corrections.md). A path needs \(\lceil h/2\rceil\) rounds to display every compulsory step, one more in the odd case. The final operation uses B together with the earlier colours. Absence of a blocking response suffices to let the corresponding colour through. In 135→024, 3 can affect 2 before F for that movement ever fires. The recurrence gives 672 of 2,116 legal films on eight places with new F activity but unchanged colours after an additional round. [Separate physical histories](../experiments/earlier-colour/evidence/extra.json) on all these films with one colouring each had 608 cases with one new F pulse and 64 with two. The read comes after the allotted rounds in both histories.

## A late reconstruction as a rival

Let 1 and 5 be blue and 3 red. For 135→024, B for 1→2 has gained one unit of row sum when B for 3→2 has gained zero. At the read a pulse from t alone gives drives \(1/108\) and zero. On a copy raise the first strength to t by \(1/108\) and lower the second equally. Compensate on inactive L connections to keep every total fixed. The responses from t exchange. The delivery to 2 now depends on the early colour at 1 while that to 4 still depends on 5. Varying the colours separately tests that dependence.

Instead, omit the contribution from F for 1→0 to B for 1→2 at the previous opportunity. The latter site is exactly at zero without that signal. Both colours now arrive at 2. Keeping the relevant totals and the links to t intact while moving gains to inactive L preserves ordinary delivery. Removing the B gains altogether permits additional deliveries. [Interventions](../experiments/earlier-colour/evidence/use.json)

A calculation using only the unchanged pictures would be unaffected by these edits. A shared summary with local adjustments remains possible. Nothing in a changed response on a copy warrants attributing a judgement of error to the field.

## Scope

The [movement histories](../experiments/earlier-colour/evidence/census.json) for sizes 7 through 11 and the [actual field comparisons](../experiments/earlier-colour/evidence/comparison.json) are different tests. The physical rule ran all 16,257 occupancy and earlier-colour combinations on seven places, one colouring per film on eight and 512 combinations on sixteen. [A separate calculation](../experiments/earlier-colour/evidence/two_replays.json) compared all intermediate drives and final strengths on selected histories. The finite comparisons could have exposed faults in the argument or the implementation.

The restriction to two neighbours is substantive. On a different geometry a group of positions can need all the members of another group without any compulsory step at the outset. The [existing reservation argument](../reports/count-together/reservation.md) describes the obstruction. The next problem concerns which changes in the possible connections can make such a difference effective.
