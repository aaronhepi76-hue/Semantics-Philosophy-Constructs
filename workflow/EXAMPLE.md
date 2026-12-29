# Did both readings matter?

[Workflow](WORKFLOW.md) · [Blank sheet](STUDY.md) · [Review](REVIEW.md)

This is a reconstruction of a real miss. We know the answer now. The first comparison ran before we noticed the defect. The table is how to prepare the **follow-up**.

## Question

A device compares an incoming 2 with the average of two stored readings. In the first examples, both readings were 1. The device registered “above”. Could that establish that it used both?

There are at least two ways to obtain that result.

- **A** takes the first and the second value, then averages them. It waits if either is unavailable.
- **B** takes the first value twice. It needs only the first value and the ordinary permission to act.

Assume the permission is present and the two values can be altered independently. A different rival that checks for the second arrival but ignores its value remains possible. Changing the value and interrupting its delivery probe different claims.

## What could refute these accounts?

| Inputs at this operation | A requires | B requires |
| --- | --- | --- |
| 1 and 1 | Above | Above |
| 1 and 3 | Equal | Above |
| 1 arrives, the second delivery is held | No comparison | Above |
| Release that 3 | Equal | Above |

For 1 and 3, the average is 2. Doubling the first gives an average of 1. If both inputs arrived and the observed result were “above”, A would fail under these conditions. “Equal” would defeat B. “Below” would conflict with both. A broken comparator or a change to permission itself would spoil the interpretation. Check the actual operands and the unaffected local uses.

## What happened in the study?

The first family of 128 settings let both accounts agree. We later tested that agreement directly. Changing the readings to 1 and 3 produced equality in the enabled case. Holding the second delivery at the joint operation prevented that comparison. Separate local comparisons remained available. Releasing it restored the pair and equality. The original device calls these copies 1 and 3 because they occupy the first and third positions.

**What the designer supplied.** The possible connections, numerical comparison, ability to hold one delivery and release it.

**What the device did.** In the checked case the joint operation took both supplied values. Holding one interrupted that use while other uses continued.

**What the investigator inferred.** Doubling the first reading alone fails here. An account using a different route to both values deserves a separate test. Nothing here establishes that the device invented the connections or asked itself whether its comparison was correct.

## A reason to stop without an experiment

A shorter question asks whether the original equal inputs alone exclude B. We can answer immediately. On every enabled pair x and x, both proposed averages equal x. Repeating only those pairs cannot distinguish the accounts. If only such pairs are available, record that limitation. Do not request a larger collection of equal pairs to decide this question.

The source study is *Can the parts still work when the whole fails?*, section 6, revision 42f1792 for the added checks. The [review](REVIEW.md) places the correction in its historical context.
