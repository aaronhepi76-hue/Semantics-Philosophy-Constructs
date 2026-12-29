# An observation after its use stops

28 December 2026 · Finite study of a continuing use

[Study index](../README.md) · [Report](../../reports/after-use/README.md) · [First plan](../../agenda/before-after-use.md) · [Study inventory](SHA256SUMS)

## First case

Open [first.json](evidence/first.json). In the names of runs, each of the two letters stands for a separate hidden past at pulse duration 4 and 5 respectively. The code I denotes the first history in the plan and J the second. Thus **II-45** has the earlier five-tick history in both groups and 4 then 5 at the two destinations. **JJ-45** has variable transit in both. Neither run name enters the recipient.

In each group the first two examples have a sole common age of five. The actual use has ages 6 and 5. L, the later opening, supplies 1. The arrival supplies 1. Both comparisons deposit 1 and both timers fire on tick five. Find **II-45** and **JJ-45** in [cycles.csv](evidence/cycles.csv), changed pulse 4, memory three, rule depend, sequence CCABA. Both give the same acts. Change 45 to 54. The interruption moves to the other destination.

| Step | Added ages | Common in the changed group | Original use | If freshly matched |
| --- | --- | --- | --- | --- |
| 0 | No change | 5 | L delivers 1 | L delivers 1 |
| 1 | C gives 6,4 | None | Silent | Silent |
| 2 | C gives 6,4 | 6 | Silent | E delivers 0 |
| 3 | A gives 5,4 | 4 | Silent | Silent |
| 4 | B gives 6,5 | None | Silent | Silent |
| 5 | A gives 5,4 | 5 | L delivers 1 | L delivers 1 |

A dash means absence. A zero is a value. The contacts use a dot for silence. E and L identify local registrations, earlier and later. The old comparison and the timer remain separate uses. In the full recipient the timer's saved interval and a copy of the age at pairing are two fields. The original compact versions share one. They agree on ordinary inputs, but a timer edit can suppress or revive a pairing in a shared version. The separate-field control preserves the ordering bit. Editing one field in an intervention can create a state that an ordinary trial would never produce. No such edit is passed as an example.

## Evidence in order

1. The [first plan](../../agenda/before-after-use.md) sets out the hidden histories and predictions. The [path](evidence/apparatus.py) and [register](evidence/receiver.py) are byte copies from [late-reading](../late-reading/README.md). [Original rows](evidence/original.csv) contain the header and lines 2 and 15 from [the earlier table](../late-reading/evidence/pairs/witness.csv). [The age alphabet](evidence/starts.csv) is copied from [its 18 examples](../late-reading/evidence/pairs/starts.csv). Echo duration is deliberately independent of transit. Both earlier worlds admit the same later C.
2. [Activity](evidence/activity.py) receives measured values from a completed register. The [first presentation](evidence/prepare.py) records the actual use before the added contact. [First results](evidence/first.json) and [digest](evidence/first.sha256) were recorded before the continuation. Each replay generates the same prefix before adding a contact in that recipient. Recording the prefix is an examiner operation. The computation does not read it back to recover a use.
3. [Continuation](evidence/follow.py) operates the same subjects across subsequent inputs. The [cycles](evidence/cycles.csv) run through all four hidden prior combinations, two orders, two affected durations, three memory implementations, seven rules and two sequences. Each sequence starts with a cycle with no addition. CCABA includes five changes. D is a two-tick gap with ages 5 and 3. In total 672 paths give 2,688 cycles. The original deposits in step 2 are separate. The version called **all** keeps an intersection. **three** keeps at most three sets. **runs** keeps capped lengths. No other past signals are read.
4. [Interventions](evidence/edits.csv) vary a stored operand, the timer input, a pulse association, a table entry and a dormant operand. The two last cases put both uses in the same group. The [item comparison](evidence/crossed.csv) summarises 3,072 single additions. Both destinations receive the same pair of items, varied over all 16 pairs, with independent prior sender histories. Each new gap, sender and transit is crossed with both orders and pulse durations. All such cases check each deposit, including zeros, before aggregation.
5. The [second plan](evidence/before-counts.md) gives the predictions for the count after the first observed continuation. [Count procedure](evidence/counts.py) and [output](evidence/counts.txt) measure the distinctions needed to maintain fixed rules. [Third plan](evidence/before-order.md) asks for matched earlier activity after seeing the weaker case. [Order search](evidence/order.py) and [record](evidence/order.txt) show the stronger pair, replayed with both three-example constructions.
6. [Separate examination](evidence/examine.py) imports none of these programs. It reconstructs the contacts, deposits and interventions from the data and stated rules. [Output](evidence/examination.txt) distinguishes past correctness from active dependence. This calculation uses another route to check known results.

## What is supplied

At a tick only an immediate value and a received value can arrive. The register emits a pulse at the first delayed arrival. We give the schedule, separation of episodes, truthful local timing, two openings, one late value, pulse return, labels for the two jobs of example and use, and grouping by measured return time. We also supply the combination rule, storage, comparison, destinations, timer, cycle schedule and whether examples expire. A use is never inserted as an example.

The recipient makes its own particular entries, accumulates ages, attaches an index, performs the equality comparison and runs the timer. No truth flag, affected slot, apparatus history or preselected correct sender enters the activity. The experimenter arranges the episodes and later assesses the actual releases. The ordinary restart comes from the specified expiry and subsequent inputs. Directly changing the table is a separate restoration check.

