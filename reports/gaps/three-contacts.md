# The same three contacts, the same total wait

[Start](README.md) · [Full calculation](../../papers/which-intervals-can-matter.md) · [Shortest examples](../../experiments/gaps/evidence/pulse_reference.json)

Give Ada just three sites, numbered 1, 2 and 3. Call the strength of the connection between 1 and 2 simply the strength of 12. A site can be made active, held quiet or allowed to respond. If two sites are active they increase their mutual strength by one. If all three are active every connection increases by a half.

If 3 alone was active among 2's neighbours and we now allow 2 to respond, **2 responds precisely when 12 is stronger than 23**. At equality 2 stays quiet. It is our usual rule. The contribution from an active neighbour is the average of the recipient's two strengths less the strength to that neighbour.

## Two histories that ordinary activity cannot tell apart

Make 12 active together once or twice, with an earlier empty step in the first case to keep the lengths equal. Clear both pulse sets. Let one fifth of all strengths remain. At the end, only 12 has any strength. In A it is 1/5. In B it is 2/5.

At site 2 only the difference between 12 and 23 can affect a response. Both values are strictly between zero and one. At site 1 the comparison with the third site is the same. The two copies agree everywhere at 3.

Any common activity adding to a pair can move the relevant differences by whole units only. A triple changes no difference. There is no way to turn 1/5 and 2/5 into numbers on opposite sides of zero by adding the **same integer** to both. Neither can land on zero. Therefore the pulses agree on the next contact. Since the pulses agree, so do the increases. The argument repeats for as long as we like. This is an earlier result about [altered starting strengths](../../papers/what-one-site-can-reveal.md#theorem-3-what-changes-after-an-absolute-edit).

## Change the timing

Here are the three further contacts found by an independent calculation.

1. Make 1 and 2 active together again.
2. After an interval, make 2 and 3 active together.
3. After a second interval, permit 2 alone to respond.

Let the shorter interval leave 3/4 of the strengths in place and the longer one 2/3. During the two intervals together, any strength which was there from the beginning is halved. This remains true if we reverse them.

| Order of intervals | Final 12 in A | Final 12 in B | Final 23 in both | Which copy responds at 2? |
| --- | ---: | ---: | ---: | --- |
| Short then long | 3/5 | 7/10 | 2/3 | B alone |
| Long then short | 3/5 | 7/10 | 3/4 | Neither |

Only 23 was increased between the two waits. When 23 ends at 2/3 it is greater than 3/5 and less than 7/10. The very same site can now respond differently to the earlier histories.

We can say more than this. With the longer interval first, **no other choice of ordinary contacts before, between or after just these intervals can separate A from B**. Reversing the order of the intervals changes what can possibly be exposed.

In the units of the original difference, each ordinary unit increase can be worth 1 before the waits, 3/2 between them, or 2 afterwards, because we divide by the total fraction left at the end. All changes are thus multiples of a half. No multiple of a half falls between 1/5 and 2/5. In the other order the middle amount is 4/3 and the available steps include 1/3. This is the difference the third contact exposed.

We compared [the calculation for any list of intervals](../../papers/which-intervals-can-matter.md) with all choices of up to five further contacts on 53 preparations in the [small exhaustive comparison](../../experiments/gaps/evidence/pulse_reference.json). Five were enough to expose all the predicted differences for those nine schedules and preparations. This is no general bound. [A further recipient](position.md) shows what the difference can actually change.
