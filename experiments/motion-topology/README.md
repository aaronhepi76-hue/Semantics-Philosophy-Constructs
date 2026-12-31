# Which movements can go together?

31 December 2026 · [Read the account](../../reports/moving-square/README.md) · [Interactive reader](../../reports/moving-square/Loops.html) · [First grid failure](../../papers/first-grid-failure.md) · [The argument](../../papers/going-round.md)

## First example

Light two filled two-by-three rectangles meeting across a single step. Choose x = 0,1 and y = 0,1,2 in the first and x = 2,3 and y = 2,3,4 in the second. Even coordinate sum is earlier. Light only (2,2) red, the other earlier places blue. The later picture reports only occupied places. Every light moves one place horizontally or vertically and stays in view. Each destination is used exactly once. Opposite steps between the same two spatial positions are permitted. The only step between the rectangles, from (2,2) to (1,2), belongs to none of the nine complete movements. The field sends red there anyway. [Record](evidence/missed.json) · [Explanation](../../papers/first-grid-failure.md)

## How to repeat it

Run `python3 -ISB tools/replay.py motion-topology` in the repository root with Python 3.11 or later. Keep assertions enabled. Only the standard library is needed. Development and clean replay used Python 3.12.14. The shortest program for the interaction between repeating a use and interrupting it is `python3 -ISB second.py` inside `evidence`. No script contacts a service or waits for an external return. [Checksums](SHA256SUMS) cover this file and the local evidence.

To rebuild the standalone reader run `python3 -ISB tools/read_loops.py`. The optional browser check `python3 -B tools/check_loops.py` uses Playwright and Chromium. The reader builds its examples from the stored pulse records. It reconstructs complete movements from the pictures independently and lets a reader inspect each of them. The arrows inside a loop identify which oriented returns survived an interruption. They do not depict moving objects. The three-circle comparison changes both the interruption and the number of rounds where specified. Its short and long reads are different preparations.

## Before execution

* [Question](../../agenda/moving-square/question.md) · [Revised question](../../agenda/moving-square/topology-question.md) · [Scope](../../agenda/moving-square/scope.md).
* [Marked steps](../../agenda/moving-square/lines.md) · [Why return can work](../../agenda/moving-square/return.md) · [The field](../../agenda/moving-square/relay.md) · [Chosen cases](../../agenda/moving-square/cases.md) · [Refutations](../../agenda/moving-square/tests.md) at 22c66ca.
* [Added controls](../../agenda/moving-square/corrections.md) and [abstract minimum](../../agenda/moving-square/minimum.md) at a84b6dc. Extending the approach moves the old A away from the red source. The fixed neighbour stays put. [Induced search](../../agenda/moving-square/small-grid.md) at 1aa321a. [All small readings](../../agenda/moving-square/readings.md) at eec355b.
* [Helper exchange](../../agenda/moving-square/second-use.md) at 2c44804 after the first repeat. [Alternative computation](../../agenda/moving-square/loads.md) at a6b182c after the small trials. [More rounds](../../agenda/moving-square/later.md) at 75cca29 after seeing the delayed central block. Those are follow-ups.
* [Which camera and which signal?](../../agenda/moving-square/coverage.md) at 8cb436c after inspection of the report. [The extra 432 relays](../../agenda/moving-square/two-parts.md) at b8d15f8 before the full comparison. Corrections leave the original records intact.

## Investigator's checks

| Check | Record | What could fail |
| --- | --- | --- |
| [Incidences and choices](evidence/census.py) | [Counts](evidence/census.json) | All 19,683 marked graphs at three points per time. Compare distributions of selected marks against all complete movements. Separately test both rules on all labelled simple graphs with one to four points per time. Compare the entire predicted family where no step lies on two cycles. |
| [Pictures](evidence/pictures.py) | [Geometry and combinations](evidence/pictures.json) | Construct contacts from coordinates. Direct movements and the count by successive unused destinations must agree about individual links. Check the pairwise trap, two colours, a fixed later picture, returns, the two perimeters, tight groups and the two strips. |
| [Induced shapes](evidence/lattice.py) | [First failures](evidence/lattice.json) | Grow connected balanced shapes of minimum degree two through seven earlier points. Check every shape before combining counts under rotations, reflections and reversal of time. See the [reduction justifying this census](../../papers/first-grid-failure.md). |

The abstract census uses zero-based labels in each of the two pictures, separately. A list of destinations is in source order. A graph here is any subset of the possible early-late pairs. Many are not grid films. On the lattice coordinates are [x,y]. Every contact at the declared distance is included. In the grid examples one parity is early, the other late. An actual full picture can have two such parts. An earlier and a later occupant at the same position are always different points of the movement graph.

## Execution of the field

