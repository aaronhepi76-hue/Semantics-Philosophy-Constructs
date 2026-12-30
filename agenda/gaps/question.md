# Can a gap change what a recipient can still use?

Question after critical reading of [the first proposal](../time-between.md) at b3e89fc · 30 December 2026 · [Earlier results](../../reports/coexisting-uses/time.md) · [A recipient which changed during a quiet interval](../../reports/memory-of-contacts/during-silence.md)

## What would this explain?

The field has no elapsed-time rule. The proposed extension asks about the consequences of **a specified change between contacts**. Discovering that a supplied multiplier reduces strengths would be circular as an explanation of forgetting. Comparing two intervals on one history might show a response to the interval while leaving it open whether that response used anything of the earlier history. Keep two different earlier histories. For each gap, compare the effects of these histories at the same later receipt.

First make the response to a certain earlier difference clear. Can a change during the gap remove that dependence while leaving another intact? Can the very same later response regain it? Under what permissions is every pulse on every possible continuation now the same? Finally, could a separate recipient actually act on the distinction?

## Shared assumptions

Use the [ordinary exact field](../../experiments/memory-of-contacts/evidence/field.py) on a fixed n≥3, table Q, previous pulse set P, ordinary steps as in [the fixed-test proof](../../papers/protecting-one-use.md). Impose a common clear contact before a gap in the examples, to leave no active pulses. A specified gap multiplies all strengths by the same strictly positive c≤1, making no new pulses or ordinary changes and leaving P unchanged. This is a stipulated dynamics. It could represent c=exp(−duration/constant) but no physical timescale is inferred. Between gaps use the ordinary rule, with no rounding and no change between contacts. Keep all common future operations identical across the two histories. Compare no further gaps, one further specified gap and a declared family of further gaps. Never infer lack of information on every continuation from agreement on a tested list.

An ordinary forced step gives each site high or low. A conditional step as in the fixed-test proof gives exactly one site intermediate contact and one other high. A target test is a fixed finite sequence of ordinary contacts with a result depending only on pulses during that sequence, no access to earlier activity. Measuring all labelled future pulses, measuring only one of these tests, changing an actual later response and assigning an external label to a pattern are different comparisons. Subsequent operations may be chosen by the investigator to separate a specified pair. The field has no such aim.

## Cases already on paper

With three sites write x=Q12−Q13. A cue from 3 to 1 gives drive x/2. A forced 13 decreases x by one. Forced 12 increases it by one. A triple does not change x. All examples end in a common clear step before the gap.

* With two earlier 12s versus two 13s, x is initially +2 versus −2. Cue 3 alone gives different responses after either c=1/4 or c=3/4. Force 13 before reading 1 instead. The distinction disappears for 1/4 and survives for 3/4. A subsequent 12 restores the earlier contrast, observable on cue 3 again. To use the exact same test beginning 13, use two 12s then the test. A single intermediate site responding alone does not change the table.
* With one earlier 12 versus two, equalise history length by a preceding all-low step in the first. On 13 followed by a read at 1 the distinction exists with c=3/4 and vanishes with c=1/4. At 1/4 the two tables are physically different. Each has only one nonzero strength, strictly between zero and one. At sites 1 and 2 the two row differences have the same sign and are between adjacent integers. At 3 both are zero. Every ordinary change adds an integer to each row difference, so their signs can never disagree following common changes. Induction gives identical pulses on **all** ordinary futures. Another permitted scaling reopens the question.
* The earlier comparison of 1/2 with 3/2 does give different individual pulses after an intervening 13. Its report of any difference between the two cues is fixed at yes, since no tie is possible. It is nonconstant on ordinary reachable states but constant throughout each of the two present families. We still need to know the general boundary of the [one conditional step theorem](../../papers/protecting-one-use.md).

## What would count against an explanation?

If a common positive scaling alone changes a drive sign with its cue fixed, the proposed rule is wrong. If a response changes across gaps while the history contrast does not, it need not demonstrate a change of use. One later contact separating a supposedly interchangeable pair refutes that claim. A physical change need never become accessible by the permitted operations. A fixed target which can never change on the states under discussion may conceal a surviving distinction.

Also compare leaving Q alone but multiplying every subsequent increase by 1/c. At each later ordinary step the actual table in the first construction is c times the second. This holds by induction because every pulse and every group agrees. No observation of those pulses, even under further chosen ordinary contacts, can decide between decay of the earlier state and increased weight of later changes. Test additional claims accordingly. No new computation has yet been undertaken for this question.
