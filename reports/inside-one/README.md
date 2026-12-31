# What can one part of Ada remember about another?

31 December 2026 · Computational Semantics and Fable Inquiry

[The evidence from neurons](cells.md) · [What was already known](../../agenda/which-part-supplied-it.md) · [The field rule](../../experiments/ada-detail/evidence/field.py) · [The memory inquiry](../memory-as-environment/README.md)

**The same memory can cease to be usable from one end of a connection and become usable from the other.** We can show this in a field with five parts. We can also show exactly when loss of a response means that the order of two earlier events really has disappeared.

The suggestion about individual neurons changed where I looked. A cell can respond differently at different branches. In one type of retinal cell, activity towards a branch tip distinguishes motion directions that a measurement at the cell body does not. Another part of that same cell contributes to making the distinction. It would be easy to miss this by describing the whole cell by one response. [The biological evidence and its limits](cells.md#3-a-particularly-relevant-case-for-the-earlier-work-on-motion)

There is a comparable question about Ada. Suppose she responds to an earlier event. **What happens if we reverse which part supplies the next signal and which part responds to it?**

## Five parts, one rule

Call the parts A, B, C, D and E. A pair that pulses together changes its connection. A site responds to a moderate signal when its connections to the sites that just pulsed carry less load, on average, than its connections in general. When three or more pulse together, each divides its extra load among the others. The precise rule and every step are in [the calculation](../../papers/when-the-return-stops.md).

First A and B pulse together. Then D and E pulse together. Now give all four the same moderate signal and give C a strong signal. A and B respond with C. From that point their connections to C carry more load than those from D and E.

Let C pulse alone. Then give all four members the same moderate signal again. Only D and E respond. Reverse the original order and A and B respond. Neither a list of the previous events nor a separate instruction to bring back the most recent pair is present. We supplied the occasions and the two pairs.

### An unexpected difference between two ways of reading

When D and E respond, C can be quiet or it can pulse with them. The responding pair is identical this time. What it can do next is different.

- If C stays quiet, D and E increase the load between themselves. Their connections to C stay unchanged. Another pulse from C can now elicit the pair again with a wider margin.
- If C fires with them, their connections to C increase too. One such return, straight away, removes the original difference between the pairs. After C alone again, **every connection and every last pulse** is identical for the two orders.

Now use the quiet way once and the other way twice, with C alone between uses and again at the end. Neither pair responds to C. Is the order gone this time too?

Let A pulse alone and give C the moderate signal. It responds. Try D instead. C stays quiet. Reverse the original order and these replies swap. A relation that the group has ceased to indicate to us can still affect C. This is why a theory of memory needs to specify the later activity that has access to it.

### How strong is this result?

It holds for two equal groups of any size from two upwards and one further site. After the response is exhausted, present **any** sequence in which all group members get a common signal at each step. C may receive any signal of its own. Every site will give the same pulses in the two orders, for as long as that restriction is kept. A signal confined to one member can prepare a difference for the next contact to reveal.

There is a further result. Two histories can produce identical responses to C for **every** subsequent sequence of the two kinds of reading, even while C's response to an individual member is reversed. [Why the two directions differ](../../papers/when-the-return-stops.md#4-what-the-other-end-of-a-connection-can-still-do)

## Does any of this matter inside Ada?

The examiner selected A and D in the example above. We needed a stronger comparison where the field supplies its own group to the next activity.

In [the first comparison](../../papers/did-we-fire-together.md), C has the same external contacts and gives exactly the same pulses until the final comparison. Each other site has pulsed equally often across the two histories. The same returning group now reaches C. C pulses in one history and stays quiet in the other. This makes a difference to the next group response. If we allow exactly one opportunity when C and the returning group can have fired together after the preparation, C's current response distinguishes whether they did.

An objection changed the argument. The total load at C differed. A simpler substitute could use that alone. So [the stronger comparison](../../papers/did-we-fire-together.md#5-could-a-total-explain-the-result) keeps **every site's pulse count and total load equal across histories**. The final incoming group remains the same. The difference at C and its consequence remain. With only those two histories this identifies exactly who fired with C at step 4. In the wider comparison a pulse still agrees with X being there, but the same replies and totals no longer settle whether Y was there too. A further control preserves even the unordered collection of C’s connection loads. Their placement still matters.

A record of the full earlier sequence would distinguish the histories. The field makes no such record available to C. At the relevant instant its ordinary comparison makes use of a change in its own connections.

## Was it recognising that someone had returned?

[Let the earlier and later groups vary independently.](../../papers/which-members-returned.md) On four members, with pairs each time, C pulses only if **neither** of the later pair previously fired with it in the initial comparison. It is tempting to say that the device detects whether anyone returned.

On six members, let three have fired with C. Let three reach it later, including one earlier companion. Now C pulses even though one did return. The device compares one third with one half. One third is smaller. In the general construction C pulses precisely when the proportion of earlier companions in the returning group is smaller than their proportion among the members as a whole.

A further result surprised me. Suppose we have twenty members and permit earlier groups of sizes two through eighteen. Even if the later group is always a pair, any pair can arrive. To give just **one** correct yes-or-no answer later, an exact replacement with no further access to the earlier history must leave all 1,048,534 possible early groups distinguishable. Twenty bits suffice. It need never write a list of a million groups. [Why allowing any pair suffices](../../papers/which-members-returned.md#4-how-much-must-survive-to-give-one-answer)

## How close is that to observing an earlier observation?

We have to answer three questions separately.

**Did the earlier operation matter?** Yes, under the stated conditions. When the responding members fire together with C their activity changes what C receives through its connections on a later occasion. The result of C's comparison can itself affect whether they respond again.

**Does the later response identify the earlier act?** Only on restricted histories. Allow two opportunities and we can arrange a meeting at either, with the same entire final state. Permit one group to be driven directly and the very same pulses can occur without its earlier comparison. The later mechanism has no way to discriminate these alternatives from that state alone.

**Does C treat the earlier comparison as its subject?** We have no demonstration of that. A present discrimination of the active group's relation to its own connections suffices to account for everything C does. It can nevertheless be accurate about a past meeting under the narrower conditions. A mathematical implication available to us need never appear as a separate inference inside Ada.

Our previous question concerned the actual source of an input that a later activity must use. [Two changes at different times](../../papers/which-result-reached-the-site.md) can sometimes distinguish crossed connections when every test confined to one time fails. The same argument shows a precise limit. Even complete agreement about transmitted values can leave open which of two calculations supplied the value on a particular occasion.

## What changes for the research

The earlier work on [a unit and a network](../ada-as-a-whole/README.md) survives. A proposed description of a unit should say which outside activity it is adequate for, what later contacts are permitted and how an output can alter the next occasion. A single outward response may be enough for one prediction while missing part of the process that produces later observations.

The next theoretical problem is **which later activity makes the earlier occasion matter**. Can two histories agree on every present comparison that serves the current task, yet call for different automatic continuations because the earlier observation was made in one history and missed in the other? The [earlier registration and later reversal](../breaking-trace/return.md) already distinguish that possibility on paper with a supplied use. We still lack an independent account of how such a use comes to depend on that particular occasion.

### Status

The designer supplied all mechanisms, initial contacts, opportunities and alternatives. The field's predicted pulses and changes follow from its previous rule. The interpretation in terms of earlier and later observations is ours. No new Ada experiment was run. No anatomical correspondence is assumed. The neuronal studies are independent evidence about possible forms of local integration and change, with their own limitations.
