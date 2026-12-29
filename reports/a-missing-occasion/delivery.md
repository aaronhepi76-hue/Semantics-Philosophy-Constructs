# When no message arrives

The [twelve-step study](../../experiments/occasions/evidence/Before-the-checks.txt) already asked how a missed sample could be identified. What the original design supplied was a schedule for the apparatus. We need to follow the consequences separately into the detector and into its recorder.

## A delivery can matter even when it repeats a zero

A detector holds a mark if there has been a flash since it was cleared. Read it and clear it at steps 4 and 12. Vary what happens at 8. Its recorder takes a step only on delivery. It starts low and counts deliveries. On a change it writes the distance in deliveries and how long the old level lasted.

Let the only flash be at 9. Read the three cases in [messages.csv](../../experiments/occasions/evidence/messages.csv), lines 9 to 15.

| At step 8 | Deliveries | Distance at the rise | Previous low lasted |
| --- | --- | --- | --- |
| Take a reading and lose it | 0 1 | 2 | 1 delivery |
| Take a reading and send it | 0 0 1 | 3 | 2 deliveries |
| Send a copy of the first | 0 0 1 | 3 | 2 deliveries |

No change row was written at 8. But the delivered zero advanced both counts. The next change used them. Copying the first zero has exactly the same effect here. The recorder distinguishes a further delivery without distinguishing whether it came from a further exposure. It need never read the finished rows back.

## A reading can occur and leave no usable difference

Put the only flash at 5 instead. Compare taking a reading at 8 and losing it with clearing the mark at 8 without taking the slower reading. The direct lever responds to the mark in both cases. Both leave the recorder untouched. Both leave the detector with the same lever, an empty store and the same phase.

Look at [the saved states](../../experiments/occasions/evidence/traces.json). Immediately after 8 one difference remains in the detector. Its output is 1 in the first case and empty in the second. The examiner can see that. The [next update](../../experiments/occasions/evidence/original/sense.py) overwrites this field before consulting it. After 9 even this difference is gone. Starting with either state after 8, every common continuation through these connections gives the same subsequent responses. The same argument works if the lost reading was zero.

A different comparison matters. Suppose the mark is left alone at 8. Then the last reading is high if there was a flash in **either** the middle or the last block. Clear it at 8 and only the last block contributes. Thus the last reading exposes the clearing precisely when the middle block contained a flash and the last one did not. An effect of clearing cannot establish that somebody read what was cleared.

## An entry can exist without changing what is permitted

In [series 19](../../experiments/connected/evidence/earlier/What-Ada-can-build/passage_tests.py) the recipient has two ways of grouping some earlier marks. A further contact concerns the sequence r r v. Omitting the call leaves its list of returns empty. Calling it with a mark for no value adds a return. Both groupings remain available either way.

Deliver zero through the open, ordinary connection. It clashes with a prediction of 1 and excludes one grouping. Deliver the same zero with the connection barred from removing a grouping and both survive. The [procedure](../../experiments/connected/evidence/earlier/What-Ada-can-build/passage.py) registers the occurrence before applying this restriction. The address of the attempted contact is supplied even for the empty return.

## Can a wait end without a message?

In the older circuit called [Far](../../experiments/reading-count/evidence/earlier/wire/stream.py), each tick still takes place when no positive current arrives. Set its wait to two ticks. An incoming 1 starts the wait. Two ticks of zero current complete it and release 1. Change just the last zero to 1 and the result is 2. The circuit also releases 2 if both units arrived together at the beginning. It caps the accumulated current at 2. In the 1 0 1 and 2 0 0 histories, just before the final step it has 1 and 2 waiting. Give both a final zero and the difference matters. With the stated endings each releases 2 and finishes with the same state. The earlier distinction can be lost at completion.

This follows from the specified operation. It is separate from the saved wire comparison. Suppress the tick calls themselves after the first 1 and the wait never advances in that description. Neither a missing pulse nor a completed wait establishes that some particular report was due.

**The limit.** If a process changes only on receipt, insert an outside interval that changes neither its state nor anything it will receive, including any timing cues. The next call then has the same state and input. Repeat the argument at every later call. Unlimited calculation on that history cannot distinguish the insertion. A continuing process can instead run down or recover during the interval. Then the premise fails. A zero input, an explicit failure, an unchanged input and no call are four different provisions that can happen to agree in a particular use.

[Two senses](stretches.md) · [Start](README.md)
