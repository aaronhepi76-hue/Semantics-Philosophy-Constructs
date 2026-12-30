# Which earlier receipts still matter?

[Question](../../agenda/receipt-history/question.md) · [Scope](../../agenda/receipt-history/scope.md) · [Planned checks](../../agenda/receipt-history/checks.md) · [Report](../../reports/receipt-history/README.md)

A receives on cycles 1 and 2 in one history and on 2 and 3 in another. Offer A one activity on cycle 2. B stays idle. Both histories end in the same field state. Withhold A's cycle 2 receipt on both copies. In the first, the activity uses what remains from cycle 1. In the second, it fails and the cycle 3 receipt remains. Without new receipts the next opportunity at A gives silence and a response respectively. See the second entry of `separations` in the [contact record](evidence/literal.json).

## What the examiner gets

After *k* [positive complete cycles](../../papers/what-the-recipients-retain.md#sufficiency-with-continued-use), the examiner names up to *p* earlier deliveries to withhold. Keep all other contacts fixed. At each recipient start at zero and update the count by `r ← max(0, r + u − a)` for receipt bit *u* and *a* opportunities. A further cycle without receipts and with *k* opportunities per site reveals every remaining count. The [count argument](../../papers/what-the-recipients-retain.md#size-of-an-exact-description) extends equality of counts to equality of labelled pulses on every future of complete cycles.

Prepare the summary before the request. [Arbitrary positions](../../agenda/receipt-history/omissions.md) include absent deliveries, where withholding changes nothing. Under the [promise of actual receipts](../../agenda/receipt-history/different-grants.md), only requests legal on both histories can separate them. Distinguish a summary used alone, one updated with the [current table](../../agenda/receipt-history/current-table.md) available throughout, and one decoded with the [terminal table](../../agenda/receipt-history/late-table.md) first supplied at the end. Only the investigator names positions, makes copies and compares outcomes.

## Replay

From the repository root use Python 3.11 or later with assertions enabled.

```sh
python3 -ISB tools/replay.py receipt-history
```

The [runner](../../tools/replay.py) prints `Passed  receipt-history` if all five programs on a temporary copy reproduce their JSON byte for byte. A failed assertion or changed record stops the run.

## What each comparison tests

**One varying recipient** · [Program](evidence/single.py) · [Record](evidence/single.json)

For *k* from 0 through 5, exhaust receipt strings, 0 through *k* opportunities per cycle and budgets 0 through *k*. The 259,385 histories give 28,359,725 arbitrary and 8,379,137 promised queries, counting repeats across budgets. At each position take the minimum count from there through the end. Compare replay from zero with summaries tracking the count and the first rises of this minimum. Arbitrary omissions also require the receipts after the last zero when the budget is positive. One wrong legal answer defeats sufficiency. The size checks include histories with every receipt present.

**Two recipients** · [Program](evidence/joint.py) · [Record](evidence/joint.json)

Cross the local histories independently for *k* from 0 through 3 with the same opportunity limits. Compare budgets from zero to twice *k*, both in total and per site. At *k* = 3 and *p* = 1 the 7 and 16 requests give the same distinctions. Check which effective receipt positions can coexist at each table. Group histories so no common legal request separates members of a group. At three cycles with two joint receipts and one count left at each site, `joint_twice` gives seven mutually conflicting cases and seven groups covering twelve partial answer patterns. A conflict within a group would defeat that assignment of labels.

**Ordinary contacts** · [Plan](../../agenda/receipt-history/literal.md) · [Program](evidence/literal.py) · [Record](evidence/literal.json)

Run the same 263,457 histories with A's opportunities before B's. Reusing altered histories covers 16,798,017 history and omission pairs. Low contacts must agree with local interception. Responses within an activity must agree. Compare the resulting sets of tables, receipt positions and omission answers with `joint.py`. As a further check, keep every schedule distinct and compare the table, actual per-cycle successes and both lists of omission answers on each individual history. At *k* = 3 there are 125 tables and 729 combinations across them. Eight further pairs first differ on one through four common actual omissions. In the four pairs with fixed opportunities, one arbitrary position always suffices.

**Simultaneous receipts** · [Pairings](../../agenda/receipt-history/pairings.md) · [Four and five recipients](../../agenda/receipt-history/five.md) · [Program](evidence/multisets.py) · [Record](evidence/multisets.json)

Compare sums *G* of pair increases from receipts alone. The 459,459 multisets include empty groups and span lengths 0–6 for two and three recipients and 0–5 for four and five. Fractional addition checks each group's integer encoding and each collision. The sole collision occurs at three recipients and length six. An earlier one would defeat the proposed minimum. The contact program checks this example at three through five recipients and a four-cycle example at six. One opportunity per site per cycle gives equal states within each pair. Offering only site 3 one early activity in the six-recipient example leaves one versus two there despite equal *G*.

**Steps in the recorder proof** · [Argument](../../agenda/receipt-history/many-records.md) · [Plan](../../agenda/receipt-history/steps.md) · [Program](evidence/steps.py) · [Record](evidence/steps.json)

Cross increases, holds and decreases over three steps at two sites. Each construction has 729 intact histories. In each of the first construction's three cycles every site receives and gets zero, one or two opportunities. The second construction fixes one twelve-cycle schedule with at most one recipient per cycle. Omitting zero through two selected actual receipts gives 16,038 and 8,505 cases respectively. Check intact states at equal counts, also fixing receipt totals in the second construction. Read altered counts from pulses. Another 24 pairs at two and three sites with budgets one and two require equal intact states and different altered answers.

The three arithmetic programs calculate separately. The contact check collects the pulse results before calling `joint.py` for the comparison. The two contact programs share [field.py](evidence/field.py) and [bench.py](evidence/bench.py), identical to the [earlier study's copies](../two-uses/README.md). The step tests reuse `literal.py`. The [growth estimates](../../agenda/receipt-history/size-with-table.md) and lower bounds for arbitrary recorders rest on the hand arguments.
