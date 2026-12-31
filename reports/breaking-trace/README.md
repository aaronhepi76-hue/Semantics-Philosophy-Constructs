# What broke in Trace?

31 December 2026 · [What we set out to disprove](../../agenda/what-would-break-trace.md) · [Open Trace](../ada-as-a-whole/Trace.html) · [Reproduce the findings](replay.md)

**Trace missed a conclusion that follows from its own stated assumption.** It also accepted a misleading description of a record and changed its calculation when we changed the wording of a requirement without changing its meaning. Those are three different difficulties. None of the tested examples showed that its calculation of the required number of messages gave a wrong minimum.

The most productive apparent contradiction was the one we could explain. A receiver can be able to do everything we require at the start and finish, yet be unable to change between those two arrangements. A distinction it needs only once during the change can be invisible when we look at either end.

We kept the released reader at `75d2e59`. We changed questions, supplied literal tables and changed inputs in disposable copies. There were no changes to the tool in response to these findings. No new Ada trial was conducted.

| Where to look | What we learned |
| --- | --- |
| [Can one group be decisive?](../../papers/one-more-group.md) | All pairs can remain usable. One triple makes a change possible. This can be hidden from checks of any fixed group size as the architecture grows. |
| [What protection costs](../../papers/what-protection-costs.md) | Suppressing interference assists one activity and can make a second impossible. One spare early message changes what the sense must distinguish later. |
| [What a change of sensing can preserve](return.md) | A lasting change of response can be encountered without reading back an earlier entry. Its present state and its history can still come apart. |
| [What was supplying the 1?](one-answer.md) | In 208 recorded cycles one comparison was silent while a result still arrived. A constant would have matched the whole bypass. |
| [Aelyxune and the size of the search](aelyxune.md) | Checking a known account, finding an account and enumerating every substitute have different demands. |

## 1. A number that the argument did not need

