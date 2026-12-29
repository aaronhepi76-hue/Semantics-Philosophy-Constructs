# What did the motor receive?

29 December 2026 · A verifier for our own research · [How to use it](README.md) · [Prior commitments](Plan.md)

**A replay can reproduce every movement and leave a false sentence about the motor untouched.** We needed a way to challenge the sentence. Here is the one that prompted this tool.

## Did the motor receive the chosen entry during setup?

In two runs the rail assembly was told to use entry 4 or entry 7. I had given that information to the motor in an earlier account. The distinction matters if the next part of the theory concerns what that particular motor could compare.

The old movement records begin too late to exclude a message during setup. I observed the same two installations again, keeping the supplied packets and the machine unchanged. The observer followed the initial states, every offer, queue, step and consumed input.

| What happened | First run | Second run |
| --- | --- | --- |
| Reference register took | 4 | 7 |
| Motor took during setup | nothing | nothing |
| Motor's first destination after release | 22 | 28 |
| Motor's destination on return | 12 | 18 |

Both complete movements matched the archive. The motor's local setup history and its state at the end of setup were identical. A reader limited to that record would have to give the same answer twice, although the entries differ. That refutes the claim about the earlier motor. After release, even before the first physical displacement, the motor has consumed 22 or 28. That first command already distinguishes these two runs. That fact alone cannot establish that the motor ever calculated the entry.

Try `motor-bind`, `register-bind`, `motor-entry` and `later-identification`. The original wording was corrected by hand before this checker was built. This is a known error used to test the instrument.

### Can the test itself assume the answer?

My first draft of another check compared the entry used with a number taken from that same use. It could never have exposed a difference. The finished check reads the incoming packet separately. On each release it follows the next part that actually took a read or a hold instruction. All 23 completed records agreed, including holds. The shorter control has five positions. The other 22 records have seven. On copies, changing only the packet, only the outward route, only the return, or both routes produced a counterexample each time. Restoring them removed it. Try `used-entry`.

**Follow an instruction faithfully and you can still go to the wrong place.** In four of the sixteen records with a definite entry the partner marked by the experimenter was different. The file deliberately includes interventions. Four in sixteen has no interpretation as a natural failure rate. Try `actual-partner`.

## What changes when the question changes?

In an earlier experiment a reader requested three reports, P, M and Y. P was delayed by one step. Its table allowed only histories without this delay. We can keep the world, available reports, initial request and principle for stopping the same. We change which answer the investigator has instructed the reader to return.

| What the earlier reader was set to give | Orders in which it took all three |
| --- | --- |
| Which pair differed | 3 of 13 |
| Which pair was compared first | 2 of 13 |

Here an order can include simultaneous batches. The reader stops when the remaining possibilities all give the same answer, or when none remain. It has no reason supplied to seek a contradiction after stopping.

Take P first, then M and Y together. For the differing pair the reader waits after P and encounters a contradiction in the second batch. For the first pair it settles on MY after P alone. The activity that produced the records actually compared PM first. The other two reports remain pending.

Now deliver Y first. For the differing pair, the reader takes a file reporting three quiet periods. It gives PM, which is correct, and stops with P and M pending. **Receiving a report of silence, receiving nothing, and having two reports still due are three distinct facts.**

The designer specified which distinction to report, the possibilities and the rule for stopping. The running reader narrowed the possibilities using the batches it took. We later compared its record with the external history. Nothing here attributes the design of a question or criticism of the rule to perception.

### A qualification to chapter 4

In “Can getting an answer prevent a discovery?” the sentence about receiving 010, 100 and 000 is valid for a delivery of all three. Read the passage across all orders this way.

> With P delayed, the three completed records correspond to P at 010, M at 100 and Y at 000. What reaches the reader before it stops depends on the order of presentation and on which answer it is set to give.

The subsequent discussion of stopping survives. The dated chapter and PDF are retained. Check `all-differing` and `all-initial`. In `experiments/enquiry-history/evidence/settling.json` compare experiments 30 and 31, case 1, ways 3 and 6, using zero-based indices. The file records which batches were taken and stores the completed reports separately. Their association follows the original delivery procedure. The new check also reconstructs all 26 prefixes from the supplied possibilities.

## Could these readings settle the matter?

