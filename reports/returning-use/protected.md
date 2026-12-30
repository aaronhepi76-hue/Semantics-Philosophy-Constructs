# When a response survives but its dependence does not

We had an apparent case of selective preservation. We could stop B's return, match every site's total and keep A responding. **That last observation was insufficient.** Had A responded for the same reason?

## The overlooked comparison

Repeat the [late exchange](inside.md) on a copy on which A never received the original signal. Normally A is then silent and its number for C starts the next round at −½. After the exchange its number is +2½. It responds, just as A now does with its original delivery, where the number is +4½. Both continue indefinitely. The activity survived, but the difference made by this particular delivery to A disappeared.

In the [six-read example](one-number.md) an ordinary variation loses the other dependence in the opposite way. Now B is silent from round two whether it received or missed the original signal. Its numbers are zero and −½. The total-preserving intervention on the intact history also changes one total when B missed the original delivery.

So we tried to understand the apparent cost of stopping B. Was it a property of these examples or forced by what we required?

## When the loss is forced

Suppose we apply exactly the **same redistribution of connections** to two histories. In both, B originally received S. In just one of them A also received S. Preserve every site's total relative to its original history. Keep the normal repeating contacts from round two onward.

In this arrangement there is a constraint between three numbers. Take B's numbers for C and A on the history where both received. Take A's number for C on the history where A missed. At entry to round two their sum is zero.

| Quantity | Ordinary value | Requirement for the proposed change |
| --- | ---: | --- |
| B for C, both reached | −½ | At most zero to keep B quiet |
| B for A, both reached | 1 | At most −½ so B's other response cannot bring it back |
| A for C, only B reached | −½ | At most zero if A still needs its original signal |

The redistribution cannot change this sum. The three numbers needed would have a strictly negative sum. Hence **in this comparison the three demands cannot be met together**. The [calculation](../../agenda/returning-use/control-limits.md) handles changes that move even B's first number.

## What if just one total can change?

At step 9 of the first round, let A and B be active together as usual, but leave S quiet. Make no other change. S loses one unit from its total and everyone else keeps theirs. This is the smallest possible loss at S for a common change of the six strengths produced through ordinary contacts, since each site's total goes up in whole units. An examiner allowed fractional alterations can sometimes do it with less. The [precise bounds](../../agenda/returning-use/control-limits.md) depend on which signed inputs are held fixed.

Now A's selected input and dependence on its original delivery remain exactly as before. B's first response stops returning if **both** originally received. But if **only B** originally received, B still responds on alternate rounds. There is now a second consequence of the original delivery at A. It prevents a later response at B. The change of contacts has made a pre-existing difference in B's connections affect its responses.

This protection has a limit. Holding the examiner's intervention fixed and removing A's actual response at step 4 leaves B's subsequent numbers unchanged. What matters to B here is who was active **at the original receipt**. A's continuing response at step 4 is dispensable for this effect.

And the total lost at S need not be the cause. A further ordinary change keeps S's total and raises C's by one. Every later conditional input and response still agrees with the preceding comparison. The difference lies on CS, which neither A nor B reads in these later rounds.

## When identical contacts change different connections

There is a second way around the restriction. We can give both histories exactly the same contacts yet let their own differences determine which connections change.

We first tried two ways of doing this. Both gave precisely the desired responses in histories where B received. They even made the same tables as one another in each of the four histories. But both failed an additional requirement. When B missed the original delivery, they increased B's and S's totals by one each and made B active at step 2 in round two. The apparent selectivity depended on which cases we examined.

The [32 records](../../experiments/returning-use/evidence/companion.json) and [independent comparison](../../experiments/returning-use/evidence/companion_check.json) show these losses. This led us to ask for a construction that respects **all four original histories**.
