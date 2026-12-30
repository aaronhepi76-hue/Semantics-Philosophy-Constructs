# What does the arrangement represent?

[Main report](../../reports/representation/README.md) · [Start with the pictures](../../reports/representation/two-pictures.md) · [Mathematical paper](../../papers/what-one-site-can-reveal.md) · [What failed](../../reports/representation/checks.md)

**First example.** Give the thirteen-site field 12 and then 45. The first response is 369 with the outlet, the next outlet drive is 1/3 and it fires. Replace 45 by 46 and the outlet ties. Remove the first direct increment before the first response and 46 now gives 2/15. Subtract the same increment after that response has written and 46 still ties. See [comparison.json](evidence/comparison.json) under `specific_cases → after_12` and its [independent reconstruction](evidence/pair_reference.py).

## Replay

Use Python 3.11 or later with assertions enabled. Only the standard library is required. From the project root run

```sh
python3 -ISB tools/replay.py representation
```

The runner works on a temporary copy and compares the 19 outputs byte for byte. Any listed Python procedure can also be run directly from its evidence directory, for example `python3 -ISB comparison.py`. Each prints its corresponding JSON. [bench.py](evidence/bench.py) contains examiner operations. [field.py](evidence/field.py) is a byte-identical copy of [the earlier field](../sensing-reorganised/evidence/field.py) at acf64ad, SHA-256 `4c9d3f4a820e2920faa4c6844801444b610be995d02dfc2907a813b0866204ee`. The ordinary law is `share`. Other laws are explicit controls. [Checksums](SHA256SUMS)

## Plans before trials

1. [Question audit and revision](../../agenda/representation/questions.md) at b828e08 and b36243d. The [theory](../../agenda/representation/theory.md), [access](../../agenda/representation/access.md), [pictures](../../agenda/representation/images.md), [change](../../agenda/representation/growth.md) and [use](../../agenda/representation/use.md) were set out at 8aee811. [Review repairs](../../agenda/representation/repairs.md) at fb490b6 precede the first run at a9b6f89.
2. [The further question](../../agenda/representation/further-question.md), [two-picture predictions](../../agenda/representation/comparison.md) at 4501277 and their correction at 3867731 precede b394b6c. The [second reading](../../agenda/representation/profiles.md) at 8530f23 was informed by the counts already seen.
3. [The return question](../../agenda/representation/return-question.md) and [single-outlet predictions](../../agenda/representation/return.md) at c70e959, amended at 3424ec3, precede c81fb59. [Fixed-contact test](../../agenda/representation/fixed.md) at b9e0ced, amended at a185417. The selected lists were frozen at c8339cd and 164dda8 before their independent replays.
4. [Overwrite correction](../../agenda/representation/fixed.md) at 02f7568 and [scope checks](../../agenda/representation/scope.md) at 537f31d follow the first account at 571a909. The overwrite check extends the fixed record. It uses the same picture schedules.

## What each comparison can defeat

| Comparison | Procedure and record | Independent calculation |
| --- | --- | --- |
| Ordinary equivalence, growth, edited thresholds and finite delay | [Procedure](evidence/access.py) · [Record](evidence/access.json) | [Forced probes](evidence/access_reference.py) · [Results](evidence/access_reference.json) |
| Image transfer and a pair of different figures that merge | [Procedure](evidence/images.py) · [Record](evidence/images.json) | [Group contributions](evidence/visual_reference.py) · [Results](evidence/visual_reference.json) |
| Which block x entered, then survival versus acquisition at 1 | [Procedure](evidence/growth.py) · [Record](evidence/growth.json) | [Exact event totals](evidence/change_reference.py) · [Results](evidence/change_reference.json) |
| What role the voltage coupling played in installation | [Procedure](evidence/installation.py) · [Record](evidence/installation.json) | Direct schedule condition in the same program and the [hand comparison](../../reports/representation/use.md) |
| Two independently variable images, timing of omission and replacements | [Procedure](evidence/comparison.py) · [Record](evidence/comparison.json) | [Thirteen-site reconstruction](evidence/pair_reference.py) · [Results](evidence/pair_reference.json) |
| Loss at the outlet versus other sites | [Reanalysis](evidence/profiles.py) · [Record](evidence/profiles.json) | Same transitions as comparison.py, recomputed with full terminal sets |
| One outlet, independent access to all inputs | [Continuation construction](evidence/outlet.py) · [Record](evidence/outlet.json) | [Proof](../../papers/what-one-site-can-reveal.md) |
| One outlet with picture contacts only | [Procedure](evidence/returns.py) · [Record](evidence/returns.json) | [Event reconstruction](evidence/return_reference.py) · [Results](evidence/return_reference.json) |
| Identification of one unknown changing copy | [Examiner's construction](evidence/protocol.py) · [Tree](evidence/protocol.json) | [Replay](evidence/identity_reference.py) · [Results](evidence/identity_reference.json) |
| No adaptive choice of later pictures | [Earlier attempts](evidence/fixed_search.py) · [Failures](evidence/fixed_search.json) · [Masks](evidence/sequence.json) · [Replay](evidence/fixed.py) · [Record](evidence/fixed.json) | [Separate replay](evidence/fixed_reference.py) · [Results](evidence/fixed_reference.json) |
| Probe including the receiving site, common extra contacts, size rival and a further installation | [Procedure](evidence/scope.py) · [Record](evidence/scope.json) | [Drives](../../reports/representation/change.md) · [Use](../../reports/representation/use.md) |

The independent calculations use different routes through the same specified mathematics. They cover the comparisons named here. The fixed replay reuses preparation and presentation from the independent tree replay. The single-outlet procedure reuses the original field. A fresh reconstruction is not claimed for every control.

## Reading conventions

In the three-by-three pictures, 1 is at top left, 2 beside it, 4 under 1. A displayed sequence of site digits denotes a simultaneous group. A dash denotes none. An integer picture mask uses bit zero for site 1. On the seven and twelve position rings the labels themselves start at zero. Sixteen-site examples list positions from 1, with commas. A table of outcomes on different probes generally concerns fresh copies. The branching and fixed procedures use one continuing copy per initial picture. Their first counted bit follows the first **additional** picture.

In the fixed sequence record the digest is of the concatenated bytes 0 and 1, first picture masks 0 to 511 in order, each word in time order. Equality of words was checked directly. The digest supports comparison between implementations. The examiner tried ordinary orders, candidate partitions and deterministic reorderings offline. The schedules were selected using knowledge of the tests. The short generators in [fixed.py](evidence/fixed.py) reproduce the chosen witnesses directly. No claim depends on how many orders were tried. The replay checks the selected orders and reported controls, without rerunning the entire exploratory search.

The response table for each third probe in [returns.py](evidence/returns.py) uses only the actual outlet row because a forced picture cannot write to that row. Witnesses then run as ordinary field steps. The original direct and the independent numerical checks use integer units or exact fractions. The field never reads the examiner's partitions, receipt histories, targets, deletion controls, schedules in advance or explanations.
