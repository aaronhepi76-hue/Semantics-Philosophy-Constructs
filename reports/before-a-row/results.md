# Which observations could have defeated the explanation?

29 December 2026 · [Start](README.md) · [Replay and records](../../experiments/unpaired-pulses/README.md)

The plan, first argument and failure conditions are at 957637f. The proposed controls and distance bound were revised at 22a7b5b before building or running this study. Parts of the explanation use established facts about order, reachability and disjoint paths. The contribution here is to derive and separate the consequences for this problem. I make no claim of mathematical priority.

## 1. Could both reports be true with the opposite outside order?

[Physical records](../../experiments/unpaired-pulses/evidence/outside.json) · [Method](../../experiments/unpaired-pulses/evidence/outside.py)

First fix ordinary switches. For a chain of three we tried every ordering of nine distinct events. These are three rises, a release, passage and receipt for each of two pulses. A release looks at the source, a passage looks at the destination, and a report requires a passed pulse. No comparison of the two end rises is used to admit an event. These tests exclude ties and use one pulse per wire. They do not count unobserved moves or possible real-valued times.

| Reports on the two wires | Event orders tried | All local conditions hold | Receipts opposite to passages | Possible first end |
| --- | ---: | ---: | ---: | --- |
| L to M, M to R | 362,880 | 12 | 3 | L |
| L to M, R to M | 362,880 | 180 | 60 | Either |
| M to L, M to R | 362,880 | 280 | 96 | Either |
| M to L, R to M | 362,880 | 12 | 3 | R |

For example, let L rise, send a pulse and get it through M. M then rises, sends a pulse and gets it through R. R rises. Deliver the second report and only then the first. The order of receipt alone favours neither outside interpretation. The counts have no probabilistic meaning.

We then admitted four physical histories with this same sequence at the receiver.

> Left strength 1, Right strength 3, gate from Left to Middle, gate from Middle to Right, test 2.

In the ordinary history L rose before R. In the other three, R rose before L. We allowed one reset at M, substituted different middle switches on the two wires, or let a passage from M to L activate the inlet for L to M. These changes to the grants are separate. Delays alone in the ordinary model cannot do this. The [relay received the four actual records](../../experiments/unpaired-pulses/evidence/sweep.json) without their outside labels. With propagation allowed, its full state and comparison agreed. This concerns the available records. A later contact capable of distinguishing the switches, for instance, would change the problem.

## 2. Did an amount get there before the sample?

[Comparison records](../../experiments/unpaired-pulses/evidence/compare.json) · [Local relay](../../experiments/unpaired-pulses/evidence/relay.py) · [Inspection](../../experiments/unpaired-pulses/evidence/compare.py)

We allowed either level and either gate to arrive next on the line. After each step any enabled transfer was also eligible to go next. Each of the four orientations has its own initial empty case. There are 200 complete orders of these operations and 684 prefixes, counting a prefix once within its orientation even if several completions share it. These are internal schedules and deliveries. The 484 legal outside event orders above count different events.

At each prefix, test with 2 without changing the stores. The strength relay and the procedure passing only permission agreed at all 684. Both agreed with fresh reconstruction in all 380 prefixes with no transfer pending. At 156 prefixes the reconstruction could already use a strength which the relay could not yet use. Other unfinished transfers need make no difference to this sample.

| Specific change on L to M to R | Amount relay | Fresh reconstruction from open gates |
| --- | --- | --- |
| Both gates open, stop the last transfer just before first test | Neither amount there | 1 |
| Same deliveries, let the last transfer occur before first test | 1 | 1 |
| Force the first gate closed before anything crosses it | Neither | Neither |
| Same closure after the strength reaches the end | 1 remains | Neither |
| Restore the interrupted route and let the amount through | 1 | 1 |

The two first tests start from separate copies. On the delayed copy a further test after transfer uses 1 too. Holding out the occupied comparator input itself prevented the comparison. Restoring it restored use. A rival retaining a second uncut log need not fail after the cut. The procedure sensitive only at opening worked when the first transfer preceded the next opening. It missed the use both with reverse openings and with forward openings when that transfer was delayed.

