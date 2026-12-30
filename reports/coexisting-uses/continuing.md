# The seventeenth repetition

[Before both uses were tried together](../../agenda/coexisting-uses/exercise.md) · [First results](../../experiments/sharing-and-loss/evidence/exercise.json) · [Predictions for continued use](../../agenda/coexisting-uses/continuing-proposal.md) · [Subsequent record](../../experiments/sharing-and-loss/evidence/continuing.json)

The picture comparison produced the expected difference on the seventeenth exercise. I think the most important thing we found was that by then **we could prevent the current message from reaching its recipient and still get the expected difference**.

Here is exactly what that means. Return to the same thirteen sites and change one starting example. A sees positions 12, B sees 15 and C sees 13. A and B again occupy the same two columns, with a single dot moved. In all three cases, after the first response we repeat one exercise. Call it K.

1. Present picture 13.
2. Give sites 2 and o an opportunity to respond together.
3. Give sites 4 and j an opportunity to respond to what just happened.

| Start | Active senders | Active recipients |
| --- | --- | --- |
| A | Neither | Neither |
| B | 2 | 4 |
| C | 2 and o | 4 and j |

These differences between the three cases persist indefinitely under this repetition. They conceal two changes.

## The first change occurs immediately

In C the two senders have just been active together. Each adds one to its connection with the other. The outlet o still responds to the repeated 13. But were we to present 15 next, it would now also respond. That picture occupies different columns from 13. Twelve of the 27 possible comparisons go wrong. Omit just the write between 2 and o and all 27 remain intact. The pulses went ahead in both cases.

## The second change takes longer

Consider j in C. With 2 alone its drive is its total connection strength divided by 12, less the strength of its connection with 2. That first total is 45. The connection with 2 has strength 5. With o also present the first drive is instead 2 × 45/12 − 5 = 2½, because the strength to o is zero.

Every joint response of 4 and j adds one to the total at j. It leaves the strength to 2 alone. So after k earlier exercises, if we intervene just before the recipients respond and remove the pulse from o, the drive at j is

`(45 + k)/12 − 5 = (k − 15)/12.`

On the sixteenth exercise there have been fifteen earlier ones. With the pulse intercepted there is a tie. Site j stays silent. On the seventeenth the same intervention leaves a positive drive. Site j responds anyway. In B, j and 4 have never responded together. There is still a visible difference between B and C.

If we remove just the past increases between 4 and j in C, dependence on the present o pulse returns. The earlier activity explains the change. It would go too far to conclude that o has ceased to matter. Its current pulse still increases the drive and can still contribute to a new connection. It has ceased to be necessary for **this binary response under these conditions**.

## How many changes must a repair make?

Initially the outlet responds to the right two columns on all 27 two-dot pictures in the test range. Consider the damaged C arrangement after k exercises. Two pictures it should reject, 15 and 68, use four distinct positions. Both now give a positive drive of k/6 if k is positive.

Each time o changes its connections, it shares one unit. Even if every bit of the unit goes to those four positions, the sum of the two drives falls by only 2/3. Why? The two subtractions together gain at most one. The two thresholds each rise by 1/6. We must remove a combined excess of k/3. Therefore **at least half as many new writing occasions at o, rounded up, are necessary**. This argument allows the changes themselves to depend on what is already stored.

There is a second consequence. Suppose k is positive and even and we meet this bound. Every unit had to go entirely to those four positions. But the same calculation works with any two different members of the left column in place of 1 and 6. Only 5 and 8 occur in every such set of four. The entire change has to go to them. Each needs k/4. We can predict the location and total of the changes, even though many different histories make those totals possible.

Could we just prescribe the same additional pulses in all three histories? From two earlier repetitions onwards, **no**. On picture 15, o must respond in A and stay quiet in C. Write R for the same additional total at o in both cases and e for the part of it going to 1 and 5. The two requirements are `e < (2+R)/6` and `e ≥ (k+R)/6`. For k ≥ 2 these [inequalities](../../agenda/coexisting-uses/exercise.md) are incompatible. Giving the same external contacts can still work because the field can respond to those contacts differently.

Here is a history that makes exactly those changes. Present 13 then give strong input at 5 and 8 with o at intermediate intensity. Repeat. Only in C does o join in and increase its connections to 5 and 8. With r repetitions, all 27 comparisons work precisely when **2r ≥ k and r ≤ 5k**. The lower bound is attained. Too many repetitions instead raise the threshold until an unchanged connection with 2 no longer suffices to reject 12.

This concerns the number of times the specified connection row must change, independently of how many other events the arrangement goes through. The history uses two contacts per such change. The field was given no instruction to spend less time on a repair.

## Must we know when to stop?

If we choose the number of repetitions from k, **we** have supplied the count. If we simply keep repeating, at some point all the answers are right, then they are wrong again. No indication of that moment was supplied to Ada. The [earlier repair](../../agenda/coexisting-uses/repairs.md) also gives a repeating variant that gets all the answers right at exactly one block boundary and loses them on the next.

We wanted a single activity that could be repeated **without knowing k**, so that for every finite earlier count both effects would eventually return and stay. The following arrangement does it.

1. Carry out the original exercise K exactly as before.
2. Give two of the 13 then 58 contacts described above, letting o respond each time.
3. Twice make 2, 3, 5, 6, 7, 8 and j active together. All other sites are quiet. Call this common group G.

G changes no connection at o. At 2 it raises the threshold for 13 by just the increase in the connection to 3. These changes cancel. At j it changes the balance between its total activity and its exposure to 2. That is enough to make a pulse from o necessary again.

