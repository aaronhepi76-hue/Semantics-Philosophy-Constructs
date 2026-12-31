# Can one process make both of the records we say suffice?

31 December 2026 · [The question](../agenda/ada-as-a-whole/one-process.md) · [The theory](../reports/ada-as-a-whole/README.md) · [Open the two groups](../reports/ada-as-a-whole/Trace.html#twogroups)

The earlier [message calculation](keeping-the-use.md) allowed a process to consult two records together. We can write down a message that would have been sufficient if it could do that. What happens if the first record is already gone by the time the second arrives?

I think the example below identifies a particular function of a distinction which we could easily overlook.

**Keeping a distinction for a little longer can reduce the number of distinctions a different process needs to keep later.** This can hold when there is no obligation to remember the distinction in the end.

## 1. Two groups of senses

Each group has three positions. Two will report the same value. One is exempt and may report either value. It can agree too. We are told the exempt position in each group before the values exist. Both values can vary independently.

Suppose that later we will be asked for the common value of **one** of the groups. We do not yet know which. When we do know, we can read one position. Then we must answer. The use is specified from outside. There is no suggestion that a sense has posed a question.

There are two occasions to leave a record.

| When | What reaches the process | What survives |
| --- | --- | --- |
| First | Which position is exempt in group A | First message |
| Next | First message and which position is exempt in B | Second message |
| At use | Second message and which group is wanted | One fresh reading may now be made |

There is no other access. Neither message has to be recovered after its use. By “two messages” we mean two different possible values of one transmission. There is only one transmission at each step.

### What seems sufficient at the first step?

Two messages. If position 1 is exempt, recommend 2. Otherwise recommend 1. Whoever receives this first message can keep it together with a similar recommendation for B, using four possible second messages. If A is required, use the recommendation for A.

One first message cannot work. Fix the B exception. With every A exception still possible the last reader has no dependable A position to consult. At an exempt position the very same reply is compatible with either common value. A reply from B cannot determine the independently varying A value.

### What seems sufficient at the second step?

Three messages, **if** the two exemptions can be seen together. Send a number from 1 to 3 missing from the pair. At least one is missing, even when the two exemptions differ. In whichever group is asked for, that number is dependable.

A second message must leave at least one dependable position in A and one in B. Otherwise some required answer cannot be given. At most two A exemptions and two B exemptions can then lead to that message. It covers at most four of the nine possible pairs. Two messages would cover at most eight.

So two is the smallest first record when there is as much room as needed afterwards. Three is the smallest second record when there is as much room as needed beforehand.

### Can we use two and then three?

**No.** Here is the entire problem in one table. Call the A exceptions that get the same first message 1 and 2, renaming the positions if necessary. The remaining one gets a different message.

| First message represents | For any particular B exemption the second process must handle | Possible dependable A positions |
| --- | --- | --- |
| 1 or 2 exempt | Both A possibilities together | Only 3 |
| 3 exempt | The remaining A possibility | 1 or 2 |

No second message can serve both rows, even for different B exemptions. If it did, all three A positions could be exempt. There would be no way to use that message for A.

Every B exemption is possible in **each** row. Therefore each row needs at least two second messages, by the same argument as for A. The rows cannot share them. We need four. The two separate recommendations already attain four.

If we instead allow the first message to retain all three A possibilities separately, the next process can send the missing number, using three second messages.

| Distinct first messages allowed | Least distinct second messages needed |
| --- | --- |
| 1 | Impossible |
| 2 | 4 |
| 3 or more | 3 |

**The earlier proof imposed recovery of the first instruction. Here the need for recovery follows.** In every successful design using two first messages, the second message by itself reveals which first message was sent. The designer could forbid us to ask for that information. It would still be present.

This is a change from three to four distinct possibilities. Both fit in two fixed binary places. It matters to a three-state recipient. An account in whole binary digits alone could miss it.

[Open the complete requirements](../reports/ada-as-a-whole/Trace.html#twogroups), accept the table and select **Keep**. Under **What if the earlier inputs arrive separately?** choose which two exemptions the first message can put together. The reader lists the available second instructions and a way to use them. All 144 rows express the assumptions of the proof. No machine has been run.

## 2. Is the restriction on reading one sense responsible?

We can force a similar gap even when the last input is one ordinary bit and the reader sees it in full. Here is a [seven-row example](../reports/ada-as-a-whole/Trace.html#seven) with only one use.

| Row | First input X | Next input Y | Late reading Z | Required bit |
| --- | --- | --- | --- | --- |
| 1 | A | 0 | 0 | 0 |
| 2 | B | 0 | 0 | 1 |
| 3 | C | 0 | 0 | 0 |
| 4 | A | 1 | 0 | 0 |
| 5 | A | 0 | 1 | 0 |
| 6 | C | 1 | 1 | 1 |
| 7 | B | 1 | 1 | 0 |

Every possible pair of X and Y occurs. Every possible pair of Y and Z occurs. Every possible pair of X and Z occurs. Nevertheless only seven of the twelve possible triples occur. The missing triples are a condition of this problem. Applying the result elsewhere would require checking that condition.

**First record.** Rows 1 to 3 force B to have a different message from A and C. With two messages the only division is A and C together, B apart. The construction below shows that it works.

**Second record with full access to X and Y.** Two messages suffice. Look down the table. Each pair X,Y determines the answer already. Send that answer. Rows 1 and 2 also show why a constant message fails.

**Second record after the two-way first record.** The following are the requirements facing the final reader. A dash here means that the combination is absent.

| What the second process sees | Required at Z = 0 | Required at Z = 1 |
| --- | --- | --- |
| A or C, then 0 | 0 | 0 |
| A or C, then 1 | 0 | 1 |
| B, then 0 | 1 | — |
| B, then 1 | — | 0 |

The first three rows disagree in pairs wherever needed to prevent their sharing. They require three distinct messages. The fourth can use the message of the first. Three therefore suffice.

Here the same second message can arise from **different** first messages. The gap persists even when the earlier message is unrecoverable. We have separated two explanations of why a further distinction could be needed.

Change the order. If Y arrives first, we can even discard it and use three messages for X, since X and Z determine every required answer. To send just two in the second step, keep Y and send the answer. **Which information comes first changes the demands on the organisation without changing a single entry in the table.**

## 3. How large can the discrepancy become?

An early contact indicates one of \(n\) positions. Next we receive a whole row of \(n\) bits. Nothing is known about those bits in advance. Finally we receive the original position again. Give the bit that was at that position. Each transmission has exactly the restrictions in section 1. In particular the process that receives the row does **not** get a second copy of the position.

One fixed first message will do if the next process can retain the entire row until the position returns. Two possible second messages will do if the whole position survives until the row arrives. They are the two values of the selected bit.

Allow \(m\ge 1\) possible first messages. Then the exact least number of possible second messages is

\[
                         2^{\lceil n/m\rceil}.
\]

**Why at least this many?** Some one first message must leave at least \(\lceil n/m\rceil\) positions possible. Consider the bits at just those positions. All patterns are possible. If two different patterns gave the same second message, choose a position in that group where the patterns differ. The first message is the same for that position in both cases. The second process cannot distinguish it from any other position in the group. The final reader would have the same message and the same returning position, yet need different answers.

**Why no more?** Divide the positions into at most \(m\) groups as evenly as possible. Send the group first. On receiving the row, keep the bits for that group in order, padding shorter groups to the common length. When the position returns, its place within its own group gives the bit to read. This works without knowing the earlier group from the second message alone.

With nine positions, retaining just which of three groups contains the position allows just three bits to be kept from the row. Losing even the group forces retention of nine bits. Preserving the complete position until the row arrives allows just one bit to survive from the row.

There is **no fixed amount of memory** that suffices at both times for this family despite the separate minima of one and two message values for every \(n\). If there are at most \(w\) possibilities at either time, the formula requires \(n\leq w\lfloor\log_2 w\rfloor\) and the stated construction suffices under the same bound. The size of the middle input and the final position alphabet are allowed to grow. The calculation counts what crosses each boundary, excluding the temporary work inside a step. It does not assert the same costs for a process that can receive only one bit at a time.

Try [two positions](../reports/ada-as-a-whole/Trace.html#repeated). Change which early column comes first. If the row arrives before the position, every distinct row must survive the first step. Any position at which two rows differ could be the next contact. In this order the two separate minima can both be attained. For larger numbers use [the formula reader](../reports/ada-as-a-whole/Trace.html#bounds) and open **A position reported twice**.

**A condition worth varying.** We supplied that the same position returns. If instead the late report can bear no relation to the first position, and the required bit is still the bit at the original position, that first position must survive intact to the middle step. Otherwise choose two merged positions, one row that separates them and the same final report after either. The requirement is impossible. The calculation depends on a particular relation between the first and last contacts. It cannot explain how a system establishes that relation.

## 4. A criterion for any finite table

Call the first inputs X, the middle inputs Y and the later readings Z. A later reading list can have several entries. Fix the requirements for each use and the later permissions, including how many entries may be read in succession. Each use is possible on every admitted row. Assume deterministic procedures. The process at each step knows which step it is. There is no communication backwards or sideways.

For a set of early pairs \((X,Y)\), call **one second message sufficient** when, for each use, there is one permitted late procedure that gives every required answer across that set. This is the [earlier question](keeping-the-use.md#2-the-rule-for-an-arbitrary-finite-table). The procedure may differ between uses. Its choices may depend only on replies already obtained. A subset can always keep using a procedure for the larger set.

Here is a necessary and sufficient condition for \(m\) possible first messages followed by \(b\) possible second messages.

1. Divide the possible values of X into at most \(m\) groups.
2. Put early pairs into the same block whenever X is in the same group and Y is identical.
3. Divide these **whole blocks** into at most \(b\) collections, each of which can be served by one second message.

If any division works, send the X group, then the collection containing the indicated block. On being told the use, follow its procedure. Conversely the values of a working first message already give the division in step 1. Each block in step 2 gives the second process identical inputs. It must send one message for the entire block. The second messages therefore supply exactly the grouping in step 3. This proves the criterion.

No nesting of the two divisions is required. Two blocks from different X groups may share a second message. Recovery of the first message is forced for a given feasible first division, **even when the second transmission is unrestricted in size**, exactly if no two blocks from different first groups can share. If two can share, group just those two and give every other block its own label. This last argument does not settle recovery when the second message is limited to a specific size.

The [reader](../tools/ada_trace/stages.js) applies this rule to at most nine distinct early pairs. Keep also limits a table with different late possibilities across early pairs to six inspectable late columns. It tries each division of X, finds the blocks that cannot be split and checks them against the permitted groups already found by Keep. For a feasible division, to count the fewest second messages take one remaining block. Consider every allowed collection containing that block, add one to the count for what is left, and keep the least result. The count for no blocks is zero. The method is finite. No claim of efficiency for arbitrary tables is implied.

### When do the two separate minima work together?

Assume the whole problem is feasible. Suppose that at each **fixed Y**, every X that can precede this Y has the same set of possible later lists Z. The set may differ with Y. This is a sufficient condition, and there is no need to allow unlimited later inspection.

Take any feasible division of the first inputs. For one block from step 2, any two of its early pairs face the same Z possibilities. Their required answers at each such Z must agree. If they disagreed, a reader supplied with this block could never meet both requirements, even with all later readings. Now take a smallest second-message rule designed for full access to X and Y. For each block use the message of any one representative pair. Its procedures work for the whole block, since the permitted lists and required answers are identical. Thus even a smallest feasible first division works with a smallest second-message count.

The seven-row case lacks this condition. At Y equal to 1, A allows only Z equal to 0. C allows only Z equal to 1. Knowing that every pair of fields occurs somewhere failed to tell us that. Equal sets of later lists are sufficient, not necessary. If all answers are constant the simplest two messages, one at each step, always suffice whatever the missing rows.

### What about more stages?

At each stage consider the histories so far. Assign each to a message. When two histories have the same assigned message, extending both by the same admitted next input must put the resulting histories in the same next message. At the end each message must permit every required use.

These conditions are necessary and sufficient for any **finite number** of steps with known stages. Necessity follows from equality of the inputs available to the next process. For sufficiency define the next message on each attainable combination of old message and next input, and repeat. This defines a procedure with no access to a longer history. The argument permits different rules at different stages. A single stationary device with no access to the stage can have further constraints.

In particular, for a complete product of possible input lists, with one required answer for each full list and use and all remaining inputs readable, all the separate minima are simultaneously attainable. At each stage group histories that require exactly the same answers across the whole list of remaining possibilities. Restrict those lists to the next actual input. Identical lists remain identical under restriction. Distinct lists cannot share. This is the familiar common-continuation argument. The substantive problem arises when different histories do not admit the same future or the available procedures differ.

## 5. What have we added to the earlier account?

The [working Semantics](../sources/README.md#computational-semantics), Part VIII, lines 898–907, already requires that applying an operation to two things put together by a description must leave them together if the operation is to be defined on that description. Our [earlier account of memory](what-must-survive.md#2-what-does-it-cost-to-forget) applied this to updating a record. The [history of rises](../agenda/receipt-history/late-table.md) also used the fact that two histories already put together must continue together on a common input. This condition predates the reader.

What we have separated here is a failure of **particular** choices to go together from the impossibility that **any** choices with the two separate minimum sizes go together. The first kind can be repaired by changing which things go together. The second cannot be repaired at those sizes without changing the required uses, the available information or how it can reach the processes.

The same reasoning applies to the successive states of one individual and to a message passed between two different individuals. It cannot by itself tell us which arrangement we are looking at. For a network, a continuing connection, a delay, a clock signal or the state of another part that can also reach the next process has to be counted. Otherwise the restriction on the earlier message could have been imposed on paper alone.

The examiner supplied the permitted cases, the stages, the possible uses and the consequences required. The instrument constructed divisions, second messages and procedures on those premises. The explanations and the choice of comparisons remain ours. A capacity of a hypothetical replacement has not thereby been attributed to a recorded recipient.

## 6. Going back to two Adas

The [actual pair](what-a-partner-can-preserve.md#a-first-use-has-there-been-an-uninterrupted-pair-of-highs) with adjacent highs offers a useful comparison. Each mark is low or high. On those rules only 00, 11 and 10 can occur as the pair's state. All three can occur after four marks. For example 0000, 0001 and 0011 reach them, respectively.

Suppose we have to reproduce only A's private choice after six marks. Every common continuation is allowed. If the sixth mark is low, these are the required results.

| Pair after four marks | Fifth low | Fifth high |
| --- | --- | --- |
| 00 | Left | Left |
| 11 | Left | Right |
| 10 | Right | Right |

Three first messages are necessary. Send the pair's state after four. After the fifth mark only one bit need survive. Mark whether the pair has reached 10. After the sixth mark go right if either that mark is high **or** the surviving bit is high. A final low distinguishes the two cases, so that bit is necessary. The two separate minima work together here.

Whose bit was that? At the fifth mark A's private bit agrees in 11 and 10. B's agrees in 00 and 10. Neither bit privately records whether the pair has reached 10. The pair supplies the distinction through the incoming return and A's own state at the next step. The [old changes to the delivery](../experiments/two-adas/evidence/intervene.json) test its use. Our proposed bit describes one replacement for that service.

Now allow two marks after the fifth instead of one. The proposed bit throws 00 and 11 together. On a high followed by a low, the first finishes in 00 and the other in 10. A would have to act differently. The same bit which was sufficient a minute ago ceases to suffice **when we change the length of the activity it must support**. No amount of inspecting the bit alone can reveal which of the two pasts produced it.

See [the archived ages](when-the-records-arrive.md) for an instance where even the separate minima themselves fail to go together.
