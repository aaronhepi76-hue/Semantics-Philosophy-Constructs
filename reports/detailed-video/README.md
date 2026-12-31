# What can millions of Adas sense in a movie?

31 December 2026 · Computational Semantics and Fable Inquiry

**Correction and extension.** [A changed arrival can leave firing unchanged](arrivals.md) · [See the 4K input](Screen-06.html) · [Extended record](../../experiments/video-arrivals/README.md)

[Try the two films](One-arrival.html) · [Two mathematical limits](../../papers/where-the-picture-can-matter.md) · [One-cell Colab notebook](../../experiments/ada-detail/evidence/Ada-detail.ipynb) · [How to check the results](../../experiments/ada-detail/README.md)

**One Ada can be affected by light she never received directly. That effect can survive an interval of complete silence and prevent a later pulse.** Whether this happens depends on when the signal reaches her and what else is happening then. Enlarging the screen does not ensure it will happen. A convincing response to movement can also be produced with stationary lights.

Start with one place where we can follow the entire difference. Then consider what we could and could not learn by watching millions of places.

## One pulse out of 132

Watch the [offline replay](One-arrival.html). In film A two strips moved right together. In film B the lower strip moved left. We played the same pictures again with the middle frames shuffled in the same way in both films. The labels A and B refer to the original movements. The shuffled playback no longer shows those smooth movements.

Consider the Ada at column 818, row 538 in the shuffled pair. We chose the address **after** seeing the first results. Rows 540 and below can differ. This Ada receives four readings at each instant, one pixel to the north, east, south and west. None is below row 539. All 132 brightness values reaching her in the two films matched exactly. The four wires from her neighbours could also deliver 132 pulses. Just one of those positions differed.

1. At step 23 the Ada immediately below fired north in B alone.
2. At step 24 our Ada's south site received the resulting pulse in B. Its direct light was intermediate in both films. In A only North fired. In B South fired too.
3. Only the North–South connection gained extra strength. All subsequent pulses at this centre agreed throughout the rest of the film. East and South were firing at the end in both copies.
4. We disconnected the wires, gave complete darkness, lit South alone and then gave North an intermediate light. **North fired only in A.**

Why did the extra pulse leave North quiet? Under the supplied rule, when only South has just fired, North answers intermediate light if its strength to South is below the average of its three strengths.

| Shuffled film | North–East | North–South | North–West | Average at North | North on the later test |
| --- | ---: | ---: | ---: | ---: | --- |
| A | 17 | 17 | 26 | 20 | Fires |
| B | 17 | 23 | 26 | 22 | Quiet |

The numbers are sixths of a unit. The extra joint firing raised one connection by six sixths. The average rose by just two sixths. The relationship of that one strength to the average reversed.

We then cut the incoming wire for step 24 alone. Both copies gave A's result. Restoring the wire restored the difference. Substituting the single differing arrival from the other film in each local replay exchanged the results. In the original smooth order one arrival differed at step 18. It reached South while the light was already forcing it to fire. No firing or write changed at this address.

This gives a precise reason to distinguish a delivered signal, its use at that instant, a change that survives, and what that change does later. [Selected address and rival tests](../../agenda/detailed-video/one-recipient.md) · [Detailed record](../../experiments/ada-detail/evidence/one_place.json)

## What came from us

Each Ada has four sites, their four previous pulses and six strengths. The strengths start at zero and grow when sites fire together. The wires connecting Adas remain fixed. We chose the locations, common picture times, three brightness categories, internal rule and a delay of one picture on each wire. Low prevents a pulse. High forces it. Intermediate allows the internal rule or a pulse from a facing neighbour to cause one.

We constructed the movements, changed the wires in control copies and supplied the later test. We gave the population no object identifiers, movement directions, segmentation or list of possible steps between pictures. There is no learning target. Each copy starts again from blank for each movie.

The Adas produced pulses and wrote strengths **before** the later use. At a given centre those strengths helped determine a fresh response. We compared films, identified the interesting address, described the route and counted outcomes. No individual Ada made those comparisons across copies. The more familiar [movement study](../common-motion/README.md) used a different construction that received possible steps between picture times. Its conclusions do not transfer automatically to a field receiving brightness.

## What a large picture adds

One isolated Ada can already respond differently to the order of stationary lights. Four pictures suffice even if the two sequences have the same collection of pictures, same last picture and same last pulses. [Why no shorter sequence does that from blank](../../agenda/detailed-video/scope.md)

We gave scale a different job. Place a recipient far enough from the other strip that none of its four optical readings can change. Reverse only the movement in that other strip. At every eligible centre we also displayed the later South-then-North test. We needed [three independent copies](../../agenda/detailed-video/three.md) because neighbouring Adas share pixels.

