# Can one part register that it fired with the others?

31 December 2026 · [The two groups and the rule](when-the-return-stops.md) · [The earlier question](../agenda/which-part-supplied-it.md)

Give one part, C, exactly the same succession of contacts twice. Require it to produce exactly the same sequence of pulses up to a particular instant. Also arrange for each of its neighbours to pulse the same number of times across the two histories. Then let the **same** neighbours send it the **same** pulses on the same occasion.

Could C now respond differently because of something that happened earlier? Could that difference have a further effect without anyone outside the machine interpreting it?

Yes. We can follow both consequences on paper in the [existing field](../experiments/ada-detail/evidence/field.py). A restriction on which histories are allowed is doing important work in the interpretation.

## 1. The calculation, with no individually selected member

Use the preparation of [the previous paper](when-the-return-stops.md). For example AB went first, DE last. The first comparison made AB pulse with C. C was then forced alone. We call AB the first group X and DE the returning group Y. The labels do not enter the machine. The calculation holds for any k members in each group, k at least 2.

At a normal opportunity every member gets the same intermediate contact. The returning group pulses if its current difference d is positive. A return without C raises d by one. A return with C reduces it by one. The first group stays at zero. Between opportunities force C alone. This gives the groups the very same incoming pulse each time.

Start with **one return without C** in both histories. Now d at Y is 2. Here are the next contacts. A dash means no pulse. The strong contacts and the choice between low and intermediate are supplied. No entry in the last two columns is fed into a later rule as a label.

| Step | Contact at C | Contact at every member, left history | Contact at every member, right history | Pulses on left | Pulses on right |
| --- | --- | --- | --- | --- | --- |
| 1 | Strong | Low | Low | C | C |
| 2 | Low | Intermediate | Low | Y | — |
| 3 | Strong | Low | Low | C | C |
| 4 | Strong | Low | Intermediate | C | C and Y |
| 5 | Strong | Low | Low | C | C |
| 6 | Low | Intermediate | Intermediate | Y | Y |
| 7 | Intermediate | Low | Low | C | — |
| 8 | Low | Intermediate | Intermediate | Y | — |

The difference in timing of the earlier member contacts is given. Whether an intermediate contact produces a pulse depends on the field. In particular, nothing in the external input to C at step 7 identifies a group, a time, or the earlier joint firing. At step 6 every single site gives the same response on both histories.

## 2. Why the last two rows follow

On the left Y responded without C at step 2. On the right Y responded with C at step 4. Each Y member gained one in total either way. At step 6 d was 3 on the left and 1 on the right. Both are positive. Y responds, adding one on both sides. The members have identical total loads across the histories.

At step 7, C receives the previous pulses of Y. On the left every C connection towards X has load 1/k and every one towards Y has zero. The mean across all 2k neighbours is 1/(2k). Zero is lower. C fires.

On the right all these connections have load 1/k. The mean is also 1/k. The rule leaves C quiet. Thus the same pulses reach a differently responding C. This comparison, not a direct inspection of a list of firings, accounts for the difference.

At step 8 the members receive C on the left and nothing on the right. The response on the left is Y. Without a previous pulse nobody responds on the right. The difference matters to another activity in the same field.

The following are predictions of the stated equations, not interventions we have run.

- Prevent just the pulse from C at 7 reaching the members on the left. The last response disappears.
- Supply that pulse to the members on the right. Their d at Y is now 2. The last response returns even though their earlier history is unchanged.
- At the end of 6, exchange just the loads on C's connections to Y between the two records, in both directions on those connections. C's response at 7 exchanges. No individual receives the name of Y. The examiner would have to identify the connections to make this change.

These cases separate a change operating through C from the other changes to Y. Even with identical total loads the two sets of connections within Y differ. Removing and supplying the pulse are important because the last response alone cannot tell us what was used.

## 3. Was the earlier **comparison** the source?

Consider the right history. At 4, before the loads change, Y has d equal to 2. Its members respond by the intermediate rule. Suppose instead they are made to pulse directly, as they can be by the strong contacts of this field. Keep X quiet, C high and every other event as before. The pulse set is identical. So is the **entire state** immediately afterwards, and every subsequent pulse under the same further inputs.

Under the [literal implementation](../experiments/ada-detail/evidence/field.py), the strong contact can bypass the comparison. A common cause or a different circuit could also supply the pulses. The original distinction between contacts would have to be available separately to tell these apart. Preventing Y's pulse would change C's later response. That consequence does not tell us whether the comparison ran.

We can go further without forcing any individual member. Replace step 2 on the right by the left contact as well. Y now pulses at both steps. C still meets Y once and gives the same silence at 7. Remove both permissions and Y meets C at neither. It still responds at 6 because its starting d was 2. C pulses at 7. Across all four alternatives, the registration at 7 distinguishes whether Y fired with C at 4, independently of whether it returned alone at 2. This rules out simply counting Y's responses. It leaves open what produced them.

## 4. When that historical reading fails

Extend the histories by an earlier extra opportunity with C strong, at a time when Y can still respond. Skip the meeting at step 4 instead. In both cases there has now been one joint response. For a direct comparison replace the span from steps 1 to 5 with **two** opportunities having C strong, each after C alone, then force C alone once more. Allow the members to respond in just one of these two slots, either the first or the second. Keep them low at the other. They start at d = 2. They meet C once and end at d = 1.

The only change in either slot is the very same increment for the group C and Y. At the last reset the entire state agrees. Neither C nor anyone else confined to this state and the same further inputs can tell **which** slot saw the meeting. Every later calculation can be accurate about the remaining loads while being an unreliable indication of that specific occasion.

Something else could mislead. The step 7 comparison is a relative one. A different earlier load towards X can imitate or reverse the effect of a meeting with Y. For example add one more joint firing of C with X before the two possible slots, forcing that group and then C alone. This increases each CX load to 2/k. It lowers d at X by one, so X stays silent on the returns. With one meeting of C and Y, the Y links now fall below the mean and C fires. Within the initial family a pulse indicated **no** meeting.

## 5. What the example earns

1. The connection changes are available to C because C compares the incoming group with its other connections. Some other part with only the pulse total would lack this access.
2. The registration at 7 has an effect within the device. This is stronger than a difference that only an investigator can read from the table.
3. We supplied the earlier opportunities, the reference connections and the limits on what else could have changed them. Under these restrictions the result separates two histories of its own participation. The present comparison itself cannot identify the person or mechanism responsible for a pulse, the act of comparing, or the date of an earlier meeting.

The most economical interpretation is that C registers a relation between the currently active group and its own altered responsiveness. The historical description is conditionally accurate. The field has no independent way here to establish the conditions that make it accurate.

This matters for [the earlier memory question](../reports/memory-as-environment/README.md). An altered part of the machine can serve as a source to an ongoing activity in that same machine. We have a specific route from an automatic comparison through changed connections to another comparison and another response. We have also found an exact limit on inferring the origin of the first comparison from the rest of the route.