| Repetition rule | What is delivered |
| --- | --- |
| depend | Use the old pairing when the age it used is still admitted in that group. |
| keep | Always repeat that pairing. |
| global | Suspend all pairings when any dependency is absent. |
| any | Accept any nonempty admission in that group to repeat the original pairing. |
| fresh | Recompute which observed openings match now. |
| delete | Remove the old pairing at the first cycle that sees its age absent. An unobserved loss can pass. |
| copy | As for depend, with a stored output delivered when the active comparison is silent. |

In **passed1** and **passed2** an index means a comparison actually ran. **deposit1** and **deposit2** give what reached the destinations. The distinction matters for copy. The timer always uses L's saved interval regardless of which opening participates. The earlier record of deliveries is external and never overwritten by the mechanism.

## What the counts mean

**Assignment.** For the two opposite orders keep old operands, saved intervals and the current table fixed. They cannot distinguish the two orders. For example a C with a four-tick echo must stop different destinations under the continuing rule. Any deterministic state serving both histories must distinguish them somewhere. In the restricted case, one of two order values in [compact_cycle](evidence/activity.py) suffices alongside the retained data. The alternative retaining measured counts also works. Neither construction needs to keep old displays. The reduced-state argument assumes no other access to pulse timing, a route, or the externally recorded past.

With k independently changeable pulse groups and n labelled uses, allowing repeated assignments, each assignment gives a different pattern over single-group interruptions. If two assignments differ at a position, interrupt its group in one assignment. That position distinguishes them. There are k to the power n such patterns. For the total of identical deposits, the number of uses in each group suffices, and interrupting each group recovers those counts. These are the nonnegative k-tuples summing to n. The [table](evidence/counts.txt) checks k equal to two or three and n from one to four. These runs keep the same equality result. If the order is fixed in advance by destination, no additional ordering bit is needed.

**A moving window.** After the first three examples for a pulse, an age is admitted exactly when it has appeared in each of the last three. Retain the length of its consecutive run, capped at three, dropping absent ages. At startup also retain how many examples arrived up to three. The operation is closed under further inputs. A direct comparison of all 3,375 triples and all 15 next examples covers 50,625 transitions.

For any two different records choose an age whose larger count is h. If h equals three, membership differs now. Otherwise repeat an available pair containing that age exactly 3 minus h times. One record now admits it and the other does not. This argument needs only allowed pairs and the specified duty to reproduce every admitted set, including the present set. It supplies the lower bound as well as a way to keep the distinction. For five alone the counts 0, 1, 2, 3 are reachable after the same initial A and B. If the next example in that same group must precede any demand, counts 2 and 3 have identical successors. Three cases suffice to emit the next answer on each such update. Four are required when that answer must also remain readable between updates. The earlier all-history rule just needs present or absent for that one use.

At most two ages have positive counts. There are 15 possible last pairs and nine assignments of the two counts from 1 through 3. Age 1 occurs only with 4, so its count cannot exceed that of 4. Age 9 likewise occurs only with 6. This excludes three assignments for each of the two edge pairs. Enumeration reaches every other assignment, leaving **129**. Of the 8,256 pairs of records, 6,363 separate now, 1,682 first separate after one example, and 211 after two. The numbers count distinguishable responses under the stated demands. They make no claim about memory in general.

## Further calculations and qualifications

The [sampling and timer plan](evidence/before-qualification.md), [procedure](evidence/qualify.py) and [results](evidence/qualifications.txt) distinguish two cases. A deletion can occur only when a cycle samples the loss. A compact register sharing a single field can change the pairing when its timer is edited. These checks cover all 32 sampling schedules along CCABA and 1,920 artificial edits across six cycles, two orders, both pulse groups, four pasts, two timer positions and ten intervals.

A [second calculation](evidence/independent-before.md) used [successive separations of responses](evidence/independent.py) without assuming the number of states. The [results](evidence/independent.txt) give 58 patterns when the next example in the same group must arrive before a response. The [next comparison](evidence/before-bridge.md) asks whether these are the same distinctions as in the [earlier omission calculation](../creative-audit/evidence/k1.txt). The [procedure](evidence/bridge.py) checks both directions. The [record](evidence/bridge.txt) covers window sizes through ten. The [argument for every fixed window size](../../reports/after-use/limits.md) depends on the specified alphabet and access.

The [additional replay](evidence/audit_replay.py) decodes the recorded contacts, derives the transition classes from the physical schedules and exercises the two implementations under sampling and timer changes.

## Replay from a checked-out copy

Use Python 3.11 or later with the standard library. From the repository root run `python3 -ISB tools/replay.py -v after-use`. To check a copy of this directory alone run the following from its evidence folder. The first two commands compare generated records directly. The next six compare output with the named files. The last checks the data and recipients by assertion.

```sh
python3 -ISB prepare.py
python3 -ISB follow.py
python3 -ISB counts.py | diff counts.txt -
python3 -ISB order.py | diff order.txt -
python3 -ISB examine.py | diff examination.txt -
python3 -ISB independent.py | diff independent.txt -
python3 -ISB qualify.py | diff qualifications.txt -
python3 -ISB bridge.py | diff bridge.txt -
python3 -ISB audit_replay.py
```

The records and plans do not establish originality, criticism or any explanatory activity by Ada. To inspect an effect, begin with the two rows of [the order comparison](evidence/order.txt) and the first twenty-four edits in [the intervention record](evidence/edits.csv).
