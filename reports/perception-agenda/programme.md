# A programme for trying to break the account

[Main report](README.md) · [Two journeys](journeys.md) · [Absence](absence.md) · [Sources](sources.md)

## One problem, three claims

When a new registration constrains which earlier observations could belong together, **where, when and for which use does that constraint become effective?**

My proposal for the continuing activity below is that **a common arrangement of earlier effects is altered as contact proceeds, before the dependent acts begin**. What survives can control several later applications of a distinction. Losing one possible continuation can then alter two registrations together, spare one of them, or have an effect only on a later contact. The activity need neither settle a unique identity nor retain every event. The part most in doubt is the common contribution.

To prevent that suggestion from surviving by changing its meaning, separate three claims.

| Claim | What could defeat it |
| --- | --- |
| Information. Separate records of the specified kind suffice for the specified use. | Two admissible histories leave those records equal and require different results under a common permitted continuation. |
| Process. In this recipient and episode a particular earlier arrangement enters both named uses. | The ordinary computation lacked that arrangement at the stated time, or one use came entirely by a different route. |
| Subject. Those uses track one continuing thing or occasion in the specified world. | A permitted change of that thing leaves the uses tied to something else, or an exchange the mechanism treats as persistence makes its attribution false. A single error defeats infallibility. It need not destroy the directed history that made the error possible. |

The first can be decided by proof in a stated family. The second requires particulars about the recipient. The third also requires an independently described source and a history relating this practice to it. No result in one row settles the other two.

## What distinguishes these roles in a difficult case?

Suppose a working detector changes, its output reaches a register, and a later comparison is altered. That sequence alone is compatible with all three descriptions. To separate them, locate three possible failures.

- If changing the contact within its stated range cannot affect the detector under any admitted setting, withdraw the claim about that sensitivity. If the detector changes but its output cannot get through, locate the break before crediting the recipient with access.
- Hold the sampled effect fixed. Can a change confined to how it is registered alter *empty* to *occupied* for this same location while leaving the location and contact fixed? If those alternatives are never distinguished in this recipient, withhold the attribution that it observed emptiness here. A successful reversal would still be compatible with a switch.
- Hold the current strength fixed. Can changing the intervening arrangement alter whose earlier strength is applied while the old strengths themselves remain available? If a direct comparison with a maximum accounts for every use and the intervening arrangement is idle, withdraw this proposed role in that episode.

These are tests of particular attributions. Where a single operation admits no separation, leave the division unresolved. A detector can be passive with respect to an individual contact even while a wider process directs it. An automatic conflict can prevent an assignment without the recipient conjecturing that its rules are mistaken.

## First problem · What makes one occasion?

Consider [the receiver for two qualities at one pitch](../../experiments/continuity/evidence/Before-a-common-change.txt). One reading waits for the other. The study supplies a common address, one delivery of each quality during a change, no overlap at that address and compatible indications of activity. [The procedure](../../experiments/continuity/evidence/paired.py) checks an empty slot and compatible activity. Those checks can pass for two different occasions. The [earlier records and a counterexample](open.md) show the limit. Its successful pairing under those provisions cannot explain how to pair deliveries when one is missing.

My conjecture is that **a change which is registered in more than one way can restrict which readings belong to one occasion, even when it cannot identify the occasion uniquely**. The mechanism I propose carries the possible correspondences as readings arrive. A dependent operation receives just the applications that are still possible. It may produce a settled registration when every surviving application agrees. This is one candidate for automatic categorisation and conflict resolution. It can produce specific false combinations.

The interesting part is whether a real sensitivity to such changes is doing the work. We could easily supply it in disguise by handing out event numbers, a shared reset at every event, an indication of the exact place of a missing reading, or a rule declaring every pair correct.

### A sharp version on paper

Take two contacts at one address. There are three occasions in the outside description. Each contact would give 0, 2 or 3 on each. A zero is a delivered indication of inactivity. A lost delivery leaves no entry. The contacts can measure different qualities. Grant for now that at one occasion either both are inactive or both are active, though their positive values can differ.

