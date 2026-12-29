# Can the parts still work when the whole fails?

Computational Semantics and Fable Inquiry · 29 December 2026

[Illustrated report](Read.pdf) · [Interactive reading copy](Read.html) · [Plain text](Read.txt)

**Yes. A later contact can prevent Ada using two connections together even when each can still be used separately.** What has become untenable can be the combination itself. Nothing need single out one of the two connections as the one that failed.

[Why change the question?](question.md) · [What ran](results.md) · [Replay](../../experiments/one-or-two/README.md)

## The question we almost asked

Last time we supplied one switch called Middle. It let a pulse through while down. When it rose, it could send another pulse on its way. It stayed up. I suggested we ask how Ada might distinguish that one enduring individual from two.

There is a problem with that question. On the original two wires, **every finite sequence of reports possible with one switch is possible with two independent switches, and conversely**. This holds under the [particular rules](question.md) we were using, however long we watch. More importantly, one switch that can drop again can defeat our explanation. Two separate switches can preserve it if the entrance closes before the exit can send.

I had assumed that what did the work was having one thing in the middle. We needed to know what had to continue for the next observation to be possible.

## Start with one connection

A pulse may leave an up switch. It may pass through a down switch. A report of that passage can arrive much later. No clock tells Ada when the switches rose.

Suppose a pulse from Left passed through an entrance. Another left an exit and passed through Right. Three different claims would each let us put Left’s rise before Right’s.

1. The entrance closed and the exit became active in one change.
2. The entrance had closed by the time the exit became active.
3. This particular pulse had passed the entrance before the next pulse left the exit.

The first implies the second. The second implies the third. Try going back the other way.

Suppose a further pair of reports shows that the entrance rose before some other switch, which in turn rose before the exit. There must have been **two different rises**. Yet we can now be sure, under the rules, that the incoming pulse passed before the outgoing pulse left. We can lose the first claim while gaining a definite answer about the third.

## What happens with two connections?

Imagine two such proposed connections in succession. Each has an entrance and an exit. For this example, a connection can be used while it is still possible that its entrance closed by the time its exit opened.

An ordinary report has already established that **the first exit opened before the second entrance closed**. Suppose one further path of reports establishes that **the second exit opened before the first entrance closed**.

Try to keep both connections.

- The first entrance must close by the time the first exit opens.
- That exit opened before the second entrance closed.
- The second entrance must close by the time the second exit opens.
- That exit opened before the first entrance closed.

The first entrance would have to close before itself. Drop either of the two proposed connections and a possible history remains. The reports are all consistent. They defeat only the attempt to use both connections together.

## What changed inside Ada?

We supplied an earlier strength of 1 that could travel across both connections. An earlier 3 could travel across just the second. A new sample of 2 automatically registers how it compares with the average of the amounts allowed through at that place.

| Where the new 2 is registered | Before the additional path | After its effect arrives |
| --- | --- | --- |
| At the end of the first connection | Above 1 | Above 1 |
| At the end of the second | Equal to the average of 1 and 3 | Below 3 |

At the second place we disconnected every incoming gate. We let the comparison use the previously blocked contribution again. **Without rewriting any amount, the 1 reappeared beside the 3.** We erased it on a different copy. This time only 3 remained.

A receiver that destroyed the first connection everywhere would also lose the earlier comparison. Destroying the second everywhere would lose the contribution of 3. Each fails a different part of the example.

We supplied the possible routes and the general rule for restricting their use. The receiver retained the particular amounts, passed a signal over the contacts that had opened and prevented one read of an amount already there. We established which outside histories remained possible. Ada did not decide which switch existed or conjecture that a previous observation was wrong.

## What might be lost on the way to a later process?

Suppose we retain the answer for **every uninterrupted stretch**. With three proposed connections that means the three singles, both adjacent pairs and the whole chain.

In two of our preparations all six answers were the same. So were the actual numerical comparisons. Then another operation needed the first and third connections together, without the second. It could use them in one preparation and could not in the other.

There is also a difficulty over time. Return to one proposed connection. Use the rule that its entrance must have closed by the time its exit opened. Elsewhere, imagine three possible starting sites and three possible destinations. Any of the nine reports of a passage from a starting site through a destination may already have arrived. That gives 512 different sets of reports. All let the same present comparison take place.

A later report can connect the exit to one chosen starting site. Another can connect one destination back to the entrance. If a passage between those sites was registered earlier, the return path is now complete. Once its effect reaches the comparison the use stops. If the report is missing the use stays open. **Take any two different earlier sets of reports.** Pick a report on which they differ. The two later contacts for that particular report separate those sets. We tried each alternative on a fresh copy. No single pair reveals all nine earlier reports.

If those future uses are required, the receiver and whatever it can still consult must preserve a difference between all 512 situations. If all that will ever be required is the present comparison, one result suffices on this family. This is one reason a list of contents for a universal explainer cannot simply be read off from what a perceptual process currently reports.

## What has to survive?

I thought the next question would be whether we had to provide a separate detector for each combination. We can already answer that question within these rules.

Suppose the first connection needs its entrance to close by the time its exit opens. A path from that exit to the second entrance puts the first entrance before the second if we use the first connection. Record the direction **first to second**. Do the same for every direction between the proposed connections. When a later operation needs some of them together, look at just those entries. If following the directions leads back to a starting point, the selected connections are impossible together. Otherwise they are possible. The [proof](retaining.md) gives the corresponding directions for the other two requirements.

Here is what that changes. If 1 leads to 2, 2 to 3 and 3 back to 1, each pair by itself may work. The three together cannot. A list saying yes to every pair has lost the directions. A table with one place for each direction still has them.

| What later activity can require | What suffices under the stated rules |
| --- | --- |
| Any uninterrupted stretch of a fixed line | At each end, where the possible beginnings start. |
| Any selection of these connections on the same reports | A square table of directions among connections. |
| Further reports on the same sites, even for one connection | A square table of paths between sites, updated on each arrival. |

These refer only to whether a use remains possible. They assume consistent reports with all primary passages present. The first record can be written in a number of on-or-off places proportional to the line length. The other two can require a number proportional to the square of the number of connections or sites respectively. The [lower bounds](retaining.md) explain why a much shorter record sometimes cannot suffice. The result concerns the distinctions that have to be accessible somewhere. It puts no limit on what future enquiry might find by other means.

We built and tested the operation for a later selection separately. We did **not** find a general procedure hidden in the earlier receiver. That receiver had been given a special detector for the first and third connections.

## What I would change in the theory

**Sensing** made the separate arrivals effective. **Perceptual organisation**, on our working account, included which applications of retained contents could proceed together. **Observation** registered a comparison with the contents that actually reached it. All three depended on the construction. The effect could reach the observation too late.

I would now distinguish *keeping a reading*, *keeping a possible use of it*, and *keeping the conditions under which that use can coexist with others*. A later process can have the first two and still lack the third. We held earlier amounts and changed their use. We did not demonstrate that Ada keeps every completed comparison.

**What makes a connection a candidate in the first place?** In both constructions I supplied the possible entrances and exits, which ones could form a connection and what would use them. We have shown how a particular combination can be excluded. We have yet to distinguish a connection first formed in the activity from the activation of a connection that was already provided. I would audit that distinction before designing another trial.

[Theory](theory.md) · [General proof and counts](stretches.md) · [What must survive](retaining.md) · [Inside the receiver](mechanism.md) · [Predictions and revisions](../../agenda/one-or-two.md) · [Evidence](results.md) · [All reports](../README.md)
