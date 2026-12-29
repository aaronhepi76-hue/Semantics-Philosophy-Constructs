# What did Ada actually pass on?

29 December 2026 · [Question](../../agenda/act-on-the-result.md) · [Predictions](../../agenda/act-on-the-result-test.md) · [Run it](../../experiments/operand/README.md)

Imagine the first two entries are alike. Ada reaches left. If they had differed, she would have reached right. Has she already made a comparison and passed on its result?

There are three possibilities worth separating.

1. A later part has both old entries. It can make the comparison itself.
2. A later part has a result that can be applied without either old entry.
3. The result is available in a **relation** between two things the later part has received. Neither gives it the result by itself.

The third case has a further complication. Two mechanisms can leave identical records on every input. One has already produced the answer as a separate signal. The other has done no such thing.

## Two preparations indistinguishable at the point of use

Give Ada a pair of old entries x and y and a variable reference r. Each is either 0 or 1. In the following calculation a difference gives 1 and an agreement gives 0. Comparing with 0 leaves a bit as it was. Comparing with 1 reverses it.

* In the first arrangement one part compares x with y and passes its result to another. The other part compares that result with r.
* In the second arrangement one part compares r with x and passes its result on. The other compares **that** result with y.

In each case keep r and the last bit produced. The stored entries agree just when x and y agreed. This follows because the last bit is 1 exactly when there were an odd number of ones among r, x and y. It follows in both orders. At fixed x,y and varying r there are two possible complete forms. For agreement they are 00 and 11. For difference they are 01 and 10. An individual entry tells the later part nothing decisive on its own.

Here is a way to see the difference between the arrangements. Take x = 0, y = 0 and r = 1.

| Operation | Old pair compared first | Reference compared first |
| --- | --- | --- |
| Earlier bit passed between parts | 0 | 1 |
| Ordinary stored pair | 11 | 11 |
| Replace just that earlier delivery with 0 | 11 | 10 |
| Does the later operation obtain agreement after replacement? | Yes | No |

In each case the sender remains intact. We replace the bit in the next part's inbox before consumption. We have to set it to the **same value** in the two arrangements. Just reversing it in both reverses the results in both.

Before the replacement, every test confined to the stored entries and the identical later operation has the same outcome. This includes changing one or both entries **after** storage. A test there can establish that the later part uses the relation. It cannot settle how the relation came about.

In the second arrangement there was a contact with x and a contact with y. They went to different operations. No separate message giving the difference of x and y was formed during this preparation. The observer can deduce it from several jointly accessible values before the recipient reads it. The observer's calculation is an additional operation.

## A comparison has an actual consequence

There are two old pairs. Only after both have been prepared do we specify which one will direct a detector. A separate contact enables or masks the change. When enabled a difference directs right. Otherwise the detector goes left. Its final reading is whatever is at that site.

We put five arrangements on the same [interpreter](../../experiments/one-machine/evidence/host.py). Each is automatic. Here is one ordinary run with old pairs 00 and 10, a reference of 1 for the first and 0 for the second where needed, and the second pair selected.

| What was kept for pair two | What the later part read, in order | How the answer reached the gate |
| --- | --- | --- |
| The difference bit 1 | 1 | Directly |
| Both old bits 10 | 1, 0 | Compared upon reading |
| First bit, second bit, inverse of second, 101 | 1, 1 | First read selected the inverse |
| The pair 01, after first comparing the originals | 0, 1 | Compared upon reading |
| The pair 01, after first comparing with the reference | 0, 1 | Compared upon reading |

All five directed right with the gate enabled. The final contents in this example were 0 at both sites. The last reading could not show which site was exposed.

There are two ways something important can disappear from the final record. Change which preparation is used and the delivered bit can stay put. Or change the delivered bit itself while the gate masks its effect, and the selected site can stay put. In 1,024 matched replacements between the parts of the two reference preparations, the later bits differed 256 times. The sites differed in 128. In the other 128 the gate was closed. These figures count fully specified cases, with no frequency assumption.

## Where the first arrangement gets its power

To get a single stored answer, one might assume it is enough to have parts which require two entries to be equal, or require them to differ. In fact we can grant **every** restriction on one or two binary entries, as many extra binary places as desired, and any pattern of shared wires. Under the stated rules for putting them together this is still insufficient.

The [general result](../../papers/what-a-pair-can-carry.md) is stronger. If every input combination is possible, every allowed record must work, and the later reader has no further access, every input capable of changing its answer must be copied into the record, possibly inverted. This applies to arbitrary numbers of inputs and independent later selections. There is even a simultaneous way of filling every position that is not a fixed copy or inversion with constants. A reader cannot count on those positions to avoid reading the originals.

Give the single answer machine two places that can each be idle, low or high. One is active for first input 0 and the other for 1. The active one takes the second input. The first passes it unchanged, the second requires its inverse. These joint restrictions suffice. An actual directed version needs rules to activate, receive, pass on, combine and save the result. We supplied them. An explicit state for idle is different from simply receiving nothing.

In the address arrangement, measuring just the last line to the gate would also suggest one reading. We interrupted that line with either bit. The one-bit and address arrangements behaved alike even then. To reach that line the latter had already read the first bit in order to determine which other entry to read. Reversing just the stored inverse had an effect on the answer exactly when that address was chosen.

## How far can we take this?

A [general construction test](../../papers/making-a-relation-available.md) separates insisting on a relation, providing a particular letter for it and carrying it across several positions. It also gives a part which can answer every actual input without being able to compare its own possible responses. Giving it one particular input it can set for itself removes that limitation.

The ability to set a value can help. It need not be an epistemological act. A fixed procedure can make the contact. Neither a reason for selecting that contact nor an explanation of the resulting pattern has been attributed to Ada.

**The designer** supplied the pairings, reference sources, local operations, addressing, gate and sequence of access. **The machines** made particular transfers and retained different arrangements. Once the examiner had isolated the stores, the machines read only the selected path. **The investigator** supplied the comparisons across possible runs and identified the histories the final readings cannot distinguish. There is no inference from a relation in an investigator's description to a component which made or named it.