| What has been restored after 30 earlier exercises? | Completed blocks required |
| --- | ---: |
| All 27 immediate comparisons at block boundaries | 10 |
| The next scheduled response at j depends on the current o pulse again, with all 27 correct | 15 |
| Both conditions would also hold if we began a fresh exercise after any intermediate step thereafter | 16 |

The last row is checked on copies. The exercise itself is never interrupted in the continuing history. Leave out G and the picture relation returns, but this dependence on o can remain absent. Keep G and omit the extra contacts at 5 and 8 and the dependence can return while the picture relation remains damaged.

The 27 comparisons concern o. A successful exercise on 13 does not establish that j can receive the comparison on each of the other 26 pictures.

### Where the three numbers come from

After t new blocks in C, put k+t for the total K exercises and 2t for r in the repair condition above. The 27 comparisons work at the boundary precisely when 3t ≥ k. The next K alone adds another one to the required count, so continuous preservation requires 3t ≥ k+1.

With o intercepted, the drive at j times twelve is k−15−t. Each K adds one. Each G subtracts one. Without interception it is 30+2k+2t and remains positive. The current sender therefore matters at scheduled exercises once t ≥ k−15. Starting a fresh exercise just after the K response but before either G requires t ≥ k−14 instead. Substitution gives the three counts in the table. These calculations repeat by induction because the actual senders and recipients still give exactly the original responses. In B the drive at 4 on 2 remains 11/60. Removing the current 2 makes it tie.

The order of events matters. Nothing in these trials changes by itself with the passage of time. A distinct time-dependent study would need a rule for what happens in an interval with no contacts.

## Can we avoid even the first interruption?

Yes, if the supplied activity is changed. In a construction called H the examiner first adds three pair contacts (45, 46, j6). On the second frame of the exercise, 2 and o can still respond, but we also make 5 and 8 active. The same two recipients follow. Use G twice after each round.

In C, 2 and o now join 5 and 8. The single unit from o divides into thirds across those partners. It increases all three connections that have to exclude a position in the middle column. In A and B, o adds nothing. If we begin before damage, all 27 possible next responses are preserved at **every step**. In B, 4 still needs 2. In C, j still needs o. And now omitting just the most recent increase between 4 and j makes j fail at the next exercise in C. Its drive drops from 1/3 to zero. The fresh write itself matters. Starting after even one prior plain K instead leaves enough to continue after that omission.

That qualification matters. In C, give 4 just the contributions from 5 and 8, intercepting **both** 2 and o after the joint change. The two relevant strengths at 4 sum to 2 × 56/15 + 1. Its total is 49 + k + t after k original exercises and t completed H blocks. The resulting drive is `−3/10 + (k+t)/6`. As soon as k+t reaches 2, 4 can fire without either of the two original senders. This is a deduction from the contacts, additional to the individual interceptions in the replay.

The [full equations](../../agenda/coexisting-uses/continuing-proposal.md) specify the changes for any earlier k. The profile in C recovers after k complete H blocks. The change in its outlet load on 5 and 8 suffices exactly when (1+t)/3 ≥ (2+k+t)/6. The check of current o dependence in C returns when t ≥ k−14. A check on every intervening stage adds one to that last requirement. The particular additional positions 5 and 8 were chosen knowing what relation to preserve.

### A consequential limit to the protection

Here is a separate hand deduction from the supplied H contacts. Take B with no previous damage and change the next picture from 13 to 15 on a copy after nine blocks. The starting picture in B was 15. Site o still fires correctly. The total at j has risen from 46 to 64. The connections with 2, 5 and 8 have each risen from 5 to 8. The connection with o is zero. If the active set is 58o the drive at j is `3 × 64/12 − 16 = 0`. If it is 258o the drive is `4 × 64/12 − 24 = −8/3`. Either way j is silent. Before the nine blocks either group made it respond.

This is a loss at the destination even though the originating site still gives the original response on each of the 27 pictures. We should test the whole range **where the result is used** as well as where it first appears. This deduction was made during review, after the original trials.

## A failed prediction worth keeping

I thought I could replace 58 with 68, leaving the designated inputs to the recipients equal in effect. That failed. The earlier j6 contact meant 6 now contributed an extra one to the strength tested at j. At the first test in C its drive fell from 1/3 to −2/3. A proposed 57 replacement also changed an unintended input, this time to 4.

We then [recorded a new comparison](../../agenda/coexisting-uses/continuing-controls.md). Both versions now start with j7 in place of j6. The other two earlier contacts give equal strengths between 4 and each of 5 and 6. The repeated group G includes both. Neither position is in the cue 13. Consequently the two versions have identical drives at the named senders, identical drives at the recipients and identical effects of intercepting their incoming pulses. This remains true at each exercise by the same distribution of increments to the tested sums.

Yet the 68 version in C leaves the outlet's connection to 5 at 1/3. On picture 15 its drive is (k+t)/6. It fires when k+t is positive. The original comparison says it should stay quiet. Even **agreement about the current causal contributions on the tested activity** leaves open what other comparisons the arrangement can make.

The [main calculation](../../experiments/sharing-and-loss/evidence/continuing.py) and a [separate calculation](../../experiments/sharing-and-loss/evidence/continuing_reference.py) checked earlier counts 0 through 18, 24, 30 and 60. Arbitrarily many repetitions are covered by induction using the formulas and the unchanged actual responses. No site was given k or a target. The once-only preparation, strengths of the contacts and recurring schedules are substantial contributions from the designer. We have no demonstration that a field can organise its own protection.
