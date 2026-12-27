# Can an apparently irrelevant distinction become decisive?

*Examiner calculation only* · [All studies](../README.md) · [Report, chapter 8](../../reports/sensing-observing-perceiving/08-prototype.md)

Neither the time of a marker nor its connection alone narrows the four current alternatives. What can a later report do if that earlier distinction survives?

**Supplied.** The three encounters, the possible exchange, the shared origin of the two marker readings and the expected answers are supplied in advance. The later audit was planned after inspecting the first results.

**Recorded.** The calculation enumerates 32 permitted histories. The orders 112 and 122 both fit. For either order of arrival each first value leaves the same four possible opening and lamp pairs. With a matching second record, the two possible first values imply opposite openings. Independent markers leave the ambiguity intact.

**What follows.** Storing only the present answers loses information needed for a later question. These are properties of the proposed problem. There is no learner in this calculation and no evidence here that a learner originated the comparison.

## Examine a case

[Question and predictions](evidence/Question.md) · [Enumeration](evidence/cases.py) · [32 histories](evidence/cases.json) · [Follow-up plan](evidence/Audit-plan.md) · [Follow-up check](evidence/audit.py) · [Eight comparisons](evidence/pairs.csv)

In the table, 1/01 means open at the first instant with the lamp off then and on at the second instant. Compare the first two rows. Both retain all four possibilities before the later reply left. Their correct openings then differ. Read the [proof](../../papers/what-must-survive.md#an-attachment-can-remain-open) and [learner proposal](../../agenda/receipt.md).

## A rival exposed by review

The 32 cases all have dark middle readings. A procedure could ignore those readings entirely. The [follow-up plan](evidence/Light-control-plan.md) and [calculation](evidence/light_controls.py) add a matched middle flash in each case, making 64 histories in all. They also consider blocking a sample. The [21 groups of attainable reports](evidence/light-controls.csv) distinguish this change from a change to the marker. Here ? means a visibly missing sample, 0 means dark, and 1 means a flash. With a middle flash, even before the marker, the instant of opening is known. Whether the lamp was ever off remains unsettled.

## Repeat this check

From the repository root with Python 3.11 or later, use the following command.

```sh
python3 -ISB tools/replay.py receipt-logic
```

[All study files](evidence/) · [Checksums](SHA256SUMS) · [How replay works](../../tools/README.md)
