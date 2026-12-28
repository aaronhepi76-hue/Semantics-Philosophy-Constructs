# Which opening supplied the reading?

28 December 2026 · Computational Semantics and Fable Inquiry

[Home](../../README.md) · [PDF](Which-opening.pdf) · [Try the two cases](Try-the-timing.html) · [Pinker and the engineering of perception](pinker.md) · [Records and replay](../../experiments/late-reading/README.md) · [Earlier shutter proposal](../../agenda/receipt.md) · [First predictions](../../agenda/before-the-late-reading.md) · [Follow-up predictions](../../agenda/before-pairing.md)

## A correct reading about the wrong occasion

An item has two properties. Write 01 for an item whose first property is 0 and whose second property is 1. An apparatus exposes an item twice. The item can be the same both times or it can change. Each opening is a distinct occasion.

At each opening Ada gets the first property immediately. A shutter lets the second property from just one opening travel to her. She cannot sense the shutter. By the time the reading arrives, both openings are over.

| Tick | What happened outside | What reached Ada |
| --- | --- | --- |
| 0 | The item was 01. It released a 1. | 0 |
| 2 | The item was 10. Its 0 was blocked. | 1 |
| 6 | The travelling 1 arrived. | 1 |

Six ticks have passed since the first opening and four since the second. Trips of either length have occurred before. Either opening could have supplied the 1.

### One more contact

At receipt Ada automatically sends a pulse. In earlier examples each pulse took as long as the journey just completed. This time the apparatus changes after delivery. The pulse takes four ticks.

Ada takes the 1 she registered at the second opening and combines it with the 1 that arrived late. The resulting pair is **11**. Neither item was 11. Both readings were accurate. Even the new measurement of four ticks was accurate.

> The pulse travelled for four ticks. The earlier reading travelled for six. What allowed a fact about one journey to determine which opening supplied a different journey?

That is where the first prediction came from. The following pages give the exact condition, the checks on the actual use, and a second case in which the difficulty arises before the test even begins.

## Exactly when does the attachment go wrong?

Count the age of a record from its opening to the instant the delayed reading arrives. Hold both ages still. The later pulse measures a separate interval. In the first arrangement the only age admitted is the duration of this pulse.

Suppose the actual journey took six ticks and the openings were two ticks apart. The first opening released the reading. The following alternatives were fixed in advance.

| Pulse takes | Age that fits | What Ada prepares |
| --- | --- | --- |
| 6 ticks | First, aged 6 | 01, the actual pair |
| 5 ticks | Neither | No pair |
| 4 ticks | Second, aged 4 | 11, a false combination |

A change by one tick breaks the usual relation, yet produces no mistaken attachment. A change by two ticks in the right direction makes the other opening fit exactly. A physically different apparatus taking six ticks leaves the right use intact. The original apparatus taking four produces the mistake.

### The direction reverses

If the second opening released the reading, the first record is older. Now the pulse has to take **longer** by exactly the gap. For example, a four-tick journey from the second opening and a six-tick pulse make the first record fit.

1. Find the time from each opening to receipt.
2. Find which of those times the earlier examples allow for this pulse.
3. A definite wrong attachment occurs exactly when the other opening alone fits.

With gaps of one, two and three ticks, we predicted 128, 64 and zero wrong attachments respectively for this arrangement. The largest possible difference between two allowed durations was two ticks. All three counts agreed.

The designer supplied the matching operation. The test compared the predicted occasions and uses with those produced as values travelled through a path one step at a time. Agreement cannot establish that all perceivers work this way.

## How a correct answer can hide the mistake

Present 01 at both openings. Let the first release its 1 and let the four-tick pulse select the second record as before. Either record would supply a 0. Either combination would give 01. Even the answer to a comparison of the two properties would be unchanged.

How do we know which registration contributed? We changed one thing at a time, then restored it. The outside interventions occur before transmission. The inside interventions occur after the attachment and before the first property is copied for use.

| Change in case 0589 | Does the delayed 1 change? | Does the prepared pair change? |
| --- | --- | --- |
| Second property at first opening | Yes | Yes, to 00 |
| Second property at second opening | No | No |
| First stored value | No | No |
| Second stored value | No | Yes, to 11 |

The first opening supplied the delayed part. The second supplied the immediate part. The properties, the prepared expression and its eventual answer all agree with the correct use. The apparatus gives no way to distinguish one item seen twice from two items with identical properties.

### When did the original cease to matter?

Our first check changed a copy of the values passed into composition. That alone could only locate a dependence at the point of use. After independent review we changed the original entries, both before and after copying. The earlier copy was unaffected. A fresh copy reflected the change exactly when it took the edited entry. Restoring the original left the changed copy intact.

> An intervention can come too late. Its failure then tells us something about timing, even if it tells us nothing about which registration originally supplied the value.

## Could a different rule always get it right?

