# What can a change make possible?

[Main report](README.md) · [Predictions](../../agenda/representation/growth.md) · [Corrections before the trials](../../agenda/representation/repairs.md) · [Record](../../experiments/representation/evidence/growth.json) · [Independent calculation](../../experiments/representation/evidence/change_reference.json)

## Which contacts happened while a site was still sensitive?

Take six sites g, x, a, b, c and d. Give x and c a strong contact together twice. Then use four events. At each, g first pulses alone. Next g and the named partners have strong contacts. Only x has an intermediate contact. Then clear the pulses. The sixth site affects the average even while it stays quiet.

| Order of partners | Does x join? | After clearing, which site can now respond to a fresh x? |
| --- | --- | --- |
| bc, a, b, ac | yes, yes, no, no | b |
| ac, b, a, bc | yes, yes, no, no | a |

Every site has fired the same number of times in the two histories. Even **every pair** has fired together equally often. But x gave away a third of its unit to b when it joined bc in the first history. It gave half to a when it joined a. In the other history those two contributions are reversed.

After two events, neither a nor b can respond to x. Each has a mean of 1/5. Both the third and the half exceed it. At the third event the site with the smaller contribution participates again. Its mean rises to 2/5 while the contribution from x stays at a third. Now a fresh x can make it pulse. Later, raising the other's mean to 2/5 still fails to overcome a half.

Something consequential happened while x **stayed quiet**. Other sites were changing in ways which made its earlier participation usable. Neither history contains an instruction to register a particular partner.

## Why the four final events can mislead us

The drive at x from g runs from 2/5 to 4/15 to −1/30. Substitute just the preceding positive drive at the third event, with the accumulations otherwise intact. It now joins that event. Neither a nor b responds to the final x. Restore the ordinary route and the distinction returns. Omitting the first event's update also loses the distinction. Omitting the second alone reverses it. Exchanging the six different connection values exchanges the two complete cleared states and the two outcomes.

One could reproduce those two ordinary cases by opening a gate for exactly two events. So we looked at all 24 orders. In four, the field actually opens three times. A schedule based on the sizes of those four events predicts the admissions in all 24. That particular schedule fails when we give xc three initial contacts instead of two.

A stronger rival survives this change. Call the number of initial xc contacts t, and the numbers of subsequent single- and double-partner events so far s and b. Admit x just when **6t exceeds 9s + 4b**. Count even those encounters x missed. Why does this work? In units of 1/30 the initial drive is 6t. Each admission subtracts 9 or 4 as appropriate. Once x fails to join, its actual drive freezes at a nonpositive value. The external count continues to fall. Both therefore stay closed. This holds for arbitrarily long lists with these restrictions. We checked all 24 orders with zero through four initial contacts.

Replace the second xc with xg. Every event is still the same size. In the first order the field now admits x zero times and a and b both respond at the end. The size-only rule treating the two initial pairs alike would still admit x twice. In fact x now has a strong link to g before the first event. Which partners count was hidden in the original restriction. The examiner can still supply a rule which includes exactly that information. [Counts and the countercase](../../experiments/representation/evidence/scope.json)

There is another rival. Give the examiner access to the size of the event **as it arrives**, before determining whether x joins. Open exactly twice. If the first two events have two named partners each, admit x on the first and third. Otherwise admit it on the first and second. The rival gets the **same complete final pulse pattern on all 24 orders**, including the four on which its admissions differ. It suffices to preserve which single-partner encounter x missed. Interrupt bc, ac, b, a just after ac and give the x probe. The rival gives g and a. The field stays silent. That comparison and the actual earlier participation distinguish the accounts.

That extra access matters. Suppose a rival may decide for x using only the preceding events. It must admit x exactly twice, retain the other rules and reproduce each terminal response. At a and b the final mean is 2/5. A single-partner admission adds ½, a double-partner admission at most ⅓ to either link. Each of a and b appears just once in each kind of event. It therefore responds to the final x exactly if x missed its single-partner event.

* For a, b, bc, ac neither a nor b responds. Both singles must have admitted x. The first decision is therefore to admit, before the rival can see any partner.
* For bc, a, b, ac only b responds. Given that first admission, the second must be an admission too.
* For bc, ac, b, a only a responds. Given that first admission, the second must now be a refusal, to leave room for b.

The last two histories agree right up to the second decision. No such rule using the past alone can work. The terminal imitation is real, but the ordinary site does not get the examiner's view of its simultaneous partners.

A limit remains even if the input examiner retains short stretches of history. Insert L silent frames around and between events. No window of length L can span two variable contacts. The histories have the same collection of external windows of that length, including multiplicity. The same holds for the internal pulses when restricted to any two sites. This argument works for any fixed L. We checked 1, 2, 4 and 8. It concerns totals of windows. Their sequence still differs.

