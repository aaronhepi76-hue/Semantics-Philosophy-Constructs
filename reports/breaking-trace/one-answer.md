# What was supplying the 1?

31 December 2026 · [Why look for two routes?](return.md) · [The original study](../after-use/README.md) · [The records](../../experiments/after-use/README.md) · [Independent count](checks/old-record.json)

There was already a case in which **one destination received an answer calculated earlier, then an answer calculated afresh using a changed record**. That is closer to the question of observing an earlier observation than I realised. It still falls short in a way that matters.

## 1. Locate the two routes

In the earlier study a local comparison used a registered bit and a delayed bit. Equality deposited 1. Inequality deposited 0. In some circumstances a later service stopped using that registration. Silence was possible. One of the supplied variants, called `copy`, stored the initial result and delivered it whenever the corresponding comparison was suspended. External records of the deliveries were unavailable to the machine.

The [procedure](../../experiments/after-use/evidence/activity.py) is unusually easy to inspect. `Continuing.start` keeps the operands and, in the copy version, a separate copy of the first result. `Continuing.cycle` gets the currently admitted ages and uses the earlier pairing only when its age is still admitted. When nothing passes to the comparison, the copy version supplies the old deposit instead. The alternative called `keep` continues to admit the old local entry on every cycle.

I matched the 384 rows of each variant in [cycles.csv](../../experiments/after-use/evidence/cycles.csv) using the original histories and order, changed pulse class, kind of retention, subsequent sequence and cycle. The observed inputs agree in each match.

| Which comparisons ran in the copy version? | Recorded rows | Deposits at the two destinations | Comparisons in the keep version |
| --- | ---: | --- | --- |
| Both | 176 | 1 and 1 | Both |
| Only the second | 104 | 1 and 1 | Both |
| Only the first | 104 | 1 and 1 | Both |

On **208 of these rows** one comparison is silent while a 1 still reaches its destination. Every one of the 384 pairs of deposits agrees across the two versions. These are repeated rows from finite comparisons. They are not independent samples of a population.

## 2. The bypass and a constant

I almost took the 208 instances as showing that the receiver needed to preserve the earlier **value**. Look at [the eight initial records](../../experiments/after-use/evidence/first.json). Each of the two first deposits in every one is 1. A device which supplied a constant 1 during each interruption would match all these deposits.

That rival is more than a possibility on paper. Our [earlier independent checker](../../experiments/after-use/evidence/examine.py) literally sets the expected delivery to 1 in the copy case when nothing passes. That is an entirely adequate expectation under the given initial conditions. Our verifier can get by with less information about the past than the procedure being examined actually keeps.

The comparison with varied initial items in [follow.py](../../experiments/after-use/evidence/follow.py), `crossed`, does not settle this. It calls `present` with its [default rule](../../experiments/after-use/evidence/prepare.py), `depend`. That is a different recipient. The wider range of values in one comparison cannot simply be credited to the other.

## 3. Now change a dormant input

In [edits.csv](../../experiments/after-use/evidence/edits.csv), lines 47–53, an examiner changed the stored later opening from 1 to 0 while that comparison was suspended. The delayed bit stayed 1. Follow just the first destination.

| Step | What entered the comparator | What arrived at the destination |
| --- | --- | --- |
| Suspended | Nothing | 1 |
| Stored value changed | Nothing | 1 |
| Add C, A and B in succession | Nothing on each | 1 each time |
| Add A again | Changed entry | 0 |
| Restore the stored value | Original entry | 1 |

The 0 was a new comparison of the edited record with the delayed value. It cannot be an updated report of what the old comparison actually produced. The earlier 1 is accurate as a report of the old comparison. It would be inaccurate as an answer calculated on the altered entry. The repeated 1 during suspension still fails to distinguish the saved route from the constant rival.

The copy version has both pieces of information when it resumes. It does not compare its own two answers. The published operations choose which answer to deliver. There is no separate signal sent to the destination saying that the source changed.

## 4. What a later activity could extract

For binary entries, suppose an activity gets both the old and the new comparison result. The two results differ exactly when **one of the two operands changed value and the other did not**. Change neither and the answers agree. Complement both and equality is also unchanged.

If the delayed value is known to be fixed, the comparison of results would therefore settle whether the stored operand changed value. It would not distinguish an untouched entry from one changed and then restored. Free the other operand and even attribution of the current difference is lost. Indeed, lines 5 and 7 give the same changed deposit when either input is altered in separate active controls. Those controls belong to the default version. The two-input rule is shared.

This is the very relation that recurred when [the two pulse conditions](return.md) mattered. It helps locate the missing premise. A change in what a thing is compared with can give exactly the appearance of a change in the thing.

There is a narrower question to carry forward. Could a later automatic activity register that its current comparison differs from its own earlier comparison **while the earlier result is allowed to vary**, and does anything actually depend on that contrast? An adequate comparison would have to let each of the two replies vary while the other is held fixed. A constant substitute and a procedure that merely repeats the present comparison should then have different consequences. A record showing two replies to an outside investigator would still be insufficient.

This is a reinterpretation of existing records. [The counting procedure](checks/old_record.py) reads only JSON and CSV. We changed no experimental data, ran no new Ada and supplied no new monitor to the old one.
