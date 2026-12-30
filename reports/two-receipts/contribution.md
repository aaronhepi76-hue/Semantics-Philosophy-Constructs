# What still depends on the earlier signal?

Suppose I tell you that Ada had two ways of making use of an earlier signal, and that one has gone. You might expect me to point to something she can no longer do. In this example I cannot do that by showing you her ordinary responses. Both continue.

## How to tell

Consider four sites. Call them S, A, B and C. We give S an opportunity to send a signal. S actually sends it. A and B respond. We make C active at the same step.

When two sites are active together the connection between them increases by one. When three are active together the increase is split. Each site assigns a half to each of the other two. In our example AB, AC and BC each gain a half.

Before either further use, make A active with S, then B with S. Give a new S signal and let A respond with B and C high. Then make B active with S and C twice. Give a fresh S and let B respond with A and C high, then make A active with S and C twice. Both A and B respond to their new S signals. The paired contacts in between matter. Without them B could respond even without its original receipt. Each response changes connections again. At this point we already have a way of asking what has been used.

* Repeat the whole sequence and prevent the original signal reaching B alone. A still responds at its opportunity. B stays quiet at its own.
* Prevent it reaching A alone and the consequences exchange places.
* Let both receive it. Undo just the original half increase on BC afterwards. Again A responds and B stays quiet. Undo the original AB increase instead and **both** stay quiet.

Sharing one necessary change is compatible with having two effects we can vary separately. There is another important detail. Withholding the signal at B means that A and C were active alone and gained a full unit between them. Removing the BC half after everyone responded leaves AC and AB with a half each. Those are different pasts. At this point they give the same later A and B responses. There is an important difference in how we can produce them. Withholding at B can be reproduced by giving B a low contact. Removing a single half leaves two half-integral totals. No ordinary group from a blank field could do that, since each participant always gains a whole unit or nothing.

## How to make it stop mattering

With a single sender, an intermediate contact gives B a pulse only if the connection to the sender is **below** B's average connection. Equality leaves B quiet. In this construction a particular contact brings B, S and C together. This increases the connection to S by more than the average rises. It makes another signal from S less effective. Call this a reducing contact.

A and B have each already responded once in the ordinary history. Exercise A again. Now put two, one or none of the two reducing contacts for B before B's next opportunity. Give any outstanding contacts immediately afterwards. Keep everything else the same, including the order in which the two recipients have their opportunities.

| Reducing contacts before B | Ordinary B | Undo the original BC half | Withhold the original arrival at B |
| --- | --- | --- | --- |
| Two | Responds | Quiet | Quiet |
| One | Responds | Responds | Quiet |
| None | Responds | Responds | Responds |

Read **across** each row. With two contacts in place, both the delivery and that particular half make a difference. With one, the delivery still makes a difference even though that half has become dispensable. With none, neither makes a difference at this response. A continues to require its own original delivery in every row.

In the ordinary history the complete arrangement ends in the same state in all three orders. It follows that **no subsequent ordinary activity starting there could tell which order occurred**. The dependence was a fact about how that history would have differed had an earlier event changed. There need be no record of this fact left inside.

## Why the difference lasts

A newly effective B changes its own future input. In the comparison missing the original BC half, one early reducing contact lets B respond. Let that response occur, then replace its changes with the changes a quiet B would have allowed. The next B use falls silent again. Removing just the new BC half leaves enough for it to continue.

We followed the altered order by 40 more pairs of activities on each history. The [calculation](../../papers/one-signal-two-uses.md) says why the contrast continues however often we repeat those complete activities. The order still matters. Take the last row, just after both delayed contacts and the remaining contacts have occurred. B now responds even without the original delivery. We can restore the difference **at the very next B read**. Bring one reducing contact for B forward from the next A activity. Bring both forward and even the original BC half matters again. These are deductions from the final inputs. The examiner changed the order again.

We also checked every order of a small collection of these steps. In 11,288 of 207,900 orders all specified contrasts held. Another 27,232 kept all the original delivery effects while losing at least one specified dependence on a half increase. They are exact counts of the chosen orders. There is no reason to take them as chances that Ada will remember.

[Recorded orders](../../experiments/two-uses/evidence/order.json) · [Contact changes](../../experiments/two-uses/evidence/moving.json) · [What a missing response allows](silence.md)
