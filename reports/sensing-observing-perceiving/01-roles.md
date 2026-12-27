# Three questions about one event

[Chapter 1 of 8](README.md) · [Next](02-sensing.md) · [Glossary](../../glossary/README.md)

## What got stronger?

Two things move around a circle. At the fourth look, the receiver recovers a strength of 2 at the top. Can Ada observe that this particular thing has become stronger?

| The thing now at the top | Its three earlier readings | Now | Compared with its earlier mean |
| --- | --- | --- | --- |
| It came back | 1, 2, 2 | 2 | Stronger |
| It came from below | 3, 2, 2 | 2 | Weaker |

In both runs, the last two readings for that thing are 2 and 2. Compared with its immediate predecessor, neither has changed. Compared with the earlier average, the answers differ. We have to specify both **which history** and **what comparison**.

How did those earlier readings come to be readings of the thing now at the top? A table written with the benefit of hindsight would give that away. In the experiment the receiver saw only sums from neighbouring places. The examiner kept track of the two things separately.

At the fifth look the comparison still differed. On copies, changing the third observation of place could change the fifth comparison. Holding the history after the fourth look fixed prevented that effect. Following an individual can supply the subject of a further observation.

> The earlier observation helps determine what is being followed. What is being followed helps determine what can be observed next.

The designer provided a way of continuing a history. We still have to explain how a learner could come to make that connection, and when it could discover a fault in it.

*Evidence* · [Illustrated study, pp. 5 to 7](../../papers/what-got-stronger/What-changed.pdf) · [Records of the two routes](../../experiments/what-changed/evidence/records/middle.json)

## What work do the three words do?

Suppose a flash reaches a detector. It can change a contact. At the end of an interval someone reads the contact and clears it. That reading may then count as the second flash of one signal. Each sentence adds a claim.

**Sensing.** Which variations can affect this recipient through this connection, at this time? The detector has a range, a direction from which it receives light, and a period during which light can affect it. Sensing names the exercise of that sensitivity. Passive reception can include a physical transformation, a comparison with a threshold, and a change that persists.

**Observing.** What is registered as being so of something on this occasion? A first report may concern a difference, a change, the presence of a mark or a relation. We can ask how the report could have been otherwise. To credit a particular judgement to Ada we need a reason to attribute that subject and that use of the reading to her.

**Perceiving.** What is held together, kept apart or put in a definite relation for the recipient? Following one signal across two flashes is one contribution. Preserving that two changes were simultaneous is another. Both can affect what an observation is about.

These are proposed roles. They give us three lines of investigation. A single process can contribute to all three. A particular construction can also separate them. Nothing requires a spoken assertion, a choice, or a demand for reasons before the first observation can occur.

### In what sense is observing active?

Directing a contact, taking a reading and registering it as concerning this occurrence are different activities. A recipient may do the last without directing the contact. Conversely, it can open a shutter and receive no reading. Earlier use can even change when a contact moves, while the recipient loses the means of identifying that earlier use. If by active we mean that Ada contributes to what the reading counts as, we still owe a description of that contribution.

*Basis* · [The definitions and their limits](../../glossary/README.md) · [Computational Semantics II, IV and IX](../../sources/README.md#computational-semantics)

## How do we know there was an observation?

Computational Semantics gives a structural test. Take a particular source and report. Specify what we can change separately and which other circumstances are to be held fixed. There must be genuine opportunities to make comparisons in both directions.

1. Can a change at the source change the report in at least one permitted comparison?
2. Across the stated reverse comparisons, does changing the report leave the source alone?
3. Can changing the way the report is made change the reading while the source stays fixed?

Intervening on a report means altering what produces it. Selecting occasions on which the report was different can select different causes as well. A later effect on the source belongs at its later time.

### An important limit

In a thought experiment, a lamp shines through a shutter onto a contact. A reporter copies the contact. Allow separate changes to all three. With the shutter open, changing the lamp can change the report. Changing the contact can change the report too. The reporter can be reversed without changing either. On a suitable one-way arrangement the report meets the test relative to both lamp and contact.

Now the report is dark and the shutter position unknown. With the ordinary faithful reporter, the contact is dark. The lamp could still be on.

> Structural observation, a fact settled by the reading, and the subject a recipient takes it to concern can come apart.

A passive device can satisfy the structural test. Restricting the word observation to a primitive judgement requires a further account of what makes a signal count that way for its recipient. This is an open part of the theory.

*Basis* · [Formal language and scope](../../glossary/formal.md) · [The four claims about light](../../experiments/subjects/evidence/four-claims.csv)

## Which differences have to survive?

Hold fixed a particular recipient, a time and a fact of interest. Include all the differences the recipient could use together by that time. This includes the earlier state, the order of arrival and any accessible outside record.

Consider two possible histories. Suppose everything available to the recipient is identical, but the fact differs. Whatever answer a deterministic operation gives on the first history it must also give on the second. It cannot be right on both.

The converse needs care. If all histories giving an attainable record agree on the fact, that record determines an answer. On a finite list we could write the answer beside each different record. We have supplied the list and done the grouping. Whether the recipient can compute or use the answer is still open.

### What can be ignored?

Try the proposed omission and repeat the comparison. If the original evidence left several answers open, ask whether the omission changes the set of answers still possible. State the other contacts and the circumstances in which they remain available.

For instance, if two contacts always deliver the same intact reading, either one can be dropped with the other in place. Dropping both can lose the distinction. Two separate tests of removal do not settle the combined removal.

This argument applies to one sense, two or any number. Noise defeats a guarantee if two histories require different answers yet can give identical evidence on every available route together. That tells us nothing about the frequency of error.

*Proof* · [Identification, preservation and later access](../../papers/what-must-survive.md) · [Computational Semantics VII and derivation 15](../../sources/README.md#computational-semantics)

## Who made the distinction?

A reading can be in an examiner's file, reachable by a particular operation, actually taken up by that operation, or still available to a different one later. Each claim can be tested separately.

| Claim | What to look for |
| --- | --- |
| The information was there | Compare all admissible histories giving the same input. |
| It reached this recipient | Trace the connection and the time. Vary the opening separately from the message. |
| It entered this calculation | Replace that contribution on a copy. Hold other routes fixed. Restore it. |
| Its effect survived | Introduce a later use. Locate what that use can still consult. |
| Ada acquired a new means | Identify the earlier capacity, the intervening work and what became possible through it. |

If two routes supply the same answer, interrupting either alone may leave the answer unchanged. Try them together and inspect the first operation at which the routes differ. A failed interruption alone is weak evidence of irrelevance.

In the other direction, a changed answer after an exchange proves only the dependence tested. A passive switch can reverse its response when we exchange its earlier state. That does not tell us whether it took a message to concern a particular lamp.

Throughout this report, **supplied** refers to the conditions and rules the designer put in place. **Formed** names what actually arose in the run before the relevant later result. **Interpreted** identifies what an examiner subsequently concluded. A rule can be supplied and the particular connection it makes still be a genuine event in Ada.

*Audit* · [Evidence and attribution](../../sources/README.md) · [The control studies](../../experiments/README.md)
