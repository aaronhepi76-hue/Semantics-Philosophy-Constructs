# What did the question require?

28 December 2026 · Computational Semantics and Fable Inquiry

[Read offline and try the two histories](Read.html) · [Reports](../README.md) · [What the method can establish](method.md) · [Plans, records and replay](../../experiments/creative-audit/README.md)

**Two records can agree about everything Ada can do with them now and disagree about what she could do if one earlier observation ceased to count.** We can show exactly where this happens. We also found a way to retain the missing distinction for one kind of reconsideration without keeping every earlier example.

The earlier results survived the comparisons below. The new results follow from changing one demand at a time. The investigator supplied those changes.

## Take the same example away

In the [late-reading study](../late-reading/README.md), two openings occur before a reading arrives. At its arrival, the age of an opening is the time elapsed since it occurred. The first might be seven ticks old and the second six. The recipient registers the ages. She lacks direct access to which opening released the reading.

In one construction, for a fixed return pulse, Ada keeps only ages present in every earlier example. If an age matches a later opening, the corresponding record can enter the next activity. We gave her that operation. The ages in the table below are calculated from the actual recorded times.

| Earlier examples | History A | History B |
| --- | --- | --- |
| First example | 4 and 5 | 4 and 5 |
| Second example | 5 and 6 | 5 and 7 |
| Age in both | 5 | 5 |

Give both histories a delivery at which the first opening is six ticks old and the second is five. The second record is used in both. In this particular test, the earlier opening actually released the reading. The resulting use is wrong in both. **A common age can differ from the time this reading travelled.**

Now try a separate delivery with ages seven and six. Neither fits five. There is no attachment in either history.

Suppose we set aside the first example and reconsider the second delivery. In A the remaining ages are five and six. Six fits the **second** opening. In B the remaining ages are five and seven. Seven fits the **first** opening. The real source for this delivery is the second in both histories. The reconsidered answers differ even though the physical event is unchanged.

This is a calculation with the existing records. We can check it by looking up a repeated copy of the surviving example, because intersecting a set with itself leaves it unchanged. [The six lines of evidence](../../experiments/creative-audit/evidence/k1.txt) refer to [the original table](../../experiments/late-reading/evidence/pairs/later.csv). The two tests are separate probes of the same earlier record. No withdrawal occurred inside the original machine.

### Why no further example could have recovered this difference

If the record now contains only five, adding another example can preserve five or leave the record empty. The same new input has the same effect on both histories. Repeat this argument after every further example. No length of that process can recover the difference between the two second examples. An empty intersection also stays empty for that pulse.

There is an important limit in the other direction. Setting an earlier example aside **cannot remove five**. An age present in every example is still present in those that remain. Taking an example away can restore alternatives. For example, the recipient might retain the fact that five ticks elapsed while ceasing to use that fact to identify a sender. Forgetting one observation does not do that job by itself.

### How much must survive?

Keep the 18 allowed later probes. Require the exact set of matching openings each time. Every relevant age appears on a probe, and we can tell which opening was selected. Different sets of ages therefore have different possible consequences.

| What the examiner may require from the same two earlier examples | Distinguishable answer patterns |
| --- | ---: |
| All ordinary probes | 23 |
| Also, any probe with the first example set aside | 58 |
| Also, any probe with either specified example set aside | 225 |

There are 15 distinct earlier age pairs. An intersection is empty, one of seven possible single ages, or one of those 15 pairs. That gives 23. If either example may be omitted, the two requests reveal each original pair separately, in order. That gives 15 × 15. The intermediate case keeps the second pair and the ordinary intersection. For each second pair the intersection may be empty, the whole pair or a shared endpoint. There are 28 occurrences of endpoints also found in other pairs. That gives 30 + 28.

These are distinctions between required answers. They are lower bounds on what an exact reader without other help must distinguish, under these demands. A table of replies shows sufficiency if any such table is permitted. The calculation says nothing about how the reader acquired its operations or which storage form it must use.

## What the earlier work lets us simplify

