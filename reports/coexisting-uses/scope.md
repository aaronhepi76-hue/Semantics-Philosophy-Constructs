# How much can we protect?

[General paper and proof](../../papers/protecting-one-use.md) · [Two earlier comparisons of a picture](pictures.md) · [What happened on repetition 17](continuing.md)

There are two ways to read the question.

1. Can a change leave one activity undisturbed **in the circumstances in which it is being used**?
2. Can it be guaranteed to leave that activity undisturbed **whatever happens next**?

Yes to the first. For the second, we have to say what is allowed to happen. That has led to the most general result of this investigation.

## A specific case before the general one

Give the same 13-site field a picture. Let it respond. Then carry out the simultaneous exercise. Present 13, let 2 and o respond, then let 4 and j respond to them. Consider a version left as it is and a second version given six further contacts. The six are 24, 23 and four occurrences of 26. We have imposed these additions in the second version.

Choose the result at j as the use we want to protect. The result at 4 is the other use. Compare the two versions under the same later circumstances. To see what matters at j we need just four quantities.

* The drive at 2 on 13.
* The drive at o on 13.
* The drive at j on 2 alone.
* The drive at j on o alone.

If the first two agree, the same senders act. The recipient adds the contributions of the active senders. Agreement also on the last two quantities therefore guarantees the same result at j. Any fully prescribed set of pulses adds the same amount to each corresponding quantity in the two versions. That is true for one such contact and for a million.

The six contacts we gave the second version change **none** of the four quantities. They touch neither o nor j. At site 2 all six raise the total by one each. This raises the threshold on 13 by one. Only the contact with 3 raises a connection being compared and it does so by exactly one. The changes cancel.

But the recipient 4 is different. In B, the earlier picture 15, it now remains quiet where it used to respond to 2. We have changed one use while protecting another across a whole class of future histories. The [proof](../../papers/protecting-one-use.md) also establishes necessity. A difference in even one of those quantities can be exposed at j by a suitable common sequence of prescribed pulses. This is stronger than keeping the same result on the unaltered exercise.

## Change just one permission

1. Give 2 alone a strong contact in both versions. The activity immediately before the next step is identical.
2. Keep o high and allow 4 to respond. In the first version it joins o. In the second it stays quiet. Only one version adds to the connection between 4 and o.
3. Now perform **exactly the original exercise**. The new connection raises o's drive from zero to 1/6 in one version. That is enough. Site j responds in one and remains quiet in the other.

The changed activity could now affect what was written just once. It reached the previously protected operation through the result of that joint activity. The two arrangements were given exactly the same intervening inputs.

## The general result

Take any number of sites from three upwards, using this rule. Choose any fixed finite test of their new responses. It must be possible for the test to give at least two different results. You may specify the whole test before you see the histories. You may read just the last pulse of a particular receiver.

**If there is any ordinary behaviour in which two histories could ever differ, there is a way to make that very test give different results.** The preceding contacts can all prescribe the pulses exactly, except for at most one occasion. There one site can respond at intermediate intensity alongside a single high site. All others are quiet. The places, the occasion and the preceding and following prescribed contacts may depend on the histories.

This says something stronger than simply following one site until a difference appears. You may insist on testing it by a particular operation and only at the end of that operation.

The reason has three parts.

1. If the earlier difference can ever matter, the examiner can bring it to the point where one site responds differently, using only forced contacts if any are needed.
2. That site can leave one different connection with a partner. For any given site, some such connection **has to be capable** of changing the chosen test in some circumstances. Otherwise add as much as desired to every connection at that site. Choose one of them heavier than all the others together. Given enough repetitions these additions can overwhelm all earlier differences in each comparison the finite test could make. If no individual addition could ever affect its result, the test could not have produced two different results to begin with.
3. The same prescribed changes in both versions can bring the test to circumstances where that particular addition matters. If the original difference already affects the test in these circumstances, we can omit the extra joint activity. If it does not, the addition makes the difference. The [proof](../../papers/protecting-one-use.md) shows why these changes can all be made with ordinary positive additions.

Even the freedom to choose which two sites take which roles matters. Under this one-opportunity rule, remove a single ordered pairing and there are histories and a test for which the promise fails. We constructed that case for all 110 ordered choices over three through seven sites. The general construction covers any number from three.

## What the finite checks add

[One implementation](../../experiments/sharing-and-loss/evidence/protection.json) made the preceding inputs using the proof. [A second](../../experiments/sharing-and-loss/evidence/protection_reference.json) grouped the histories by actual responses to common sequences.

On four sites we tried 273 starting histories in 37,128 unordered pairs. The receiver had two potential senders. The four quantities agreed in 1,728 pairs. For each other pair we constructed a distinguishing sequence. A separate enumeration found 175 pairs with unequal quantities still undistinguished by sequences of up to two frames. Allow three and every one of those 175 can be separated. There is no general three-frame guarantee.

On three sites the fixed transmission test was silent after *every* preparation of length at most two. The test requires one connection strictly larger than a second and that second strictly larger than a third. Two forced steps from blank cannot produce the required ordering. Three can. Restricting what we tried could have made the test look constant.

## What this leaves open

The histories must still differ in a way that could affect future pulses. Some differences between numerical records are permanently invisible. A previous distinction may also have disappeared throughout the arrangement. The theorem creates no information about an external event that left the very same state in both histories.

The proof gives the examiner control of individual inputs, exact unbounded accumulation and as many prescribed contacts as required. It supplies no internal process for identifying the appropriate preceding sequence. It says nothing about how likely that sequence is when a sense is attached to an ordinary environment. It certainly cannot establish that an arbitrary creative agent must have this property.

A consequence for the architecture is nevertheless clear. To say which uses can be kept separate, specify **what can affect the next change of the arrangement**. Drawing a boundary around sites presently used for one operation does not settle this. In the example, a single occasion for two activities to change a connection together undoes the protection.