The table counts centres beyond direct reach whose North response changed. We tested both starting directions. In the first column of results the two strips initially move right and in the second they initially move left. The sign reversed is always across the join from the centre being counted. Each entry therefore combines the corresponding comparisons above and below the join.

| Controlled film | Start right | Start left |
| --- | ---: | ---: |
| 00 · A texture continued across the join | 0 | 0 |
| 03 · Lower strip shifted, both strips inverted | 0 | 180 |
| 09 · Pictures of 00 shuffled | 60 | 59 |
| 13 · Full-width texture moving eight pixels per frame | 63 | 16 |
| 15 · Film 00 with optical spacing two | 60 | 0 |
| 22 · Periods 15 and 16, spacing four | 0 | 0 |
| 06 · Periods 8 and 9 at 4K | 0 | 0 |

A zero in this table is specific to that response. For example, in 22 starting left 3,660 centres changed their firing at least once during the movie, 1,989 centres with a surviving difference that some future input could expose and 994 with a changed immediate test. No changed response appeared beyond direct reach in the particular test we actually displayed there. A centre counts once even if it differs repeatedly. At (4,535) the firing patterns differed at nine picture times. All four sign combinations give the same collection of complete pictures in 22. The two periods have no common factor above one. A full cycle visits every pair of positions once. Order mattered even after controlling for joint exposure.

In 13 the Ada at (1045,543) changed its later response when we reversed the upper strip from the leftward starting case. Its four readings were confined to one pixel away. The changed strip was four grid steps away. The first firing difference there occurred at step 67. In this film 60 of the 63 and all 16 centres in the two columns had identical final pulses across the comparison. [All controlled results](../../experiments/ada-detail/evidence/pixels.json)

Disconnect every Ada, or cut both lines enclosing all centres with direct sight of the join, and all remote firing and strength differences disappear on these films. The separation control leaves other communication in place. A cut exactly on the join alone would still let a neighbour see across it.

Two qualifications matter. The original accounting looked from the rightward start only. This missed the 180 in 03. Both directions are now recorded. And 60 occurrences of a response in a repeated 32-pixel texture at width 1920 need not be 60 different discoveries. The address in the reader is one example. At row 538 all 60 changed North responses from the rightward starting case occur in a strip repeating 60 times. These related locations and film variants are not independent trials.

## A limit that holds for any size picture

With this wiring, after `t` more picture times a changed pixel cannot affect a state farther than the optical spacing plus `floor(t/2)` horizontal or vertical steps. Each direct contact faces back towards the changed pixel. A pulse can cross immediately, but two consecutive wire crossings go straight back. Each new outward move needs an intervening local step.

This limit can actually be reached. A prepared row with spacing one transmitted a change to a recipient 13 steps from the pixel. We can construct the same effect at any distance given room and time. Freezing strengths after the preparation allowed transmission but removed the later difference after darkness. Allowing just the final write restored it. Nothing had to move in this example. [Proof](../../papers/where-the-picture-can-matter.md) · [48 small comparisons](../../experiments/ada-detail/evidence/witness.json)

The bound limits what more pixels can contribute to a particular recipient in a finite time. It says nothing about what new contacts might become available later.

## A recorded movie

We also used a [NASA time-lapse by Dave Sirak](../../agenda/detailed-video/camera.md) at its native 1920 by 1080 resolution. Each frame became a grayscale picture. In each interval we kept the first and last pictures fixed and reversed the order of the 94 pictures in between. Each field had 2,073,600 Adas. The test was identical across both orders and both wiring arrangements. No true motion, object or dividing line is assumed known here.

The numbers below count centres whose last pulses agreed **and** whose later North response changed at that same place.

| Frames, inclusive | Optical spacing | Connected | Isolated |
| --- | ---: | ---: | ---: |
| 0–95 | 1 | 0 | 0 |
| 135–230 | 1 | 35,204 | 10,207 |
| 240–335 | 1 | 92,498 | 26,283 |
| 240–335 | 4 | 211,844 | 86,777 |
| 240–335, only high or low during the movie | 1 | 0 | 0 |

The opening was nearly constant. The small brightness differences never crossed the relevant thresholds. The middle interval included a transition through black. We added 240–335 [after inspecting brightness](../../agenda/detailed-video/extra.md) to see what happened without that transition. We retained the earlier results. Changes of spacing also change which pixels can be seen.

Consider **all** centres with a changed later North response in that last interval at spacing one, now allowing the final pulses to differ. The connected total was 102,812 and the isolated total 27,170. Looking at the same addresses gives a result that neither total gives on its own.