A statement about what is possible from a record has a simple test. Keep cases with exactly the same available record together. For each case write the answers that would do. A single reader could work throughout this group if and only if at least one answer occurs in every case. Necessity follows because the reader must answer alike on identical inputs. For sufficiency choose one such answer for each group. That defines a finite table. We have supplied no table to Ada by proving that one exists.

**Why checking pairs can miss the decisive case.** In the opening interval study, the same six frames on a retained strip came from several histories. Suppose an outside reader must give either one of the two actual ages in each history.

| History | Acceptable ages |
| --- | --- |
| T2 | 5 or 6 |
| T5 | 6 or 7 |
| T10 | 5 or 7 |

The first two allow 6, the last two allow 7, and the first and last allow 5. No age works in all three. Four rows met the stated restriction. Every pair across all four passed. The three shown are a smallest conflict. The first five frames matter to the description even though they are shared. Only the final frame is being added at this point. This is a new demand on old records, with the later U fixed at 1 outside the view and both ages in 5 through 7. The machine was never asked for an age. Try `one-age`.

**Why a perfect account of an action can still omit information about the world.** Across 32 earlier trials there were eight distinct records of the worker's opening and input messages. Each fixed its recorded forecast. In every group there were cases where X and Y agreed on the two middle frames and others where they differed. The relation at the source cannot be recovered from just these records. This says nothing about a future independent reading. Try `worker-forecast` and `simultaneous`.

**Why a delivery can leave its origin undecided.** In the sampling study both a saved copy and a fresh zero produced the list 0, 0, 0. The middle arrival is recoverable in this design. Whether another sample was taken is not. See `Copy-000` and `Fresh-000` in the export for `fresh-read`, and compare `middle-arrival`. A second conflict involves a lost sample and no sample at all.

**How much of the past is needed depends on the later demand.** Consider just four histories that all deliver entry 7. Retain selected fields from a digit, a calculation and the reference sent.

| History | Digit | Calculation | Sent | Delivered | Partner at source |
| --- | --- | --- | --- | --- | --- |
| second | 1 | 7 | 7 | 7 | 7 |
| two_returns | 2 | 7 | 7 | 7 | 4 |
| selection | 2 | 4 | 7 | 7 | 4 |
| sealed | 2 | 4 | 4 | 7 | 4 |

Each consecutive pair differs in just one of the three offered fields. Distinguishing all four histories needs all three in a fixed selection. Detecting whether this final transmission changed needs only the sent reference because delivery is fixed at 7. On this list, distinguishing the correct physical partner from a wrong one needs only the digit. That last regularity is conditional on the list. It supplies no physical law connecting a digit to a partner. Try `four-histories`, `four-mismatch` and `four-wrong` with `--minimal`.

## Can two accurate lists introduce a false possibility?

Two moving lights start at levels 1 and 3. Both then give 2. We compare each final reading with that light's own earlier mean. We also record whether that light has visited its final place before. More than one journey can fit the same four displays.

Consider the last example in the motion file. Places 0 and 1 stay occupied. Eight possible journeys give just three different reports.

| Comparison at 0 and 1 | Visits at 0 and 1 |
| --- | --- |
| Above and below | Both returning |
| Below and above | Both returning |
| Below and above | Both new |

A list of comparisons alone permits “above and below”. A list of visits alone permits “both new”. Joining these freely would allow both to hold together. But two first visits require the lights to exchange places on the final step having stayed at their starting places until then. The light ending at 0 began with 3. Its final 2 is below its own previous average. **This missing combination has a physical explanation within the model.** Try `last-display`.

We tested this separation across the entire file. One input means the **whole sequence** of four displays from both channels. We keep the two places in the same order in each list. We count each distinct report once per input.

| What the independent reconstruction found | Count |
| --- | ---: |
| Allowed journeys | 7,269 |
| Distinct complete inputs | 6,441 |
| Original joint reports counted within inputs | 7,161 |
| Inputs where free combination changes the answer | 408 |
| Extra joint reports across those inputs | 768 |

Two distinct calculations agree. The checker counts all pairings of distinct lists in each group and subtracts the number of recorded pairs. A separate programme builds all permitted journeys from individual walks, checks every stored journey and report, and tries the mixtures directly. As a control, pairing the comparison list with the sites fixed within each group adds nothing. Try `all-displays` and `unchanged-sites`.

