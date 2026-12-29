# What could the other operation have revealed?

29 December 2026 · [Question](../agenda/a-reading-on-each-continuation.md) · [Proofs of the limits](how-small-can-the-difference-be.md) · [The arithmetic inlet](../reports/private-kinds/README.md)

**Every comparison of earlier and later readings can be independent of a hidden starting condition. Whether two possible next readings would agree can still depend on it.** A sensor with just five states can have this property. There is an exact condition for ruling it out, even with unlimited internal memory if there are only finitely many possible marks.

## What goes missing?

Two operations, L and R. Three states give a reading of 0. They are called A, B and C in the table. D gives 1 and E gives 2. The letters naming the states belong to our account of the machine.

| State | Reading | State after L | State after R |
| --- | ---: | --- | --- |
| A | 0 | D | D |
| B | 0 | E | E |
| C | 0 | D | E |
| D | 1 | A | A |
| E | 2 | B | B |

Start anywhere. Try any sequence whatsoever. A reading always differs from its immediate predecessor and agrees with the one two steps back. This holds even if we include the initial reading. The sequence of names may be 0, 1, 0, 1 or 0, 2, 0, 2. Every comparison of two positions in it gives the same result in both cases.

Now begin at a state reading 0. Would L and R give the same reading **from there**? At A they would both give 1. At B they would both give 2. At C they would differ.

Even a recipient who sees the actual numbers and can choose operations using everything received so far cannot always settle that comparison in a single run.

* If the first operation is L, A and C have both become D.
* If it is R, B and C have both become E.

In either case there are two possible starts with different correct answers, the same readings so far and the very same remaining state. No later use of these operations can separate the two. The argument allows unlimited time, an exact memory and complete knowledge of the supplied rules. It assumes the starts are hidden except for the readings. Copying the initial state and applying a different operation to each copy would suffice. A surviving external record could suffice too. Resetting to **some** state with the same displayed 0 would not suffice.

This is a statement about what can be recovered through these particular contacts. It neither forbids a later experience outside the stated range nor gives the sensor an interest in recovering anything. [What survives a first use?](continuing-access.md) explains why the means of access belong in the statement.

## The two comparisons

Take a nonempty set of states. Every operation always acts and determines a single new state. At least one operation is available. All starts and all finite sequences of operations are allowed. The report is a mark determined by the current state. There are **k possible marks**, where k is finite. The same names apply on both continuations. The mark may be a tuple supplied by several parts. A position with no pulse can be treated as a report of silence only if that position is actually distinguishable.

Write `su` for the state reached from s on the sequence u. Read operations from left to right. Write `h(su)` for its mark. The sequences ending at a reported position are all finite sequences if the initial mark is supplied, and all **nonempty** sequences otherwise. Use that same convention in both comparisons.

1. **Within one sequence.** Fix a sequence and any two reported positions in it. Whether their marks agree is independent of the starting state. Require this for every such comparison. The positions can include the beginning only when the initial mark is supplied.
2. **Across continuations.** Fix any two permitted sequences u and v ending in reports. Whether `h(su) = h(sv)` is independent of s. Both runs begin at **the same s**. Require this for every such pair.

The second implies the first by taking two prefixes. The table disproves the converse. In particular a regularity proved for every actual sequence may fail to settle a comparison between two alternatives to what happened. An examiner's rerun grants no such access to the apparatus.

## Which hidden differences matter?

Call two states **equivalent** when they give the very same named report at the end of every permitted sequence. For instance, A and C are different even though both show 0. R reveals a 1 from one and a 2 from the other. A difference that can never alter any named report may be ignored here. If the initial report is withheld, a difference visible only before acting is also ignored.

An operation takes equivalent states to equivalent states. To check this, put that operation in front of any allowed sequence. It therefore makes sense to speak about its effect on the resulting classes of states.

**Result.** Suppose the within-sequence condition holds. Then agreement across continuations is independent of the start **if and only if no operation merges two different classes into one**. Equivalent physical states may still be merged. In the five-state example L removes the difference between A and C, while R removes the difference between B and C.

A short proof follows for finite machines. The same result with unbounded memory follows immediately afterwards.

### Why a merger defeats agreement

In a finite set of classes repeat one operation. Eventually some class returns to itself. Take a positive number of repetitions that brings it back. Call that sequence e. If the operation ever merged different classes, e cannot restore every class. Choose a class that e changes. By definition, some allowed continuation v gives different named reports from this class and its changed version.

Compare v with ev. From the returning class the marks agree. From the changed class they differ. This violates the second condition. The argument also works without an initial report, since v in that case ends after at least one operation. This direction needs no within-sequence assumption.

### Why preservation suffices

On a finite set, an operation that never merges different classes is a permutation. Any sequence u of such operations has a positive repetition count N that restores every class. Each cycle returns after its length, and a common multiple works for them all.

Compare u with v. Run u, continue to a total of N copies of u, then run v. On that one path the report after the first u and the last report have a start-independent agreement by the first condition. The last mark is exactly what v would have reported from the original class. This proves the second condition. An empty u, when allowed, already compares two points on one path.

