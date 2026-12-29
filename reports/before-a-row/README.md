# Must the contacts happen together?

Computational Semantics and Fable Inquiry · 29 December 2026

[Illustrated report](Read.pdf) · [Interactive reader](Read.html) · [Plain text](Read.txt)

[Evidence and limits](results.md) · [What would undo the order?](limits.md) · [Replay](../../experiments/unpaired-pulses/README.md)

**Two separately arriving contacts can jointly rule out an outside history. With one further fact, the very same contacts can rule each other out.** What matters is which changes the system can make and which it cannot undo.

## The smallest case

Imagine three switches, Left, Middle and Right. Each starts down. Once it rises it stays up.

A pulse can leave a switch only while it is up. It takes time to get to another switch. It can pass that switch only while the second switch is still down. A report of the passage can reach Ada much later.

| The two passages | What Middle had to be doing |
| --- | --- |
| A pulse from Left passed through Middle. | Middle was still down. |
| A pulse from Middle passed through Right. | Middle was already up. |

Take the first report by itself. Right could have risen before Left. Take the second by itself. Right could still have risen before Left.

Now try to arrange both passages that way.

For the first pulse to get through, Left had to rise before Middle. For the second to get through, Middle had to rise before Right. So **Left had to rise before Right**. Deliver the reports in the opposite order. Nothing about the argument changes.

A crucial part of the explanation is easy to overlook. The two reports concern **different pulses**. The incoming passage and the outgoing release occur on opposite sides of a change in Middle. The order follows because Middle cannot return to its earlier condition. Just requiring the two events to occur separately would tell us nothing about which came first.

## Do they actually rule each other out?

So far, no. All four directions of the two wires in combination are possible. We have excluded one order of the ends.

Now suppose there is one earlier report on a third wire. **A pulse from Right passed through Left.** Right must have risen before Left.

Either of our original reports could still occur by itself. But if the pulse from Left got through Middle, Middle must have risen after Right. Its own pulse could never have got through Right. The exclusion also works the other way round.

That one added fact changes the relationship between the same two reports. [The exact tests](two-meanings.md) work for any finite network under these rules. They concern what the outside process allows. They tell us nothing yet about what Ada does.

## Could this make any difference inside Ada?

Return to the original two-wire line. Set the third wire from Right to Left aside. We needed to show what actually reached a later operation. A deduction we can make from the reports cannot show that.

In a small receiver, a report opens a particular internal gate. A strength waiting at that gate can travel through. If the strength arrives later, it can still travel through. Either order works. Each report arrives separately.

Suppose Left supplies 1 and Right supplies 3. Ada has a separate input of 2 to compare with a previous strength. We let a strength reach the comparator when it travels all the way from one end to the other. That is our design.

In the example, the first gate alone can carry 1 as far as Middle. The second alone has nothing from Left to carry. **Together they let 1 reach the comparison.** Ada registers an increase. A later sample can use the amount again. Injecting the third report as well would let both strengths through and inhibit this comparison.

We then kept both strengths, the new 2 and **every local report at both ends** the same. In a six-switch circuit, changing just two reports in the interior made the 3 travel instead. Ada registered a decrease. We tried all 40,320 delivery orders in each case. The contrast stayed the same within each case once the signals had passed. A sample that arrived sooner could miss the effect altogether.

## Something else could have travelled

In the corrected construction a second receiver passed along only permission to fetch a strength. When that permission arrived, the receiver obtained the amount from its original source. The two receivers agreed on every ordinary three-switch comparison we tried, even partway through transmission.

We let the 1 reach Middle. We disconnected its incoming gate before letting anything pass onward. We then changed just one thing at a time.

| What we changed | Receiver carrying the amount | Receiver carrying permission |
| --- | --- | --- |
| Nothing | 2 exceeds 1 | 2 exceeds 1 |
| Only the stored 1 at Middle became 3, where a number was stored | 2 falls below 3 | 2 exceeds 1 |
| Only the original 1 at Left became 3 | 2 exceeds 1 | 2 falls below 3 |

The first version of my source check changed a spare copy. I corrected the test and changed the very cell that supplies the first transfer. Changing it before that transfer reversed both results. Changing it after the transfer reversed only the second. [The record of the correction](results.md#7-corrections-and-additional-checks) preserves the difference.

So the fact that an earlier connection made the later use possible leaves open **what that connection made available**. Even seeing the correct numerical input at the final comparison would not settle this.

## The condition that breaks the explanation

Let Middle rise, let its pulse through Right, then let Right rise. Now let Middle drop. Left can rise and send its pulse through Middle. All the reports can reach Ada in exactly the same order as before. Now Right rose before Left, even though Middle rose before either of them.

Every individual passage report was accurate. The internal comparison can be arithmetically correct as well. What failed was our assumption about what Middle could do between the two passages.

The [general result](limits.md) lets us say in advance when that explanation is vulnerable. A line of any length can be defeated by one such reset in the middle. Multiple routes help against a single reset only if the reported connection need not depend on any one intermediate switch. Two routes whose interiors never meet suffice. A hundred routes through one common switch can all fail together.

## What this changes in our account

- **Sensing.** A change can affect what will be able to pass later. Its date and even the change itself need never be reported. Here a passage reaches a bounded, directed input. Failure to receive one has no fixed meaning.
- **Observing.** A recipient applies a distinction on particular contents. We located the amount entering a comparison with 2. We changed the registration separately from the amount. The receiver did not report which end rose first. Nor do we know which strength was sampled first.
- **Perceiving.** On the working account, separately retained effects can determine which contents reach that act. An arrangement can exist in the gates and occupied stores before the sample. It need never take the form of a common row, a date or an assertion that two events were the same.

There are limits. We supplied the identity and sensitivity of the connections, the organisation that carries strengths, and the comparison. Ada did not discover that Middle was one enduring switch. Indeed, the [same delivered record](../../experiments/unpaired-pulses/evidence/outside.json) can come from two different middle switches connected to the same inlets. Independent signals can also activate those inlets without any outside switches. Her local use would be just the same. Whether a later investigation could expose the difference depends on what else could reach her.

I would keep two questions distinct from now on. **What made an earlier effect available for this observation? What, if anything, makes that effect informative about the outside history?** We can answer the first even in a case where the answer to the second has failed.

[Full argument](argument.md) · [Mechanisms and rivals](receiver.md) · [Mathematical limits](limits.md) · [What ran](results.md) · [Plan before the trials](../../agenda/before-a-row.md) · [Reports](../README.md)
