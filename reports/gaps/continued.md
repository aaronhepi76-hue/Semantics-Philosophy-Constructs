# Why can losing a change matter when the response stays the same?

[Main report](README.md) · [Predicted differences](../../agenda/gaps/recipient.md) · [Corrections before trial](../../agenda/gaps/limits.md) · [Evidence](../../experiments/gaps/evidence/uses.json)

Suppose 1 sends a signal on two occasions. At the first, 2 responds. At the second, 2 stays quiet. We prevent a change which would normally accompany the first response. The two responses still look exactly the same. Yet when the activity repeats, **neither works again**. The sender continues as before.

Here is why that can happen.

## Two opportunities on one history

Prepare 12 twice and 23 four times. In A leave the next four contacts empty. In B make 13 active four times. Clear the last pulses in both. Let a fraction c of all the strengths remain. This is the only waiting period.

A single opportunity consists of making 3 active, letting 1 respond alone, then letting 2 respond alongside active 3. We repeat the following sequence.

1. Give the first opportunity.
2. Make 12, 13, 12 and 13 active in that order.
3. Give the second opportunity.
4. Make 23 active. Start again.

At the start of each opportunity, 12 exceeds 13 by 2c in A. In B it falls short by 2c. Each added 12 between opportunities is matched by a 13. Neither the forced nor the optional increases of 23 affect 1. So **1 sends every time in A and never in B** for any c above zero.

In B, 2 receives nothing and stays quiet. In A, 2 receives 1 and responds precisely when 23 exceeds 21. Call the difference between 23 and 21 at the start of a repetition s. Initially s is 2c.

* If s is positive, 2 responds at the first opportunity. This adds one to 23.
* The two 12s reduce the difference by two in total. If the first increase occurred, the second opportunity faces s−1. A response adds another unit to 23.
* The last 23 adds one whether 2 previously responded or stayed quiet.

| s at the start in A | First response | Second response | s next time |
| --- | --- | --- | --- |
| Zero or less | Quiet | Quiet | s−1 |
| Above zero and at most one | Active | Quiet | s |
| Above one | Active | Active | s+1 |

Thus the two occasions continue to differ whenever at most half the initial strength remains. This follows for arbitrarily long repetition. We checked the physical rule for 44 repetitions at six fractions and a second implementation for 60, including fractions either side of the exact tie.

## Lose a single increase

On the very first occasion let 2 respond as usual. Keep 3 quiet while 2 responds. The arrival at 2 is unchanged, but 23 cannot increase. We checked the same consequence by removing just that increase on a copy after both sites pulsed. The next forced pair clears the difference in the active sites. Putting the increase back restores the original course.

| c | Intact first and second responses in A | Responses during the interrupted repetition | All later repetitions after that interruption |
| --- | --- | --- | --- |
| 1/4 | Active, quiet | Active, quiet | Quiet, quiet |
| 1/2 | Active, quiet | Active, quiet | Quiet, quiet |
| 3/4 | Active, active | Active, quiet | Active, quiet |
| 1 | Active, active | Active, quiet | Active, quiet |

In the interrupted repetition, the second opportunity faces 2c−2, which is never positive. The next repetition starts at 2c−1. The table above now decides every later response. At c=3/4 delaying that interruption by just one repetition already lets both responses survive. At c=1/2 delaying it has no such effect. We also checked late interruptions.

These are losses under **this continuing activity**. Other allowed contacts can restore the missing response. For instance when 0<s≤1, moving the final 23 just before the second opportunity takes the second input from (s−1)/2 to s/2, and the next repetition starts at s+1. Nothing extra has been added to the contact list. This last comparison follows by hand.

## Could the same apparent result occur without any dependence between the occasions?

Yes. Keep 3 quiet whenever 2 can respond and give just one 12 and one 13 between opportunities. The final 23 restores the initial difference each time. Every ordinary response at the two specified places in A and B agrees with the intact example. The first response now makes no change at all.

Try giving 2 the same signal in B at the second opportunity of the first repetition, with c=3/4. In the original arrangement, the first signal was absent. Its missing increase leaves a difference of −1/2, so the new signal has no effect. In the comparison it meets +1/2, so 2 responds. **The two histories agree on what happened at the named responses and disagree on what that very same input could have done there.**

## Where this leaves the question about two uses

The recipients were actually active on one running arrangement. Nevertheless both opportunities involved the same 23. When s=5/2, preventing just the first increase or just the second leaves exactly one optional increase in either case. Both responses occur either way and the last 23 leaves identical states. From then on there is no difference left for this arrangement to act on. We would learn more by finding two separately effective consequences of a common arrival.

[The sharper question](../../agenda/two-receipts/priority.md) · [Related neuroscience](neuroscience.md) · [Independent comparison](../../experiments/gaps/evidence/receipt_reference.json)