The [earlier proposal for corrections](../../experiments/contact-survey/evidence/theory/Ada-next-session.md#3-when-the-first-zero-matters) already recorded which arrivals exclude a possibility. Narrow the demand to omitting at most one example named by the examiner. Start each comparison from the same original history.

For each relevant age, what would a later request have to know?

| Earlier examples that ruled it out | What to retain | When the age is admitted |
| --- | --- | --- |
| None | It is present throughout | Always |
| Exactly one | Which example it was | When that example is omitted |
| At least two | More than one | Never under this demand |

The names of further exclusions can be forgotten here. One omission cannot remove two. Conversely, asking the ordinary question and each permitted single omission recovers precisely those distinctions when every age is testable.

We checked every ordered triple of the 15 distinct pairs. There were 3,375 triples. For ordinary probes there were 23 different sets of answers. Permitting one named omission gave **303**. Permitting two gave **3,375**. These are [new finite checks](../../experiments/creative-audit/evidence/k2.txt) on a specified continuation. They do not license successive unrecorded deletions.

Try the three pairs {1,4}, {2,5}, {3,6} and their reverse. No age occurs twice. A single omission leaves nothing common in either order. Omitting the first two together leaves {3,6} in one history and {1,4} in the other. The shorter record has discarded exactly what this new request needs.

## How changing the demand changes the result

### Can she tell that agreement was never broken?

Start with a known mark. Suppose an opportunity to read the next mark occurred, but its contents were missed. It might have been blank, a match or a difference. Now suppose two such opportunities were missed. In either case we cannot say whether the last mark agreed. We also cannot say whether agreement was unbroken.

Now we learn that the last mark agreed. With one missed opportunity, agreement cannot have been broken and restored. With two it could have been. Storing “open” separately for the two answers erases the distinction.

The [original monitor](../../experiments/habit/evidence/memory.py) already kept the combinations. The new check shows when that work matters. With four opportunities and any number of visible misses, preserving the full combinations takes seven distinguishable records if the original mark is known throughout, compared with six for the two separate answers. If the original mark is supplied only at the end, the counts are fourteen and eleven. We count the different answers a record must allow before that mark is supplied. With at most one miss the difference disappears.

Even these figures can overstate a narrower job. If all we ask is whether agreement was unbroken given a final match, including a separate result when a final match was impossible, four replies suffice with a known mark. If another offer can still arrive, five distinguishable conditions are needed.

### How many wrong attachments were forced?

The earlier study counted 6,720 single attachments to the wrong opening in 93,312 deliberately constructed histories. It established that being right on one particular history forced a mistake on its indistinguishable partner.

Consider a further demand. When a history has a constant journey time across all three episodes, require the correct single attachment if all constant histories with the same visible signals agree about the source. Allow the recipient to leave other cases unsettled. The examiner admits journeys of four, five or six ticks.

Under that demand, **5,760 wrong attachments are unavoidable** for a fixed rule working from those signals alone. In 11,520 histories a single choice is compulsory even though each visible sequence permits opposite actual sources equally often. Half must be wrong. If no single answer were ever required, a rule that always declined would avoid every false single attachment.

A rival given the duration range can suspend on the other 960 wrong attachments. That range was withheld from the earlier recipient. A second rival can make 49,920 further correct attachments whenever no constant history fits and the last delivery alone has just one physically possible source. So two procedures can make exactly the same number of forced mistakes and still leave different cases unsettled. Neither is credited to Ada. The numbers are consequences of a constructed family and a new obligation. They estimate no frequency in the world.

### Can a truthful reading require more to be remembered?

In a [study of two occasions](../../experiments/connected/evidence/Proofs.md), a reader needs to know which pairs of unseen properties remain possible. A later reading may help only if it concerns the right occasion. Suppose one property is already known to be zero on the later occasion. A delayed zero could simply repeat that observation. A delayed one must come from the earlier occasion. The two values do different work.

We considered all 15 nonempty collections of possible binary pairs and asked what must survive for every permitted comparison. With no later sample, eleven different records suffice. A guaranteed reading from the earlier occasion reduces this to nine. A guaranteed reading from either occasion, with the source unnamed, requires thirteen. Every case can still receive a zero that reveals nothing, so the original distinctions are needed. A one can expose a new difference. If a truthful notice can also name an earlier zero, all fifteen distinctions become necessary.

That difference between thirteen and fifteen disappears on the five collections realised by the switches. Both versions require five there. The two specific calibration rounds in the later proposal need only two for this comparison. The larger result cannot be transferred without checking what the arrangement permits.

## What survives in the theory

Sensing limits the differences that can enter. An observation can register a difference on an occasion. Perceptual organisation can make some combinations available for further activity and exclude others. These are still working roles. The comparisons do not establish that every architecture has three distinct parts, or that every registration is already a judgement.

The practical question is what a later explainer might need. A common age can serve ordinary matching. A record of what ruled an age out can serve another operation. The ability to stop relying on a match while keeping the age is a third matter. No assumption about where an explanatory question originates is needed to tell these capacities apart.

**The next comparison should keep the observation intact.** Let the earlier match enter an activity. Change the condition under which the age was used as travel time. Check separately whether the elapsed interval remains usable, whether the old attachment continues to affect the activity, and whether an unrelated use survives. Before building it, identify who or what determines which dependence to suspend. Supplying that decision would permit a study of its consequences while leaving its origin open.

[What the method can establish](method.md) · [Inspect and reproduce the comparisons](../../experiments/creative-audit/README.md)
