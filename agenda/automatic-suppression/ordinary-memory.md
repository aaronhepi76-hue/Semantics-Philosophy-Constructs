# Can one site require four states for one use and unboundedly many for another?

Deductions and refutations after review of [the question](memory-question.md) at 29e6b29. No change to the [thirteen-site field](../../experiments/automatic-suppression/evidence/field.py). Revision 1 · 30 December 2026.

**Hold the entire family of permitted contacts fixed** when changing the response to be reproduced. Give a replacement machine the pictures in order, one at a time. It may have whatever fixed program and initial state we like. It gets no copy of the field, previous history or future. Its outputs do not affect its inputs. Ask how many possible states it requires, counting all internal storage. Allowing it unbounded precision can already allow unboundedly many states with a single register. When separating histories of equal age, even supplying the absolute age alone in addition would not help.

## Use ordinary contacts only

Start in C with k=0, use the prelude once. Use the [corrected 134h schedule](correction.md). On every block independently allow either 13 or 15 for the picture. Do **not** clear connections or omit any increase. The two outputs are j when offered the picture senders and j when given an opportunity beside 6. We call them the first and second pulse. These are contacts at different times. No additional test of the comparison on other pictures is required of this replacement. A terminal test on 37 will be a separate condition.

The conjecture is that the first pulse alone requires exactly **four** states. The second pulse alone, or the two pulses together, admits **no finite exact replacement**. This is a statement about all finite picture sequences no matter how long. It is compatible with a small memory for any specified length. The replacement need not give any of the other pulses or signed sums.

Let z be the count of earlier 13 pictures in this sequence. Site 2 responds on 13 and stays quiet on 15. Site o does the same. Before their response the strengths at 2 give, in twelfths, 32/5 + 2z on 13 and −52/5 − 2z on 15. The two G changes per block cancel in these sums. A response in 258o raises the mean at 2 by 1/12 each time but also adds 1/3 to the connection with 5. A quiet 2 causes no change in that row. At o, 13 gives 4+2z and 15 gives −2z in twelfths. The first picture in a block affects neither row. This is an induction since the sender groups are 258o and 58 respectively. Check all four claims. In particular test the tie at z=0.

Use the previous [two quantities](second-loss.md), a=r+m−t and b=1+t−2r+m, counting actual retained picture increases r between 4 and j, extra increases m beside 6, and t completed blocks. On 13, site 4 remains positive on 258o. On 15 the two senders give j twice a nonpositive contribution, since q=a−t−14 ≤ −14. Thus 15 prevents both the first j pulse and the corresponding increase. The earlier recurrence applies with

`p = [picture is 13 and a≥0],   g = [b>2p],   a′ = a+p+g−1,   b′ = b+1−2p+g.`

On 15 we do not need the value at 4 to predict these two pulses. Check the recurrence against actual changes before classifying any history.

## Minimal explanations under this restriction

| Entering the block | First pulse on 13 | First pulse on 15 | Next state on 13 | Next state on 15 |
| --- | ---: | ---: | --- | --- |
| Initial | 1 | 0 | Ordinary | Protected |
| Ordinary | 1 | 0 | Ordinary | Lost |
| Protected | 1 | 0 | Protected | Protected |
| Lost | 0 | 0 | Lost | Lost |

From the initial state, an immediate 15 gives a=0,b=3. This enters the protected class and the second pulse is always present. After n≥1 consecutive 13s, a=0,b=1−n. The first subsequent 15 makes a negative. Once negative it stays negative. These facts give the table for arbitrary continuations. The rows are inequivalent. A 13 separates Lost. The pair 15 then 13 separates Ordinary from Initial and Protected. A 13 followed by 15 then 13 separates Initial and Protected. All four states can occur. No claim of minimality for an examiner supplied with an absolute age is needed here.

For the second pulse take all histories of length 2h where exactly one 15 occurs, after n intact pictures with h≤n<2h. Every history has the same numbers of each picture. The first 15 is followed only by 13. At age 2h all are Lost and no second pulse has yet occurred. Until the first second pulse, r=n,m=0. Hence the next second pulse occurs in block 2n+1. From the common age this takes 2n+1−2h blocks, all supplied with exactly the same picture 13. These h future sequences disagree in pairs. As h grows, no bound on the number of states can hold. Try h=2, then h=3, 10, 50 and larger. A schedule where only 13 ever occurs cannot produce this lower bound.

This account does not require storing the entire history. While still Ordinary keep n. On the first 15 the silent wait remaining is n−1 blocks. Count down one per block to the stage where g is always present. The second pulse can therefore be reproduced from a fixed number of modes and one growing count. At maximum age T this takes O(log(T+2)) bits. The argument at equal age gives the corresponding lower bound for replacements that must still handle arbitrary continuations. Check an equal-horizon formulation separately.

## What would change the conclusion?

* In actual ordinary histories a different sender set, drive, pulse or joint increase would refute the corresponding deduction. Inspect the full field before merging any histories. A pair with the same four-state prediction yet different first pulses on a common future would refute sufficiency. A fixed finite exact replacement for all second pulses would defeat the claimed lower bound. Agreeing on a finite list cannot establish either general result.
* Include a single **terminal** picture 37 among the required first responses, on a copy after any number of further 13s. The first use can now itself require unbounded memory. Even using just 13 before and after a low-4 contact in place of one intact receipt after n intact blocks, all later blocks have identical contacts. At t≥4 the response on 37 has drive in twelfths 18+3n−2t+3 max(0,t−2n) in histories already interrupted, n≥1. At age T choose 2T/3<n<T with n≥18. The first silence at ceil((18+3n)/2) gives different future observations. This is a different permitted range. Check whether the literal picture 15 can also give the same separation. It changes contributions at 2 and o.
* On 13 alone with one earlier loss let the investigator lower 4 at that one receipt, preserving j. For n≥1 this has the same boundary state as one late omission. Before W there is only a solitary j. W overwrites the difference and 1−n≤0 leaves the opportunity beside 6 unused. Recheck the **full** state here. This equivalence of boundaries is stronger than agreement of two pulses.
* To rule out merely waiting since the interruption, fix a total T intact pictures and the occasion of low 4. Use both G with 3 replaced by 9 in all but n of those T earlier blocks. With n≥2, W should stay quiet before the interruption, b immediately afterwards should be 2−n and the first ensuing joint pulse should be n blocks away. Check this modification separately. It changes the permitted earlier contacts. Holding the earlier counts of each variant fixed would require another construction.
* A second pulse at the predicted time might have no later effect. Compare adding a possible recipient after every opportunity in every block with a common contact that does nothing. Verify ordinary responses first, block the pulse locally **after** its increase beside 6, restore it, check any later changes, and ask what kind of use this shows. A recipient getting the second pulse as an input might be very small.

A delayed response with no change in the intervening times is a case of memory of events. It leaves [the effect of elapsed time](../time-between.md) open.
