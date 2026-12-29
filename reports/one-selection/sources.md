# How to check the argument

[Overview](README.md) · [Theory](consequences.md) · [Research programme](../perception-agenda/programme.md)

## Scope and order

The baseline for this reading is local revision `bc238d6`. The [second task](../perception-agenda/programme.md#2-did-a-single-earlier-restriction-enter-more-than-one-use) objects to treating two fields of one answer as two later activities. The [timing argument](../perception-agenda/timing.md) already gave the replay objection. The [earlier analysis](../perception-agenda/open.md) already traced one assignment within one report. The particular checks here concern different arrivals, the consequences of one exclusion, the two directions of information loss and the distinction between kinds of reuse.

The earlier reports and some procedures were known. The kinds of use were fixed before following these particular paths. Examples were refined during reading. Line 116 shows the value of making both later movements inevitable by distance alone. The main pair and later controls were then developed by hand. These are retrospective comparisons of archived records. None is a blind prediction or a fresh run.

We used the working manuscript identified in the [edition guide](../../sources/README.md#computational-semantics), lines 921–937 on availability and use, 1325–1332 and 1355–1358 on implementation and the recipient's boundary, and 1497–1501 on incomplete evidence. The manuscript is a source of problems and distinctions. The arguments can be checked without accepting it.

## Two lights

In the project start at [What got stronger?](../../experiments/what-changed/evidence/), in `experiments/what-changed/evidence/`. The [original plan](../../experiments/what-changed/evidence/plans/08-moving-sources.txt), lines 43–54, already proposes the transition 02 to 13. Its [amendment](../../experiments/what-changed/evidence/plans/08a-exchange-check.txt) records a corrected expectation in a different exchange. Do not credit this inquiry with discovering that initial exclusion.

- [moving.py](../../experiments/what-changed/evidence/moving.py), lines 11–40, 65–93, 121–141 and 192–222, specifies the views, ordinary and permissive runs, outside check and saved records. [circle.py](../../experiments/what-changed/evidence/circle.py), lines 8–35 and 45–67, separates the views, admits assignments and carries effects. [course.py](../../experiments/what-changed/evidence/course.py), lines 11–20, and [prior/receiving.py](../../experiments/what-changed/evidence/prior/receiving.py), lines 30–37, give the calculations.
- In [moving.json](../../experiments/what-changed/evidence/records/moving.json), lines 8179–8429, the separate two-display example records A's prefix. At 1 the old count, sum and set encoded as a number are 2, 3, 3. The permissive version adds 2, 5, 6. A set is encoded by adding 1 for place 0, 2 for place 1, 4 for place 2 and so on, doubling each time.
- The [motion file](../../experiments/what-changed/evidence/records/motion.jsonl.gz) has one case per line after decompression. Count from 1. In each case read `views`, `observations` and `local`. The last two contain only final comparisons, ordinary and permissive respectively. The outside journeys in `possible` are unavailable to the recipient. The 6,441 inputs and the two sets of final answers are old evidence.

| Check | Lines in the motion file |
| --- | --- |
| A then B, finish at 0 | 5855 and 5796 |
| Finish at 1, then at 2 | 5854 and 5795, then 5851 and 5792 |
| Equal reports through displays two and three | 4168 and 1931, ending at 0 |
| Same comparison ending at 1 or 2 | 4167 and 1930, then 4164 and 1927 |
| Equal states after different visit reports | 5871 and 5985 |
| Further checks below | 116, 4882, 4981, 3010, 2034 and 316 |

The alternating three-light patterns are in moving.json 8698–8729. The separate [varying strengths](../../experiments/what-changed/evidence/records/motion_levels.jsonl.gz) control uses the first group of results on lines 1820, 1823, 1826 and 1850. See moving.py 177–191. The test of mixing signs and visits uses motion line 6441.

## Attempts to find a simpler explanation

**An early failure.** See [Readings.txt](../../experiments/what-changed/evidence/Readings.txt), lines 75–107, and [middle.py](../../experiments/what-changed/evidence/middle.py), lines 22–64, 75–111 and 127–173. In 03, 14, 14 or 25, 03, 03, changing the third display can affect the fourth visit and fifth strength at 0. The fifth visit is necessarily a repeat. Replacing the comparison results alone leaves the update intact. That last check was made in the earlier study.

**Branches.** In moving.json, lines 1493–1779, 03, 12, 12, 03 allows both staying and crossing at the third display. The first comparison coincides with that branching. On motion line 4882, 12, 12, 13, 24 branches on the second display. Staying gives above at 1 on three and new at 2 on four. Crossing gives below and return. Both branches proceed. The procedure stores reports and future arrangements separately. It never reports these cross-time pairs as pairs.

**A second clean exclusion.** Line 116 gives 45, 35, 25, 24. Place 3 needs the history from 4 on display two. The history at 5 then gives below at 5 on three and new at 4 on four. Permitting 4 to serve twice adds above and return. Only the second display needs the exclusion to settle those histories.

**Four combinations within the old survey.** Use 12, 14, 25 or 45 as the opening, followed by 03, 03, 02 in every case. In that order the signs at 3 on the third display and visits to 2 on the fourth are below with return, below with new, above with return, above with new. Distance settles the links. The later sign and visit are separable even without competition.

## The other recipients

- [Second use](../../experiments/second-use/evidence/) in `experiments/second-use/evidence/`. Read the [retrospective selection](../../experiments/second-use/evidence/plans/06-after-equal-count-search.txt), [matched.py](../../experiments/second-use/evidence/matched.py) 14–72 and 102–120, and [matched.json](../../experiments/second-use/evidence/records/matched.json) 96–285, 618–1042 and 2262–2485. After eight, the ordinary possibilities at 2 have codes 61 and 62 in case I, 60 and 63 in II. In case I, after nine, the codes at 1 are 62 and 63 carrying marks 1 and 0 respectively.
- [After use](../../experiments/after-use/evidence/) in `experiments/after-use/evidence/`. Read [activity.py](../../experiments/after-use/evidence/activity.py) 8–42, 62–78 and 99–177, prepare.py 44–69, follow.py 45–74, first.json 602–701 and cycles.csv 2018–2023, 2074–2079 and 2100. The full machine supplies the saved rows. The compact calculation runs within checks when assertions are enabled. For the separate age edits on copies see qualify.py 31–77 and [qualifications.txt](../../experiments/after-use/evidence/qualifications.txt) 3–10. Each cycle's edit is separate.
- [What Ada can build](../../experiments/connected/evidence/earlier/What-Ada-can-build/) in `experiments/connected/evidence/earlier/What-Ada-can-build/`. See plans/24-what-made-that-zero.txt 4–22, within.py 66–82, [passage.py](../../experiments/connected/evidence/earlier/What-Ada-can-build/passage.py) 11–56, boundaries.py 12–37 and passage_tests.py 10–32 and 63–102. In records/19-actions.json see 24710–24717, 24900–24938, 24996–25002 and 26260–26355. The two arrangements give the numbers of arguments for q, r, u, v as (2,1,1,0) and (2,2,0,0). In 19-conditions.json see free, held and misconnected starting at 12388, 13145 and 13946. Compare the unrestricted preparation in 19-actions.json 7203–7230, 7460–7530, 8690–8703 and 11288–11311 with the broad condition in 19-conditions.json 82–220 and 5795–5811. The clash is numbered 9, counting from zero. The lists in 19-actions.json at 1614–5621 and 7203–22995 have 426 outgoing expressions and 540 prediction entries respectively. For the repeated search see new_use.py 20–41 and 49–69.

All four constructions are different. The comparison concerns their written operations and selected saved outcomes. Nobody can recover a certified history of every internal read from those outcomes alone.
