# How much of a past does an observation need?

[The question](README.md) · [Earlier proof about available evidence](../../papers/what-must-survive.md) · [Studies](records.md) · [What would refute the account?](criticism.md) · [Proposed comparison](../../agenda/whose-past.md)

These are deductions about descriptions of possible histories. The examiner supplies the possibilities and the question. A recipient need never list a history or express the question in words.

## Start with the same present

Fix what the recipient can use together at the time of the comparison. Include any previous state, timing or other route that can affect it. Consider the nonempty collection of histories still possible given those records and the assumed conditions.

A question has a determinate answer under these assumptions exactly when all the histories give it the same answer. This is the [Part VII result](../semantics-audit.md#what-a-reading-settles). The following applies it to the subject of an observation.

Suppose there is a definite present target in each history, picked out in the same way, for example the sole thing now at the left contact. In every history it has a single predecessor at the earlier occasion. Its reading now is x. Write P for the set of possible earlier values **of this target**. Include an earlier value only if some whole history could give it to this target while fitting the evidence.

For a finite, nonempty P of comparable exact values, the answer to *Has it increased?* is as follows.

| Condition | What follows under the stated conditions |
| --- | --- |
| x is greater than the largest member of P | Yes |
| x is less than or equal to the smallest member of P | No. Equality counts as no increase. |
| x is above the smallest and at most the largest | The answer varies across the possible histories. |

**Proof.** In the first row x exceeds every possible earlier value. In the second it exceeds none. In the last row there is a possible history with the smallest earlier value and one with the largest. The first gives an increase and the second does not. This exhausts the possibilities.

The same argument works for an earlier mean, provided each history supplies the appropriate mean. In the [circle records, section 5](../../experiments/what-changed/evidence/Readings.txt) a strength of 3 exceeds both possible means. A strength of 2 lies between them. A return to the top remains a separate question.

### What exactly has to be distinguished?

Take three possible earlier strengths, 1, 3 and 5, and a current 4. The distinction between 1 and 3 is dispensable for this comparison. The distinction between either of them and 5 matters. A recipient given only the information that the present thing came from the first two could answer correctly while still being unable to tell which of them it was.

This gives a test that applies to any question. Hold the other facts fixed as far as the construction permits. Exchange two assignments of earlier to present things. If the required answer changes, something distinguishing those assignments must reach any recipient guaranteed to answer correctly in both cases. That difference could be conveyed through another route. The argument specifies no particular means of tracking.

If the answer survives one exchange, we have learnt about that pair only. To dispense with the assignment for the whole question, check **all** assignments admitted by the remaining evidence.

### Could enough comparisons reveal an identity?

Yes, with a stronger grant. Suppose the actual earlier strength of this same target stays fixed while we ask different questions about it. We know that three earlier individuals measured 1, 3 and 5 and we know which value belonged to whom. Suppose someone can supply the correct answers, yes or no, about the **actual past** in each case.

| Actual earlier strength | Was it below 3? | Was it below 5? |
| --- | --- | --- |
| 1 | Yes | Yes |
| 3 | No | Yes |
| 5 | No | No |

Anyone who can combine both answers with the earlier assignments can identify the predecessor. For k distinct, increasing old values, use each value except the smallest as a threshold. The i-th value from the bottom lies below exactly k minus i of those thresholds. Equal old values defeat this particular route to identity.

The question *Is every possible earlier value below this threshold?* is different. With a finite set it tells us only about the maximum, however many thresholds we try. Even if we can also tell whether none are below it, the sets {1, 5} and {1, 3, 5} give the same answers at every threshold. The information we ask about the evidence need not reveal the actual past. An answer of *undetermined* may be entirely accurate about the evidence.

This is a consequence of the [argument about changing questions](../../papers/what-must-survive.md#2-what-does-it-cost-to-forget). It concerns what a set of answers could distinguish under fixed conditions. Combining answers obtained about different targets or under changed assignments would give a false result.

## Why separate lists can mislead

Two continuing things had strengths 1 and 3. Both now give 2. There are exactly two assignments.

| Earlier values of the things now at left and right | Left increased | Right increased | Number that increased |
| --- | --- | --- | --- |
| 1, 3 | Yes | No | One |
| 3, 1 | No | Yes | One |

For each place separately the possible old values are 1 and 3. If we now combine the two lists freely, we invent the histories (1, 1) and (3, 3). Each uses one predecessor twice. That mistake destroys our ability to tell that exactly one increased.

**An organisation can preserve a restriction on how things go together while leaving which is which undecided.** The restriction in this example is that each earlier thing continues exactly once. The designer gave us that restriction. The [single arrival records](../../experiments/what-changed/evidence/records/assignment.json) give another case in which the separate lists agree and their pairings differ.

## Where the argument stops

- **A newcomer.** If the thing at the left might be new, a comparison with its predecessor may be undefined. It is a mistake to treat *no earlier reading* as a reading of zero. One can still establish that the current value exceeds all the earlier readings.
- **Measurement.** An increase in a reading and an increase in the measured property can differ. For uncertain values compare every jointly possible pair of true values. The pairs (1, 2) and (3, 4), written earlier then later, both increase. The pairs (3, 2) and (1, 4) give opposing answers. Their separate lists agree.
- **An infinite set.** Keep the test of whether every possible earlier value is less than x. A largest value need not exist. For earlier values strictly between 0 and 1, a reading of 1 is greater than every one, even though 1 is the least upper bound.
- **Use by Ada.** If all the old maxima tried were 3, a fixed comparison with 3 could mimic consulting the past. At a present 4, change the earlier pair from (1, 3) to (1, 5). This makes *greater than every earlier value* false. It leaves *greater than its own past* unsettled. Check which question the recipient's actual operation answers. A stored number alone is inconclusive.

## What can another sense add?

Use the same comparison across histories for one contact or any collection of contacts. Suppose an additional contact preserves every earlier route, and we can align all its contributions with the same occasions. For each possible new reading, keep just those earlier histories that can jointly produce it.

The new reading makes a **particular** distinction available when histories previously indistinguishable give different joint records. It narrows the answers to a given question only if some possible answer disappears. When only one answer remains, it follows from the joint record and the stated assumptions. New distinctions can be immaterial to this question. A redundant contact can still preserve access if the first one fails.

### A quantitative example without a preferred number of senses

Take a lamp, a fixed interval of beats and any number of shutters. Each working detector records any overlap between an opening and a flash. A flash can start at any permitted beat and must last at least d consecutive beats entirely inside the interval. Assume a d-beat flash is possible at every start under consideration. All outputs are dark. We know the opening schedules and their alignment.

For shutter i, let Hᵢ be the starts at which a d-beat flash would pass entirely unseen by that shutter. Keep a start only if it is in every Hᵢ. All-dark records exclude a flash exactly when no start survives.

**Proof.** A surviving start gives a flash missed by every shutter. Conversely, any missed flash would contain a missed first d beats, so its start would have survived. An extra shutter removes exactly the previously surviving starts that it would see. Removing some starts can matter while leaving the question of whether there was a flash open.

With openings written as 1 and closures as 0, two shutters both timed `11001100` miss a two-beat flash at beats 3 and 4. Change the second to `00110011`. Now every beat is covered. Each detector alone still opens four times. The relation between them changed. [Original example, pp. 4–5](../../sources/observation-archive/papers/What-did-Ada-observe.pdf)

If alignment is uncertain, treat each possible alignment as part of the history. A shared clock known only to the examiner cannot do the recipient's work. If changing a contact also changes the source, blocks a different reading or displaces a stored sample, the simple inclusion argument no longer applies. Compare the two complete arrangements.

## What the result says about the three roles

Sensing can supply differences between histories. Perceptual organisation can preserve a relation such as which sample counts for which occasion. An observation can concern a fact that depends on that relation, or a fact left unchanged by every admissible assignment. This tells us when a distinction is required for a specified result. It cannot identify the method the recipient actually used or turn our deduction into the recipient's judgement.
