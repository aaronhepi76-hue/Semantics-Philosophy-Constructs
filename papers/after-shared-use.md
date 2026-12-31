# What can remain after two uses of an observation?

31 December 2026 · [The question and possible refutations](../agenda/after-shared-use.md) · [When memory can be a source](../reports/memory-as-environment/README.md)

Suppose Ada has made two observations. Both registered high. Four activities A, B, C and D each used one of those settings. Two activities used each setting.

**Did A and B use the same observation?**

I thought some continuing connection to the earlier settings might be necessary for a later activity to make this distinction. It isn't. A common supply can retain it after every connection to those settings has gone. There is a precise limit to the claim. The same contact can also give exactly the wrong impression.

These are deductions about two proposed mechanisms. Neither is an experimental result from Ada.

## 1. Which relation?

One outside event can lead to two completed observations. One observation can be used twice. Two independent observations can be delivered by one mechanism. These are three separate relations.

The [earlier inlets](without-a-complete-inlet.md) already showed how other reports could force coincidence at a common event. The [draining vessels](../reports/enduring/README.md) showed how a limit on the number of bearers could tell us which one came back. The [anonymous receiver](../reports/which-arrival/README.md) allowed at most one report from each arrival in that comparison. Applying that rule to the two uses would settle the question against sharing in advance.

Here we hold both completed settings fixed and change **which setting actually supplied each activity**. We count an operation as complete before its effect branches. Each setting operates the jobs ready to take it. Once a job has taken a setting, it no longer accepts another. Which branches are ready can vary. All three divisions into pairs and both orders are admitted. The two settings make the same individual result available to each job in every case.

In these constructions, withholding a setting with its branches ready prevents both the strokes it drives. Interrupting one branch after distribution prevents only that stroke. The drive itself does the work. We state the connections that make these consequences follow. Observing both strokes fail together would be insufficient to identify these connections in an unfamiliar device.

## 2. All four jobs draw at once

A and B each need four units of work. C and D each need two. We chose to investigate the two larger jobs. Their demands distinguish them in advance. Nothing about those demands settles which setting each actually uses.

Each setting drives its jobs through one stroke lasting two equal intervals. The earlier setting delivers three quarters of the work in the first interval. The other delivers one quarter. The rest comes in the second interval. **All four jobs draw on the same supply during both intervals.** Knowing which jobs were active together tells us nothing.

| Jobs using the earlier setting | Earlier setting drives | Other setting drives | First draw | Second draw |
| --- | ---: | ---: | ---: | ---: |
| A and B | 8 | 4 | 7 | 5 |
| C and D | 4 | 8 | 5 | 7 |
| A and C, A and D, B and C, or B and D | 6 | 6 | 6 | 6 |

In the first line three quarters of eight plus one quarter of four gives seven. Five units remain.

A part that accumulates the amount drawn finishes at **12 in every case**. No calculation on that number alone can distinguish the histories.

Now suppose the same supply warms in proportion to the square of the total draw in each interval. Take the two durations and the proportionality constant as one. Assume the same starting condition, negligible cooling and no other source of heat.

- Seven then five, or five then seven, leaves 49 + 25 = **74**.
- Six then six leaves 36 + 36 = **72**.

By the time of contact all the branches, drives and individual readings can be gone. One inlet responds above 73. A fixed operation can keep the next load disconnected for an extra cycle after a response. There is a definite opportunity to receive the response on every history.

In this construction the inlet responds exactly when A and B drew on a common setting. Interchange the two observations in every history. The heat stays the same. **The later activity can use the distinction even though, from its sole contact, it cannot determine which observation either of those jobs used.**

The supply has no list of the pairs from which to compute a result. We did grant a common period of work, different courses of delivery, a shared physical response, and a causal connection between the setting doing the work and that course of delivery. No address or clock reading is given to the later recipient. Timing enters the construction.

## 3. Exactly what must the supply preserve?

Suppose the response to a draw of size x is f(x) and the two responses add. The decisive comparison is

    f(7) + f(5)     against     2 f(6).

Equality defeats even a perfect reading of the final state. Inequality permits a threshold between the two values. A fixed sensor must actually distinguish them. A constant plus a fixed multiple of the draw always fails. Calling a response nonlinear is insufficient. For example f(x) = x + (x−6)³ + 216 increases with x for nonnegative x and gives the same total on the two sides.

### How much variation can the delivery tolerate?

Allow each branch to shift its own first fraction up or down by as much as δ, independently. Its total work stays fixed. We admit all such errors within [0,1]. The first draw can shift by at most 12δ since the four demands sum to 12. Write I for that first draw. With the square response,

    final heat = I² + (12−I)² = 72 + 2(I−6)².

For the separate case the distance from six is at most 12δ. For the shared case it is at least 1−12δ. Therefore a single threshold at **72.5** works for every δ strictly below **1/24**. This is a different threshold from the one chosen for the exact example. A fixed response strictly above 73 first fails when 1−12δ equals 1/√2.

At 1/24 let A and B share the earlier setting and reduce every first fraction by 1/24. In a second history let A and C share it and increase every first fraction by 1/24. Both histories now give exactly **6.5 then 5.5**. Both are admissible at any larger allowance.

The opposite answers have become inseparable even if we expose both draws in full. Greater sensitivity to that same supply cannot recover the distinction. A separate branch contact or a future consequence still accessible elsewhere would change the problem.

