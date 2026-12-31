# When the return stops, has the order been lost?

31 December 2026 · [Initial question](../agenda/which-part-supplied-it.md) · [The field rule](../experiments/ada-detail/evidence/field.py)

Five sites suffice. Let the first two pulse together, then the next two. The fifth site will give the same signal to all four. Can the four respond in a way that depends on which two went last?

They can. The more interesting question is what happens **because they responded**. A change at the fifth site can alter what will be remembered without altering which of the four respond this time. We can even arrange for two apparently identical losses of memory. After one loss the order is gone. After the other, a different contact reveals it.

These are deductions from the published rule. I have not run this sequence on Ada. The rule is one we supplied. So are the initial contacts and opportunities for further activity. The consequences below were not supplied as instructions.

## 1. The five sites

Call the pairs AB and DE. Call the remaining site C. The names are for us. The rule is the same at all five sites.

- A strong contact makes a site pulse. A low contact keeps it quiet.
- At an intermediate contact, the site compares its connection to the sites that just pulsed with its connections in general. If the first average is **lower**, it pulses. It excludes itself. With nobody to compare against, or on a tie, it stays quiet.
- After all have responded, every site in a group of two or more firing together adds **one** to its total connection load. It divides that one equally among the other sites firing with it. An isolated pulse changes no connection. The previous pulse set is replaced on every step.

Start with zero loads. When a group is forced below, use strong contacts at its members and low elsewhere.

| Contact | Pulses | What follows |
| --- | --- | --- |
| Force AB | AB | The AB connection now holds 1. |
| Force DE | DE | The DE connection now holds 1 too. |
| All four intermediate, C strong | ABC | Each of A and B saw zero towards DE, below its mean of ¼. Each of D and E saw 1 towards its partner. |
| Force C alone | C | The last pulse set now tells us nothing about the order. |
| All four intermediate, C low | DE | A and B each see ½ towards C, exactly their mean. D and E each see zero, below their mean of ¼. |

Reverse the first two contacts. The first two connections are then exactly as before. Only the pulse set differs at this point. The next group is DEC. After C alone, the four sites respond with AB.

**The fourth contact is important.** It replaced the last pulses, including those that followed from the order. Something else carried the difference into the fifth contact. We can locate it. Had C stayed quiet at the third contact, AB would still have pulsed in the first history, but nobody would have increased a connection to C. After C alone, all four would have responded. Having the right pulses in the pairs did not suffice.

We supplied a sequence in which the two pairs were separate and exhaustive. Recovering the group that did not fire with C therefore recovers the group presented last. Take away that condition and the descriptions can disagree. The field does not receive the words “last” or “pair”.

## 2. Two ways of using the same return

After C alone, give all four the same intermediate contact. We can keep C quiet or have it pulse with the responding pair. In either case DE respond in the first history. Force C alone again.

- **C kept quiet.** D and E each add one on their mutual connection. Their connections to C stay at zero. They are more disposed to respond to C again.
- **C pulsed with them.** D and E each add ½ to the other and ½ towards C. They now have the same relation to C as A and B. Neither pair will respond on the next such contact.

In this second case both the AB and DE connections are 1½. Every member's connection to C is ½. All other links between the pairs are zero. The previous pulse set is C. Reverse the original order and **every part of this state is identical**. No continuation from this state, given the same further contacts, can reveal which pair went first. An outside record or a future contact correlated with the order could still tell us. This statement is only about what survives here.

Here is the surprise. Allow one return with C quiet, followed by two returns with C pulsing with the pair. Insert C alone after each. Once again neither pair responds. Yet C's connections towards A and B are ½ each and towards D and E are 1 each. Its mean is ¾.

Force A alone, then give C an intermediate contact with everyone else low. C pulses. Force D alone instead and C stays quiet. Reverse the original order and these results reverse. Neither inspection writes to the connections. We may use both in succession.

The same four quiet sites gave us no way to tell these two kinds of loss apart by asking them to respond to C again. **Reversing the direction of contact** made the surviving difference consequential.

## 3. The calculation for any two equal groups

Take exactly 2k + 1 sites with k at least 2. Call the first group X, the second Y, each of size k. Their union is everyone except C. To compare orders hold the membership of both groups fixed and reverse which comes first. X and Y are roles in the calculation.

Force X and then Y. Each member has total load 1, all within its own group. The row mean is 1/(2k). On the next intermediate contact at all members with C strong, each X member sees zero towards Y. Each Y member sees 1/(k−1) towards the other Y members. Exactly X and C pulse. Every X member now has total 2 and a connection of 1/k to C. Force C alone.

For a member i, put

    d(i) = total load at i − 2k × load between i and C.

When C alone has just fired the member responds at intermediate intensity precisely when d(i) is positive. X starts at zero. Y starts at one. The symbol d is our description of a comparison already in the rule. There is no extra counter.

Call one opportunity the common intermediate contact followed by C alone. C can be low or strong on that intermediate contact. If Y responds, its members gain one in total. With C quiet the connection to C gains nothing. With C strong it gains 1/k. Therefore

| Before the opportunity | C during it | Responding members | Change of d at each Y member |
| --- | --- | --- | --- |
| Positive | Low | Y | +1 |
| Positive | Strong | Y | −1 |
| Zero | Either | None | 0 |

