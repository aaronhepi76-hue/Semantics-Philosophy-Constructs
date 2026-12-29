# Which part could have seen a change in transmission?

29 December 2026 · [Question and decision](../agenda/inside-the-same-movement.md) · [Check the rows](../tools/reading_routes.py) · [Synthesis](../reports/what-can-ada-perceive/README.md)

A device can calculate one entry and subsequently use another. Did a different entry arrive from the one sent? Even the machine's own earlier calculation and the movement together can be insufficient to answer that question.

This is a new reading of records we have already seen. The four cases are selected for comparison after the fact. The alterations were made by the examiner. The receiver had no list of these four alternatives. The following names for the stages belong to the analysis.

## Where the four histories become indistinguishable

From [the seven-position record](../experiments/private-inlets/evidence/movement.json), read the histories in this order.

| Saved case | Actual partner | Fourth digit | Calculated | Offered to selection | Sent | Received and used |
| --- | --- | --- | --- | --- | --- | --- |
| second | 7 | 1 | 7 | 7 | 7 | 7 |
| two_returns | 4 | 2 | 7 | 7 | 7 | 7 |
| selection | 4 | 2 | 4 | 7 | 7 | 7 |
| sealed | 4 | 2 | 4 | 4 | 4 | 7 |

The actual partner is a fact about the physical samples as recorded by the examiner. The fourth digit is one input to the arithmetic procedure. The calculation produces a set with one member in each of these cases. The next column is the set that actually arrives at the operation which prepares a reference.

Read down the table two rows at a time.

1. On the ordinary second history the seventh reading belongs with the word. On the first history two substituted arithmetic returns produce exactly the same sequence of results. The calculation then gives 7 for a word that came with the fourth reading. The digits and terms differ. All later entry values match.
2. In the next row the original calculation remains 4. The arriving set is changed to contain 7. Comparing what was sent to the rail with what it used cannot reveal this earlier change.
3. In the last row 4 survives to the point of sending. The delivered reference becomes 7. **The last two rows differ only in the set offered and the packet sent** in the saved record. Even a subsequent reader given the calculated entry, both movements and the true partner would still lack this distinction.

The rail begins afresh from a list of positions, a direction, an amount and one reference. Every row gives it the identical list 3, 8, 6, 12, 11, 15, 18 and the same three further values +1, 10 and 7. Both whole release records match, including the internal reads and paths, giving 28 then 18.

The decisive step is in [the examiner](../experiments/private-inlets/evidence/movement.py). The last replacement happens **before** the [rail is made](../experiments/private-inlets/evidence/recipient.py). The rail never first held 4 and then lost it. Its initial state is a fixed function of the delivered packet. The [transition rules](../experiments/private-inlets/evidence/wider.py) are identical. By induction its entire state and effects remain the same under the same future operations and deliveries. This conclusion has no time limit within those provisions. It gives no restriction on what a retained sender or a new contact could supply.

## Being present during a change

Compare `position` with `stored` in the same record. Both use entry 4 with coordinate 11. Both move to 21 and back to 11. In the first case the incoming coordinate at installation was already 11. In the second it was 12. A write then supplied 11.

Only on the second path did slot 4 have 12 in its cell while receiving 11. Its rule had both available. The [interpreter](../experiments/one-machine/evidence/host.py) used the existing symbol and the arriving letter to find a row. Every applicable write of 11 leaves 11, with the same control state and no emission. There is no retained report of the difference. The successful lookup alone does not show the slot computed “changed”.

The fourth and fifth slots now both have 11. By inspection, either reference would give the same movements. The selected slot would change. The current position, which slot was read, and whether a change was registered are different matters.

## An earlier case makes the local restriction stronger

The [two-position rail](../experiments/incomplete-inlets/evidence/acts.json), under `interventions`, has positions 10 and 20, adds seven on the outward movement and starts with entry 2. Its program agrees with the seven-position rail after widening the range of totals. The table gives the outward command to the motor and the subsequent return coordinate.

