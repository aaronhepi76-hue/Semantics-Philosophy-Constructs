# Did a different pulse reach the site?

31 December 2026 · Correction and follow-up to [the requested comparisons](extra.md), after [the first report](../../reports/detailed-video/README.md) at `402a5b4`. [The planned single-outlet question](../one-output/question.md) remains separate.

## What was already seen

The first cell counts differences in direct light, the recipient's firing, final pulses, strengths and three possible later uses. It does not count differences at the incoming wire before the contact rule operates. At zero differences in all seven counts I mistakenly said that there was no remote difference. This exceeds what was checked.

In the 4K case 06 the lower strip starts at row 1080. With spacing one the centre at (10,1078) has no direct lower contact. At step 7 the Ada immediately below fires S for ++ and NS for +−. At step 8 the upper recipient receives a different south input, while the optical value there is 47 in both films. South is low and the recipient fires NE in both. At column 28, −− versus −+, the neighbour gives NS then S across the copies. The light at receipt is 77 and the recipient fires E in both. These were checked by nine-step replays in separate 17 by 17 patches. An independent estimate from a larger patch gives 4,476 and 3,466 distinct remote centres with changed arrival histories. Check those counts by a full-frame reconstruction. This is a repair informed by those findings.

## What to measure

During the same pairs of movies, at the same place and tick, compare the four incoming bits **as delivered by the existing wires** from the preceding firing. The first movie tick has zero incoming bits. Do not count a send on the last movie tick that would arrive after disconnection. Cut or missing wires carry zero. Keep this passive record outside the operation of each Ada. Repeat the original 27 controlled and seven camera comparisons. No new movement claims, wiring, receiving rule or optimisation. Keep the first cell available for a run in progress.

Count centres, once per comparison even when several arrivals differ. Add two sets of six counts per row and wiring, in the same contrast order as the original seven measures.

1. At least one difference in the delivered four bits on some movie tick.
2. At least one differing bit that meets **intermediate light at that same site and time in both films**.

For a fixed external optical history and a recipient that starts the same in both copies, the second set is contained in the first. The set of centres with changed firing is contained in the second. Check this at each centre where all four optical categories agree throughout, in particular beyond direct reach of the changed strip. A difference at some other contact, or an intermediate contact one tick later, does not qualify.

## What would conflict with this account?

Suppose there is a first firing difference locally. Up to it, the previous pulses and strengths match. At the first changed site the external category is the same, so low or high cannot give a difference. The comparison inside the recipient has the same sign. Only unequal arrivals at this intermediate site can give unequal firing, and then only if the internal comparison is not already positive. Later differences may have a different cause. Thus the two new sets and actual firing separate, **when the whole direct history is held fixed**, three disjoint cases among recipients with differing arrivals.

* All differing arrivals met forced external contacts.
* At least one differing arrival met common intermediate light, but firing never changed. The internal comparison already sufficed on every such occasion.
* Firing changed. At the first difference, an unequal delivery on intermediate light with no sufficient internal contribution made the difference.

Do not make these subtractions on the whole frame if own light also changed. The categories classify centres over the entire movie. The same centre can experience many irrelevant arrivals before or after an effective one. A subsequent write or a different post-dark response is an additional claim.

In the 4K 06 example I expect differing arrivals but no firing differences beyond direct reach, from either baseline. I have no estimate for how many intermediate contacts were already internally active. The first two cases above may not both occur in that movie. No such remote differences are possible across the separating cuts, or with all links absent. No effective difference can reach more quickly than allowed by [the propagation bound](reach.md). A crossing into a recipient that faces a dark missing pixel can still be a delivery.

Keep the precise seven previous outcomes, matched intersections and physical test. Compare all earlier row counts with the saved original, independently reconstruct deliveries from neighbouring pulses and cuts on small fields, and compare the two selected 4K examples by ordinary site operations. Check a last-frame-only change, one displaced intermediate input and a contact that already has a positive internal comparison. A changed old row, a false exposure from a neighbouring site, a lost first or last tick, a changed result after varying the execution layout or any replay mismatch suspends the interpretation. The GPU build must remain a distinct run if it changes the saved format.

## Keeping the comparison at the same places

The two counts alone suffice to do the subtractions on results already restricted to the tested exterior, since every such centre has identical own input histories. They fail for an ordinary movie. For example, take five columns, three rows, spacing one. Of six frames all are dark except for two bright pixels on the top row of frame 1. Reverse the interior so the bright picture comes at frame 4. Compare the pair of columns 0 and 1 with a separate version using 0 and 3. In both cases three top-row centres change their own optical histories and firing. The differing deliveries in that row return to the two bright addresses. Only in the second version are their own light histories identical across orders. The first version has zero recipients with identical direct histories and a differing arrival, the second has two. The unrestricted totals agree.

Retain the same-centre intersections on every row for all six contrasts. Filter by equality of the complete direct **category** histories of a centre before counting its changed deliveries, changed arrivals on intermediate light, changed firing, final pulses, strengths, potentially usable differences, immediate tests, the displayed test and the same-final-pulses case. Record all of them under each wiring. The number of eligible centres on a row is its width minus the count with changed direct category histories. Do not infer equal original bytes from equal categories. Keep these site-specific facts distinct from the two baselines restricted by geometry.

The existing HD 00 address (818,538) is a test for accepting the wrong site. At tick 18 East has intermediate light, but the unequal delivery arrived at South where light is high. The same address in 09 has an effective delivery. In 4K 06 only rows 1078 and 1081 can have changed deliveries outside direct reach under either far reversal, since no exterior centre ever fires differently and the wires come from one step away. The first common picture rules out any changed delivery there before tick 3. A delivery from a missing optical direction requires spacing above one. Reconstruct arrivals on the full frames and use these tests against the recorded bits.
