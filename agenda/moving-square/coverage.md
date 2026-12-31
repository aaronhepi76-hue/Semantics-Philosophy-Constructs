# Which camera, and which extra signal?

31 December 2026 · Follow-up to the [first results](../../experiments/motion-topology/README.md) at f2be17c. Before additional trials.

## A second copy of the geometry

The initial study's 278-site board has **one** time role at each of eight positions, even earlier and odd later. It never sees the single reverse movement (1,0) to (0,0). The descriptions of the 45 occupied pairs and 219 colourings must retain this restriction. Those numbers count every legal input for that board. The account of a general camera has to allow both time roles at each position.

Take the same eight spatial positions and prepare both an earlier and a later point at each. Join only potential unit axial movements. There are now two disjoint parts to the potential movements by the parity of the early end. On paper, reversal makes the occupied-pair count of either part 45. Reflection through the midpoint of the crossing reverses spatial parity and preserves the shape, so the same colouring count holds as well. We consequently expect 2,025 complete pairs of pictures, 47,961 colourings and 3,364 individual complete movements including the empty one across the whole camera.

The whole field shares helpers, all pairs of rows, and means. The geometric product alone does not prove its physical behaviour. Prepare one 550-site board. Compare every one-round first read with the result of directly constructing complete movements on all eight positions independently of the factorisation. Include reverse crossings, swaps and simultaneous occupancy at different times. A mismatch in a single delivery or a single block matters.

Besides individual raw trials use one binary column per illuminated and coloured input. Store the columns in parallel as sets of cases where each site fires. A bulk update must be a consequence of the same rule. In particular check that the site being read has never co-fired with any member of the preceding group on that response. On recall use the row gain and t. On all other intermediate visits require that a previously firing recipient also has strictly positive drive from the initial offsets alone. A fresh one needs exactly that condition. Prove the comparison as it runs and check small examples with the original load matrices including exact pulse groups. Report parallel calculation separately from explicit updating of every weight for every film. This comparison is limited to the fresh, single read.

## A problem with the diversion

The [original intervention](../../experiments/motion-topology/evidence/interrupt.py) adds an offset from a presently active relay to a fresh block. A completely unrelated active input to the same zero drive should do exactly as much. Test the bias, the first relay of the same chain and an inactive source. Require equality of final loads and pulses when the added input is active. A difference would contradict this account. Passing the comparison would eliminate the old diversion as evidence for distinguishing origins.

On the original two-square board, one return starts at P=(0,0), goes left then up through (−1,1), then reaches the turn at (0,1). A second relay has the same last turn but starts at (−1,1). Keep just that first return as a source of the block, and silence the second relay, on the full film. Compare with only P, Q=(1,0), (−1,1), (0,1) lit. Try exchanging the two weights to the central block. On the full film red should now reach Q. On the partial film red should be prevented from arriving. This comparison still varies arrival time, condition of the cut and the number of lights.

### Stronger version with the same preparation and matched arrival time

Use the same potential geometry for both cases below, the union of their positions. Give only P red. Keep the same numbers of lights, the same time role at the start, the same step under test, last turn, two last neighbours and arrival operation. Do not silence any passage.

1. Both filled unit squares as in [the controlled test](tests.md).
2. The chain (−2,2), (−2,1), (−1,1), (0,1), P, Q, (2,0), (2,−1). Include every axial contact. There should be exactly one complete movement, with red crossing.

Call the relay from P via (−1,0) and (−1,1) to the turn (0,1) the first. Call the one from (−2,2) via (−2,1) and (−1,1) to that same turn the second. Both should arrive on the third operation when present. Only the first should reach this turn in the two-square film and only the second in the chain, of these two signals. Check that their inputs are otherwise indistinguishable at the block visit in the sense of there being one pulse on one of the two routes in either case.

In both films remove the weights to the central block from all its other returning relays. Do this on both sides of the comparison, with full ordinary preparations as separate controls. Exchange the weights, one and zero, to that block from the two proposed relays. Compare from fixed histories within each film. Require the same pulse groups right up to use, a reversal of the red response in opposite directions across the two films and continued blue where previously present. With all other returns intact the full film should be insensitive to the exchange. As always, reverse only the temporary weight changes after use.

This is a test of whether the particular wired read distinguishes two active channels. The initial association of a wire with a start is supplied. A different internal process could still use the same pictures. No general necessity of origin tracking could follow.
