# A pulse reached Ada. Did it make any difference?

31 December 2026 · [See the 4K input](Screen-06.html) · [One effective delivery in HD](One-arrival.html) · [First account](README.md) · [What was counted](../../experiments/video-arrivals/README.md)

We had counted changes of firing. That missed changes in what reached Ada.

## The activation function was supplied

In this 4K movie, below 104 a site stays quiet. At 152 or above it fires. At intermediate light a pulse from the facing neighbour suffices. Without it the site fires if the other sites that just fired have a lower average strength to it than all three taken together. If none fired or there is a tie, it stays quiet. The four sites use the same rule.

The categories, wires and timing were our design. Firing together changed the strengths. In HD this changed how a site answered **in the absence of an incoming pulse**. When light and a pulse force an answer the stored difference cannot change it.

## What follows

Start two copies in the same local state with the four brightness categories agreeing at every step. When firing first differs the previous pulses and six strengths agree. The first difference requires an unequal arrival on an intermediate reading at that site and time. Its internal comparison must be zero or negative.

Count each centre once per comparison. The last three columns divide the first. A centre whose firing changed may have had earlier deliveries that made no difference.

| Movie, starting direction | Changed arrival | Only on forced light | Reached intermediate, same firing throughout | Changed firing |
| --- | ---: | ---: | ---: | ---: |
| HD 00, right | 359 | 359 | 0 | 0 |
| HD 09, right | 1,859 | 1,199 | 120 | 540 |
| HD 18, right | 1,200 | 900 | 300 | 0 |
| 4K 06, right | 4,476 | 4,476 | 0 | 0 |
| 4K 06, left | 3,466 | 3,466 | 0 | 0 |

These centres were too far from the join to see the other strip directly. Hold the nearer strip fixed and reverse the far strip, pooling both sides of the join. Here even the original light values match. Each row is a separate comparison.

In HD 09, 360 of the 540 changed their strengths. All 360 could answer some later input differently after disconnection and darkness. Of those, 300 differed on at least one short check. Just 60 differed on the particular North after South check. All 60 had the same final pulses in the two films. [Full counts](../../experiments/video-arrivals/evidence/paired_rows.json)

## What 4K meant

We supplied 3,840 × 2,160 places, each with one Ada per copy. Each upper row repeated after eight pixels and each lower row after nine. Over 72 steps the pair of offsets visits all 72 possibilities once, then returns. Reversing a direction changes the order while preserving the collection of whole pictures. This was a generated display with a restricted variety of patterns. It tells us little about natural detail.

Beyond direct sight all changed arrivals occurred in rows 1078 and 1081. Starting right, 3,466 were above and 1,010 below. Starting left, 3,413 were above and 53 below. The [independent calculation](../../experiments/video-arrivals/evidence/band.json) retained the full width and sufficient rows for all possible influences. In the [viewer](Screen-06.html) at step 8 the changed signal meets low light in both examples.

## The real recording

The separate NASA time-lapse was 1,920 × 1,080. In the selected interval, frames 240 through 335, we reversed the interior frames. Keep only locations where the four categories never differed across orders. Wires run one step regardless of optical distance.

| Optical distance | Matching categories | Changed arrivals | Firing changed | Strengths changed | Usable locally after darkness | Different immediate answer |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| One pixel | 562,664 | 4 | 3 | 3 | 0 | 0 |
| Four pixels | 509,604 | 91 | 19 | 4 | 4 | 1 |

At spacing one the three altered tables changed all six strengths equally within each centre. That cancels in every comparison. Two centres still differed in their final firing. Clearing those pulses matters. At all four addresses at least 350 of 384 raw light values differed. They were only the same for the purposes of this activation rule.

At spacing four, (510,458) had South at 142 and 130 on step 4. Both are intermediate. South received a pulse and fired only in the recorded order. The final North–South strengths differed by 46 units. The other five agreed. Six of the 24 short tests would differ, including East followed by intermediate North. South followed by North would miss it. These are calculated possibilities. Ada did not conduct the tests.

**None of the four addresses on the first list was on the second.** Changing the spacing changed which centres qualified for inclusion as well as what they received. This does not show those same four recipients acquiring a new power. The [address record](../../experiments/video-arrivals/evidence/matched_camera.json) comes from a separate calculation of every site in both orders after we knew the row counts.

We compared all 6,985,440 earlier counts. All agreed. The new instrument counts deliveries before the light rule operates. No incoming measurement was returned to Ada. The [original outcomes](README.md) survive. The inference from unchanged firing to unchanged arrival fails.
