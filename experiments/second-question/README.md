# Did the two readings ever disagree at the same time?

[All studies](../README.md) · [Timing plan](evidence/Before-the-comparison.txt) · [Assignment plan](evidence/Before-moving-one-entry.txt) · [Checks](../../tools/README.md)

**The worker records X on and Y off.** Both readings are accurate. It took X early and Y late. Compare the second and third cases in the [timing record](evidence/timed_comparison.json). The short summary is under `matched_pairs` at the end.

| What happened on the middle job | Early X, Y | Late X, Y | Recorded X, Y | Final forecast for Y | Actual final Y |
| --- | --- | --- | --- | --- | --- |
| The two switched together | 1, 1 | 0, 0 | 1, 0 | 1 | 0 |
| They stayed opposed | 1, 0 | 1, 0 | 1, 0 | 1 | 1 |

The [worker](evidence/original/source/candidate.py) starts with eight supplied rows in which X, Y and Z agree. The designer gives it a comparison rule, a priority order for eligible requests and three jobs covering Y, Z and Y in turn. The [examiner](evidence/timed_comparison.py) sets the sampling times. Only the examiner sees those times and the covered answers.

The worker requests X and Z, then X and Y, then X and Z. The middle replies remove permission to use X directly for Y. On the last job X is zero and Z is one. Z supplies the remaining vote. Restoring permission on a copy after both replies brings back a contrary vote from X and leaves the forecast open (`null`). The worker's complete states match after each job in the two histories. Even perfect retention of these replies cannot settle whether X and Y differed simultaneously.

## Can the same reading have two effects?

In the first [assignment case](evidence/move_one_entry.json), look at the probe `present = [0, 1]` for X and Z. With Y zero stored beside X zero, either direct copying from X or a matching earlier row can keep the answer open. Removing both leaves one. The [investigator](evidence/move_one_entry.py) moves just that Y entry beside X one. The forecast becomes one. Restoring the entry restores the original result. The investigator chose an eligible order in the earlier jobs and changed the stored assignment on copies. These tests leave open how a recipient could discover which readings belong together.

## Where the second question went

Taking one reading can eliminate the earlier rows that gave the worker a reason to request another. In [428 selected histories](evidence/check_return.json) with the affected contact second, the two values differed on the board in 215. The worker completed 44 comparisons and encountered 38 differences. The selection gives no estimate of future error rates. Following a supplied rule for withdrawing a permission does not establish that the worker criticised its own practice.

## Repeat the checks

Run `python3 -ISB tools/replay.py second-question` from the repository root. The [separate calculation](evidence/check_return.py) reconstructs 2,072 decisions from 168 saved sessions and checks both follow-ups without importing the worker.

The [selected files](evidence/original/Selected-SHA256SUMS) from *Where did the second question go?* retain their original bytes. The list uses the older paths, with `prior/source` now at [original/source](evidence/original/source/). The public checker verifies these files and omits the two outside papers. The timing plan omits personal remarks. Its digest changed in the procedure and result. All experimental values are unchanged.