In the [arrival case](../ada-as-a-whole/Trace.html#arrival), retain just the first two rows. Give the reader one field, the step of arrival. Require the recorded response at North. Here is the entire difficulty.

| Row | Step | Required reply |
| --- | ---: | --- |
| Shuffled A | 24 | N |
| Shuffled B | 24 | Silence |

A single rule of the given input cannot serve both. Trace finds the conflict.

Hide the first 24. Under **Gaps**, ask it to keep copies of one source together. Trace explicitly says a visible copy fixes hidden copies. Both cells read the very same [entry](../../experiments/ada-detail/evidence/one_place.json) at `/scrambled/individual/0/receive_tick` by the same operation. Trace now says the range of possible steps is unspecified.

Hide both copies. Under this same assumption it still does not matter whether the number is 24, 12 or something else. If the first answer is a function of that step alone, the second must be the same. The required answers differ. **Every common value fails.** With just one hidden, we even know the value.

The [calculation of gaps](../../tools/ada_trace/gaps.js) records a missing range before it accounts for the shared source. With a finite range available in [the camera comparison](../ada-as-a-whole/Trace.html#camera), it does make the deduction. Two hidden copies of spacing can jointly take 1 or 4. Neither common filling succeeds. When the two copies are deliberately allowed to differ, two of the four fillings succeed.

This is a missed deduction. Trace abstains. It does not assert that a common filling succeeds. Leaving the ordinary question open before assuming a shared source is defensible. So is declining to count all possible fillings without a range. The failure is to distinguish what we need to **count the possibilities** from what we need to **rule them all out**.

We granted a static rule using just the step. A receiver with a different internal state on the two occasions could give different responses. The two records are copies of one table entry. That establishes neither one physical occasion nor Ada's recognition of it.

## 2. When the summary and the source disagree

In the [wait comparison](../ada-as-a-whole/Trace.html#waits), compare one site's intact and interrupted sequences at the fifth position from the left. The [original calculation](../../experiments/wait-placement/evidence/placement.py) records a change exactly when those two bits differ.

| Second order | Intact | Interrupted | Reported change at 5 | Reading the two bits |
| --- | --- | --- | ---: | ---: |
| Archive | 10101010101010 | 00010101010101 | 1 | 1 |
| Altered copy | 10101010101010 | 10101010101010 | 1 | 0 |

In a disposable copy we exchanged the full A and B records inside one stored comparison. We left the saved account of the effect where it was. Now the two descriptions disagree.

All **67** registered checks in Trace passed. The [checks of this comparison](../../memory/trace/claims.json) look for different interrupted strings **between the orders** and for particular saved answers. They do not establish that each saved answer was obtained from the two displayed fifth positions **within its own order**. The first order still has a different interrupted string.

Which conclusions need attention in this copy? The common intact sequence survives. The contrast in fifth responses used by `waits-2`, the answer of `waits` and the first half of `waits-3` need reconsideration. The separate numbers for another continuation have not been altered. The changed copy ceases to exhibit the claimed difference if we read off the fifth bits. This does not refute the possibility of such a difference, and the original evidence is consistent.

Project memory independently **did** report the altered study. Its file inventory found a change. The Trace journal named no failing claim. These two events can coexist. Following dependencies after a failure and discovering that a dependency has failed are separate jobs.

## 3. Which change in a sentence is Trace sensitive to?

In [the switch paper](../../papers/acting-together.md), the first three rows require equality. They force equality on the fourth row. Requiring different responses on that last row then makes the complete task impossible for two private rules.

In separate copies we altered just the last row. The rest of the paper remained fixed. The negated version deliberately contradicts the surrounding explanation.

| Last requirement | What the row says | Differences entered for all four rows | Trace journal |
| --- | --- | --- | --- |
| The two high responses must differ | Different | 0001 | No flag |
| The two high responses must be unequal | Different | 0000 | Flags switches |
| It is false that the two high responses must differ. They must agree. | Same | 0001 | No flag |

The [reader of the paper](../../tools/ada_trace/library.py) detects the literal words “must differ”. That is adequate for the original line under a fixed wording convention. It cannot track the stated relation under these changes in language. The private-switch calculation is correct for each table it received. In both altered copies, project memory detected a changed source.

We therefore have a genuine risk in treating a calculation on the extracted table as a calculation on what the author meant. The installed reader does not claim general language understanding. We have no evidence that the original published line was mistranslated.

## 4. Three results that looked wrong

### The same number can conceal a lost arrangement

In the [six-row example](../ada-as-a-whole/Trace.html#repair), set aside rows 4 and 6. A with D fails on left, B with C on right. Two messages suffice. Both AB with CD and AC with BD work. Restore both rows. C and D now clash on centre. Two messages still suffice. Only AC with BD of those two arrangements survives.

Trace shows a freely chosen solution and also a destination reached from the old assignments. In the supplied order the former is AC with BD, the latter AB with CD. Restoring the rows defeats that **destination**. Reordering the rows can change the freely chosen example while the minimum stays the same. The [interface](../../tools/ada_trace/reader-carry.js) and [restoration rule](../../tools/ada_trace/carry.js) do distinguish them. The apparent contradiction was ours. [Earlier observation of the destination problem](../../papers/through-a-change.md)

### Keeping a procedure need not preserve a fixed list of inspections

In [five rows](questions/schedule-ordinary.json), the reader has two inspections. The initial three require Gate and A. Restore the two cases with Gate = 2 and B is needed for that reply. No pair of fields now suffices on its own. Read Gate first, then A for 0 and B for 2. Gate = 1 requires only the fixed answer 0.

Trace says the old procedure can continue but a fixed pair no longer works. This is coherent. [Plan](../../tools/ada_trace/plan.js) preserves choices and stops on replies the old procedure encountered. The reply 2 was never encountered. When B has to be read first or lost, the expanded task fails even if the procedure can change. Taking B first leaves four rows with B = 0. Even on the first three, neither Gate nor A alone suffices. Passing it up leaves the two new rows inseparable.

### A message across a known boundary is different from a continuing memory

In [the four uses of an observation](../../papers/after-shared-use.md), A and B are type P, C and D are type Q. The first two jobs use one registration. The next two use another. Are the two P jobs together? PPQQ and QQPP say yes. The four other orders say no.

We divide each word at a known place, let the sender read the entire beginning and let the reader read the entire remainder as one field. Trace gives these correct minima.

| Letters already past | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Messages needed across this division | 1 | 1 | 1 | 2 | 2 |

After two letters the last two alone suffice. After three, compare **PPQ and PQP**, both followed by Q. Their answers differ. Two messages suffice by keeping the third letter.

One example offered for the third position instead groups PPQ with QQP, recording whether the first two were alike. That works in isolation. It cannot be formed from the single message after two letters and a third Q, since PPQ and PQQ give the same inputs to that operation and require different groups in this example. Asked to check both stages together, Trace finds the compatible grouping by the third letter. [Related earlier problem](../../papers/one-process-two-records.md)

Now remove the information about position. Require one unchanged operation for each arriving letter, no other changing state and only a final state to read. **Three states are necessary and sufficient.** A two-state operation either gives a constant or permutes the two states. A constant can come last in two orders with opposite answers. With just permutations the operations commute and order is lost. [The explicit three-state rule](../../papers/after-shared-use.md) works. An independent check also ruled out all 256 assignments of two-state operations even with separate rules for the four named jobs.

One question gives the position to the procedure. The other asks what the mechanism must carry while the sequence is happening.

## 5. What I would retain

Three comparisons belong in any account we give of Ada. What distinction reached the operation before it began? Which of the available procedures was actually in place? Which earlier conditions did the operation still depend on, even if the final answers no longer show it?

The same questions separated a missed deduction, a failure to notice inconsistent evidence, a literal sensitivity to wording and several correct results here. Trace is our instrument. We supplied its premises and interpreted its reports. These findings give us ways to criticise our account of Ada. They confer no power of criticism on Ada herself.
