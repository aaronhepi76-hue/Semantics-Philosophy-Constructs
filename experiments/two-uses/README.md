# Does an earlier signal still make a difference at both destinations?

30 December 2026 · [Report](../../reports/two-receipts/README.md) · [Two uses](../../papers/one-signal-two-uses.md) · [Many recipients](../../papers/what-the-recipients-retain.md) · [Checksums](SHA256SUMS)

From the repository root use Python 3.11 or later with assertions enabled.

```sh
python3 -ISB tools/replay.py two-uses
```

For a single comparison try `python3 -ISB experiments/two-uses/evidence/moving.py`. The replay makes twelve comparisons in a disposable directory. The only inputs to the calculations are the supplied formal contacts and the earlier records for the explicit reconciliation. No external libraries, accelerator or network are required.

## Sequence and scope

The [earlier study](../gaps/README.md) includes two receipts with a shared consequence. The new [question](../../agenda/two-receipts/question.md) at 3ac6667 and [priority](../../agenda/two-receipts/priority.md) at 8d9d998 require distinct later activities exercised on one changing arrangement. The [predictions](../../agenda/two-receipts/refutations.md) at 5c224c1 and [amendments](../../agenda/two-receipts/amendments.md) at 2497f61 came before the trials. The actual evidence at 5deb2a8 was under `experiments/two-receipts`. The present directory uses a distinct study name to keep its index separate from the earlier task of the same name.

The [field](evidence/field.py) is unchanged. Its state consists of last pulses and a symmetric table of connection strengths. A contact is high, low or intermediate. Each active group of g≥2 adds 1/(g−1) to every internal connection. [The examiner](evidence/bench.py) supplies the contacts, the names of sites, the opportunities and the alterations on copies. Inside each step the field uses the preceding pulses and strengths to decide its intermediate responses before making any change. No examiner's future calculation, decision criterion, tally, activity boundary or schedule comparison is supplied to the sites.

## Records

In the four-site records `both` means the signal reached A and B, `without` means no initial signal, `no-B` withholds its delivery at B and `drop-B` undoes the ensuing BC half in the coupled case after both responded. The simple case uses BS instead. A signed numerator is the input multiplied by the number of neighbours. Zero is quiet. The site C is the additional partner when present. Recipient names are matched by role across implementations.

| Record and program | Decisive comparison and result |
| --- | --- |
| [First and continued effects](evidence/four.json) · [program](evidence/four.py) | Nine histories on each of two fields. Two short orders and a sequence of 82 opportunities. Local withholding, low contact, separate and shared increases, complete activity slopes. |
| [All orders](evidence/order.json) · [program](evidence/order.py) | Two reads of each site and four reducing contacts for each. The field calculation groups equal states with identical remaining steps and counts the suffixes after a first failed prediction. A second calculation visits all 207,900 orders and checks each first failure. 88,074 preserve all ordinary responses with both reached. 11,288 preserve every comparison, another 27,232 all original delivery contrasts but fewer deletion contrasts. |
| [Moving one contact](evidence/moving.json) · [program](evidence/moving.py) | Initial use by both. Two, one or zero reductions before B, followed by 40 further paired activities. Withholding the earlier arrival, removing a half, removing all changes and replacing the pulse's increases by those of silence have different effects. Three early reductions give a temporary interruption. |
| [A consequence of silence](evidence/further.json) · [program](evidence/further.py) | Permute pairs, matching participation at the decisive read. Compare the extra A response and AC change, swapping one or more increases and fixing B's response in both directions. Then 20 paired activities. |
| [Any number of recipients](evidence/many.json) · [program](evidence/many.py) | Two through six recipients. All 124 subsets across sizes, on fresh and successive histories, including absent sender and 61 further cycles with unequal opportunities per size. Compare low contacts with local interception. Cue the sender differently and exchange two cycles through seven recipients. |
| [One fewer site](evidence/smaller.json) · [program](evidence/smaller.py) | Two through seven recipients. At immediate replacement, at least one pair of patterns has the same relative strengths. Allow one further responsive contact first and a fixed sequence distinguishes every subset. |
| [Unfinished use](evidence/defer.json) · [program](evidence/defer.py) | Direct pulses first, predicted counts second. Include 12,960,000 four-cycle histories on two recipients, retaining multiplicities of identical states. A difference with all totals equal occurs at three cycles if offered lists may differ. Check the 38th activity, one lost cue and one omitted increase. |
| [Who was active together](evidence/pairs.json) · [program](evidence/pairs.py) | Six orders, three states. Exchange any subset of the four differing strengths in each directed comparison of histories with distinct states. Of 384 such copies only the empty and complete choices in each comparison preserve every total. Resume with and without the extra AC increase. |
| [Independent four-site record](evidence/recipient_reference.json) · [program](evidence/recipient_reference.py) | Fractional connections indexed by pairs. Independent calculation of deliveries, moved contacts, later orders and controls. |
| [Independent delayed activity](evidence/postponed_reference.json) · [program](evidence/postponed_reference.py) | Two through five recipients. Includes permutations of offered lists, successive subsets, count boundary tests, mixed histories and omitted changes. |
| [Independent pairing](evidence/pairing_reference.json) · [program](evidence/pairing_reference.py) | Extra step on the smaller arrangement, six-site trials and substitutions. |
| [Cross-check](evidence/reconcile.json) · [program](evidence/reconcile.py) | Match roles and fractions across records. Compare selected common fields, including 12 preparations, 36 timing cases, 12 alterations, 24 orders, 30 controls and 12 temporary interruptions. Ordinary AAB versus BAA controls are matched by recipient and occurrence. The records cover different scopes. The check covers the shared predictions listed in the program. |

## What could have failed?

A prescribed pulse failing after a previously successful activity, an increase at the wrong site, a different sign on a tie, an unexpected discrepancy between orders or failure of a restoring intervention would contradict the specified reading. A loss of the first response with all relevant changes intact would also require revisiting the account. The timing and pairing comparisons test the simpler claim that a record of total participation already suffices.

The calculation found a **shorter** example with every total equal than the planned example if different calls are allowed. The resulting two lower bounds in the [paper](../../papers/what-the-recipients-retain.md#when-do-totals-stop-sufficing) are subsequent deductions. Checking the independent records required aligning nested positions and labels. Corresponding contacts and signed inputs were then checked explicitly. The first record at f4edb1a reported the input before blocking in three diagnostic entries in moving.json. The revised record uses the effective zero input and checks those entries, with the same pulses and resulting states. Reconciliation now includes the temporary loss cases. The proof also corrects an unnecessary “only if” attached to the interruption in the amendment. All finite checks are confined to their stated families. The proofs carry the unrestricted quantifiers.

Nothing here determines why the contacts were supplied in this order, identifies the right activity for Ada to protect, or establishes that an observed pulse is a judgement about a past event.