## A relation used after the first difference has been cancelled

Consider sixteen sites laid out by rows.

```text
 1   2   3   4
 5   6   7   8
 9  10  11  12
13  14  15  16
```

In one field give every pair in the same row a strong contact once. In the other do this for columns. Both now see the upper left square of four dots, then intermediate input everywhere. The first produces the bottom eight pulses. The other produces the right eight. On the lower right square followed by the same intermediate input the responses are the top eight and the left eight respectively.

Now give each field the collection the other received first. Clear the pulses. All the direct additions from the pairs and squares are identical. Every site has the same total as its counterpart. The eight sites inside the two squares have 8 units each. The others have 7. An initial check wrongly expected 8 everywhere. The remaining difference is **which halves actually pulsed together**, contributing a seventh to each link inside the respective halves.

Two later probes show different things.

* **3 and 11.** Site 1 is quiet after rows first and fires after columns first. That difference already existed before the squares. It survived cancellation of the initial difference in the pair additions.
* **3, 6, 7, 9 and 11.** Site 1 initially ties in both. This remains so up to and including the second square. The second response changes its drive to −2/21 versus 1/21. The final balancing preserves those drives. Omitting just that response's write removes the later distinction at 1. Omitting just the first response's write preserves it.

The second example is acquisition relative to one particular use. In the first example the operation has found a new way to sustain a previously available distinction.

## How small could the new discrimination be?

We compared all 32,768 possible probes omitting 1. On 808, the two histories gave the same early answer at 1 and different late answers. There were 224 of size five, 180 of size six, 180 of size nine and 224 of size ten.

Why none smaller than five when the probe omits 1? For one to four hits, an early pulse at 1 means the cue missed all its original neighbours. Agreement means missing both the row and column neighbours or hitting both sets.

If it misses both, after balancing the total load to the cue is at most 1/3 + k/7 for k hits. Only position 6 can add the square's third. This is below the threshold 8k/15 even for one hit. If it hits both, at least two units are present. In either arrangement at least one of these hits lies in the same half as 1. That adds at least a seventh. Even the four-hit threshold 32/15 is smaller than 2 + 1/7, by just 1/105. Thus the answers agree. The empty probe always ties.

At five hits the threshold becomes 56/21. The indicated cue gives totals 58/21 and 55/21. The bound is attained.

It is tempting to see the five-dot case as detecting a column of three dots. Replace 7 with 15. The column triple stays. Both arrangements now give 1 a pulse. This was checked [before balancing](../../experiments/representation/evidence/comparison.json) as well as being a consequence of the load calculation afterwards. The arrangement is sensitive to **how many relevant links bring each contribution**. Our visual description can go beyond that use.

## What if the probe can change the receiving row?

Now allow 1 to be among the lit sites. The smallest example uses **three** dots. Among all 697 probes of at most three dots, including the empty one, just 1,7,8 and its transpose 1,10,14 newly separated the two histories at 1. A probe containing 1 and other sites adds one to its total and also places that unit entirely on the very links about to contribute. This changes what the comparison can reveal.

For 1,7,8 both drives are initially −7/15. Even just after the second response both sites stay quiet. But the drives are now different, −17/35 and −1/5. The final balancing adds 2/5 to both for this probe. The second crosses zero. Omit the second response's contribution and both end at 1/15. Omit the first instead and the difference remains.

Here is the more informative comparison. Stop just after the second response. Leave out the balancing. Instead give **the same additional pair 1,16** to both fields a specified number of times. On separate copies then give 1,7,8 and read 1.

| Additional contacts | Rows first | Columns first |
| ---: | --- | --- |
| 0 | Quiet | Quiet |
| 1 | Quiet | Quiet |
| 2 | Quiet | Pulse |
| 3 | Quiet | Pulse |
| 4 | Pulse | Pulse |

Before we present the test, the current drives at 1 are equal across the two fields. They are both −8/3 at zero extra contacts and both −23/15 at two. The 2/7 gap arises **on presenting 1,7,8**. The added pair has no member among 7 and 8. Each time it raises the total at 1 by one and leaves the two contributing links unchanged. Each drive thus increases by 2/15. **The difference between the drives stays exactly 2/7.** What changes is whether zero lies between them in the right way. Neither the appearance nor the disappearance of the pulse difference dates the formation or the loss of the difference in the connections.

This also gives an exact general condition for a fixed test after common forced additions. Let the two starting drives for that test be a and b with a less than b. The additions move both by the same amount h because the drive is linear in the loads for a fixed cue. Only the second fires exactly when −b < h ≤ −a. Which values of h are possible is a separate question, addressed by [the contrast calculation](../../papers/what-one-site-can-reveal.md). [Proposed check](../../agenda/representation/scope.md) · [Records](../../experiments/representation/evidence/scope.json)
