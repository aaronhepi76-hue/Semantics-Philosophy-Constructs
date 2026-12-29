# Why the minimum changes from seven to eight

[The working example](README.md) · [Two seven-event cases](../../papers/private-kinds.md#seven-events) · [Test plan](../../agenda/private-kinds-test.md) · [Complete replay](../../experiments/private-inlets/README.md)

There are two candidate readings of the same kind on A. There is one occurrence of the designated mark on B. A and B remain the same. All three senses give fewer than K readings each. For either rank we require an actual history in which C happens to miss the entire kind, although no one tells the receiver this. Every placement and correspondence that fits the three local records must put B's designated report at the desired occurrence. It is insufficient merely to exhibit a matching history.

Three versions of the problem can be separated.

| What the two actual histories have to share | Least event cap K |
| --- | ---: |
| The local records A and B. C's counts and correspondences can vary. | 7 |
| Also the local counts on C. Its marks may name different kinds in the two histories. The hidden correspondences across all inlets may vary. | 7 |
| The same actual meanings at all three inlets and the same count for every mark. Only C's recorded order varies. | 8 |

The third condition applies to the two **witnesses**. We do not give a receiver a dictionary, allow it to put the two trials together or tell it that the order in another history is possible. Supplying such evidence would be another problem. Keeping actual meanings fixed without keeping C's counts fixed is already possible at seven.

## Exhausting the smaller cases

Use the order in which new kinds first appear as their names. There is one pattern for each way to partition the K ordered positions into kinds. Every shorter source can be padded with events no one registers. A placement is any increasing subset of positions. The whole K-element subset is excluded at each inlet to keep the records incomplete. Thus at K = 7 there are 877 source patterns and 877 × 127 = 111,379 placements for one inlet. Different placements yielding an identical local record are **all** included.

| K | Source patterns | Designated A and B combinations | Combinations admitting a common source | Joint placements on such sources | Combinations supporting both ranks with a blind witness each |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0 | 0 | 0 | 0 |
| 2 | 2 | 0 | 0 | 0 | 0 |
| 3 | 5 | 3 | 3 | 30 | 0 |
| 4 | 15 | 36 | 36 | 1,020 | 0 |
| 5 | 52 | 464 | 428 | 25,930 | 0 |
| 6 | 203 | 6,864 | 5,188 | 613,950 | 0 |
| 7 | 877 | 121,056 | 65,631 | 14,576,940 | 14 |

The [first calculation](../../experiments/private-inlets/evidence/minimum.py) takes every pair of placements at each source. If even one gives a different partner or no partner, the whole source is a rival for that rank. A C record must occur on some supporting source and on no rival. Only then check whether some true placement of C misses all occurrences of the target kind. Keep every such witness. [Results](../../experiments/private-inlets/evidence/minimum.json)

The [second calculation](../../experiments/private-inlets/evidence/bound.py) uses that at a given source each of the two reports must have a unique position and those positions must agree. It first erases every event of the designated kind on a supporting source. If the remaining sequence can be placed on any rival, **every** record C could truthfully supply while missing that kind can be placed on that same rival. Otherwise check every subset of the remaining sequence. [All 14 cases](../../experiments/private-inlets/evidence/bound.json)

Both implementations enumerate source patterns and increasing subsets. They use different tests of the crucial universal and existential conditions. The common assumptions, in particular freedom of placement at a fixed source, need their own argument. See [why these tests suffice](../../papers/private-futures.md).

## Which settings failed to agree?

At seven events the 14 combinations of A and B allow 29 ordered pairs of C patterns across the two ranks. Of those, 23 pairs have the same counts after local renaming. There are 110 ordered pairs of witnessing placements, 78 of them with matching counts. No pair preserves every actual correspondence as well. One calculation checks this directly by all reorderings of the second witness's C positions, and compares the result with the other characterization using common names and counts.

Only **two** of the 14 combinations can keep A and B's meanings fixed across the two witnesses. For both, in the names of A, B is 00122 with the third report designated. A's candidates are positions 2 and 5. The counts below are the counts at C in the order of the **actual kinds** 0, 1, 2. No additional kind is present.

| A | Counts permitting the first | Counts permitting the second |
| --- | --- | --- |
| 010212 | (3, 0, 2) | (2, 0, 3) |
| 012012 | (3, 0, 1) or (3, 0, 2) | (1, 0, 3) or (2, 0, 3) |

In neither row can the same count vector appear on both sides. This is why simply checking that C contains three of one mark and two of another would be inadequate. The [eight-event construction](../../papers/private-kinds.md#eight-events-with-the-same-settings-at-all-three-senses) attains the stronger condition. Enumerating every eight-event instance is unnecessary.

This is a finite result about these exact information conditions. It gives no minimum number of events for perception in general.