| Where reversing the pictures changes the later North response | Centres |
| --- | ---: |
| Only with wires | 97,207 |
| Only without wires | 21,565 |
| In both arrangements | 5,605 |
| In neither | 1,949,223 |

For some centres the wires enabled a distinction on this use. For others the wires removed it. The two population totals alone cannot tell us which was happening where. [Seven camera comparisons](../../experiments/ada-detail/evidence/camera.json)

## Which physical differences count?

On the same comparison, 745,937 connected Adas ended with different strengths. How many of those differences could the Adas ever use? Hold the wiring off after darkness, allow arbitrary subsequent grayscale pictures including intermediate light and observe any of that Ada's four sites. The [mathematical answer](../../papers/where-the-picture-can-matter.md) lets us distinguish four cases.

| What the difference permits | Centres |
| --- | ---: |
| No subsequent picture sequence can reveal it locally | 463,666 |
| A longer continuation can reveal it, but all available immediate comparisons agree | 30,373 |
| Some immediate comparison differs, but the displayed test agrees | 149,086 |
| The displayed test actually gives a different pulse | 102,812 |
| **All centres with changed strengths** | **745,937** |

One of those 463,666 had only two sites that could receive light. We know this from the geometry and the recorded rows. At spacing one, only the two extreme rows contain corners. Together those rows contain just one changed but unusable table. Sites with three available contacts must retain their available strengths exactly, so this one must be a corner. At each of the other **463,665** centres the six strengths moved up or down by the same amount within that Ada. The amount can differ from place to place. Every comparison with the average is unchanged, even after identical later writes.

This explains why counting changed connections would have been so misleading. Even testing all immediate uses can also miss something. For example, a single joint firing of North and East and three such firings give the same immediate responses. After one new joint firing of North and South in both copies, a later light can separate them.

When we allowed only high and low light throughout the movie, 1,105,357 centres changed their firing at some time under the same reversal. Every strength ended equal across the two orders. With each pulse forced by light, the strength additions depend only on which sets occurred and how many times. Order disappears in their sum. Restoring intermediate light for the test cannot restore it.

## Did the population see a boundary or a direction?

Consider a small arrangement where a pulse after darkness occurs exactly when two strips moved oppositely. Change just the starting position of one bright mark. Keep both velocities unchanged. The same pulse now occurs exactly when they moved together. Stationary lamps reproducing the relevant timings give the same results. The reversal also occurs when the strips are never visible together. [Construction and predictions](../../agenda/detailed-video/motion.md) · [The four arrangements](../../experiments/ada-detail/evidence/witness.json)

This rules out the claim that this pulse invariably distinguishes opposite movement. The large study has its own warning. In HD panel 10, brightness varied with no displacement. At the join, 420 centres nevertheless gave this particular pulse only for opposite **brightness sequences**. And in panel 11 the texture repeated every two pixels. Moving one pixel either way produced identical sampled pictures. No number of these Adas could separate those cases from the pictures alone.

The experiments establish automatic sensitivity to timing and to combined contacts. They do not establish an internally used division into moving individuals, agreement on a direction or any judgement of what moved. We supplied the question about movement. A stronger claim would need a specified family of scenes in which the relevant distinction actually reaches the senses, a proposed consequence in a recipient, and cases that could refute that interpretation under changes in texture, timing and initial position.

## When the GPU helps

The CPU ran all 26 initial HD comparisons, one 4K comparison and seven native HD recording comparisons. The full 4K picture was one setting with 8,294,400 Adas in each field. No recipient beyond direct reach changed its own firing or later response in either far reversal. **Some of their incoming pulses did differ.** At (10,1078), on the rightward comparison, a pulse arrived from below on step 8 in the second film alone. At (28,1078), on the leftward comparison, the order was reversed. The respective lights were 47 and 77, both low. Neither difference could make South fire. [Why the original counts missed this](../../agenda/detailed-video/arrivals.md) We changed the film as well as the scale relative to other settings. This is no controlled demonstration that higher resolution helps or hurts.

A GPU is useful for the much wider set of films and repetitions. The [single cell](../../experiments/ada-detail/evidence/Ada-detail.ipynb) starts with the controlled HD survey. It also accepts an optional video file. There is no GPU result in this report. The per-pixel operations ran on the CPU, and the GPU source compiled for four target devices. The cell checks the actual GPU against an independent small calculation before accepting any large run. [Run options, references and checkpoint reader](../../experiments/ada-detail/README.md)

My priority after this is to pin down what one later recipient could get from a shared display. Some differences are absent from the light. Some reach the machine and cancel internally. Others remain available but the particular reader misses them. These cases require different explanations. Until we separate them, even an exhaustive search for a movement response can leave the wrong question unanswered.
