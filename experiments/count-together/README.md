# What makes two readings count together?

29 December 2026 · [Report](../../reports/count-together/README.md) · [Plan and revisions](../../agenda/count-together.md) · [All studies](../README.md)

## The first contrast

Open at places 0, 3 and 4 with amounts 1, 2 and 3 in that order. All later occupied places show 2. Read 035 as places 0, 3 and 5. The [old Circle](../what-changed/evidence/circle.py) receives just the two triples of adjacent sums on each display. Each light may stay or move one place around six sites. Each must continue once.

| Displays | Earlier records in range of final 0 | Actually used at 0 | Further use at 5 on 245 |
| --- | --- | --- | --- |
| 034, 035, 014 | 0 with total 3 and 5 with total 5, each over two | 5. Below, new | Below, again |
| 034, 025, 014 | The same two records | 0. Above, again | Above, new |

Both numerical candidates remain present. Changing the position of a different light changes which of the candidates is needed elsewhere. The measurement, separation of each display, possible moves, use exactly once, comparison, visits and update were supplied. The particular continuations proceed from the sums. The investigator records the inputs to the automatic operations, intervenes on copies and infers which earlier contributions reached each comparison. No external names, chosen assignment or schedule of future displays is sent to Circle.

## Inspect or replay

Run from the repository root with Python 3.11 or later. No network or external packages are needed.

```sh
python3 -ISB tools/replay.py count-together
```

Expected final line is `Passed  count-together`. The replay compares the five regenerated outputs byte for byte with the saved files. The staged [inputs](evidence/inputs.sha256) are five unchanged files of [What got stronger?](../what-changed/README.md) at local base 10163c2. The procedure checks their digests. Normal operation leaves the records untouched.

| Result | How to find it |
| --- | --- |
| [Actual operands](evidence/operands.json) · [Procedure](evidence/operands.py) | Under three → incoming, compare 035 and 025. Read before, at_014 and at_245. For a change in position alone compare longer_prefix and after_longer_prefix. Under two, equal_whole_states contains the identical records with different pasts. |
| [Six-place comparisons](evidence/fields.json) · [Procedure](evidence/fields.py) | three_displays_by_occupancy counts individual target sites separately from pairs of histories. one_step_by_occupancy gives every representative and the unresolvable supports. |
| [Bounds](evidence/rings.json) · [Procedure](evidence/rings.py) | The two families up to 40 places and small searches for disjoint sets of complete mappings. The latter need not give two forced origins at one target. |
| [Alternative procedures](evidence/links.json) · [Procedure](evidence/links.py) | In each ring, read totals and witnesses. On eight sites look for 01245 to 01345. This is a separate positional calculation. |
| [Independent totals](evidence/checked.txt) · [Procedure](evidence/verify.py) | An additional check written after seeing the results. It counts the destinations of every subset. It imports neither the old receiver nor another calculation. |

The operands and fields programs observe the specified comparison and update arguments of the toy recipient. One accepted arrangement can exercise the same comparison as another. Counts of calls, distinct old records, different reports, possible origins and complete assignments are different quantities. The examiner also uses an unobserved copy for the selected operand tests. Larger rings are not implemented by the old receiver.

The [first plan](../../agenda/count-together.md) preceded review and the [finite bounds](../../reports/count-together/limits.md) preceded the checks. The smaller counterexample and corrected controls were derived before running. The enumeration could expose an error in the proof or its application. Agreement does not determine how the supplied conditions arose.
