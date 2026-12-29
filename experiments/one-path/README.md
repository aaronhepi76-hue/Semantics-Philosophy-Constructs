# One continuation and several copies

28 December 2026 · What can a later recipient actually receive?

[Report](../../reports/passage/README.md) · [Prediction](../../agenda/before-passage.md) · [Previous study](../after-use/README.md) · [All studies](../README.md) · [Checksums](SHA256SUMS)

## First example

In [the record at the cut](evidence/before.json), compare **three-CBCA** with **three-CCBA**. Before these four additions, A and B led to an actual use of an opening five ticks before a delayed value. A means {4,5}, B means {5,6}, C means {4,6}. The pulse returned after four ticks in this group. A second group with a five-tick return is unchanged. The order of the middle two additions is the only change between histories.

| Earlier acts | Both histories |
| --- | --- |
| Old equality readings received, from first use | 1, silent, silent, silent, silent |
| Common ages reported to the second recipient | 5, none, 6, 6, none |
| Other comparison and timers | 1 and two intervals of five every time |
| Most recent actual example | A |

The last two examples in the first history share 4. In the second they share 5. The later recipients have no direct access to this fact.

Use [paths.csv](evidence/paths.csv). Select U equal to 1 and the following T numbers from [starts.csv](evidence/starts.csv). T is the first new example and U the second. The terms left and right refer to these two histories. They are examiner labels only.

| T | New ages | First comparison in the two histories | Age marks in the two histories |
| --- | --- | --- | --- |
| 1 | 5,4 | Silence versus 1 | Tick four versus tick five |
| 8 | 6,4 | Both silent | Tick four versus no mark |
| 11 | 8,6 | Both silent | No marks in either |

The later response to U always agrees. A difference made at T can remain on the recipient's strip. A **1** in **old_still_differs** or **ages_still_differ** records different accumulated marks when the strip is read after U. A dash is comparison silence. A row of nine dots is an age report with no timer firing. A star shows a firing at that position, counting from one. A question mark in the [controls](evidence/edits.csv) denotes a frame withheld under the intervention. Zero is a possible equality result, checked separately at the interface. It never arises from these particular comparisons.

## Record of the study

1. The [plan](../../agenda/before-passage.md) preceded the study. We already knew the result for A. The unchanged [apparatus](evidence/apparatus.py), [bounded register](evidence/receiver.py), [activity](evidence/activity.py), [setup](evidence/prepare.py), [18 schedules](evidence/starts.csv) and [previous comparison](evidence/order.txt) are copies of the correspondingly named after-use files. The historical prepare script supplies functions only. Its original command belongs to the earlier study.
2. The [new recipients](evidence/receiving.py) get one scheduled report at a time. The comparison recipient registers the delivery. The second uses the added report of the admitted ages to set timers. It need only receive those ages since membership of five already fixes the comparison in these cases. We supply this additional access. Neither recipient is given old examples, raw signals, history names, time between cycles or an instruction to distinguish the two histories.
3. [cut.py](evidence/cut.py) made and recorded both strips and the examiner-only traces and table snapshots before the new continuations. The [digest](evidence/before.sha256) identifies those original data. Every later simulation repeats the prefix, compares the new execution with the record and then proceeds with the same lower recipient.
4. [one_path.py](evidence/one_path.py) applies the 18 × 18 schedules to each history with both implementations of the same rule. It checks the compared group's stored contents and holds the other comparison and both timers constant. The cases in [paths.csv](evidence/paths.csv) hold the first and second future inputs common across both histories. Some schedules have identical pairs, giving 15 different age sets. [edits.csv](evidence/edits.csv) contains 18 first schedules crossed with five conditions and the same U equal to A. The old acts and lower states stay fixed. Interchanging both outgoing frames between the two histories changed the immediate marks where they differed. A double exchange restored them. A missing frame and a receipt with no storage are separate controls.
5. [copies.py](evidence/copies.py) starts a different reader **at** a filled window. It receives the present response and later responses. It has no earlier reports. All 3,375 ordered triples are formed through the path after the old pairing has acted. They are grouped by actual retained state and checked for correspondence in both directions with the three suffix intersections. One representative per state is used to try the 225 ordered first and second additions on separate copies. The examiner compares their responses with direct intersections. Every triple is checked against the reconstruction for its own state.
6. [reconstruct.py](evidence/reconstruct.py) uses raw tick positions and direct intersections to check the records. It also groups continuations by the union of their first pairs. [The output](evidence/check.txt) was obtained after seeing the results. This second calculation was by the same investigator.

## Why six

The calculation asks about a fixed set of **separate continuations from the same starting state**, specified independently of the present report. We give the reader no access to old examples. Every observed age pair is allowed again in any order. Only one return group varies.

