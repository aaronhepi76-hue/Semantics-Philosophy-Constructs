# When losing an influence helps

[Predictions](../../agenda/coexisting-uses/loss.md) · [Added controls](../../agenda/coexisting-uses/repairs.md) · [Record](../../experiments/sharing-and-loss/evidence/loss.json) · [Independent calculation](../../experiments/sharing-and-loss/evidence/loss_reference.json)

## Why bring in a fifth site?

Suppose you tell me that two different things have been retained and you show me two different connections. I still want to know what difference either made to anything the machine subsequently did.

Here one difference in the earlier history affects whether site 1 responds to site 2. A separate difference affects whether site 4 responds to site 2. Site 5 can respond to either sender. We can therefore see a further consequence inside the machine. The five sites all follow the same rule.

First let each sender act separately. Give 2 a strong contact. Then allow just 1 to respond at intermediate intensity. Then allow just 5 to respond. Repeat this sequence through 4. The other sites have low input. Interrupt a pulse going to 5 and the corresponding positive response disappears. Restore the pulse and the response returns.

The examiner prepared four histories. Write p for which of two earlier pairings was more frequent, and s for the number of times 1 and 4 had been active together. No site gets either label.

| p | s | Through 1 | Through 4 | Both admitted together | Intercept only 1 before 5 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | 1 | 0 | 1 | 0 |
| 0 | 5 | 1 | 1 | 1 | 1 |
| 1 | 4 | 0 | 0 | 0 | 0 |
| 1 | 5 | 0 | 1 | 1 | 1 |

The prediction that “No sender gives a tie” needs clarification. Site 5 gets a tie when neither sender fires. At the senders themselves there **are** ties. Site 4 ties when s = 4, and 1 ties when p = 1 and s = 5. All ties are silent under the specified rule. The predicted pulse table stands.

When p is zero, 1 always responds. So 5 responds whether or not 4 did. In those two cases we have made a difference at 4 which has **no effect on 5**. Remove 1's contribution to 5 on that occasion and the difference at 4 has an effect again. We held fixed what 1 and 4 had already done to their connections together. Both separate uses still work.

This is one precise sense in which suppression could help. Something already available in one part fails to make a difference to another. Prevent what interferes with its reception and it can make a difference there. Who prevented it here? **We did.** Starting with a low contact at 1 gave the same immediate result and also prevented a change between 1 and 4. The two interventions differ.

## When Ada herself withholds a response

The strength stored between two sites records previous joint activity. At intermediate intensity a site responds to a single active neighbour when their shared strength is *below* the average strength in its row. A high intensity always makes it respond. Whenever two or more sites respond together, each shares one unit equally among the others.

After the separate uses we activate 1. Next we keep 1 high and allow 2 and 3 to respond. Of the two, only the one which had shared **less** with 1 responds. What happens to the next change?

| Earlier connections 12 and 13 | Sites that respond | New connections 12 and 13 |
| --- | --- | --- |
| 1 and 2 | 1 and 2 | 2 and 2 |
| 2 and 1 | 1 and 3 | 2 and 2 |

The missing response matters because the entire unit goes to one connection. Force both candidates to join 1 and that unit is split. The difference between the connections survives. Both trials add the same total to the two connections.

Repeat the two early activities. Both now depend on s. With the third pulse restored, the earlier behaviour remains instead.

| p | s | Before, through 1 and 4 | After the ordinary change | With the extra pulse |
| ---: | ---: | --- | --- | --- |
| 0 | 4 | 1, 0 | 0, 0 | 1, 0 |
| 0 | 5 | 1, 1 | 1, 1 | 1, 1 |
| 1 | 4 | 0, 0 | 0, 0 | 0, 0 |
| 1 | 5 | 0, 1 | 1, 1 | 0, 1 |

In the ordinary run Ada has changed what the first use is sensitive to, leaving the second use intact. An effect of the very same connection between 1 and 4 can now reach 5 by either route. Removing that connection before the change prevents both earlier transmissions wherever they were positive.

Two further controls isolate the cause. Allow all three pulses but direct the unit to the partner who would ordinarily have responded, putting the other loads back to their ordinary values. The new dependence returns. Conversely, keep the equal division and remove just the extra change between 2 and 3. The new dependence still fails. These are examiner edits after the response. Here the decisive difference lies in what gets written.

### An exact test of that explanation

Name the two connection strengths a and b in order. Let T = a + b and δ = a − b. With the other connections unchanged, the drive at 1 after 2 alone is

`(s + a + b)/4 − a = (s − T − 2δ)/4`.

It must be nonpositive for s = 4 and positive for s = 5. Thus the required and sufficient condition here is `4 ≤ T + 2δ < 5`. Originally T = 3, δ = −1 or +1. After the ordinary change T = 4, δ = 0. Restore just the former difference at the new total and the old use returns. Remove just the difference at the old total and 1 always fires. Both features of the change matter.

There is a danger of arguing in a circle. Once we require this one binary result on this one occasion to depend *only* on s, of course it cannot still report p for all four cases. That tells us nothing about whether removing p helped. The useful comparison is what a particular missing pulse allowed the same unit to do. The separate intervention at 5 tested a different consequence entirely.

## Where did the old difference go?

There is an interval in which looking at all the connections would give the wrong answer. Immediately after the ordinary change the entire connection tables agree at fixed s. But the sites still active are 12 in one case and 13 in the other. Site 5 has a drive of +½ in the first and −½ in the second.

* **Use it now.** Give 2 a strong contact with 5 intermediate. Only the first history adds a connection between them. Later the old distinction can be transmitted directly from 2 to 5. Both new uses remain.
* **Wait one contact.** First force 2 alone. All the connections and all the activity now agree. Give the same opportunity to 5. I initially expected no further change. In fact both cases write the connection. They now do the same thing. From identical complete states no common future inputs can separate those pasts in this deterministic field.
* **Keep it in the same sender.** Instead give 1 and 3 high input with 5 intermediate immediately following the equalisation. Force 123 and then 35. Both new uses work. On a later copy, three 12 contacts followed by a lone 3 let the original sender 1 again transmit the p difference to 5. The [exact rows](../../agenda/coexisting-uses/repairs.md) show how the same sender can retain another use.

A later independent observation about the old event could of course supply a distinction again. The impossibility concerns **these merged states under the same subsequent contacts**.

## Previous use can keep something alive

There is a fourth possibility. Return to the early activities. Let the two senders act together on a common cue at least once before equalisation. Apply the same change. When s = 5 the older p distinction survives. When s = 4 it disappears on the overwrite as before. No extra route was installed.

Only in the p = 0, s = 5 case did 1 and 4 actually pulse together. Each such occurrence increases their connection by one and makes both positive drives more positive on the next occasion. The other three cases add nothing. If we provide this opportunity a times, the connection therefore holds `s + a(1−p)(s−4)`. Equalising 12 and 13 leaves it alone. A later common contact sequence 12, 13, 13 brings the drive at 1 on cue 2 to one quarter of the difference between this connection and five. The old distinction once again has a consequence in the s = 5 cases.

The connection already served both uses. Using them together adds a record of **whether they coincided**. The old dependence can cease at the usual destination and still be available through the consequences of its own previous exercise.

[Predictions, including equal-duration controls](../../agenda/coexisting-uses/loss.md) · [What the picture field does](pictures.md)