The first sequence is complete. Exactly one delivery is missing in the second. The recipient gets the two ordered sequences, their channel of origin and a common beginning and end. Neither the gap's position nor cross-channel arrival times are accessible. A common beginning and end bound the record. They do not mark the individual occasions. No further restriction on values applies.

Fix one use before looking at the cases. For each received 3 on the second contact, distinguish whether the first contact also exceeded its own threshold of 2 on that occasion. This use is ours. It avoids assuming that one quality and another are comparable in magnitude. Keep separate yes, no, both possible and no compatible assignment. There is no claim that the old receiver has this outlet.

Process the two streams in order. Allow either a matching pair with compatible activity or, once, a move past a first-channel entry without consuming a second one. Keep only possibilities that can finish with exactly one omission. A partial path can be extended as more arrives. It cannot consult a future value. Delay final registration if the path could still be disqualified. A fresh calculation after the end is the principal timing rival.

| First sequence | Second sequence | Possible omitted positions, counted from 1 | First also high when second gives 3 |
| --- | --- | --- | --- |
| 2 0 3 | 0 3 | 1 | Yes |
| 3 3 0 | 3 0 | 1 or 2 | Yes |
| 3 2 0 | 3 0 | 1 or 2 | Either |
| 2 2 0 | 3 0 | 1 or 2 | No |
| 2 0 3 | 0 0 | None | Conflict |

In the first row the zero of the second sequence can go only with the middle zero. Its 3 must go with the last reading. Simply taking the second arrival on each channel gives the wrong comparison. In the second row either positive reading can be the partner, yet both are high. Requiring unique pairing before every settled application fails. In the third row one is high and one is low. Counting the compatible assignments cannot tell these rows apart. The last row lies outside the promised world. It also contains no 3. Only a separate indication that no assignment survives can expose this conflict. An empty list of comparisons could equally occur with 0 0 0 and 0 0.

### The point at which the rule misleads

Consider first readings 0, 3, 2 and second deliveries 3, 2. The rule excludes anything except a missing first entry on the second contact. It gives yes. Now allow one genuine difference in sensitivity. The first contact can read 0 when the second reads 3. Suppose the full second sequence was 3, 2, 2 and its middle entry was lost. All delivered readings are accurate. The first contact was low when the second was high.

The false attachment is forced by the very restriction that previously fixed one. If the recipient itself permits that disagreement, both comparisons become possible. This is a consequence of the proposed rules. It would take an ordinary use of the false attachment in a specified recipient to establish the stronger [functional resemblance to an illusion](../../experiments/illusion/README.md).

## How much of the pairing has to survive?

The first attack can be made on paper. Take any finite record length and one unmarked loss in the second stream. Replace values by active or inactive for matching only. Under the strict promise, deleting position i or a later position j in the first activity pattern gives the same remaining pattern precisely when every indication from i through j is the same. Between the two positions each entry is compared with its immediate neighbour. Outside that interval nothing shifts. So the possible omissions in a consistent record form one uninterrupted run. The strength comparison can still change within the run.

Now permit one mismatch of activity at a paired occasion. The observations 0 3 0 and 3 3 allow omissions at 1 and 3. Omitting the middle entry would require both paired occasions to disagree. **The permitted positions can have a hole.** This example works even when disagreement is allowed only in the direction first inactive, second active. Reversing the activity patterns gives the same hole for the other direction.

Even so, given the first channel's high indications and the position of a particular second-channel 3, the earliest and latest possible omissions suffice for that one comparison. The k-th received value matches first-channel entry k if the omission is later than k, and entry k+1 otherwise. The extremes tell us whether each is possible. Record separately if there is no compatible assignment. This argument works for any nonempty set of allowed positions with exactly one loss.

**Now keep two applications together.** Compare first-channel readings 0 3 0 with 2 3 2. The second channel still delivers 3 3. With one mismatch allowed, these histories have the same high indications, the same second readings and the same earliest and latest omissions. Each individual answer is open. With 0 3 0, exactly one of the two answers must be yes. With 2 3 2 the middle omission is also possible. Both answers can be no.