### What if the pair is specified only afterwards?

With demands 4, 4, 2, 2 the common heat of 72 leaves A with C and A with D indistinguishable. The first result applies to a privileged pair.

There is a stronger case. Let the independently known job sizes be a, b, c, d. Let S be their sum and x the sum driven by the earlier setting. Return to the exact three-quarter and one-quarter deliveries. Then the first draw is S/4 + x/2. The heat is

    S²/2 + (x−S/2)²/2.

The three divisions use x equal to a+b, a+c and a+d, or their complements. Subtract the heat for AC from that for AB. Then do the same for AD. The two differences are

    (a−d)(b−c)/2       and       (a−c)(b−d)/2.

Hence an exact reading distinguishes AB together from both alternatives **precisely when no job size on the AB side also occurs on the CD side**. Equal demands across the two sides can be exchanged without changing either draw.

Four different sizes are necessary and sufficient here for recovering the complete division in all cases. For 1, 2, 3 and 4 the three possible heats are 52, 50.5 and 50. A contact distinguishing these three values can preserve the division. One threshold alone cannot distinguish all three. Even one chosen pair can require more than a single threshold. Give A, B, C, D sizes 1, 3, 2, 4. The AB heat of 50.5 lies between the AC heat of 52 and the AD heat of 50.

With more jobs and two drives the formula still gives just the unordered pair of total demands. Distinct individual sizes no longer suffice in general. Even with three activities on each drive, sizes 1 through 6 admit both 1+3+6 and 1+4+5 on one side. Each sum is 10, each other side sums to 11, and the relation between the jobs of sizes 1 and 3 changes. No assumption of unlimited precision repairs that loss.

## 4. An alternative that uses order alone

This second construction has a stronger scheduling condition and needs no readout of the amount drawn. The two uses of one setting finish before either use of the other. Either setting may go first, and the two activities within each pair can occur in either order. Every use changes one common part. Nothing tells it when a new pair starts.

Start at state 0. A or B applies the first rule. C or D applies the second.

| Present state | After A or B | After C or D |
| --- | ---: | ---: |
| 0 | 1 | 2 |
| 1 | 0 | 0 |
| 2 | 0 | 1 |

One use of each kind in either order returns 0 to 0. So two mixed pairs end at 0. Two of the first kind then two of the second give 0 → 1 → 0 → 2 → **1**. Reversing the pairs gives 0 → 2 → 1 → 0 → **1**. The final state carries just the distinction we sought.

**Three states are necessary during the work**, even though only two final answers are required. Assume a fixed deterministic operation per activity, no other changing state, no position signal and access only to the final state. On two states an operation either erases the previous state by giving one constant result or preserves the distinction by leaving the states alone or interchanging them. A constant operation can be put last in two histories with opposite answers and would erase the difference. If every operation preserves the distinction, all four operations can be reordered without changing the result. Neither possibility works.

The state during the work matters. In ABCD and ACBD the states immediately before D are 2 and 1 respectively. Exchanging just those states would reverse both final responses to the same last use. An independent calculation from a surviving schedule could ignore this exchange. That is a proposed separating intervention, not a report of a trial.

**The scheduling condition does real work.** Keep the order ABCD but supply A and C from one setting and B and D from another. The final state is still 1. More generally, suppose two different divisions of the four positions are allowed, each with every assignment of activities. Choose two positions together in one division and apart in the other. Put A and B there. The entire named sequence can agree across opposite answers. No amount of memory of that sequence alone can decide the question.

## 5. Why this is still short of observing an earlier observation

Let two settings be copied. Drive the energy demands of A and B from one path while the two jobs obtain their actual answers from different copies. The supply still warms to 74. Or use one earlier setting for both jobs while spreading the power demand evenly. The heat is 72.

Even the separate interruption checks in section 1 may survive. Keep the power branches to AB and CD and interchange only the inputs that give B and C their answers. Give a missing data input a default low so it cannot prevent a powered stroke. Disabling either drive still prevents its two strokes. Cutting one stroke branch still prevents only that stroke. The answers stay high on ordinary histories. If possible, vary one setting’s value while holding power routing fixed and check which answers change. This proposed comparison goes beyond the all-high histories.

The physical rule still works. What failed was the assumed correspondence between the cause of the work being measured and the cause of the results being used. In the order example, scheduling can take the place of that correspondence. Both deserve independent scrutiny.

Even in the original case the later activity might simply protect a warm supply. A connection from the inlet to a cooling delay establishes a use of a present condition. The very same mechanism, including its response to altered heat, admits this account. The stronger interpretation that the new registration concerns an earlier observation has to exclude something further.

| Claim | What follows |
| --- | --- |
| Each setting must remain separately accessible for a pair relation to be available later. | The two constructions refute this requirement. |
| Equal results of the four activities imply that no distinction about their origin remains. | Both constructions refute it. |
| Any effects of common origin will do. | Simple accumulation and the equal-current histories refute this. |
| The later activity has identified an earlier observation as its subject. | Still open. A protective response fits the first construction. |

The designer supplied the local laws, the ordinary demands, the available contacts and the permitted histories. In the constructions the work would leave one common state and the later rule would use it. The identification of that state with a historical relation, the alternative account and all criticism here belong to us.

A permanent attachment and a temporary causal connection are different requirements. We can dispense with the former here. Removing every way for the earlier difference to affect what survives would defeat the very distinction we want to explain.
