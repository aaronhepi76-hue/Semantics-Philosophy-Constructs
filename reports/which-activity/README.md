# Which activity should stop?

1 January 2027 · Computational Semantics and Fable Inquiry

[Offline edition](Read.html) · [Plain text](Read.txt) · [Why we changed the question](../../agenda/which-activity.md)

**Could Ada interrupt exactly the right activity while being unable to say what she registered there?**

Yes, in a particular construction. Even after the interruption the part that directed it can be unable to tell which of the earlier comparisons gave Same and which gave Different. If another part can later inspect the effect of a different comparison, it can sometimes recover the one we were interested in.

That gives us a way to separate three things we had come close to treating as one.

1. Something that happened earlier makes a difference now.
2. Its effect reaches the particular activity concerned.
3. A later part registers which comparison was actually made.

The new results below are deductions about possible machines. We have earlier records of the first kind of effect. We have no new observation of Ada recognising her own past.

## 1. Why the earlier question was too easy

Suppose two earlier comparisons both gave Same. Each first reading was 0. The second readings were 0 and 1. Each second reading comes back later from memory. One comparison was wrong. Stop the activity that began with that comparison.

Now exchange the second readings. The other activity must stop. Leave the readings alone and change both settings to Different. The required stop changes again. We thought this would make the connection to each particular comparison matter.

It need not. If the second readings already go back to the right activities, use either earlier setting to operate a common switch. On Same stop wherever the local return is 1. On Different stop wherever the return is 0.

Why did we miss this? With opposite second readings and exactly one mistake, **the two actual settings have to agree**. Our proposal left a common switch sufficient. We still need to explain what connects the returns to the activities.

There is a related danger. Even a single unchanging pulse can have different effects at two differently prepared gates. If we want to claim a distinction reached the sender, we must rule out every common command that could succeed under the actual conditions at the gates.

## 2. Give the returns somewhere else to go

Start four independent activities, A and B in the top row, C and D in the bottom row. Each comparison sets one of two paths, Same or Different, and starts its own activity. The activities are already in progress and separately interruptible before any test.

As before, each first reading was 0. Each actual setting could be wrong. Seal the old second reading at its starting position. There are two 1s and two 0s. Nothing or just one thing went wrong in the earlier comparisons. Let the four sealed pieces move.

The part controlling the stops has limited senses. It gets three kinds of contact.

1. **Before movement**, it can tell whether the number of Different settings is even or odd, both overall and separately in the lower row and right column. Two and zero feel the same to these switches.
2. **During movement**, it feels an exchange within one row or within one column. It cannot tell which row or which column. It feels nothing if the whole square is flipped left to right or top to bottom.
3. **After movement**, it can tell whether there are evenly or oddly many 1s in the lower row and in the right column. The same two pieces as before carry the 1s, wherever they have moved.

It receives no intermediate counts, individual marks, addresses carried by pieces or feedback from successful stopping. We supplied the starting relation between each activity and its piece. The part must cope with what happens to that relation afterwards.

## 3. What could survive all that movement?

Suppose one setting differs from the other three. The two initial half readings locate it, even though they do not say which setting it had. An odd total tells the part this is the one-mistake case. An even total means let everything continue.

**The exceptional activity is correct.** Start with two of each reading. Change one comparison. Its former partner is left alone with the unusual setting. The mistake is at that partner's companion.

Which two pieces had equal readings? There are only three divisions to consider.

| Division | One pair | Other pair |
| --- | --- | --- |
| Rows | A and B | C and D |
| Columns | A and C | B and D |
| Diagonals | A and D | B and C |

An exchange in either row leaves Rows alone and exchanges Columns with Diagonals. An exchange in either column leaves Columns alone and exchanges Rows with Diagonals. A whole flip changes none of the three divisions.

Let each pulse exchange two of three connections. The resulting wiring takes the final division back to its original one. Send a stop to the other member of the exceptional activity's original pair.

### A difference made by order alone

In both histories below A registered Different. The others registered Same. The two 1s finish in the upper row. In each history we exchange the lower row once and the right column once. Only the order of these two pulses differs **at the receiving part**.

| | Row then column | Column then row |
| --- | --- | --- |
| Original 1s, visible to us | A and C | A and D |
| After the first exchange | A and D | A and B |
| After the second exchange | A and B | A and B |
| Follow the connections back from Rows | Diagonals, then Columns | Rows, then Diagonals |
| Who was paired with A? | C | D |
| Which activity stops? | C | D |

[The construction](../../papers/stopping-without-the-setting.md) shows how each contact changes what the next one can do. A memory of the entire sequence could produce the same ordinary result. Substituting the other arrangement of the three connections before the final contact would distinguish the proposed use from a mechanism that ignored them and consulted a separate record. We have not made that intervention.

## 4. What did the part that stopped C learn about C?

Reverse every setting and every stored bit in the first history. A is now the only Same. The 1s finish in the bottom row. The starting and ending switches all give exactly the same signals as before. So do the movement contacts. C is still the right activity to stop.

In one history C registered **Same**. In the other it registered **Different**. Every signal that reached the stopping part agrees. Its own stopping response agrees. Nothing it can deduce from that record alone will settle what C registered.

There is a second freedom. Flip the whole square at the end, in either or both directions. Nothing the stopping part receives changes. Pick one final position. Its piece could have started at **any of the four activities**.