Keep the earlier examples fixed. Consider two complete histories. Ada gets 0 at tick 0, 1 at tick 2 and a delayed 1 at tick 6. She sends a pulse at tick 6 and receives it back at tick 10. Every silent interval agrees.

| Outside history | Opening that sent the 1 | Use of the second record |
| --- | --- | --- |
| 0697. Items 01 then 10. Path changes from 6 to 4. | First | Wrong |
| 0378. Items 00 then 11. Path stays at 4. | Second | Right |

Consider any fixed recipient with the same starting state and only this access. If it must select the second record in the second history, what could make it behave differently in the first? The entire input and its own pulse are the same. It must make the same attachment. Keeping both open avoids the forced error, at the cost of leaving the second history open too.

### How far does this argument reach?

Of 360 distinct complete input histories, 72 could have come from either source. In 48 of these, exactly one source fits the equal-duration assumption. Getting every such ordinary case right forces 192 specific mistakes in their changed counterparts. The 192 arise because each of those 48 histories hides four cases with the other source. The untransmitted value and whether the apparatus was exchanged can both vary. The result holds even if the recipient can suspend attachment elsewhere. Requiring a single answer everywhere would force at least 288 mistakes across the whole collection of 1,728.

There is a further deduction. Suppose the old path is empty and both present devices will respond identically to every future action. The next action is then the same, and so is its return. The argument repeats. **No number of further pulses into those devices can recover the difference.** A surviving trace of the earlier trip would change this premise.

These are limits on the stated access. Nothing here forces all fixed perceptual architectures to suffer a definite illusion.

## Where did the timing relation come from?

In the first experiment there was only one opening in each earlier example. Ada registered how long delivery took and how long her pulse took. We supplied the operation of keeping the pairs and using them again. We varied which durations went together while keeping the separate counts identical.

| Earlier examples | Right single | Wrong single | Both | Neither |
| --- | --- | --- | --- | --- |
| Equal durations | 576 | 192 | 0 | 960 |
| 4 with 6, 5 with 5, 6 with 4 | 576 | 192 | 0 | 960 |
| All nine pairs | 1,152 | 0 | 576 | 0 |

The predictions for this table were made before running the first construction. Each row uses the same 1,728 arrangements. These are counts in a constructed collection. They say nothing about prevalence in nature. Each of the first two rows hides 96 wrong attachments that gave exactly the right expression.

### Why identical totals matter

Return to the pulse of four ticks. After equal durations it admits age four, so Ada uses the second opening. After the reversed pairing it admits age six, so she uses the first. After all nine pairings it leaves both. The readings in the test have stayed fixed throughout.

A rule using only the separate totals cannot account for this. Neither can a permanent preference for the nearer opening. In the first two arrangements the same number of mistakes conceals a reversal of which earlier record is used.

> The comparison gives us a way to criticise an account of the operation. A total count of mistakes would have missed the difference.

There is a substantial grant here. With only one opening in each earlier example, the problem of which opening released the reading had already been removed. What happens if we take away that convenience?

## A journey that never took five ticks

Give two earlier examples, each with two openings one tick apart. The pulse always takes four ticks. Supply a new operation. Retain the ages present at delivery in every earlier example with this pulse duration. Use those common ages in a later activity. We have supplied the condition that the earlier journeys should have a duration in common.

| Example | Ages at receipt | One possible history | Another possible history |
| --- | --- | --- | --- |
| First | 5 and 4 | First sent it, 5 ticks | Second sent it, 4 ticks |
| Second | 6 and 5 | Second sent it, 5 ticks | First sent it, 6 ticks |
| Later use | 6 and 5 | Second sent it, 5 ticks | First sent it, 6 ticks |

Keep the early and late first properties at 0 and 1. During the first two examples either opening would release a 1. In the last example the items are 00 then 11 on the left and 01 then 10 on the right. On either side only a 1 reaches Ada late.

The only common age in the two examples is **5**. The elapsed time is real. In the first example five ticks elapsed since the first opening. In the second, five elapsed since the second opening.

In the right-hand history, neither reading travelled for five ticks. In each example the five ticks were counted from the opening that did **not** send it. And yet this is the one age that survives both examples.

At the later delivery the second opening is five ticks old. Ada uses it. We arranged for every reading across all three episodes to agree between the two histories. The resulting expression uses the right opening on the left and the wrong one on the right.

> Ada retained an age and used it. Calling that age the journey time adds a claim about which event started the journey. The investigator can show why that claim would be false. Ada made no such verbal claim.

## How to expose the difference

Before the later use, insert one more example. Put **two ticks** between its openings. Suppose the first apparatus continues taking five ticks. Suppose the other continues taking either four or six. Let either opening release the value.

| Journey | Ages if first sent it | Ages if second sent it | Does 5 survive? |
| --- | --- | --- | --- |
| 4 ticks | 4 and 2 | 6 and 4 | No |
| 5 ticks | 5 and 3 | 7 and 5 | Yes |
| 6 ticks | 6 and 4 | 8 and 6 | No |

