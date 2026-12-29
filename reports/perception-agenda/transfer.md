# When can a relation alter one observation?

[Main report](README.md) · [Journeys](journeys.md) · [Research programme](programme.md)

## A distinction the first draft missed

Suppose the possible records for the light at each place are unchanged. Only the combinations of records across places differ. Can this ever alter what the moving-light receiver reports about **one** place?

**No, for this rule and common future displays.** A complete list at one place here means every possible tuple of count, total and set of visited places kept together. The observation list at one place keeps comparison and return together. We compare sets, with no weights, multiplicities or ordering. Breaking apart the fields in a tuple would lose more.

To see why, take the next display. For each new position, find each old position that can supply it in at least one legal matching of the whole display. This uses all the positions. A reachable edge by itself need not belong to a complete matching.

1. Each possible earlier tuple at such a position occurs in at least one whole arrangement. The chosen matching works with **every** such arrangement because movement eligibility consults positions alone.
2. The comparison and update at the new position use just the tuple along that edge and the new position and strength. Thus every result obtained in this way really occurs in a complete extension.
3. Conversely, every complete extension uses one of these edges and one of the listed tuples. The procedure just given therefore recovers exactly the next separate lists. If no matching exists both constructions have no extension.

Repeat for every further common legal display. The same conclusion follows at every finite step. A common undecodable display stops the ordinary receiver in either case. The argument applies to any number of lights with these conditions. It does not cover motions constrained by earlier strengths, selective loss of branches, a response about several places at once, or a response that changes which contact arrives next.

Here, an earlier pairing **within** a tuple can matter at one place. Finding which moves are possible also requires the whole current arrangement of positions. Only the extra correlation **between the retained tuples** has been removed. Calling all three things *binding* would obscure the result.

This extends the [earlier argument for separate visits](../../experiments/second-use/evidence/What-must-stay-together.txt), section 4. In the longer journeys, no ordinary sequence of common future displays can separate the individual possibility lists, yet the very next joint report differs. A later process reading both entries of one joint report has different access again.

## Why the first proposed search is closed

The first draft proposed searching the ordinary records of series 8, 9 and 12 for two equal separate lists just before the last input, equal numbers of joint groups and different exact joint reports on that input. Under the documented generation it cannot succeed. This is about the original one-step receiver with exclusive matching. Deliberate edits, relaxed motion, augmented fields and other recipients fall outside it.

Here is a direct proof using the recorded families. Count distinguishes different lengths. For a single group the two lists already specify it.

- The standard four-display journeys in [moving.py](../../experiments/what-changed/evidence/moving.py) and their series 9 replay have distinct preceding totals 5 and 7. Each group pairs opposite totals. Fix where each starter arrives after three displays. More than one route for that assignment requires two transitions allowing exchanges. Then all three occupied pairs are the same adjacent pair. Exchanged starters have both visited both positions. Starters ending at home either both stayed or both exchanged twice. Hence pair a single visited place with a single one and two with two. Otherwise the assignment already fixes both visit records. This reconstructs the groups from the lists whenever the totals identify the starters in this family.
- Arbitrary strengths occur on three named four-display routes. *Fixed* and *round* have unique matchings. In *near* the two visit sets at 1 are {0,1} and {1,2,3}. At 2 they are {2,3} and {0,1,2}. Each has one attached total. A complete arrangement must cover every position ever occupied, hence the union of all four listed sets. The wrong pairings lose 3 or 0. This forces the grouping even against a matching list from another family. The same reasoning covers the variants in [access.py](../../experiments/what-changed/evidence/access.py).
- The longer ordinary prefixes in [access.py](../../experiments/what-changed/evidence/access.py) and [middle.py](../../experiments/what-changed/evidence/middle.py) have unique matchings. The short exclusion case begins with just one display. Nothing there adds a possible separation.

A contrary recorded row would require inspection of our reading of the generator or the record. It would be a mistake to treat a fruitless search here as support for separate processing in general.

## What can make an exclusion matter?

Take two candidate arrangements that admit the same individual values. A later contact restricts the allowed values on the first side. For each value of interest on the second side ask whether it still has **at least one permitted companion** on the first. It can disappear from one list while staying in the other exactly when the contact removes its last companion on one account and leaves a companion on the other.

If the recipient groups several values under the same description, make this check for the whole group. Every way of getting that description has to go before the description disappears. This is a necessary and sufficient condition for a difference in the **set of possible descriptions** under pure restriction. A downstream switch can still ignore that difference. A joint comparison, a change to the descriptions themselves and feedback into sensing need their own account.

Return to [the longer journeys](journeys.md). Suppose we somehow receive a faithful indication that the light now at 3 is visiting for the first time. In L the light at 2 may be returning or new. In R it must be new. This indication would reveal a difference about 2 without itself naming a visit at 2. It is a deliberately strong additional grant. Ordinary future displays do not supply it in the way supposed here.

## A recorded contact that does some of this work

In [series 28](../../experiments/connected/README.md) two hidden properties can each be 0 or 1. Write them in order, earlier then later. The recipient gets incomplete readings, a calibration covering the allowed pairs, and subsequently a reading from an earlier sample. The designer provides the apparatus, the history of demonstrations, the means of combining them and the use. A side contact can pass a property or send zero. With a common switch exactly one side passes its property. With independent switches both can be hidden.

The numbers below are zero-based cases under the first assignment. Follow the same line, case number plus one, through the conditions, received, acts and answers files. Interpret the stored piece numbers through the register. Position 83 in the answer string, also zero-based, compares the two missing properties for this assignment only.

| Case | Admitted hidden pairs | Faithful earlier value | Remaining later values | Equality result |
| --- | --- | --- | --- | --- |
| 4 and 40 | 01, 11 | 0 | 1 | Different |
| 8 | 00, 01, 10 | 1 | 0 | Different |
| 57, complete calibration | 00, 01, 10, 11 | 1 | 0 or 1 | Open |

**Case 4.** The later side reading is 1. It already fixes the later value. The pairs are all combinations of their individual lists. The earlier sample settles disagreement without any missing combination. Case 40 has the same feature with independent switches. The ordinary and grouped routes both select expression set 9 after delivery.

**Case 8.** Both side readings are zero. A common switch makes two hidden ones impossible. Both individual lists are still open. With the earlier value 1, the later value 1 loses its last companion. The exact route selects expression set 13 and gives disagreement. Filling the missing corner before the delivery selects 14 and leaves equality open. The earlier lists and sample agree. In case 57 under free switching the fourth pair really is possible. The fully calibrated route selects 14. Restricting the demonstrations can produce the false exclusion and select 13.

**Where did the difference first matter?** The exact and completed lists already differ before the sample is read. Separate calls **without** a sample in case 8 produce expression sets 0 and 2 with the same immediate equality results. In calls **with** the sample, the sets are 13 and 14. The first two calls are alternatives to the sampled use. They are not preparatory acts feeding into it. The procedure obtains the sample before staging any of these calls and even composes 13 before 2. Using the sample restricts which later values occur in the selected pairs. The recipient composes expressions from those pairs. The later values above are our reading of them. We have no separate report from Ada of the later value by itself. The calculation in [sample.py](../../experiments/connected/evidence/sample.py) prepares the expressions before the replies and reuses replies for identical work within an assignment. A distinct entry in a file need not be another contact.

These cases distinguish a causal question from a logical one. The programmed route can read a group even when a simpler representation would do. A restriction on combinations makes a difference to exact versus completed use in case 8. The same spoken conclusion in case 4 would be a poor test of that restriction. Neither shows that the recipient discovered why the switch stayed fixed or recognised a false calibration.
