# Which movements can a receiver release together?

30 December 2026 · [Account](../../reports/visible-catalogues/README.md) · [Proof](../../papers/when-all-the-single-answers-agree.md) · [Interactive case](../../reports/visible-catalogues/Together.html)

Before the trials we specified the [question](../../agenda/field-of-view/catalogue-question.md), [record](../../agenda/visible-catalogues/design.md), [order and size claims](../../agenda/visible-catalogues/bounds.md), [use](../../agenda/visible-catalogues/use.md), [planned challenges](../../agenda/visible-catalogues/tests.md) and [additional controls](../../agenda/visible-catalogues/checks.md). The baseline is the earlier [two uses of one preparation](../field-of-view/README.md).

```text
python3 -ISB tools/replay.py joint-releases
python3 -ISB tools/check.py
```

## What crosses from one operation to another

In [store.py](evidence/store.py) the designer supplies a rectangular field, two ordered binary pictures and a bound k on the number of distinct one-square movements, counting rest. Locations may be occupied repeatedly. A route can cross the border. The program receives no actual trajectories. It computes the set of permitted allowances and records which of nine routes from every earlier position can individually be present, including exits. The additional word records the remaining entry requirements. Incompatible films are reported separately. The word lengths and theorem condition on compatible films.

Only a fixed string of 9wh plus b binary places crosses to the second operation. This is an explicit encoding of the retained **data**. It excludes hardware, temporary work, the cost of fixed lookups and Python object space. The program does not even seek to minimise total storage. Reading two raw pictures uses just 2wh places. The first list is granted for the additional-storage result. The receiver can use more than one word for identical joint answers. The lower bound concerns the worst number of distinct answers over films with a fixed first list.

The second operation receives a signal at each of some distinct earlier positions, with a specified step. Check the listed paths individually and retain only allowances containing all activated steps. Send the values together if any allowance remains. The empty input gives an empty output, zero is a value, and a closed group gives `None`. At k=1 the decoder can supply every one-step allowance because the first list itself checks each step's feasibility. Empty records can then conceal which outside movements were possible.

At a corner an exterior path can enter by either incident side. Even without a missing exterior requirement the receiver has to cover all the earlier lights and recovered later lights. Two examples in `bare` show how ignoring those obligations would pass an impossible group.

## Checks and records

| Calculation | What is being checked |
|---|---|
| [Physical paths](evidence/physical.py) · [record](evidence/physical.json) | Form all endpoint-eligible physical paths on a padded field. Check coverage by movement subsets and path necessity by deletion. Test pairs of films through k=9 and their transposes. Count families by distinct requested movements and distinct earlier positions. The 2 by 6 and 6 by 6 examples first disagree at order k for k=2 through 6. On 2 by 5 the missing light lies at a corner and the difference disappears at k=5. |
| [Geometry](evidence/geometry.py) · [record](evidence/geometry.json) | Check all 512 sets of supported movements for the k=2 bound and all 256 extra-light selections for each of six bands below. Check that a proposed set of activations actually has distinct sources. On the short band, restricting requests to distinct in-frame destinations reduces the 43 results to 12. The larger band restores all 43 with distinct in-frame destinations. The underlying histories still allow overlap. |
| [Local use](evidence/local.py) · [record](evidence/local.json) | Enumerate the 16 complete histories across five very small scenes and compare against actual operations. [direct](evidence/direct.py), [receiver](evidence/receiver.py) and [uses](evidence/uses.py) are unchanged copies from field-of-view. This check uses their row then column convention. |
| [Every small pair](evidence/all_small.py) · [record](evidence/all_small.json) | Combine physical path footprints independently of the record. Include every pair on strips of width 1 through 6, a vertical strip of six, 2 by 2, 2 by 3 and 3 by 2. There were 18,004 ordered pairs and 162,036 cases with k=1 through 9. Of these 1,470 were incompatible. In 45,535 cases some later light had no feasible visible supplier. In 13,250 of those cases such a light had an earlier neighbour within one step. |
| [Band construction](evidence/classes.py) · [exchange](evidence/class_controls.py) · [record](evidence/class_controls.json) | Store the word before supplying inputs. Independently calculate the full allowed sets by physical paths. Exchange valid words at an unchanged first record, restore them and try a device retaining the photographs instead. Include matched extra lights, reflected groups and groups with different destinations. |
| [Reader control](evidence/reader.py) · [record](evidence/reader.json) | Both films at every one of 64 earlier selections, two targets and five movement limits. This includes over-limit requests. To compare actual controls and drawings with this record, run `python3 -B tools/check_together.py` with Chromium and Playwright installed. This optional offline test covers four screen widths. |