[Field rule](evidence/field.py) is unchanged from [the earlier ring](../earlier-colour/evidence/field.py). [Wiring](evidence/wire.py) creates potential steps, first blocks B, tests F of a single choice and G of a permitted turn, separate relay sites for each possible starting point and step, and delivery D and receiver Y sites for each colour. [Schedule](evidence/run_field.py) applies the two pictures and prearranged visits. It logs effects and applies only the requested interventions. The program is given no occupied chains or assignment. Start identity is built into the wiring. It is as necessary to report this provision as it is to report the resulting dependence on a return.

| Trial | Record | Comparison |
| --- | --- | --- |
| [Two squares](evidence/physical.py) | [One-round census](evidence/physical.json) | One 278-site matrix, including all dark and partial pictures. Test all 219 legal colourings of 45 distinct occupied films in the even-early, odd-late part. Compare turn, singleton, relay, block, delivery and receiving sites. |
| [Interruptions](evidence/interrupt.py) | [Four directions](evidence/interrupt.json) | Preserve each subset of the four returns. Intervene at turns, change only the opportunity to trace, omit singleton effects and divert a signal from a different start. Check longer loops. |
| [Use twice](evidence/second.py) | [Drives and pulses](evidence/second.json) | Omit one term at a delivery, restore in a copy, repeat on changed rows, exchange the accompanying site at fixed group size, replace a later delivery group with a single pulse or silence. |
| [Compare computations](evidence/compare_groups.py) | [Agreement](evidence/compare_groups.json) | The complete array and [an exact calculation from shared activity](evidence/groups.py) must agree on every group and every final entry. Five small schedules include a repeat. Both use the same prepared offsets and schedule. |
| [Three circles](evidence/arms.py) | [Centre and outer ends](evidence/arms.json) | The field is identical between films at each extension. Keep all later places fixed. Interrupt one or both outer turns through three, four or six rounds. |
| [Later](evidence/later.py) | [Delayed effect](evidence/later.json) | Use more rounds on a corresponding larger field. Compare already recorded block stages, last changes, survival of the central return and the effect of interrupting it. Reads the earlier `arms.json`, which is itself reproduced first. |
| [Failed restrictions](evidence/missed.py) | [Surviving colours](evidence/missed.json) | Let the same mechanism operate on the first grid failure, the first live cycle failure and the paired perimeters. Observe what the recipients actually do when the proposed procedure is insufficient. |

The three last trials in this table use the calculation from shared activity. No step assignment enters that calculation. Removed directions and disabled turns are forced quiet. A term omission or diversion balances a temporary load change at a silent site and reverses just that change immediately after the response. Ordinary learning remains. Trial names identify the examiner's conditions. The word “right” in the three-circle records can name a spatial side. The letter E names a particular arrangement at the end of the path.

A **contact** is one whole visit. A **relay operation** contains three visits. A **round** includes new turn and singleton tests, all its relay operations and a block update. One time through the two-square schedule with eight relay operations takes 39 visits including the two pictures and the read. A second use of the same field repeats just the final four visits. These durations are provisions of a test apparatus.

## Further controls

* [Select one of two origins](evidence/origins.py) · [Results](evidence/origins.json). Compare adding the bias to adding a signal from a different branch. See why that misses the distinction. Then exchange two weights on opposite occasions, preserving the last turn. Compare the earlier 278-site case with unequal arrival operations and a second 403-site preparation with both arrivals at operation three. The latter keeps the first 40 visits unchanged within each film. The two films have different pictures.
* [Both time roles everywhere](evidence/camera.py) · [Results](evidence/camera.json). Enumerate all movements directly and all 47,961 colourings of 2,025 picture pairs. One batch column per case is an investigator convenience. The sign calculation checks absence of past coactivity at the relevant read, tests the offset sign alone for fresh rows, and checks that every previously activated recipient outside recall already has positive offset drive. Recalled rows need only the presence of a gain. Compare every individual delivery, reception and last block with direct movement. Compare every firing group across the 550-site and 982-site preparations. Use complete arrays on four films per preparation as a separate check. Three-part coordinates in site names start with 0 for earlier and 1 for later, followed by x and y.

* [One more film](evidence/rival.py) · [Results](evidence/rival.json) · [Follow-up plan](../../agenda/moving-square/rival.md). Replacing the read of a selected relay with that of an earlier unused edge can reproduce the first two exchanges after the temporary changes are reversed. The two-endpoint case separates them. The original chain exposes a different impossible step after only one round. Repeat it with two rounds. Count colourings separately for a different law prohibiting swaps.

When a diagram says “Ada sends red”, a particular site fires. Red and blue reaching a single recipient need not correspond to two actual lights there. A route can fail the simultaneous requirements while remaining active, and a receiving site can fire again without a second delivery. No agent is credited with the investigator's comparison.