A recipient keeping just those separate answers, high indications and extremes cannot recover this distinction. It could do so if it still had the original activity indications and the matching rule. The point is to identify the use and what is still accessible. This is the same difficulty as the longer light journeys in a smaller setting.

## What can a later delivery change?

An end-of-record proof permits a fresh calculation. A later agreement cannot guide an earlier act. Consider the first received 3 on the second channel. Under the strict law, let the first stream have delivered 3 2 0 and the second just 3. If the second later supplies 0, either of the first two occasions could have supplied its 3. If it supplies 2, only the last occasion can have been missed. Its 3 must accompany the first 3. A later contact can settle a comparison even after both candidate partners were available.

A record adequate at the end can fail earlier. Take first sequences 3 2 0 and 3 2 2, each fully received. So far only 3 has arrived on the second. Under the strict law all three omissions remain possible in both. Both first channels have the same high indications. Now the second delivers 2 in both. One comparison settles as above. The other stays open. With one mismatch allowed, use 3 2 0 0 versus 3 2 2 2 and the common continuation 2 2 after the first 3. In the first history an omission at position 1 or 2 would leave two discrepancies. The first 3 must pair with the first 3. In the second history either pairing remains possible.

The [waiting argument](waiting.md) settles a question I had intended to put first. Let the second sequence begin with 3 and finish before the first begins to arrive. Only the final comparison about that 3 is required, and some assignment must fit. If activity always agrees, two odd-or-even distinctions suffice to summarise the whole second sequence. Permit one disagreement. No fixed number of alternatives suffices across all lengths. Require the answer to stay available as the readings arrive, or require recognition of impossible records, and even more distinctions can become essential. The proof identifies what a recipient could lose. It cannot establish what any recipient has already done.

## The work to do next, in order

### 1. What would make the wrong attachment a mistake about an occasion for Ada?

**The first task is an argument about one existing activity.** Use the [two-opening study](../../experiments/late-reading/README.md) to try to defeat a particular interpretation. Is the operation supposed to apply a delayed property to the opening which released it, so that it can get that opening wrong? Consider the completed use after the pulse returns. On the rival account the whole job at this point is to combine the property with every earlier record whose age and measured pulse duration form a registered pair. Only the investigator requires this to recover the release. Both descriptions could apply at different levels. Neither description requires Ada to notice a mistake.

Here is the difference. On two occasions a first property is delivered immediately. Only one occasion also releases a second property. The recipient later combines this delayed property with an earlier first property. In the *same* round, earlier isolated cases paired equal durations. In the examples below the earlier records are six and four ticks old at receipt. The new pulse takes four ticks. The operation uses the second record in all three.

| Episode | Properties at first and second openings | Actual release | Values joined |
| --- | --- | --- | --- |
| 0378 | 00 then 11 | Second | 11 |
| 0697 | 01 then 10 | First | 11 |
| 0589 | 01 then 01 | First | 01 |

The [received histories](../../experiments/late-reading/evidence/records/signals.csv) for 0378 and 0697 agree including silence, pulse and return. In 0697 the joined properties come from different openings and the result describes neither item. In 0589 the same error of assignment changes no value. The [outside conditions](../../experiments/late-reading/evidence/records/outside.csv), changes of source properties and [prepared acts](../../experiments/late-reading/evidence/records/prepared.csv) establish a contrast for the investigator. In 0589 changing the first opening's delayed property changes the delayed reading. Changing the first record's immediate value in the copy used for composition leaves the result alone. Changing the second's alters it. The [later check](../../experiments/late-reading/evidence/records/registration.json) distinguishes an original entry from a copy.

**My conjecture.** A receiver can apply a distinction to an occasion through a fallible way of locating it. Following that way exactly can still give an error about the occasion. To say this here, we owe an account of how the practice came to be directed at the releasing occasion independently of exactly how the receiver goes about finding it. What fixes that application has to come from the history of the practice. A mismatch in the examiner's ledger alone cannot supply it.