Except where indicated, coordinates are column then row starting at zero. A linear address is the row times the width plus the column. Steps are numbered 0 to 8 in reading order from northwest to southeast with rest at 4. An allowance of k may include unused movements. The direct proof uses the fact that any smaller compatible set may be padded to k.

## A change in one use while two others remain the same

Only the middle row of a three by eight field is lit. The movement limit is two. Take three of the five ordinary films.

| Scene | Earlier columns | Later columns | Mandatory path | Both to 1 | Both to 2 | Exchange |
|---|---|---|---|---|---|---|
| C | 1,2,4,5,6 | 1,2,4,5 | 6 to 5 | Yes | No | Yes |
| D | 1,2,4 | 1,2,5 | 4 to 5 | No | Yes | Yes |
| E | 1,2,6 | 1,2,5 | 6 to 5 | Yes | No | Yes |

All three permit all four individual paths from 1 and 2 to 1 and 2. All three permit each of left, rest and right individually. The two earlier activities, carrying a value from 1 and comparing a later value at 2, cannot separate them. The new release from both earlier positions can. Across the five films we checked 2,880 ordinary trials and 11,520 ordered exchanges. For C to D and D to E the old outputs were unchanged across all 576 inputs each. The joint operation changed on 128 inputs each. Exchanging C and E changed none. Swaps here test a control wire. They can give a control inconsistent with the unexchanged film.

These three cases share only **local** individual lines. A compulsory path elsewhere suffices to mimic the answer. A count shortcut for A through D fails at E. A two-bit alternative still works on all five. The larger comparison holds the entire individual list fixed.

## Pairs that differ even with the same full list of individual paths

For each first record we selected one real film per distinct full result. In the two k=2 bands, 192 of the 256 extra-light placements share this first record. The remaining 64 have a different first record and four possible joint results. In the other bands all placements share the first record.

| Field and k | Films selected | Input groups per film | Ordinary checks | Pairs exchanged | Pairs differing at one position |
|---|---|---|---|---|---|
| 3 by 7 short, 2 | 43 | 22 | 946 | 903 | 101 |
| 7 by 7 alternating, 2 | 43 | 22 | 946 | 903 | 101 |
| 7 by 7 solid, 3 | 47 | 130 | 6,110 | 1,081 | 123 |
| 7 by 7 solid, 4 | 47 | 256 | 12,032 | 1,081 | 123 |
| 7 by 7 solid, 5 | 16 | 382 | 6,112 | 120 | 32 |
| 7 by 7 solid, 6 | 16 | 466 | 7,456 | 120 | 32 |
| Total | 212 | — | 33,602 | 4,208 | 512 |

A group here represents a requestable set of up to k different velocities, including the empty set. Use one actual assignment to distinct sources per set. Other assignments using the same velocities on individually open paths cannot affect a release under this law. In all seven by seven checks the source and destination of each velocity are fixed. This is a comparison of the group permissions. It does not enumerate every possible data value or every assignment of paths.

For each unordered pair the examiner picks a separating input from ordinary results. The device gets no expected output. Only the additional word is exchanged before the release is evaluated. Each pair changed the release and restoring the word restored the consequence. The rival recalculating from pictures ignores the display change. Each binary position has an ordinary pair differing in that position alone. The intervention bears on the use of a record in this implementation. The general minimum follows from distinguishable tables in the [proof](../../papers/when-all-the-single-answers-agree.md). Neither check establishes the origin of the movement law or recognition of an individual.
