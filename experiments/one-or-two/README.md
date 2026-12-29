# Can the parts still work when the whole fails?

29 December 2026 · [Read the answer](../../reports/one-or-two/README.md) · [Earlier question](../../reports/one-or-two/question.md) · [Predictions and changes](../../agenda/one-or-two.md) · [Results](../../reports/one-or-two/results.md) · [Experiments](../README.md)

## A case to inspect first

Open [uses.json](evidence/uses.json) at **installed**. Follow the moves labelled carry from beginning 1 into both destinations. The mark from Y2 reaches X1 by way of N. Before the block, test 2 uses 1 and 3 at the second destination. Afterwards that test uses 3. The first test still uses 1. Under **isolated** the read is opened on an untouched copy with all incoming gates disconnected. The old amount comes back.

Compare **joint**. There the two local uses can look exactly alike in two histories. Only a further operation using both at once distinguishes them. See **fresh_cuts** before interpreting what it took to block the use.

## Replay

From the repository root use Python 3.11 or later with assertions enabled.

```sh
python3 -ISB tools/replay.py one-or-two
```

The last line should read `Passed  one-or-two`. The replay compares all nine outputs byte for byte in a disposable directory. It needs only local files and the Python standard library. The old [numerical contrast](../continuity/evidence/receiving.py) and [earlier relay](../unpaired-pulses/evidence/relay.py) are copied as inputs. Their [identities](evidence/inputs.sha256) are checked by [circuit.py](evidence/circuit.py). The programmes do not import investigator histories into the working receiver.

| What the investigator checked | Procedure and evidence |
| --- | --- |
| Rise orders and the moments of release and passage. Optional extra arrows require their two actions to fit between their endpoint rises. | [orders.py](evidence/orders.py) · [orders.json](evidence/orders.json) |
| Which stretches survive, how many different patterns arise, what else can be used jointly and what can still be exposed by later input. | [patterns.py](evidence/patterns.py) · [patterns.json](evidence/patterns.json) |
| An independent alternative recalculating each permission from the available reports at the read. | [reconstruct.py](evidence/reconstruct.py) · [reconstruct.json](evidence/reconstruct.json) |
| What the local signals and amounts actually did under the proposed interventions. Registration replacements are examiner edits. | [circuit.py](evidence/circuit.py) · [uses.py](evidence/uses.py) · [uses.json](evidence/uses.json) |
| Alternative later contact pairs, missing data, the extra consumer and removal of access at the sample. | [checked.py](evidence/checked.py) · [checked.json](evidence/checked.json) |
| Every receipt order under two transfer schedules, followed by the full analysis of individual transfers and receipts for the specified seven inputs. | [timing.py](evidence/timing.py) · [timing.json](evidence/timing.json) |
| The local preparations and late reconstruction on all consistent small backgrounds with their primary reports. | [wide.py](evidence/wide.py) · [wide.json](evidence/wide.json) |
| Two copies, direct reads after access changes, an alternative using ordinary marks, and when a gate still matters. | [repairs.py](evidence/repairs.py) · [repairs.json](evidence/repairs.json) |
| A later selection over retained relations, a false shortcut, a three-way failure and changes to the relations as reports arrive. | [table.py](evidence/table.py) · [table.json](evidence/table.json) |

The last programme gives a separate reader the rows of one [table](../../reports/one-or-two/retaining.md) and a subset of connection numbers. For example, a row of 12 means columns 3 and 4 are marked, since 12 = 4 + 8 and column 1 has weight 1. The independent check in reconstruct.py sees all reports. The two procedures have different inputs.

## Reading the records

Each directed inlet is a pair of site labels. X1 is the first entrance, Y1 its proposed exit. L and R are the outer sites. A direction in a report identifies the affected inlet. It gives no direct instruction to use two reports together. The index of a beginning starts at 1. In a cell (a,h), a identifies the internal track. At h = a − 2 the track holds the source amount. At a − 1 it holds the pre-connection tap. At h ≥ a it holds a copy at comparison h.

The three separate receivers are called share, close and pulse. They test whether the reports still permit, respectively, a shared change, closing the entrance by the time the exit opens, or the succession of particular passages. An open track does not distinguish a forced requirement from a merely possible one. A sample at 2 compares 2 to the mean of the admitted earlier amounts. Empty means no operands. The paired consumer has its own access. Under **old_and_new** the older comparator also distinguishes waiting for an amount from inhibition by both amounts. None of these names attributes a reason to Ada.

The [proof](../../reports/one-or-two/stretches.md) and the enumerations have different scopes. The [earlier construction](../../reports/before-a-row/README.md) had no corresponding way to prevent just one use of an occupied end store. No trial supplies evidence of an acquired policy, a settled judgement about a physical individual or an explanation invented by the receiver.