Begin with the [original prediction](../../agenda/before-the-late-reading.md), [registration of isolated pairs](../../experiments/late-reading/evidence/stage.py), [calibration record](../../experiments/late-reading/evidence/records/calibration.csv) and [actual uses](../../experiments/late-reading/evidence/receiver.py). The investigator explicitly asked about release before the trial. The actual source affects what arrives. Both accounts grant this. Each calibration episode has a fresh register, only one opening and item 01. The register counts and the surrounding procedure keeps the set of all measured pairs. There is no competition between openings during calibration and no rejection because a source was misidentified. That rules out one easy story about how the practice acquired its direction. It leaves the constructor's contribution to explain.

The same two episodes give a useful check. Applying the reversed calibration to 0378 and 0697 selects the first opening in both. Admitting all nine duration pairs selects both in each. Literal equality of durations is therefore too narrow a rival. Under the equal calibration, if the actual pair of durations occurs in the table, the actual opening's age necessarily survives. A single wrong attachment is impossible under that condition. In 0697 the actual pair, six and four, is absent. That puts the case outside this guarantee. Whether the practice was supposed to cover this case is precisely what needs an independent answer.

**An existing result sharpens the difficulty.** On the ordinary completed cases of this study the selected records are exactly the openings that *could have released the reading if the registered relation held*. Any such release needs a travel time equal to that opening's age at receipt. The pulse duration is given. Conversely, for an age and pulse in the relation, take that opening as the source. Give it the received second property. Keep both first properties, the gap, the instant of delivery and the pulse unchanged. That age as travel time gives the same delivered history. The [permitted cases](../../experiments/late-reading/evidence/apparatus.py) include every such combination.

Hence a correct account of the possibilities under an assumption can give the wrong opening in fact. No further agreement on cases satisfying that assumption will tell us which job the receiver was given. See the [original grouping check](../../experiments/late-reading/evidence/group-prediction.md) and the [saved group containing 0378 and 0697](../../experiments/late-reading/evidence/records/traces.json). This check was proposed after preparation of the acts. It did not direct them. The control marked *before* stops a separate copy at pulse emission. It admits either opening in these examples using the registered ages alone. Those references do not enter the completed use.

**Work still owed.** Write two accounts of the very same preparation, beginning before the disputed episodes. In one, trace a purpose of this construction through the use of an opening's two properties together and into the actual restriction of which earlier value can enter. In the other, trace everything to the reuse of a measured relation and the investigator's independent assessment of release. Use the same boundary, the operation that produces the references for composition, and the same admissible preparations. For each, name the stage at which the proposed subject was fixed and what earlier work would have gone differently had a different pairing mattered. Keep the history of the constructor distinct from the recipient's encounters.

- A claim that calibration kept a relation because it had selected the right opening from several already fails. Likewise, a later comparison made by the examiner cannot have directed the earlier act. The preparation could nevertheless direct the act without sending a label for the source.
- An earlier preparation of this operation that depended specifically on its recovering properties from one opening, even where timing and release could diverge, would challenge the claim that only the examiner required that correspondence. Trace its effect into the particular use. A constructor interested in demonstrating a wrong attachment could have reason to build a completely reliable timing operation. The stated aim of the study alone does not settle the matter.
- Preserve the measured history and its effects while considering the rival target. If every relevant act of preparation and use still has the same explanation, withdraw the claim that those acts single out the release uniquely. Report what evidence about their production is missing. Matching future pulses cannot retrieve a lost history of preparation.

Return a short account of **whose error, in what respect and under what conditions**. In particular distinguish a mistake within the intended circumstances from taking the operation beyond those circumstances. The operating range of the apparatus does not decide this. [The manuscript on direction and error](sources.md) makes this a question even for a very simple automatic practice.

### 2. Did a single earlier restriction enter more than one use?

Only carry forward the strength of attribution that survives the first criticism. A question about the operation remains possible even if its outside subject is unsettled. Separate having a reference, using it once and using the same contribution twice. The two-opening record demonstrates a reference entering composition. Editing an original followed by making a fresh copy does not turn it into two independent uses of the old copy.