| Case | Issued | Reached motor | Return |
| --- | --- | --- | --- |
| unchanged | 27 | 27 | 20 |
| restore | 27 | 27 | 20 |
| exchange | 17 | 17 | 10 |
| reroute | 27 | 17 | 20 |

In `restore` the reference was changed to 1 and back to 2 before the first release. No difference between the ends of the outward delivery survives. The intervening change did occur. The whole recorded releases agree with `unchanged`.

In `reroute` the issued 27 becomes 17 before the motor takes it. Up to completion of the outward movement, **no single installed part can settle whether this happened**, even if it were allowed to remember every ordinary step of its own.

* Every part except the motor can have that same local history in `unchanged`. In that history the command arrived intact.
* The motor has the very same local history in `exchange`. In that history too the command arrived intact.

This counts what each part actually takes, produces and stores. It excludes access to the examiner's writes to a pending queue, elapsed outside time and other parts' states. The ordinary motor can distinguish the last two rows on the return. If an ordinary change of reference back to 2 is permitted between releases in `exchange`, the return to 20 follows as well. This last case is a deduction from the tables. Neither comparison shows that the information was absent **in combination**. The two ends of the transmission are enough for an unrestricted joint reader.

## How many earlier contacts are needed?

For this calculation only, promise a later reader that the case is one of the first four. Restrict its possible additional contacts to the fourth digit, the calculated entry and the sent entry, each available separately at its own stage. Exclude the true partner and the examiner's intervention. How much must cross to distinguish the four rows?

* If the places to read are fixed, all three are necessary to identify the row. Consecutive rows differ at exactly one of these places. Omitting any one merges its two neighbours. All three suffice.
* If those places remain accessible for later inspection, two readings suffice. Inspect the calculated entry first. If 7, read the fourth digit. If 4, read what was sent. One binary reading cannot separate four cases.
* With a single forward passage, the reader can inspect each contact as it happens and finish with just four possible records. Use the number of leading entries matching the last row, stopping when the match first fails. Those numbers are 0, 1, 2 and 3. A three-stage procedure can equivalently set a counter to zero and add one for digit 2, one for calculated entry 4 and one for sent entry 4. Four final records are necessary if there is no later access. That count excludes the control of the procedure.

For the narrower issue of a **mismatch on the last transmission** the sent entry alone suffices under this promise. All four rows use 7, and only the last sent 4. To detect use of the wrong physical partner on this list the fourth digit alone suffices. Neither is a general detector. These distinctions illustrate why the task matters.

The middle solution calls for access in a different order. In the worst case the last solution requires visits to every stage even though the final distinction takes only two bits. These are constructions on paper, with an externally given list of cases. Their interpretation does not transfer to other faults. The fourth digit need never reliably identify an external source outside that list.

The counting argument extends to a row of m fixed binary contacts, with possibilities consisting of any number of leading ones followed by zeros. For all m+1 patterns, every fixed subset that separates them contains all m contacts, by comparing neighbouring patterns. Access to persistent contacts in any order permits repeatedly halving the remaining interval of possible lengths by reading the middle boundary. This takes at most the smallest k with 2ᵏ ≥ m+1 readings. No binary decision procedure with fewer readings can have enough different endings. A left-to-right counter needs m+1 possible final values. These are familiar counting and binary search arguments. The application is to distinguish opportunities to sense, access to earlier contacts, and what ultimately has to remain.

## Consequence for the next layer

The actual machine has no such reader. A proposal to let a later part compare the two ends has to specify how the earlier end survives and how the two values come to concern one delivery. With overlapping transfers, giving the part pre-paired ends would supply that correspondence. Even with the correspondence, the equality of two entries cannot say whether either followed the external source correctly. That further claim needs a different route.

The [check](../tools/reading_routes.py) reads the two saved records, compares the relevant histories and examines the small counting example. It does not rerun the machines or implement a monitor inside Ada.