The [intermediate substitutions](receiver.md#added-before-testing-a-relay-that-carries-no-amount) separated carriage from fetching. With 1 installed, changing the occupied amount at M to 3 gave 3 at the end of the amount relay. Changing just the isolated original to 3 left 1 at that end. The permission relay has no numerical field at Middle. It transmitted the occupied signal in both preparations, fetching 1 and 3 respectively. The preparation with the original restored returned to 1. This is a comparison of specified circuits, including different access to a source. The within-circuit edits at Middle and at the source have different targets. No substitution at a nonexistent field is claimed.

The old numerical comparison really was called with one earlier contribution, total 1 or 3. An outside observer recorded its arguments and return. We also isolated a single local use on either occupied line. For each test level from 1 to 3, setting the input amount to 1 versus 3 changed the ordinary registration. Imposing each possible sign at the report assignment left the input alone, all 36 reverse settings. This is the direction for these elementary assignments on this scope only. The reverse edit replaces the numeric reporting operation. It is not a subsequent action by a learner.

## 3. What if the comparison only depends on two special inlets?

[Six-switch cases](../../experiments/unpaired-pulses/evidence/sweep.json) · [Procedure](../../experiments/unpaired-pulses/evidence/sweep.py)

On the six reporting wires we tried all 64 arrangements. The order of outside rises admitted 62. Of those, 13 forced L before R, 13 R before L, and 36 allowed either. Exactly two unordered pairs of opposite forced records agreed on every wire touching an end.

For each of the [four hand cases](receiver.md#a-comparison-that-can-go-either-way), we tried all 40,320 permutations of six gate arrivals and two levels. Here the examiner allowed every enabled transfer to complete after each delivery. The test arrived after these eight deliveries. No code told the relay that eight deliveries were expected. The first three cases gave above, below and no comparison respectively. In the fourth, deliberately injecting an impossible circuit, both arrivals reached the comparator and inhibited it. These permutations are **not** an enumeration of all internal interleavings on six switches. The earlier induction covers the settled effect. The three-switch test also examines unsettled states.

A second ordinary sample of 3 compared with 1 or 3 gives above or equal respectively. We tried both settings of each level independently, including equal levels. The line used can change with the numerical sign unchanged. The full return still identifies the line. Reading only the two middle directions would fit the four hand cases but disagrees with the full outcome including inhibition on 39 of the 62 legal orientations. In particular, reverse just the outer B to R wire in the upper case. There is now no route. The two-inlet shortcut would still deliver 1.

## 4. When will the device overlook a contradiction?

Here is a limit anticipated before the run and made precise afterwards. With both reference levels present and propagation finished, both lines are occupied exactly when each end can reach the other. That requires a circuit. A circuit somewhere else does not imply this condition.

Use four switches. Report R to L and a circuit L to B, B to A, A to L. No rise order exists. Nevertheless 3 from R reaches L. There is no path from L to R. The test 2 registers below. This is a deliberately inconsistent input to the receiver. The outside switch model could not have produced it.

Four switches are the fewest for this failure when at most one direction can be reported on each wire. A directed circuit needs at least three vertices. With only three switches it must include both ends and would inhibit the settled comparison. Even then, if one line reached the comparator first, an earlier test could already have produced a sign. Both intermediate signs occur in the six-switch injection according to which line is allowed through first.

**Local inhibition, inconsistency of the whole record and a wrong outside attribution are three different things.** In the reset example even a check of all reports for a circuit would find none. That receiver can meet its rule exactly while an interpreter relying on the one-rise premise gets the order wrong.


## 5. How far do the claims extend?

[Order enumeration](../../experiments/unpaired-pulses/evidence/orders.json) · [Reset calculation](../../experiments/unpaired-pulses/evidence/resets.json) · [Independent counts](../../experiments/unpaired-pulses/evidence/checked.txt) · [Proofs and scope](limits.md)

Take every labelled simple layout with the two ends fixed. Count each direction record just once, regardless of the number of orders producing it. A missing link is simply absent from this set of reports. "Opposite pairs" counts unordered pairs on the same layout that each compel an order and compel opposite ones.

| Switches | Layouts | Legal records | Left must precede Right | Right must precede Left | Either | Opposite pairs |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 2 | 3 | 1 | 1 | 1 | 1 |
| 3 | 8 | 25 | 9 | 9 | 7 | 19 |
| 4 | 64 | 543 | 207 | 207 | 129 | 1,227 |
| 5 | 1,024 | 29,281 | 11,649 | 11,649 | 5,983 | 241,603 |

Every settled actual selection agreed with the possible rise orders on all 29,852 legal records. The unrestricted minimum predicted by splitting at separating switches held for every layout with connected ends. Of 242,850 opposite pairs none kept every direction touching either end fixed. On two longer paths from L to R, protecting one, two or three steps gave just two opposite pairs in each corresponding layout of 6, 10 and 14 switches. Two changes suffice in each. With ten steps protected, the 42-switch example checked the construction, not all pairs.

The [reset calculation](../../experiments/unpaired-pulses/evidence/resets.py) separately orders physical changes. In each gap any finite number of high switches can send. Previously released pulses survive source drops and can pass a destination that is low again. The enumeration covers 219,092 orders of changes and 488,908 combinations of report set and designated resetting switches for sizes 2 through 5. Through four it includes both directions reported on a wire. At five it permits at most one. All possible orders of reliable rises agreed with deleting the incident restrictions of resetting switches. For acyclic inputs with a forced order the least number needed to admit the opposite order agreed with the independent disjoint-path count, except that a direct link cannot be defeated that way.

| Reporting layout and directions used for loss and reset | Fewest losses to reopen | Fewest reversed directions over pairs | Fewest internal resets to reopen |
| --- | ---: | ---: | ---: |
| Ten wires in a line pointing right | 1 | 10 | 1 |
| Two separate two-wire paths pointing right | 2 | 2 | 2 |
| Two ways into Middle, two out, all pointing right | 2 | 4 | 1 |
| The six-wire upper case | 1 | 2 | 1 |

The middle column minimises over pairs. Neither member has to be the specified starting record for the other columns. The [independent check](../../experiments/unpaired-pulses/evidence/recheck.py) was written after seeing the results. It counts physical event orders by sets of preceding events, computes all small reachability tables by successively allowing each intermediate site, compares reversal counts and checks shared cases. It imports no original program. Its agreement cannot settle the interpretation.

## 6. Which part of the explanation was essential?

A deduction after the tests. For a single chain it is enough that at each interior switch **the passage used to enter it must precede the release used to leave it**. A single irreversible rise is one way of making that condition hold. Any number of unrelated changes could take place inside the switch. No common date of transition between switches is needed. The result follows by composing the local orders with the positive travel times along each wire. Without the local condition, the reset history is possible in the enlarged family. Another independent route can still settle the end order.

The important shared provision is a constraint on what the same place can do on different encounters. Dividing that place into two unrelated sites can preserve every receiver input and destroy its external significance. This is a limit on inference from these records. It leaves future investigations open.

[Back to the explanation](README.md) · [Proposed tests](../../agenda/before-a-row.md)

## 7. Corrections and additional checks

The first trial was preserved in e7b535e. The revised predictions were recorded at 146a6c3 before making these checks. [Additional records](../../experiments/unpaired-pulses/evidence/distinguish.json) · [Procedure](../../experiments/unpaired-pulses/evidence/distinguish.py)

### When did the original amount cease to matter?

At first I had separate copies for the external source register and the cell that emitted the first transfer. Editing the former in the carrying circuit left the other copy untouched. Even changing it before any transfer would have failed to change the amount carried. I also found that after the permission signal reached the opposite end, the old procedure could record a numerical value as sent on a further gate. The next store ignored that digit. On L to R to A the reported second transfer on L's track was 1 sent and permission stored.

Both circuits now use **one live source cell per end**. All permission hops pass only an occupied signal to the receiving operation. At the crossing alone that operation fetches from the original cell. We inspected its input at actual calls, including beyond the crossing and on all four six-wire arrangements. With both sources installed on L to R to A there are three transfers, since R also sends on its own track. The inspection includes all three.

Change Left's 1 to 3 in fresh preparations. Cut its incoming route to Middle immediately after the first hop in each. Open the onward gate after the edit and cut. These are the actual operands at the test of 2.

| Time of changing the emitting cell | Carry | Fetch |
| --- | --- | --- |
| Before the first hop | 3 | 3 |
| After the first hop | 1 | 3 |
| After the first hop and restored before onward passage | 1 | 1 |

Changing 3 to 1 reverses the levels in the table. We repeated the separate edit at Middle itself. All previously archived comparison answers and numerical inputs survived. The original source-only control could not establish when the initial copying happened. The corrected control identifies a change across the first hop. No universal claim that a matching rival is impossible follows.

### What is forced and what remains free?

Both orders of sampling the two reference levels worked with the same switches rising in the same order and identical input deliveries. Only the rise order is forced. In the reset example even a permanent drop of Middle with no second rise allows Right to rise before Left. All ordinary switches must remain up after rising.

The [two criteria for reports](two-meanings.md) address different comparisons. For each consistent background, choose an unordered pair of distinct unreported wires and orient each. Compare the possible rise orders for the background, each addition and the combination. Compare these sets with joining paths in the background. The enumeration is exhaustive through five switches within that family. No direction on a wire is privileged by its name.

| Switches | Both possible individually | Incompatible together | Only together force Left before Right | Only together force Right before Left |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 36 | 6 | 1 | 1 |
| 4 | 3,492 | 420 | 36 | 36 |
| 5 | 518,280 | 45,240 | 2,343 | 2,343 |

Of 819,804 combinations considered, 521,808 admit each report alone. Among those, 45,666 forbid the pair, whereas 4,760 admit the pair and require an end order that neither added report by itself requires. Many other pairs are possible without doing either of those things. The two tests agreed with the independently calculated rise orders in every applicable case. Two opposite reports on the same wire lie outside the table. The exclusion uses two paths of zero length in that case.

These are counts of different restrictions on possible records. They are not new abilities of the relay. No further inquiry or new training process is implied.
