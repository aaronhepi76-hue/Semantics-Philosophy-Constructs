# Can the parts change separately while the whole keeps working?

31 December 2026 · [Work through the change](../reports/ada-as-a-whole/Trace.html#rectangle) · [Edit the diagram](../reports/ada-as-a-whole/Trace.html#passage) · [The question](../agenda/ada-as-a-whole/through-a-change.md) · [What could be known from just two divisions?](../agenda/ada-as-a-whole/from-one-division.md)

A sender and a reader work together using three messages. They could carry out the very same activity using two. Can we introduce that change one part at a time?

**Sometimes they will need four messages to get from three to two.** And a single use that is set aside for the duration of the change can make the fourth unnecessary. Once the change is complete, the use can be restored.

This is a deduction from the rules of a small example. It also led us back to a change we made to our own reader, where no extra message was needed. The difference is informative about a property of a partnership. It concerns the changes possible to one member while the other must still be able to work with it.

## 1. The six cases

| Old message | Cases that will end up together on the left | Cases that will end up together on the right |
| --- | --- | --- |
| A | A1 | A2 |
| B | B1 | B2 |
| C | C1 | C2 |

In the terms of the previous paper, we are giving the sender an earlier observation. It tells the sender which of these six cases has arisen. The reader gets a message. It can also see a mark, telling it which **pair** the case belongs to. The pair always consists of one case in each column and the two cases come from different rows. For every such pair either member can be the actual case. The reader must say which member it was.

For example, suppose the mark names A1 and B2. If the message gives the row, A means A1 and B means B2. If it gives the column, 1 means A1 and 2 means B2. Either system works. A single message cannot work. The same mark would require opposite replies. In the [literal table](../reports/ada-as-a-whole/Trace.html#rectangle) the first member of each listed pair requires 0 and the second 1. Accept the table, then choose **Keep**.

The designer has supplied the six cases, the allowed pairs and the two meanings of the replies. We could have named the cases with six arbitrary marks. Neither their present names nor the reader's knowledge of the whole table tells the reader which member of a pair actually occurred. We are studying the change between two given solutions. We have supplied both.

### The difficulty in getting started

A1 cannot move to B. If it did, the reader could no longer distinguish A1 from B2 when facing the mark A1 / B2. It cannot move to C because of C2. The same argument applies to **every case**. Nor can we prepare a different reader that would get around those six obstructions. It must still work with all three old messages in their current roles.

What if the sender changed several cases at once? The reader is required to work immediately before and after that change. It must therefore be able to handle a case which moves to B **and** every case previously at B. Moving B2 out in the very same step does not help. The very same reader, seeing B and A1 / B2, would still be required to give opposite replies on the two sides of the change.

The reader is free to change what a label means, provided it continues to work with the sender it has at that moment.

### A way through

Allow a fourth message D. Before each sender change, prepare the receiving side of the destination for the extra case. The cases that still use the source keep their previous replies.

| Change just made | A | B | C | D |
| --- | --- | --- | --- | --- |
| None | A1 A2 | B1 B2 | C1 C2 | – |
| Send A1 to D | A2 | B1 B2 | C1 C2 | A1 |
| Send B1 to D | A2 | B2 | C1 C2 | A1 B1 |
| Send C1 to D | A2 | B2 | C2 | A1 B1 C1 |
| Send B2 to A | A2 B2 | – | C2 | A1 B1 C1 |
| Send C2 to A | A2 B2 C2 | – | – | A1 B1 C1 |

In each occupied group the cases lie in one row or one column. No mark ever offers two cases of such a group. The last two groups are precisely the intended columns. The names left in use do not matter.

This is one route. Trace can return a different one. What matters is that it shows a reader ready for **both sides of each move**.

## 2. What if one use can be put aside?

Set aside record 1 only. The mark A1 / B2 can still be presented with B2. There is temporarily no demand to answer when that mark is presented with A1. A1 itself must still be served on its other mark. All six early cases, both completed arrangements and the least number of final messages remain the same.

1. Prepare B to take A1. The only objection was the reply just set aside. Move A1 into B. A now contains just A2.
2. Put B2 and C2 with A2, one at a time. A is now the second column.
3. Consolidate the first column. For example move C1 to B. This leaves C empty.
4. Prepare the final reader for the restored demand and restore it. A1 and B2 now have different messages.

Three labels suffice. This route keeps every other reply correct before, during and after the change. No permanent loss is necessary.

Try it by choosing **Set aside record 1**. Hiding a recorded reply would be different. Lack of knowledge about the reply gives us no permission to drop the obligation. Nor is a pulse being physically prevented from travelling. No claim about neural inhibition or the value of forgetting in general follows from this example.

### What if we cannot get the old use back?

There is a trap in the word “temporarily”. First find an arrangement which works when one requirement disappears. Will it work if that requirement returns? Go back to [the other six rows](../reports/ada-as-a-whole/Trace.html#repair) and leave out row 4. Here there are four early cases. The case C no longer has to give 1 on Centre. A and B can keep their old message. C can now join D. This gives two groups.

Restore row 4. C and D would have to give opposite replies to Centre. No revision of the reader can do that with the new grouping left intact. Yet A with C, and B with D, was a working division into two groups all along. A route to this division is still available with three labels.

We now make two separate checks. Does the **particular destination we reached** admit a reader for all the restored uses? And if we knew all along that the use would return, **could we have reached a suitable destination** under the same temporary release? In the second question we require the fewest final labels for the original full task. We keep that end condition the same with and without the interruption. The first check can fail and the second succeed.

In either case, the arrangement at the beginning must also be able to handle the full task. The designer can prepare a different reader once the obligation is lifted and must prepare the full reader before it is restored. In the rectangle both checks succeed with a capacity of three during the temporary release.

## 3. When is a single move enough to understand all changes?

Fix a finite list of early observations. Each has one or more possible continuations. The sender sees just the early observation, including every difference we agree it can consult afresh. It sends one of K distinguishable values. The reader sees the value and the use required. It can consult the permitted late fields according to the specified rules. A use requires its own exact result on every listed record. The old and intended assignments of early cases are specified up to the names of the values.

One service finishes before the next change. There is no earlier signal in transit, external instruction to synchronise a simultaneous switch, or continuing private state by which a recipient could tell before from after. Between two services the designer can replace either the sender or the reader. The reader's procedure can be chosen separately for each message and use. This independence concerns the **rules we allow**, regardless of whether a particular physical apparatus has room to implement them.

Call a group of early observations admissible when one message can serve all their required uses with those late permissions. Every subset of an admissible group is admissible. Under the conditions above, **all possible changes of rule can be examined by considering moves of one early observation at a time between admissible groups.**

* A reader change leaves the division of early observations alone.
* If one reader works with two senders, it works with any sender which, for each early observation, uses either former assignment of that observation. All possible uses and continuations of that observation are covered. Thus even a simultaneous reassignment of many early observations can be broken into single moves.
* Conversely, suppose one earlier observation moves and both divisions are admissible. Prepare the new procedure for the destination message while preserving the old procedure for the source and all the others. Everything previously at the destination is still there, so this change of reader works already. Now move the observation. The unchanged source procedure still works for everyone left there. This also covers an empty destination.

A message can be renamed consistently in the mathematical account without attributing a renaming operation to the machine. Carry the physical labels forward when exhibiting the moves. Up to names, two identical divisions have the same possible future moves. The proof uses freely assignable readers. It can fail if two messages must always use the same procedure, a particular reader can never be changed, or there is a bound on the reader's total program.

In testing a move, test **the entire destination**. A familiar caution from [Keeping the use](keeping-the-use.md) is that one late inspection can distinguish any two of the three cases 00, 01 and 10 that need different answers, while it cannot give the respective answers 0, 1 and 1 on all three. If we read the first place, 00 and 01 are confusable. If we read the second, 00 and 10 are. A test which objected only to pairs would admit a move the reader could never implement.

In mathematical language, when the only obstructions are pairs this is the problem of changing one proper graph colouring into another one vertex at a time. More generally, a forbidden set of observations must never all be given one colour. This is the corresponding hypergraph problem. Our use of these familiar problems is to locate, and state conditions for, the passage from changes in two procedures to changes in an assignment. No priority claim is intended.

## 4. A general limit

Suppose the old arrangement uses r labels and an intended working arrangement uses c. Then

\[
             \text{at most }r+c-1\text{ available labels suffice during the change.}
\]

Take c minus one fresh labels. Move all the observations belonging to the first c minus one intended groups to their respective fresh labels, one observation at a time. Each destination grows within an intended group. Each source shrinks within an old group. Only members of the final intended group remain on old labels. Gather them on any one of the old labels still in use. Section 3 supplies the readers.

This limit can be attained. Take a full rectangle of r rows and c columns with one early case per square. For every pair outside a common row or column, provide one late mark which can follow either of those cases and requires different replies. No other case gets this mark. Any one group with two cases of a row in different columns is now confined to that row. An outsider must have a different column from at least one of the two. The same argument holds for columns. We use at least two rows and two columns.

Consider the **first** time one row has no two cases sharing a label. It now needs c distinct labels. Each of the other r minus one rows still has two cases sharing some label, since only one case moved. This label is confined to that other row. All those labels are additional. We need at least \(c+r-1\) at once.

When \(r>c\), this applies even to the looser demand of reaching **any** smallest arrangement. Each group fits inside a row or column, so it has at most r cases. To cover all rc cases with c messages, every one has to cover r cases. Only whole columns can do that. Fewer messages cannot suffice.

| Old rows | Final columns | Capacity that can be forced | Binary places before | Binary places during |
| --- | --- | --- | --- | --- |
| 3 | 2 | 4 | 2 | 2 |
| 4 | 3 | 6 | 2 | 3 |
| 5 | 4 | 8 | 3 | 3 |
| 6 | 5 | 10 | 3 | 4 |

For a smaller destination the number of extra labels can grow without bound, but the capacity is less than twice the original number of labels. **One additional binary place always suffices** with unrestricted use of the bit patterns. Sometimes an unused pattern is already available. This says nothing about the cost of making a physical change possible, the size of a reader or how a designer might find the route.

### Remove just one requirement

In a full rectangle with at least two rows and at least two columns, put aside the reply at one end of just one pair mark, keeping the original column division as the destination. Keep every early observation in the sender's domain. For two rows and two columns the one released reply would otherwise be that observation's only record. One can supply that observation with a separate harmless mark as well, before and during the change. This imposes no restriction on sharing. If the observation disappears from the table altogether, Keep leaves the restoration question open. In the square example staying with the original two rows would already suffice if any smallest division were allowed. The specified destination matters here. The least possible capacity during this change goes down by **exactly one**.

For sufficiency, use c minus two fresh labels for all columns except the two in the pair. What remains on the r original labels has just two columns. Call the pair A1 and B2. Transfer A1 to B, which is now permitted. Collect the whole second column on what is left of A, then gather the first on B. Reimpose the requirement after preparing the missing reply at the destination.

For necessity, take a hypothetical route for the reduced task. Give the affected early observation one further label all to itself. It can now receive its original responses throughout. To start, separate it from its row. Follow the reduced route for the other observations and then put it into its intended column. Every intermediate group on the reduced route with that observation removed still works for the full task on its remaining cases. This would give us the original change with just one more label. The full rectangle requires \(r+c-1\), so fewer than \(r+c-2\) cannot work even with the temporary release.

This last argument is more general. If a relaxation concerns only d distinguishable earlier cases, and each can still be served on its own under the original permissions, a route using K labels after relaxation implies one using at most \(K+d\) throughout for the original task. Both original endpoints must work, and the early cases must still be distinguishable for the sender. Restoring a whole field of late access, changing the sender's information or allowing two parts to change together would be different interventions.

## 5. What can we infer if we know only how the two arrangements overlap?

The designer may know that both arrangements work without knowing which other arrangements work. Make a diagram with r rows, one per old group, and c columns, one per intended group. Occupy a square if at least one earlier observation belongs to both. Leave all other squares blank. There are no empty rows or columns. The [editable diagram](../reports/ada-as-a-whole/Trace.html#passage) uses a letter for a group still in its old row and a number for one assembled by column.

Here is an exact guarantee. For a selection S of rows, write \(N(S)\) for all the columns with an occupied square in those rows. Count

\[
          F(S)=r-|S|+|N(S)|.
\]

Start at no rows selected and end with all rows selected. One step adds or removes a single row. For each route take the largest count on the route. Let W be the least of those largest counts.

**W is sufficient for every problem with these two working divisions. Some problem with just these intersections requires W.** This second assertion allows us to vary the possible late marks and required replies. If we know more about them, the capacity actually needed for a particular problem can be smaller.

### Why it suffices

At S, leave the unselected rows whole. Gather the selected rows into the columns they touch. These are all parts of known working groups. The count of messages in use is exactly \(F(S)\).

Now add a row. Send members to the columns already in use first. If new columns are needed, reserve the row's own message for **one** of them. Send each remaining new column to a fresh message. At most the greater of the old and new counts is needed. The final members left on the row's former message belong to that last new column. If no new column is needed, the row's old message empties. The same steps can be reversed to remove a row. Multiple observations at an intersection can be transferred one at a time.

### Why the guarantee cannot be improved

Consider again a separate pair mark with opposite replies for every two observations outside a common row or column. Allow a private late mark for any observation that would otherwise have no continuation. These conditions preserve both given divisions. No help from other groups can be presumed.

Choose once and for all one representative observation in each occupied square. During **any** proposed change, let S now be those rows in which no two representatives have the same label.

* Each row outside S has a repeated label confined to that row. These require at least \(r-|S|\) different labels.
* Among representatives in S, a label can occur in only one column. Two in different rows and different columns conflict. Two in one row and different columns are excluded by how we chose S. Thus the representatives in S need at least \(|N(S)|\) labels. None of the labels confined to the rows outside S can help.

Together these require at least \(F(S)\). Moving one earlier observation changes S by at most one row. Initially S contains precisely the rows with a single occupied square. Add these rows from the empty set first. Each addition introduces at most one column, so the count never exceeds r in this preliminary sequence. In the final division every row belongs to S. Disregard repeated selections. We have a route of the stated kind, so at some point at least W labels are required. This proof allows detours, spare labels, groups made from only part of an intersection and arbitrary changes of reader.

One consequence is easy to use without any search. The full worst case \(r+c-1\) can be forced by these intersections **exactly when every square is occupied**. If a square is missing, start with its row. That step uses at most \(r+c-2\). At every later step in an order that adds one row after another, at most \(r-2\) whole rows and c columns are in use. In the full rectangle every first row already requires \(r+c-1\).

### What further information can change

Return to the six cases. Removing the first requirement still leaves both observations A1 and B2 in the table, so **every intersection is unchanged**. The column division is still the only smallest one up to names. The six conflicting pairs formed a cycle of length six, alternating columns. Removing one conflict leaves a connected path. Along the path the two labels must alternate, which fixes the division. All three old groups still conflict in pairs. Even knowing the old and final divisions and knowing that no two whole old groups can merge leaves two possibilities for the passage between them. On the full table four labels are required. On the reduced one three suffice.

## 6. A change to our own tool

We have an example at the other end of the scale. In the [previous paper](why-split-a-group.md), the old second instruction used 23 different messages. One possible replacement needed 22. One old message, 4, contained two situations. One could go to 19 and the other to 23. Each other old group remained whole. Here the diagram alone promises no extra label will be necessary. First select the 22 rows that each meet only one column. No step adds to the count. The remaining row can then release its two cases to destinations already present.

There is a distinction between writing the two final instructions down and making them work in succession. In the completed replacement, the replies to 4 have been retired. Sending the reader that replacement first would leave the sender with no assured reply for the two cases it still sends as 4. [Inspect the intermediate reader](../reports/ada-as-a-whole/Trace.html#regroup) under **Can one part change at a time?**

| Step | Number in use | Required comparisons preserved |
| --- | ---: | ---: |
| Extend the replies to 19 and 23. Keep 4. | 23 | 5,832 |
| Move the first case out of 4. | 23 | 5,832 |
| Move the second case out of 4. | 22 | 5,832 |
| Retire the unused replies to 4. | 22 | 5,832 |

[The checker](../tools/ada_trace/age-check.js) verifies each of these intermediate instructions on the source comparisons.

### Two destinations with 22 messages

The four steps above lead to the repair with only one old group split. The ordinary working rule shown in [The order of access](../reports/ada-as-a-whole/Trace.html#ages) was reached by a different construction. Look at lines 357 and 2752 of [later.csv](../experiments/late-reading/evidence/pairs/later.csv). The first has E in the group 5 or 9 and retained ages 4 and 5. The second has E at 6 and retained ages 4 and 6. Both come from old group 8. Both still receive 8 in the single-split repair. The ordinary rule sends them to 16 and 20 respectively. Renaming the messages cannot change that difference.

Does the same capacity suffice to reach the ordinary arrangement? Yes. First take the 17 old groups each wholly contained in one new group. Then take 4, 8, 9, 12, 15 and 16. After each of these six transfers, the occupied counts are 22, 22, 23, 23, 23 and 22. Trace now checks this second route separately. There are 22 preparations of a reader for a destination and 28 moves of individual early situations. Thirteen preparations already have identical entries, five add entries, two withdraw entries and two replace previously specified replies. At each of these 50 steps it checks the required replies on all 5,832 lines. Physical slot numbers are kept apart from the names used in the ordinary list. The two destinations have the same capacity and the same answers, yet different assignments.

A [further check](which-reply-changes.md) follows each combination of slot and later reading. It asks which replies ever **have to** change, including changes that are undone before the end.

As in the preceding study, the order of access and the messages belong to our reader of the records. We constructed these intermediate rules after the original work. The earlier Ada never received them.

## 7. How to challenge the result

[Trace](../reports/ada-as-a-whole/Trace.html#rectangle) asks whether we can reach **any smallest division** from a given working old rule. When the table is small, the tool keeps a list of divisions that can be reached by moving one earlier case. The search omits message names, but carries actual labels forward when displaying the moves. If it needs more capacity than the starting arrangement, inspect the list for one less. It contains the start, it contains every legal move out of every division on it, and it contains no smallest division. A missed legal move or a missed smallest division would defeat that certificate. A failure of the prepared reader on even one old or new case would defeat a proposed step.

If a smaller rule can be supplied from whole old groups, we can simply transfer those groups into their respective destinations, one case at a time. In particular, if every early observation has the same late possibilities, two observations that can share must have identical required answers at every such continuation. All observations with that same answer table can share the reader of one of them. Provided the use is possible to begin with, old groups can be consolidated directly. Different restrictions on the allowed continuations play an essential role in the six-case obstruction.

When the obligation is to return, we perform a second search through the groups that work on the reduced table. We now stop only at a division that serves the whole table at its full-task minimum. The full set of replies need be possible only at the start and end. Some divisions on the reduced table may already use the desired number of labels or fewer, yet fail the test of restoration. A successful route with no temporary release also works with one. Thus a higher capacity for the planned return than for continuing to serve everything would expose an error.

The diagram asks about **a specified destination** under just the two known divisions. For a proposed W the tool gives a path and, when the endpoints allow it, all subsets reachable with one fewer message. It can tell us what follows under incomplete information about the possible groups. It is no substitute for the first calculation on a particular table.

[The procedure](../tools/ada_trace/transition.js) and [independent software checks](../tools/ada_trace/transition-checks.js) use finite tables, including the limits stated in [the guide](../tools/ada_trace/README.md). The mathematical statements have no nine-case limit.

## 8. What can emerge here?

The partnership can constrain the process of replacing its own organisation. Either part can be freely rewritten between services. The parts together can nevertheless have no way from one working arrangement to another under their present capacity and duty to preserve all replies. What blocks the change depends on their relation, the admitted continuations and the order of revision. It is not a measure of the intelligence of either part.

That changes what I would look for in an account of reasoning. If an earlier practice becomes a subject for criticism, can a proposed alternative even be tried beside it? What must remain available to compare them? Could two existing parts take up their new roles separately? Is there some independently identifiable use that could be interrupted and restored? A failure to make the change need not mean that the alternative was never conceived, or that the system lacked the information to describe it.

The last inference has limits. Here the designer already knows both working arrangements and can alter either role. One joint replacement, an additional signal or the suspension of all obligations between the arrangements changes the question. The result does not show that Ada has conjectured anything, that an interruption is good in itself, or that every change of mind involves such a difficulty. It tells us what a specified act of revision could require **even after the thinking needed to propose it has been done**.