Now the difference appears without telling Ada the source. One recipient continues to use the second record. The other has no common age left and prepares no pair. This is automatic conflict resolution. The second recipient has neither identified the earlier source nor criticised its rule. If the other apparatus now takes five ticks too, the test loses its force.

### What else survived the checks?

In 22 of 324 pairs of earlier examples the only common age was a duration neither journey took. Six lay inside the apparatus’s actual range. When the duration was the same, 90 of 108 pairs singled it out. The other 18 left two ages possible.

Holding the second example and the test fixed, changing the first example alone could yield all four results. Neither, both, first only and second only were possible. A rule using just the latest example cannot reproduce this.

The first set of later tests had a weakness. The value alone could tell a different recipient which opening sent it. We then varied both items independently. All 93,312 combinations preserved the timing rule’s attachments. The shortcut made a mistake in half. These are additional checks on the same construction.

This extra example changes what happens in a **new** sampling episode. It does not contradict the limit on repeated pulses into two devices whose future responses are identical.

## What Pinker adds to the investigation

In [Visual cognition, pp. 13–14](https://stevenpinker.com/files/pinker/files/pinker_1984_visual_cognition_an_introduction.pdf#page=14), Steven Pinker points out how much of recognition we might give away by handing a recogniser a feature such as a head. He asks what physical regularities make a distinction available and what a subsequent activity needs from it.

### A concrete problem in vision

One eye sees a field of dots. The other sees a slightly different field. An offset can help determine depth only if the two appearances belong to the same point. Giving the system already matched dots removes much of the problem. [Marr and Poggio](https://pubmed.ncbi.nlm.nih.gov/968482/) showed how support from neighbouring matches and competition among rivals could contribute to a solution. Pinker discusses their work on [page 34](https://stevenpinker.com/files/pinker/files/pinker_1984_visual_cognition_an_introduction.pdf#page=34).

For Ada the measured interval has the same logical difficulty. As a time since an opening it is available. Using it as the travel time requires a connection between **that** opening and the arrival. We gave that connection away in the isolated examples. The second experiment shows one consequence of removing it.

[Cave, Pinker and colleagues](https://stevenpinker.com/files/pinker/files/cave_pinker_et_al_1994_location_in_visual_images_cognitive_psychology.pdf#page=20) separated the same place on a screen from the same place relative to the eyes. The second predicted an advantage in their task. But the fixation cross also changed position. A position relative to the cross survived as a rival. A discriminating test can still leave a third possibility untouched.

### A human result worth keeping separate

[Yarrow, Roseboom and Arnold](https://pubmed.ncbi.nlm.nih.gov/21688937/) alternated lights and tones at equal intervals. Their location could group a tone with the light before it or after it. Later judgements of simultaneity shifted in the direction implied by that grouping. [Uno and Yokosawa](https://pmc.ncbi.nlm.nih.gov/articles/PMC9734665/) varied pitch and height instead. The shift depended on which pairings were tested.

These studies motivate asking what makes a temporal pairing available. Neither demonstrates Ada’s rule in people. The separate literature review distinguishes Pinker’s own proposals, the experiments he helped conduct and the alternative explanations that survive.

## What changed in the theory?

In this construction it is possible to separate three contributions by asking what would change if we interfered with each. Their names describe roles. They do not require three separate devices or a fixed order in every act of perception.

1. **Sensing.** The two contacts distinguish silence, 0 and 1. Neither indicates the opening that sent a delayed value. A clock and the separation of episodes are further provisions.
2. **Observing.** The receiver registers each immediate property separately, the delayed arrival and the intervals. Two equal values can still have two distinct records.
3. **Perceiving.** A retained relation restricts which registrations enter a joint use. It can leave two, leave none or select one. That organisation can determine the subject of the next comparison and still be wrong about its origin.

The designer provided these operations, including how to combine two properties. Before any result was evaluated, Ada formed particular records, kept particular relations and prepared particular expressions. We later compared those uses with their actual sources. The distinction between a valid deduction and a false premise remains intact. No conjecture, justification or criticism by Ada is required.

### Returning to an earlier proposal

An earlier shutter proposal asked whether a reading could outlive its mistaken use. It supplied a marker tying two reports together. We can now ask the question where the recipient made the connection itself. Can it withdraw the use of five ticks as a travel time while preserving which opening really was five ticks earlier?

Let the test pair enter a continuing activity. Only then change the spacing and cut off access to the original displays. Compare a receiver retaining only the common age with one retaining how it arose. Require an old, unrelated observation to remain usable. Neither receiver gets an error message or an answer about the true source.

> The minimum distinction suggested here is between what was registered and what further use was made of it. Whether a later explainer needs the full history of that use is still open.