Say the old triple is X,Y,Z. A reader getting the present full common set receives the intersection of all three. After adding T it gets the ages shared by Y,Z,T. After U it gets the ages shared by Z,T,U. After a third addition the old triple has gone. The ages common to the latest one, two and three old examples therefore suffice. Any difference among them can be revealed now, after a T including a differing age, or after repeating this T. There are [129 such possibilities](../after-use/README.md#what-the-counts-mean).

For a given first T, repeating T as the second example exposes at least as much as any other U. Intersecting the final report of the repeated T with U gives what would have been reported for T,U. No subsequent addition could recover more from the starting state. This reduction permits a check of **all lengths** from the [two-example tests](evidence/paths-on-copies.csv).

### Sufficiency

Use six copies. On each, repeat one of {1,4}, {2,4}, {3,4}, {5,7}, {5,8}, {6,9} twice. Their union covers all nine ages. The union of the reports after the first additions gives everything shared by Y and Z. The union after the second additions gives Z. Together with the present intersection we have the full information needed for all later admissions. The [check](evidence/copies.py) recovers these exact sets for each original case.

### Necessity under the same access

Every permitted pair contains at least one of 4, 5 and 6. So it contains at most one of the six other ages. Five first additions leave at least one of those six untested. Why does that omission matter?

Take age 1. Consider old triples written in time order as {3,5}, {1,4}, {1,4} and {3,5}, {2,4}, {1,4}. The current intersections are both empty. The latest pair is the same. The last two pairs share 1 and 4 in one case and only 4 in the other. Every first addition missing 1 gives the same answer in both. From the second addition on the response is identical because the latest old pair is identical. Giving {1,4} first would have shown the difference.

[Six witnesses](evidence/witnesses.csv) repeat this test for ages 1, 2, 3, 7, 8, 9. A two-digit entry such as 14 denotes the pair {1,4}. For each such age the two histories even agree in their prior report sequences. A fixed family of continuations that misses any one of the six as a first addition cannot serve all these cases.

| Number of prescribed paths | Largest number of distinct report sequences taken together |
| ---: | ---: |
| 0, current report alone | 23 |
| 1 | 52 |
| 2 | 86 |
| 3 | 116 |
| 4 | 125 |
| 5 | 127 |
| 6 | 129 |

[All counts and representative choices](evidence/fixed.csv). Each row was checked over all sets of that many distinct first pairs. With one path the 52 are groups of histories giving different reports. Several underlying histories can fall into each group. This is not a count of how many individual histories can be uniquely identified.

A later activity that receives only the old equality result can distinguish at most four possibilities, even with these extra copies. The count of consecutive appearances of five, capped at three, fixes every answer it can receive. Current delivery followed by two further examples containing five distinguishes all four. Neither result gives the lower process the ability to make copies, select a future, or diagnose an earlier misidentification.

## Subsequent checks

The [follow-up plan](evidence/before-boundaries.md) separates a comparison with the same input T from an inference when T is hidden and may differ. The [procedure](evidence/boundaries.py) also suppresses only the write at T, leaving the earlier and later writes intact. The [results](evidence/boundaries.txt) show when a difference in the immediate marks disappears from the retained strip.

The [second use](evidence/before-second-act.md) asks whether a mark retained from T actually enters a further operation. In [lamp.csv](evidence/lamp.csv) **first** and **second** are the outputs of the aligned comparison for each earlier history. A zero is a completed comparison with no matching tick. The **coarse** version detects any mark in each frame. **Swap** exchanges only the old saved marks. **Blank** hides them by making the old strip empty. **Miss** removes the earlier frame, preventing the operation. **Restore** replaces the exact record. No examiner's assessment is supplied to [the lamp function](evidence/second_act.py).

Inspect T,U equal to 1,8 and 1,2 for the reversal, 1,1 for an equal answer that still depends on the old mark, and 8,1 for different lamps with identical histories of the earlier comparison. All 324 schedule pairs were generated. The study leaves open whether other procedures can serve the same use.

## Repeat

The [additional replay](evidence/audit_replay.py) derives run lengths from the schedules, checks all recorded lamp outcomes and controls, compares response lists for every fixed set through six copies and tests the six witnesses on every ordered pair of additions.

From the repository root use `python3 -ISB tools/replay.py -v one-path`. In the evidence directory, with Python 3.11 or newer and assertions enabled, the commands are

```sh
python3 -ISB cut.py
python3 -ISB one_path.py
python3 -ISB copies.py
python3 -ISB reconstruct.py | diff check.txt -
python3 -ISB second_act.py
python3 -ISB boundaries.py | diff boundaries.txt -
python3 -ISB audit_replay.py
```

The first three commands and `second_act.py` compare their output with the included records. No other study or network access is required.
