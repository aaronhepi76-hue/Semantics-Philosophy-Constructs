# How much of the past does one response need?

30 December 2026 · [Report](../../reports/memory-of-contacts/README.md) · [Field proof](../../papers/memory-of-two-pulses.md) · [Counting uses](../../papers/an-exact-memory-bound.md) · [Previous preparation](../automatic-suppression/README.md)

From the repository root with Python 3.11 or newer and assertions enabled, run

```sh
python3 -ISB tools/replay.py memory-of-contacts
```

Eight comparisons run on a disposable copy and are checked against their respective JSON files. For a single record, for example, run `python3 -ISB experiments/memory-of-contacts/evidence/order.py`. The checks use the standard library. No GPU, network or outside data are required. [Checksums](SHA256SUMS).

## What came first?

The [question](../../agenda/automatic-suppression/memory-question.md) at 29e6b29 and [ordinary proposal](../../agenda/automatic-suppression/ordinary-memory.md) at f9d0d63 followed the earlier work on an omitted change. Predictions for [two recipients](../../agenda/memory-of-contacts/two-recipients.md) and [matching previous pulses](../../agenda/memory-of-contacts/same-pulses.md) at 6dc23cd preceded the [amendments](../../agenda/memory-of-contacts/qualifications.md) at 9440666. These qualify the interpretation of a wait, correct an expression for a modified group and distinguish replacements given a clock. Results first collected at efd6768 motivated the [counting comparison](../../agenda/memory-of-contacts/counting.md) at 821da8d, amended at a804382 before the additional checks.

The ordinary calculation initially omitted the initial state when counting which replacement states had been visited. This failed a check on reachability. We included it before comparing the four states. The first state has already gone by the first complete block. In the altered large-group control the raw b is 2−T, while the input at the second opportunity uses 2−n. For an earlier control with a supplied age, three states suffice at ℓ. Neither correction changes the unlimited second-response result.

## Which things were given?

[Field](evidence/field.py), [bench](evidence/bench.py), [preparation](evidence/study.py) and [paths](evidence/paths.py) are unchanged copies from the automatic suppression study. [Blocks](evidence/blocks.py) uses those transitions. We supply the preparation, opportunities, pictures and any explicit interventions. Pulses and increases are computed from the strengths and preceding pulses, including the comparisons that leave an input just at zero. Counts and exact signed inputs are inspected by the examiner. The independent programs each reconstruct the preparation and field from the same supplied rules without calling those transitions. They can share a faulty premise. Reconciliation compares specified overlapping quantities.

| Comparison | Record and procedure | Specific threat |
| --- | --- | --- |
| Pictures 13 and 15 | [Ordinary](evidence/ordinary.json) · [program](evidence/ordinary.py) · [second calculation](evidence/ordinary_reference.json) · [program](evidence/ordinary_reference.py) | All 2,046 nonempty words through ten blocks. A mismatched pulse, state transition, first delay or last test with picture 37 would reopen the calculation. |
| Additional use of g | [Receipts](evidence/interval.json) · [program](evidence/interval.py) · [second calculation](evidence/interval_reference.json) · [program](evidence/interval_reference.py) | If the original responses change, the new recipient is interfering. Check 11 distinct histories in two equal-age groups, matched numbers of receipts, and the first subsequent miss. |
| Pictures 19 and 12 | [Earlier sender](evidence/order.json) · [program](evidence/order.py) · [second calculation](evidence/order_reference.json) · [program](evidence/order_reference.py) | A different earlier pulse or incident connection at j, failed transfer, or shared length of further pulses within one family defeats a stated equality or separation. The 69 long histories yield 727 within-family pairs. |
| Counts and memberships | [Classes](evidence/classes.json) · [program](evidence/classes.py) | Regenerate every word through ten, then merge only identical physical states in a second calculation. Compare response sequences on all futures through length twenty at ages one through twenty. Shorter-word exhaustion ends at age nine. After [review](../../agenda/memory-of-contacts/counting.md) we directly checked the three-picture p word through age twenty and included all common altered-group cases of lengths three and eight. |
| Agreement across records | [Reconciliation](evidence/reconcile.json) · [program](evidence/reconcile.py) | Disagreement of the listed quantities across records defeats the corresponding agreement claim. |

The last comparison reads the other saved records. Replay checks each preceding output against those records. The count program shares the field with the ordinary program. It uses a different comparison of futures, without its replacement table. Its shortest lengths above age nine include proved predictions with the proposed distinguishing words checked. The finite checks alone cannot rule out a disagreement on a longer history.

The [reports](../../reports/memory-of-contacts/README.md) distinguish three matters. A difference might be available somewhere, might be required to reproduce a particular response, or might actually contribute to a later change. The extra recipients are different conditions. They are not part of the baseline two-response field. The [next question](../../agenda/time-between.md) about elapsed time requires a change to what happens between contacts.
