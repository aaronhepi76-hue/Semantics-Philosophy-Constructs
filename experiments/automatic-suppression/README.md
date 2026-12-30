# When one activity changes the effect of another

30 December 2026 · [Report](../../reports/automatic-suppression/README.md) · [Proof about omissions](../../papers/when-a-lost-change-protects.md) · [Limits on positive arrivals](../../papers/when-two-signals-arrive.md) · [Previous field](../sharing-and-loss/README.md)

From the root, with Python 3.11 or newer and assertions enabled, run

```sh
python3 -ISB tools/replay.py automatic-suppression
```

This runs eleven checks on a temporary copy and compares each output with its corresponding JSON file. For a single calculation run `python3 -ISB experiments/automatic-suppression/evidence/loss_paths.py`. The checks use the standard library. No network, GPU or outside data are needed. See [checksums](SHA256SUMS).

## What was specified first?

The [question](../../agenda/automatic-suppression/question.md) at 7c1b962 follows the earlier five-site exercise. Predictions for [transmission at j](../../agenda/automatic-suppression/destination.md) and [conditional replacement](../../agenda/automatic-suppression/replacement.md) at 1cd2ae6 precede [corrections to the initial count](../../agenda/automatic-suppression/correction.md) at e98c83d and [additional interventions](../../agenda/automatic-suppression/second-loss.md) at 9de702f. The latter file includes the new two-loss comparison from 0a104ab and 52b4f9b, and the correction of one failed entry during trial. The [addition limit](../../agenda/automatic-suppression/separate.md), [indication of context](../../agenda/automatic-suppression/context.md) and [crossed contributions](../../agenda/automatic-suppression/crossed.md) were proposed before the joint uses were run. The [longer comparison](../../agenda/automatic-suppression/reconcile.md) follows the discovery of returning responses in a control. See [errors and limits](../../reports/automatic-suppression/limits.md).

## Which results support which claims?

| Comparison | Program and saved record | What to inspect |
| --- | --- | --- |
| 27 pictures through both recipients | [destination](evidence/destination.py) · [results](evidence/destination.json) | Changes at block boundaries and the stronger condition during the next block. H fails on 12 and 24 in B at t=3. |
| Independent ordinary calculation | [destination_reference](evidence/destination_reference.py) · [results](evidence/destination_reference.json) | Intervals of passage and two dependencies by k, late return of seven positives with 1349. A plus extends through the checked end only. |
| Change a pulse or a change at a particular occasion | [perturb](evidence/perturb.py) · [results](evidence/perturb.json) | Separate the 12 picture change from the sender change. On 13 distinguish removing the increase before or after W. |
| Second calculation of selected disruptions | [omission_reference](evidence/omission_reference.py) · [results](evidence/omission_reference.json) | Sender, immediate transfer and the last increase after intact and after forced prefixes. |
| All three omission choices in eight successive blocks | [loss_paths](evidence/loss_paths.py) · [results](evidence/loss_paths.json) | Multiplicities, protection, intervention on the substitute, temporary transfer, and gaps on 37 and 67. |
| Is opening a route otherwise visible? | [context](evidence/context.py) · [results](evidence/context.json) · [independent calculation](evidence/context_reference.py) · [results](evidence/context_reference.json) | Compare the five and thirteen sites. Use the singles in the actual field after one joint use. The two implementations use different amounts of all-low padding in the large case. The clear leaves the same loads and empty pulse set. |
| Two sites change roles | [crossed](evidence/crossed.py) · [results](evidence/crossed.json) · [independent calculation](evidence/crossed_reference.py) · [results](evidence/crossed_reference.json) | Distinguish removal at admission, withholding an earlier change, and intercepting a final arrival. Check the sign conditions for indefinite repetition. |
| Reconcile the measurements | [reconcile](evidence/reconcile.py) · [results](evidence/reconcile.json) | This check reads the saved records. It matches the common boundary summaries and selected identical quantities. The other ten calculations are rerun separately. |
| Onset and later persistence | [onset](evidence/onset.py) · [results](evidence/onset.json) | Follow-up at 56e98e7. A single admission needs both sites. Fresh responses can change before the first ordinary final read. |

Both ordinary and changed continuations use exact arithmetic. The primary programs use [field](evidence/field.py) and [bench](evidence/bench.py), identical to the previous study, plus [study](evidence/study.py) with a final blank line removed. The [picture sequences](evidence/paths.py) and [site names and preparations](evidence/named.py) are examiner operations. The other implementations reconstruct their own state. They share the specifications. They are independent calculations of common quantities, not independent discoveries of the theory.

## Reading the quantities

* Picture numbers name two positions, in row order from 1 to 9. `o` is a letter. `j` and `h` are sites. A, B, C begin with 12, 15, 13 in that order. The compact field is synchronous. An intermediate opportunity reads the preceding active set. A change takes effect after that decision.
* k counts the original K exercises. t counts blocks under the comparison schedule. Each boundary and intermediate picture check starts on a separate copy. The first presentation replaces all pulses and only sites 2, o, 4, j can have intermediate contacts. Thus equal rows at those sites with the same contact schedule permit exact reuse of a probe calculation. The extended scan has 32,998 distinct sets of the four relevant rows, 890,946 ordinary picture uses and 3,563,784 further receiver copies. The 77,882 reuses are recorded separately.
* The independent ordinary scan covers 345,060 pictures. Reconciliation compares the corresponding aggregate criteria at 4,260 choices of schedule, k and t, each across all three preparations. It does not compare every picture record individually. Later intervals are finite unless there is a separate proof. Signed quantities carry their scale. A zero gives silence.
* In the eight-block enumeration we retain the entire physical state and first intervention as the key, and count histories reaching it. Requests made while the site was already quiet remain in the history count. The 6,561 histories per k have 17, 9 and 9 final physical states for k=0,1,2. No sampling distribution is implied.
* The five-site crossing checks after the first final read include every intermediate position through forty blocks on each joint history. There are 1,036 such sets of four probes per history. The separate computation includes the earlier positions and uses 24 blocks, 2,500 probes per history. Its sign test certifies the stated continuation and no unrestricted switching claim.

## Credit

The contact schedules, roles, interventions and analysis were provided from outside. The field produced pulses and joint increases before the tests on its copies. Terms such as protection or lost use refer to compared consequences. No site estimated an error or set itself the task of preserving a relation. The [question of an exact replacement](../../agenda/automatic-suppression/memory-question.md) is separate from what the field actually stores.
