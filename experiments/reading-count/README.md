# When does a reading count?

[Study index](../README.md) · [Plans and checks](evidence/How-to-check.txt) · [Earlier inputs](evidence/earlier-inputs.csv)

Can an earlier reading still affect a new forecast once it has stopped settling the old one?

## The next request is the same

**Supplied.** The investigator chose [four patterns](evidence/Before-the-four-patterns.txt) after exploratory trials. These give eight earlier rows, with the first pattern repeated five times in all. A new row starts with 1. The investigator withholds R throughout and supplies replies to the requests Ada makes. The procedure for comparing rows and settings was supplied.

**Formed and used.** Ada asks for A, B and C in that order. In [comparisons.json](evidence/comparisons.json) read the first, third and fifth entries under `trials`. Each gives B as 0. At the third request Ada has yet to receive C.

| Reply to A | Forecast of R when asking for B | Forecast of R when asking for C | Prediction for C |
|---|---|---|---|
| 1 | 1 | Open | 0 |
| 0 | Open | Open | 1 |
| No value | Open | Open | Open |

In `course`, each step begins with Ada's action. The reply follows it. `ask` gives the requested place (0 for A, 1 for B, 3 for C), `forecast` concerns R and `predict` concerns the request. In these fields `null` means no definite value.

**What the comparison tests.** Suppose the earlier forecast of R carried the effect forward. Interrupting the matching rows' first proposals removes this forecast while Ada asks for B. Restoring their use before B arrives leaves the later course unchanged. Now keep the readings fixed after B. When A and the initial value agree, the earlier rows allow B to supply a prediction for C. Blocking that particular comparison removes the prediction of 0. Ada still asks for C. Compare `interventions.second` and `interventions.without_B_C`.

The retained reading has a further use in this construction. The examiner made the interruptions. The result does not establish that Ada recognised a mistake or evaluated the reliability of A. The [next plan](evidence/Before-changing-the-use.txt) and [record](evidence/use.json) also show how a changed prediction can leave later actions unchanged.

## Other recipients and editions

The [wire](evidence/wire.json), [clerk](evidence/clerk_check.json) and [comparison worker](evidence/comparisons.py) are separate constructions. [How to check](evidence/How-to-check.txt) relates all nine records to the plans and preserves an unresolved reference to an earlier prose edition.

The historical page *What did Ada keep?* belongs to *When-does-a-reading-count*. The [sampling study](../sampling/README.md) with the same title concerns earlier and replacement samples in another receiver.

## Replay

Run this from the repository root with Python 3.11 or later and assertions enabled.

```sh
python3 -ISB tools/replay.py reading-count
```

The replay compares all nine outputs byte for byte and runs the [verifier](evidence/verify.py). The [input check](evidence/prior_inputs.py) uses selected files from two checked archives and one earlier extracted copy. The [input list](evidence/earlier-inputs.csv) gives the original paths. No archive is needed. The [one-message plan](evidence/Before-one-message.txt) omits a personal reference. Its check uses the published plan. The guide and input paths were updated for this edition. All nine saved results are unchanged.

[Study inventory](SHA256SUMS) · [Repository checks](../../tools/README.md)
