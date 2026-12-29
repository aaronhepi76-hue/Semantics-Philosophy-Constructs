# What changed when the last shared example expired?

28 December 2026 · Computational Semantics and Fable Inquiry

[Try the three studies](Read.html) · [Which false match is forced?](review.md) · [Prediction](../../agenda/before-shared-example.md) · [Proof and records](../../experiments/shared-example/README.md) · [Previous two histories](../passage/README.md) · [Reports](../README.md)

**Can a receiver tell that the same age occurred twice without being told which age occurred?**

In this construction it sometimes can. Whether the comparison is still possible depends on what the two occasions have in common.

## What Ada was given

Two openings occur, then a delayed reading arrives. At its arrival the openings might have been four and two ticks ago. Call that pair **4, 2**. It is one example. Each new example replaces the oldest of the three still in use.

An age is reported if it occurs in each of the last three examples. There are [fifteen possible pairs](../../experiments/shared-example/evidence/starts.csv). In this apparatus **every pair contains at least one of four, five and six.** Consequently a single example can never contain both two and seven.

We supplied a lamp that lights if the reports on two specified occasions have any age in common. We then withheld the detailed reports from the lamp. Each sender sees just the current common ages and conveys a message. The lamp starts without any earlier history and gets only the two messages. The question of what has to reach the lamp is ours. Ada asks no question.

## An age can remain unnamed

Give the first three examples **4, 2** then **4, 2** then **5, 2**. The common age is two. The first message says only that one age outside four, five and six occurred.

Make the next two examples **5, 2** and **4, 2**. At the later occasion the active three are **5, 2** then **5, 2** then **4, 2**. The later message is the same. The two groups of three still share one example, **5, 2**.

Could the later unnamed single age have been seven? It would have to occur in that shared example alongside the earlier two. No permitted example contains both. The same argument holds for any two different ages outside four, five and six. Thus **two such single ages must be the same while even one example is shared**. A receiver can give the right comparison without receiving the particular number. The proof is ours. The receiver implements the supplied comparison.

Now let three new examples arrive. The last shared example has been replaced.

| First three examples | Next three examples | Actual ages compared | What the two messages say | Required result |
| --- | --- | --- | --- | --- |
| 4,2 · 4,2 · 5,2 | 4,2 · 4,2 · 5,2 | Two and two | One outside, one outside | On |
| 4,2 · 4,2 · 5,2 | 7,4 · 7,4 · 7,5 | Two and seven | One outside, one outside | Off |

The same messages, under the same conditions of access, require opposite answers. The short comparison would light the lamp in both. It remains internally consistent. A condition which made it appropriate has ceased to hold.

[The proof](review.md) separates the particular choice above from a forced consequence. A different six-message construction can keep two and seven separate. Three and seven must share a message in every such construction. An unchanged comparator with the same access will indicate a match for those two single ages after expiry. The interactive page uses this stronger case.

## Exactly which distinctions does this use require?

The rule takes the following six messages when the two reports still have an example in common.

* No age.
* Two ages.
* Four alone.
* Five alone.
* Six alone.
* A single age outside those three.

If either report is empty, the lamp stays off. If either contains two ages and the other is nonempty, the lamp lights. The double must be the whole shared example, so every age in the other report belongs to it. For two single ages, light the lamp if the messages agree.

This shows that six suffice. Why could there be no rule with only five? Take the six first reports **empty, three alone, four alone, five alone, six alone, and four together with six**. For any two, we can arrange the *same* second report requiring opposite outcomes. Any first message that merges those two makes the required comparison impossible. The [actual histories](../../experiments/shared-example/evidence/forced.csv) cover all fifteen such comparisons both with and without one missed occasion. This argument leaves freedom about how the required distinctions are expressed.

| Unseen additions between receipts | Examples shared by the two windows | Message values needed per receipt | Additional values if told whether five is present |
| --- | ---: | ---: | ---: |
| None | 2 | 6 | 5 |
| One | 1 | 6 | 5 |
| Two or more | 0 | 21 | 14 |

The counts concern **different possible messages** in the indicated arrangement. One signal capable of taking six values can do the work of the first row. They give no required number of organs, no score and no objective for Ada.

Why 21? There are 23 possible detailed reports. An age of one occurs only with four, and nine only with six. No report can include either without its companion. Dropping one and nine therefore preserves every overlap comparison, leaving 21 distinct possibilities. For any two remaining possibilities, pick an age in one and absent from the other. That age can occur by itself as the next report once no example is shared. The answers must then differ. [Complete argument and the extra signal about five](../../experiments/shared-example/README.md)

## Why the earlier two histories would have misled us

In the [earlier study](../passage/cases.md), after the additions both reports were confined to four and five. Suppose the old comparison says whether five is present. One further distinction, whether there is **exactly one** age, then determines which of the four possible sets was received. The rule works for all 648 ordinary lamp outcomes in the earlier table.

That distinction fails even with consecutive receipts in the wider family. Consider **5,3 · 4,3 · 4,3 · 5,3**. The successive reports are three alone and three alone. Change just the first pair to **4,1**. Now they are four alone and three alone. Each time the received count is one, and five is absent. Only the first comparison should light the lamp. Enlarging the family of earlier experiences changes what must be conveyed.

## What this changes in the Semantics

There is a difference between *which properties of the two occasions the investigator can distinguish*, *which distinctions the automatic use must preserve*, and *what the recipient actually gets*. A common constraint can allow two occurrences to be compared even when the recipient never learns which age occurred. When the constraint expires, the same report can conceal the very difference that now matters.

This places a condition on any proposal to pass perceptual conclusions on to an explainer. Specify which later distinctions might be needed, when they could be needed, and what will still be accessible then. A record adequate for a continuing activity can have discarded what a subsequent reconstruction requires. If the interval until the next receipt is unknown and might span three additions, the first report already has to allow for that possibility under this access rule. Discovering the gap later cannot restore a distinction already lost.

We supplied the pair family, the three-example window, the two occasions, the meaning of a tick, the possible messages and the use to be made of them. The senders produced specific messages from particular registrations. The reader used those messages. We constructed the rival histories and the proofs. They do not establish that Ada represents a shared example, grasps the argument, detects its failure or originates an explanation. Those are different demands.
