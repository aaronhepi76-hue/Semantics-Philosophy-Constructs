# Two Adas given the very same readings

30 December 2026 · [Report](../../reports/two-adas/README.md) · [Question](../../agenda/two-adas.md) · [Predictions](../../agenda/two-adas-test.md) · [Separate delivery](../../agenda/two-adas-delivery.md)

## Start with one read

Open [the saved contacts](evidence/histories.json) at `comparisons → adjacent → modes → both`. The two entries give 100110 and 101010. In each, inspect the fifth and sixth entries of `steps`. After five the stores are 10 and 11. A is high in both. B's level reaches A on the next mark, a low. With the links then cut the `fresh` records show RL and LL. A fetched the right operand in the first history and the left in the second. Compare `apart`, `AtoB`, `BtoA`, `AA` and `BB`. None of those preparations separates the two histories at the final cut.

The first letter or digit in each pair is A's, the second B's. The letters in `fetched` are indexes actually accessed. Pulse digits are values, including 0 when no pulse occurs. In `incoming` the first digit is what A receives from B. A missing connection supplies 0. The two outside levels can vary independently. The principal histories use 0 on the left and 1 on the right.

The [first argument](../../papers/what-a-partner-can-preserve.md) defines the comparison for any number of recipients. The [second argument](../../papers/when-a-return-is-needed.md) sets out what a redesign could accomplish. The chronological order was question at 8c1e0d4, strengthened comparison at c9b2762, rules and predictions at d19d74d with amendments through 83f1db8, first records at 6e5e7a0, further proposal at fa7c48e with scope at 40a1fed, then separate delivery at b4675dc. The later deductions on gains and losses and on unequal starts are labelled in the papers. The third job arose from a candidate mechanism. It was described before execution, after working out the transitions.

## What the first recipients could do

[Receiver and wiring](evidence/receivers.py). Each has its private bit and a fixed table. The row number, starting at zero, reads the three binary digits **incoming partner, own state, current mark** in that order. The pulse operation reads an outside level by the old private bit before the update. Only the examiner gets row numbers and the record of operand access. The construction assumes contact boundaries and the old levels on the two wires.

| Procedure | Record | What could have gone wrong? |
| --- | --- | --- |
| [Read the laws from the history](evidence/examine.py) | [All three requirements](evidence/examine.json) | A wrong required read, dependence on fresh levels in the update or a change from reversing evaluation order with both old bits held. Includes deliberate violations using a newly written bit. |
| [Compare wiring and joining times](evidence/histories.py) | [The eight histories](evidence/histories.json) | Either isolated record, a single permanent direction or a pair of identical copies could already separate the named pasts. The change of starting time could leave the result invariant. |
| [Change a delivery or an operand](evidence/intervene.py) | [Uses and returns](evidence/intervene.json) | An apparently effective outward message could still matter through another path with the return fixed. A pulse could agree with a recomputation while ignoring A's switch. |
| [Search alternative tables](evidence/limits.py) | [Exact counts](evidence/limits.json) | One-way solutions, a second permitted one-row solution or a coding allowing either update to depend on a single old store would narrow the corresponding claims. |
| [Construct replacements](evidence/rivals.py) | [Positive controls and failures](evidence/rivals.json) | A simple delay or extra memory can suffice in some cases. An unobserved break in the position law can leave the recipient unchanged. |
| [Compare complete states and continuations](evidence/cuts.py) | [Earliest separations](evidence/cuts.json) | B may retain a difference after a cut without A being able to use it. Empty suffix means immediately. A null suffix means no continuation of that type separates the acts. |
| [Compare independent descriptions](evidence/crosscheck.py) | [Rules, short cases and altered delivery](evidence/crosscheck.json) | A handwritten table or description could disagree with the actual receiver. This check connects the independent calculations back to that receiver. |

All 1,023 mark strings up to length nine, including the empty one, were checked per job. Before a first position mark there are ten unrestricted final reads in this set. The examiner also followed all reachable pairs of reference condition and receiver state until no new pair occurred. There were 3, 6 and 4 respectively. The eight possible next outside triples at each were checked in both orders. Extending beyond a finite horizon requires the stated reference conditions to be preserved by the transitions. The papers give that argument.

For each job only one of 64 ordered pairs met the private reading requirement under the fixed absent response and one differing entry when the partner was high. Varying the permitted response or the task changes that question. None of the 4,096 one-way two-bit designs per direction met the whole private requirement in any of the three jobs. Four per direction met the first one with a joint reader. None met the other two that way. The examiner performed these searches. Neither receiver could inspect a rival.

## Separate progress through the earlier interpreter

[Compiled tables](evidence/programs.py) use [the unmodified interpreter](../one-machine/evidence/host.py). Its file digest appears in [the delivery record](evidence/delivery.json). It is the only earlier executable dependency. Each program has 80 rows on 30 control states. R0 and R1 are the two resting states. The other 28 are temporary. A contact uses four successful steps. The one tape cell stays blank. There can be two letters queued. Across each pair just one commit row differs. A literal pulse is issued by a row reading the full outside triple. The row tests establish the pulse function, without establishing a separate indexed read inside the interpreter.

[Delivery procedure](evidence/delivery.py) · [Complete record](evidence/delivery.json). Each individual program was checked on 64 combinations of old bit, partner bit, triple and local order. Every row was used. At drained cuts all eight fresh offers were tested with each delivery order and ordinary operation apart. For the first two histories of the first and third jobs, each of five ways of handling the outward letter was crossed with five treatments of the incoming return, in two local orders. For each target the string records the unaltered value followed by replacements before consumption. A restoration such as 101 is one letter changed twice. Null means no change.

The loss comparison is under `loss`. In each case the order of offers and attempted steps from contact six is fixed across reliable, lost and restored runs. Each `received` entry lists the contact at the recipient, contact at the sender and actual level. Only the examiner records the numbers. One extra expectation in the first run check was false. After 00111 we expected a different eighth B pulse once a wrong level had arrived on its seventh contact. With that particular previous B and mark, either level sets B high. The first wrong source, the first changed value and the first changed act are distinct in the record. B is still waiting at the end of both loss cases.

[All progress orders](evidence/schedules.py) · [Counts and completed states](evidence/schedules.json). For each named word at fixed outside levels, allow either recipient to advance whenever enabled and either next outside offer as soon as its recipient has committed the preceding one. Offers append letters. There are no intervening edits, losses or idle steps. Each finite path on a word of length n has 2n offers and 8n successful steps. Each node contains the two positions in the outside streams, both step counts, controls, full ordered queues and visible tape contents. Constant blank cells and fixed wiring are checked by the construction. The examiner checks each pulse, delivery and committed bit on the way. Equal nodes have the same available future. The number of ways of reaching a node is passed to each legal successor and added at merges. This represents all the paths without executing a separate copy of every path. The eight graphs together had 2,406 nodes and 3,868 edges. Each ended at a single drained state for its word. This covers only the specified scheduling rules. The argument for other lengths is in the [delivery proposal](../../agenda/two-adas-delivery.md).

## Reproduce the records

From the root of the research package, with Python 3.11 or newer and assertions enabled, run

```sh
python3 -ISB tools/replay.py two-adas
```

This works on temporary copies offline. It runs the nine procedures linked above and compares each output byte for byte with the matching JSON file. [Inventory](SHA256SUMS) · [All experiments](../README.md)