The proof gives a possible way to act under the stated grants. It requires the ability to perform the sequences and compare their readings. A shorter calculation might suffice. For the [arithmetic inlet](../reports/private-kinds/README.md#can-the-operation-be-entirely-symbolic), add up the incoming digits on each continuation and compare the parities of those two sums. The same initial parity occurs on both sides and cancels. In this case it need never be recovered. This comparison concerns parity under the ordinary feedback law. It says nothing about equality of the amounts used by the motor.

### Why a finite range of reports is enough

Allow infinitely many internal states and finitely many possible marks. There are two steps.

* If the second condition holds, consider each sequence ending in a report as a column of marks, one entry for each possible start. Two distinct columns must differ **at every start**. There are at most k such columns, since one row has only k possible marks. A class is fully described by its entries on those columns. Hence there are only finitely many classes, and the merger argument applies.
* Suppose instead that the first condition holds and operations preserve distinct classes. Pick a single finite sequence exhibiting as many distinct reported marks along it as any one sequence can exhibit. The maximum exists since the number is at most k. By the first condition the same positions represent these distinct marks at every start. On any further continuation, the last mark must repeat one of them, and which one it repeats is fixed by that continuation. Thus the list of named marks at these representative positions determines **every subsequent report**. It also determines the report at the end of the chosen sequence. Only finitely many such lists are possible. The chosen sequence cannot merge classes, so only finitely many classes existed before it too. The permutation argument now applies.

In either argument there are at most k factorial classes, since a list of r distinct marks can have at most k!/(k−r)! values. This does not bound the internal memory a designer may supply. It bounds the differences accessible by the specified reports under these conditions. [The bound can be attained.](how-small-can-the-difference-be.md#the-number-of-different-futures)

## What changes with the available reading?

| Available reading | What follows if all within-sequence comparisons are fixed |
| --- | --- |
| Two possible marks and an initial reading | Every endpoint either agrees with the initial mark or is the only other mark. All comparisons across continuations are fixed. |
| Full state after each operation **and initially**, finitely many states | Repeating any operation returns some state to itself. Since that equality to the initial state holds everywhere, the same power restores all states. Every operation is a permutation. |
| Full state only **after acting**, finitely many states | Even this may leave a comparison between two continuations open. Three states suffice. If each state can reach every other the minimum is four. Two marks also suffice for the four-state case. |
| A coarser mark, even including the initial mark | The five-state example is smallest. A machine in which every state is reachable from every other can exhibit the same difference. Twelve states then suffice and are necessary. |

For the third case take states 0, 1 and x. Both operations fix 0 and 1. From x, L goes to 0 and R to 1. Every sequence of **reported** states is constant. The two operations disagree only at x. An initial reading would immediately spoil the premise. Counting a report at a place where none was delivered changes the problem.

## Would a bounded number of copies always do?

Two faithful starts suffice for any **one specified pair** of continuations if there is a common convention and a way to use both reports. There is no fixed bound that suffices to make **all** their comparisons available in every machine of this kind, even with three marks, two operations and an initial report.

For any n at least two, allow an unknown circular list of n independent bits with an initial pointer at any one of them. Every list state shows 0. L advances the pointer. R discards the list and goes to D if the indicated bit is 0 and E if it is 1. Now use the two pairs A,D and B,E from the first table, with one change. On those four states L does nothing and R swaps within each pair. There is no other access to the list.

On every sequence, readings agree precisely when the number of R operations between them is even. The n continuations made of i advances followed by R, for i from 0 to n−1, expose n particular bits by their readings of 1 or 2. With n copies of the original start one can compare them all. Fewer cannot guarantee even their complete **pattern of agreements**. On any such procedure, each copy can expose at most one list position. Follow its behaviour with all bits zero. Flip one unexamined position. All the procedure's readings, including what determined where it looked, remain unchanged. At least one of the required agreements changes.

Here a copy means one starting run, counting the original. The claim concerns an unknown list state and a device whose only access is through the listed operations. It places no lower bound on a recipient given the list, a distinct simultaneous inspection or arbitrary further duplication. It also does not suggest keeping all the comparisons is a general aim.

## Where the conclusion ends

* **Unboundedly many marks.** On the nonnegative integers, display the integer and allow L to send x to 2x+1, R to 3x+1. Each operation is injective and every run strictly increases. No two different positions agree. Yet L and R agree at 0 and disagree at 1. Finiteness of the observable range or a suitable replacement matters.
* **Restricted operations.** The proof uses the right to follow any sequence, often repeatedly. A mechanism that expires, accepts only some sequences or is reset between uses needs its own account. The [finite checks](how-small-can-the-difference-be.md#how-long-a-disagreement-can-hide) are deductions under the stated law. Unknown laws require further work.
* **Feedback.** If actions depend only on earlier agreements within the run and a fixed common input, the same actions are taken from all starts by induction. If actual names guide actions, the sequence itself may change. A bit with operations hold and flip passes both comparisons for fixed sequences. Hold after seeing 0 and flip after seeing 1, and the first agreement now depends on the start.

Nothing in the proof says that a judgment, an explanation or a criticism took place. It bounds what a supplied operation can expose. Whether a particular earlier reading actually contributed to a later act is a further matter, as in [the two ways of moving the rail](../reports/incomplete-inlets/README.md#did-the-earlier-calculation-itself-reach-the-motor).