X stays at zero. Once d reaches zero, neither further kind of opportunity can restore the response. Let b count **successful** returns with C quiet and j count **successful** returns with C pulsing. At every boundary immediately after C alone,

    d at Y = 1 + b − j.
    Load from C to each X member = 1/k.
    Load from C to each Y member = j/k.

In particular the number of further successful returns with C pulsing each time is exactly d. There is no fixed finite number of states that can reproduce this count for every length of history. After any number b of quiet-C returns, b + 1 such returns remain. Two different numbers b are separated by continuing with strong C until the smaller count is exhausted and trying once more. This requires the unbounded exact loads of the supplied rule. No claim about the capacity of a physical cell follows.

For the two prescribed opportunities, d is a complete and smallest description of future **counts** at the members. Equal d gives identical future counts by the table. Unequal d can always be separated as above. For the identities of the responding members we also need Y when d is positive. At zero their identities are immaterial under these permissions.

## 4. What the other end of a connection can still do

C's mean at a boundary is (1 + j)/(2k). Supply a single member's pulse, then let only C respond at intermediate intensity. The differences between its mean and the selected connection are

    member of X      (j − 1)/(2k)
    member of Y      (1 − j)/(2k).

Only positive differences produce a pulse. One site can therefore change its response to a member while that member's response to the site stays the same.

| Earlier successful returns, in order | d at Y | Next group responding to C | C after one X | C after one Y |
| --- | ---: | --- | --- | --- |
| None | 1 | Y | Quiet | Pulse |
| Quiet, strong | 1 | Y | Quiet | Quiet |
| Quiet, strong, quiet, strong | 1 | Y | Pulse | Quiet |

All three histories have **identical future member responses for every succession of the two opportunities**, including their positions. Yet from the other end we find a discrimination, its absence and its reversal. The two directions use the very same symmetric connections. Each end compares a connection with a different set of others.

When the returns run out, j = 1 + b. For b = 0 the entire stored order is lost. Each group has gained exactly once with C and once alone in its original presentation. When b is positive, a single member at a time gives C a pulse precisely for X. Even if the examiner does not know the division, a succession of these contacts recovers the membership of the first group. We supplied the ability to contact individual members. Nothing here implies that the field goes looking for them.

## 5. A stronger limit on further contact

At exhaustion each member has d = 0. What happens if we permit **any** further contacts so long as all members receive the same intensity on each step? C can receive any intensity of its own. Start with C alone as the preceding pulse.

Inductively all members have the same d and all or none have just pulsed. For a set P of previous pulses excluding the member itself, use the signed quantity |P| times the row total minus 2k times the sum of the loads towards P. Its sign is exactly the comparison in the rule. When C alone has just pulsed this quantity is d. With all members and no C it is −d, since all partners except C are included and the site excludes itself. With everybody or nobody it is zero. So every intermediate response agrees across the members. A common high or low is immediate. If C is intermediate, its neighbours previously all pulsed or none did. It is silent in either case.

When all members pulse without C, every d increases by one. With C too the increase on each connection to C is 1/(2k) and d stays fixed. With no members, nothing changes. This proves the induction.

Thus after exhaustion, **every pulse at every site agrees** for all common future member contacts across all the exhausted histories, even when b differs. The conclusion includes choices based on previous replies, provided the chooser starts at this boundary with the same information. With b positive a single nonuniform contact prepares a difference for C to detect on the **following** common probe. At exhaustion the immediate response to the nonuniform contact itself is just the forced set. The individual tests give the order, not the size of b. This is compatible with the [earlier one-site result](what-one-site-can-reveal.md), which permits individual stimulation.

Before exhaustion there is another limit. Reversing group order permutes the field after the first two contacts. Every operation commutes with that exchange if the drive on the members is common and we give the same contacts in both histories. A chooser restricted to the counts and C, with equal initial information, also meets this condition. One seeing member names could reveal the order by changing its later contacts. C's responses and the number of members firing therefore agree throughout. This includes the first two counts. A recipient restricted to those reports cannot recover the order under this drive. A member can still respond differently. Giving the recipient the early labelled inputs would change this conclusion.

## 6. What could defeat the explanation?

The preparation matters. With one extra permanently quiet site present from the outset, the X mean after firing with C is 2/(2k + 1). It is still below 1/k. The first return still works. Yet the new scaled difference uses 2k + 1 in place of 2k, so a return with C strong now costs 1 + 1/k. After k quiet-C returns, k strong-C returns exhaust Y. The original field allows k + 1. Even a rule treating a tie as a pulse makes X join the first return in the original field.

A less visible assumption is that adding the same total to a member tells us how it will respond. Both sorts of successful return add one. Their effects have opposite signs because of **where** that one went. Keeping only the number of times the member responded loses the distinction. Keeping d alone loses what C can do.

The [earlier receipt argument](what-the-recipients-retain.md) already gave exact counts under a schedule of offers and used single-member tests. The [field with two uses](one-signal-two-uses.md) already showed that timing and connection placement can matter. The earlier [picture example](../reports/representation/pictures.md) already showed the influence of quiet sites. The new comparison is the loss, persistence or reversal at C with identical future returns in the other direction, and the exact difference between loss under **all common contacts** and erasure of the order from the state.

[Can the field use this difference at C without our choosing a particular member?](did-we-fire-together.md)