Take the [two-light record](open.md) as a separate case. For one predecessor the report contains both a comparison of strength and a visit flag. Follow the actual source of each down to what they share. A whole earlier group can be supplied to both even when neither needs its full contents. The stored total and the set of places visited can be read independently. The relevant contribution is **which earlier record is applied here**. In the [specified operation](../../experiments/what-changed/evidence/circle.py) each accepted assignment feeds one predecessor into both calculations at this place. The total and the visit set travel together. This answers a question about that procedure. It does not show that two distinct subsequent activities relied on a common restriction formed earlier.

For that stronger claim pick two distinct later activities before following either one. Demand a trace through the selection and each use. An intervening stage that only copies already calculated results is too late. An actual second selection with no use of the first defeats the claim of one shared selection for that episode. One selection feeding both challenges the rival of exclusive independent calculation. If the record stops at the outputs, give the rival in full and stop there. [The timing argument](timing.md) gives the contrasts, including how replay could imitate a common reversal. Do not count the two-light case as a second use in the two-opening recipient.

### 3. Risk the missing-reading account on an independently described recipient

A suitable independent recipient would already accept the relevant ordered effects, sometimes miss an entry, and have an ordinary use depending on both contacts. Specify it by these conditions before looking at its responses. Match the unit of time and all available cues, including unintended information about delivery order. Identify what an unresolved application and a conflict would actually do to this use. No such recipient is established in the material relied on here.

- **Position alone.** Pair by rank from the start. It fails the first row if the comparison must be made as stated. A receiver that signals missing data instead has a different rule.
- **Require a unique assignment.** This misses the determined uses on rows two and four. A device that suppresses every ambiguous act may still be following this rule.
- **Carry compatible alternatives.** For the strict activity law, settling the third comparison contradicts the proposed use if the conditions and readout are correct. Declaring the fifth feasible would contradict the separate conflict check. Silence there settles neither claim. Losing one alternative is different from deliberately emitting a single action compatible with one of them.
- **Recompute from the deliveries.** Every final answer above can agree. Look for an ordinary intervening contribution, before the end, that can affect a dependent act. If the sole source of the comparison is a fresh reading of the whole tape, withdraw the claim of earlier operative organisation in that episode. A correlating earlier record alone does not settle this.

A stronger claim says that two later uses share one actual restriction. One consumer can be exposed to a difference that another cannot use. Two copies can also agree everywhere. [The cases for testing actual sharing](timing.md) give the needed contrasts and where to stop.

## What would earn a new experiment?

Require a live disagreement about one specified use after these readings and deductions. State a feasible change that would separate the surviving accounts, what must stay fixed, what will be measured before the result, what would count against each and what would remain open. A programme that fits every result by moving the boundary between the roles has failed. If no decisive change is available, report the limit.

With one contact the problem can recur between earlier and later effects. With more, specify which share a condition and whether a single assignment can meet all of their demands. A complete reference sequence, one loss, reliable order and known boundaries are large grants. Defer removing the reference or enlarging the family until the first dependency is understood.

Reopen the clock question only if a named exclusion depends on comparing durations across occasions and a change in the time reference could separate the remaining accounts. Defer a search for the origin of the grouping rule until the target has some history in which that grouping was not already given. The same applies to the origin of explanatory criticism.

## Decisions after a conflict

A contradiction may concern the account, the assumed world, the intervention, the reading or the mapping between them. Preserve the first prediction and the observation separately. Name what would distinguish these failures. A rival producing the same result defeats an inference of uniqueness. If both predict the wrong result, reopen their common premises as well. If the two agree wherever we can look, report that limit.

For each completed enquiry return the supplied conditions, the recipient's contribution before the outcome, its actual use, our later interpretation and the strongest surviving objection. Record which earlier claim must change and which survives. The aim is a narrower, better explanation of what happens. Frequency of agreement, performance and success at reproducing our own grants confer no authority on it.