Yet the relations between the pieces cannot change just any way. If we list every possible origin beside each position, all four lists say exactly the same thing. They lose which combinations can occur together. That is precisely what the six possible arrangements of the three connections preserve for this use.

The construction also works with eight activities, then sixteen, and so on. At eight sites, even with one mistake the two settings occur three and five times. The two readings occur four times each. The solution survives the loss of a unique exceptional setting.

## 5. Now let another part return to memory

Give it a different job. At C there were two possible paths. Service has to go to the one that **actually** got set, whether that comparison was right or wrong. The setting at C can no longer be inspected.

At the start we retained whether the number of Different settings in the lower row was even or odd. That says whether C and D agreed. Now let the service part sense just the effect still present at D.

- If C and D agreed, register at the service switch what D gives now.
- If they differed, register the opposite.

In the two histories just considered, the lower row had an even number of Different settings. D gives Same in the first history and Different in the reversed one. This lets the service part register what C **actually** did. It can keep that result after contact with D ends and use it to direct service.

What happened at C had already contributed to the earlier record of agreement. Reading D would be useless on its own. Reading that earlier record would be useless on its own. Together they can give us something neither supplies individually.

**A fresh observation of one memory can restore access to an earlier comparison made somewhere else.** The condition is that an appropriate relation to it has also survived. A new comparison of the original readings could just repeat the correct answer and miss the mistake entirely.

How much additional contact does this require? With the particular switches and access above, four activities require one other contact in the worst case. Eight require three. Sixteen require seven. The [general proof](../../papers/stopping-without-the-setting.md) gives half the number of activities minus one, even when the next inspection can depend on all earlier replies. It also shows why losing three further records out of eight can leave this use intact in one arrangement and destroy it in another.

These numbers would change if the service part could sense a different property. For example, let it know the precise number of Different settings. With exactly one mistake and half of the old readings equal to 1, a count above half means the mistaken activity registered Different. Below half means it registered Same. No further contact is needed for that particular use.

## 6. When must the correspondence survive?

We separated a mathematical question from the particular mechanism. Suppose a first part can preserve something about the route alone. Only afterwards do the complete settings and complete final readings become available to the next part. There is no other access to the route. The next part controls fixed stops. All permitted contents must work on each possible route.

| What must the part cope with? | How many different preparations about the route are required? |
| --- | --- |
| Four activities, two returned 1s, one discrepancy | 6 for the 24 routes |
| Five activities, three returned 1s, one discrepancy | All 120 |
| Six activities, three returned 1s, one discrepancy | 144 for the 720 routes |
| Any number of activities, one fixed nonconstant count of 1s, up to two discrepancies | Every route |

With two 1s and just one Different, there is an even stronger result. Suppose before the contents arrive a single return position is still free to have **every possible origin**. To guarantee the right stop, the number of activities has to be a power of two. The remaining correspondences must have a particular form. After suitable naming, each changes the same selection of binary coordinates at every position.

We got this constraint by asking which changes could leave the response correct. A square or a cube was not assumed in that proof. It does not follow that a real machine contains anything shaped like either. [The proof and its limits](../../papers/how-much-of-the-route.md) include the cases in the table.

The demand matters. Keep the same four-place sensors and reverse only the earlier settings in the first example. Three settings are now wrong. The part still stops C. It has just stopped the only activity whose setting was right. Its senses have reported their assigned properties accurately throughout.

## 7. Where this leaves the inquiry

**What we supplied.** One act per position, continuity between that act and an ongoing activity, faithful storage, restricted movement, contacts sensitive to particular relations, limits on discrepancies, the operations that change connections, and what counts as successful interruption and service.

**What the proposed machine would form before use.** The movement pulses would leave one particular arrangement of the three connections. Only when the final contacts arrived would that arrangement direct the stop. Further access to a surviving effect elsewhere would let a later part set a switch for the earlier comparison. No new run has established that a previously built Ada does these things.

**What the old records show.** In the [plate study](../using-a-repeat/records.md#4-an-internal-recipient-can-use-the-result) a repeated signal at a place could mark a plate. Cutting delivery left the repetition detected and the plate blank. The [program](../../experiments/second-use/evidence/uses.py) already included the place in the comparison and in the address of the cell it set. The [anonymous report study](../which-arrival/README.md) instead used constraints on which arrivals could still have reported. Both are relevant. Neither ran the construction above.

**What an interpreter can still dispute.** The later part can also be described as responding to a present contact at D and to a surviving relation. Calling this a memory of C adds a historical interpretation. We have specified how to use the distinction and how the use could fail. We have given Ada neither a reason to doubt a rule nor an ability to recognise a comparison as her own.

[Two other ways to obtain the effects](../../papers/what-the-gate-receives.md) show why it matters where a distinction is available. An automatic gate can use the ages of arrivals to establish individual routes under a restrictive travel law. A further gate with a separate contact can use an instruction that identifies neither the drive nor its setting by itself.

**The next question I would ask** is what happens when the same place makes two comparisons while consequences of the first are still in use. We have so far let the identity of the place stand in for the identity of the act. Can a later contact distinguish which act affected which activity when that shortcut is gone? That is a question about preserving an occasion. It belongs before attributing any recognition of ownership.