**Every extra report occurs elsewhere in the file.** There are 100 distinct report values among the 768 additions. The combination excluded on line 6441 occurs on line 34. Grouping solely by the final sites gives 15 groups and no extra pairs. This answers a weaker question. A report can be possible at these sites and impossible given how the lights arrived there.

The original receiver excluded these 768 combinations **for those particular inputs**. We proposed a way of separating its possible reports and showed exactly what that would lose. A different procedure that tracks which lists can go together could reproduce them all. The results are silent about whether an earlier shared arrangement or later reconstruction produced an answer.

### What the original Fable verifier contributes

Within any one display history the archive has at most two distinct comparison lists and at most two distinct visit lists. Number them separately within the group. Relabelling preserves the question of whether a pair was present. There are fifteen nonempty tables of pairs on two values per side. Seven occur here with the chosen ordering.

I ran the original F1 checker on **all fifteen tables**. It accepted each separate side in all 30 single checks. On the joint check it rejected six tables. The new checker agreed on every table. Each rejection included a pair the original rows lacked. Putting the names back into each affected display gave a genuine missing report in all 408 cases. The calls are fifteen comparisons, applied back to 6,441 groups.

The six rejected tables comprise two with only opposite corners of the square present and four with just one corner missing. In the archive, 360 groups miss two pairs and 48 miss one. Thus 360 × 2 + 48 = 768. F1 had to supply one counterexample per rejected table. The local checker did the counting. This comparison uses one boundary, the identity edit and a particular correspondence of the parts. It tests one use of the richer verifier. It says nothing about F1's performance on the other kinds of claim.

## Could a different rule recover the missing report?

This was the next test. [What has to stay together?](Pairings.md) compares keeping the two reports at each site associated with one another and keeping the two kinds of property separately. One works throughout this file. The other loses an indispensable distinction. The follow-up gives a local way to preserve it.

## How I would use this in the inquiry

1. Before writing that a part received something, name the part and the moment. Look for what was actually taken. A queued offer, an output elsewhere or a later movement cannot substitute for the missing record.
2. Before saying a distinction was available, state exactly what that part had and what would count as an answer. Look for a whole group of identical records demanding incompatible answers.
3. Before discarding a relationship, check which additional possibilities that would introduce for the intended use. A distinction can matter jointly even if each side alone survives.
4. If the remaining claim concerns **what caused an operation**, go back to the procedure or a comparison in which the proposed contribution can be changed independently. Neither a finite table nor a successful replay by itself can settle that claim.

The distinction matters for the next enquiry. In three earlier transfers, neither the outgoing command alone nor the incoming command alone settles whether a change occurred. An examiner with **the correct pair** can compare them. Try `issued-alone`, `received-alone` and `both-ends`. If two transmissions overlap, assigning the two ends to the same transmission can already supply what we are trying to explain. The verifier checks what follows from a proposed correspondence. Testing the pairing itself requires information obtained independently of that pairing.

### Two checks that have to agree

I exchanged two arrival records in memory. With the original facts about which transmissions had changed held fixed, the new pairing gave a conflict. If I also redefined change by comparing the newly paired ends, the check passed even with the wrong pairing. `both-ends` is therefore a check on a definition.

The reader reconstruction already compares every recorded answer with the expected result of the stopping rule. `received-answer` checks consistency after this comparison. Changing the answer on way 6 to PY in both places in the original record stopped the reconstruction. Changing it only after extraction gave a conflict with way 10. Neither positive control is independent evidence for the corresponding mechanism.

The checks are finite and deliberately include claims already suspected to be false. Their frequency tells us nothing about the reliability of our other work. They test explicit readings of selected records. Selecting the records and attributing them to the right part remain responsibilities of the investigator.

## Reproduce

From the directory containing `verifier` use Python 3.11 or later. These commands require no connection or extra packages.

```sh
python3 -ISB verifier/check.py --list
python3 -ISB verifier/check.py motor-bind
python3 -ISB verifier/check.py one-age
python3 -ISB verifier/check.py four-mismatch --minimal
python3 -ISB verifier/check.py last-display
python3 -ISB verifier/test_verifier.py
```

A single rejected claim exits with status 1. The tests expect deliberate rejections. The [guide](README.md) gives the editable format, evidence files and the optional original F1 command.
