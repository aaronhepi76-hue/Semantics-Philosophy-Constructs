# How many sites can keep the contributions of one signal separate?

30 December 2026 · Hand argument before trials · [Terms and controls](one-arrival.md) · [Ordinary share rule](../../papers/which-intervals-can-matter.md#the-field)

The strongest comparison we currently have in mind is this. One site S emits. At a single later step m≥2 other sites can each be affected by that one pulse. An examiner on copies can withhold its arrival at any subset. Alternatively we can give the same sites low contacts to suppress their responses. All other contact choices are held fixed. We want each of m specified subsequent activities separately to depend on whether its own site received and acted on the signal. Each should actually work **in succession on the same field**, for every pattern, and after every finite number of complete repetitions. Can a fixed rule achieve this at all sizes?

## A restriction with an exact answer

For the first comparison assume that the only pulse before the receipt is S. The intervention changes only the arrival to named sites on that step. Each reached recipient responds and each missed one stays quiet. At the very next step **force a common pulse set**, independent of the previous pulses. Require the subsequent effects to distinguish all 2ᵐ subsets. No record outside the ordinary table and active set is available to the field. The trials will test the conjecture that the least number of sites required under that immediate replacement condition is **m+2**.

Suppose there are just S and the m recipients. The same S either fires or is quiet during the receipt, independently of the local interceptions. If S is quiet, no arrival and any single arrival give no change on any pair. If S fires, no arrival gives no change and all arrivals give a common increase on every pair. After the common forced step even the pulse sets agree. A uniform addition to every strength changes no input in the field. Both cases leave some pair of distinct patterns indistinguishable on every subsequent ordinary history. This proof does not impose any particular wiring or preparation, except for the stated field and interventions. It is a bound on a very particular comparison. It cannot be applied to every instance of two uses.

## Achieving the bound repeatedly

Use S, m recipients i and one additional site C. There are m+1 neighbours per site. All unmentioned sites are low. Let

`z = T_S−(m+1)Q_SC,       dᵢ = Tᵢ−(m+1)QᵢS.`

Thus S responds to C alone precisely when z>0. A recipient responds to S alone precisely when dᵢ>0. We first specify an ordinary reachable preparation.

* Force S with all the recipients once. Then force just all the recipients m times. Every dᵢ now equals m−1/m. The value of z is one.
* In the positive history give one all-low step. In the negative history force SC. Now z is 1 or 1−m respectively. All dᵢ remain the same.

One cycle is the following sequence. No reinitialisation takes place between cycles.

1. Force C, then let S respond alone. Give C high and the recipients intermediate. Every reached recipient fires with C. Call the resulting subset U. The diagnostic control withholds the signal only at the missing recipients. The alternative control leaves deliveries alone and gives these recipients low contacts. **Every responding recipient increases its dᵢ by one**, regardless of how many other recipients responded. All its new partners exclude S. This holds even if only one site received because C was high.
2. Force each pair Si once. This immediately replaces the receipt mask, beginning with the first pair. Each recipient's d falls by m. S gains m in z in total. The values now are −1/m for those who missed, and 1−1/m for those who acted on the arrival.
3. For each recipient i once, in any order, perform its following complete activity. Repeat the combination of a forced S singleton and `C?i` exactly m−1 times, then force S alone and give `S?i`. All successful pulses at i with C add one to dᵢ. The last successful pulse alongside S subtracts m. If the response began positive it remains positive at each of these opportunities until the last change, with net effect −1. Otherwise none occurs. Thus each activity produces m later pulses and changes at its own site, or none. No other recipient's row changes. At the last success z goes up by one.
4. Force all the recipients m times, then force SC once. These last groups restore every dᵢ to m−1/m. The SC subtracts m from z. The total change to z over the cycle is the number of successful final responses.

Consequently S still responds in the positive preparation even if an entire cycle was intercepted. It remains quiet in the negative one. Every subset of arrivals can be followed by every other subset on the same running history, with the same correspondence between the most recent receipt and each subsequent activity. All the deliveries and contact schedules are supplied. The ordinary recurrence does **not** give the arrangement the means to choose what to withhold.

A failure on any subset, order of recipient activities or pattern in a subsequent cycle would defeat the prediction. In particular calibrate a subset on a history that has previously behaved differently. Compare the ordinary steps with explicit interception of the initial signal at each site. Check that a pulse in an activity really changes iC and later iS, and that withholding the current singleton signal at one later read removes that increase. Do not assume its interference has no effect thereafter.

## What is and is not refreshed

At the end the old contrast need no longer control the next activity in the same manner. To ask whether it still exists anywhere, compare two equal-sized subsets differing by exchanging A and B in a single cycle. No induction has said the two **tables** must agree. For example, if exactly one recipient is active in a cycle, its iC rises once at receipt and m−1 times in its own activity. Its iS also gains an extra unit. The other receives none of these extra changes. A common continuation need not retrieve the old use. The two complete tables still differ nonuniformly, so the earlier [ordinary pulse result for reachable states](../../papers/what-one-site-can-reveal.md) is relevant. Test an actual further consequence without supplying which site is the answer to the field.

For the strongest matched case consider two successive cycles with exactly one distinct recipient in each, A then B versus B then A. All changes within each cycle have been specified in terms of the successful recipient. They add in either order from the same positive preparation. The last forced SC is common. The final states should be **identical**. Earlier differences mattered in practice while the activities were being performed. Neither ordering can now be recovered by any common future. Distinguish the ability to exercise a contribution when called upon from the retention of an account of when it was used.

## Why keeping the pulses for one more step matters

Do not silently extend the impossibility to m+1 sites if the next step can still respond to the receipt. Here is a proposed counterexample for **distinguishability**. Start with S and m recipients, all mutual recipient connections equal to b>0, no connection to S. Prepare by forcing all recipients together repeatedly. Choose b large, for instance m+2 by repeating (m−1)(m+2) times. Supply S alone, then S high and the recipients intermediate. Any reached subset U responds. Now give S low and all the recipients intermediate **before** replacing the active set with a common forced step.

If all were reached, the preceding set is full and all inputs vanish. The increase so far is uniform. If none was reached, every recipient receives just S and all respond, adding an increase on the recipient group alone. For every nonempty proper subset U, the S row has a positive increase exactly on the members of U. It is unchanged by the intervening response since S is low. This S row separates every such subset modulo uniform additions. The full and empty cases differ by the receiver-group increase modulo uniformity. Thus with this one additional opportunity, all 2ᵐ patterns give different reachable tables modulo uniformity. After a common forced step some ordinary future can distinguish each pair by the previous result. This argument does not require the exact second responses for the intermediate subsets.

This is a bound on access **somewhere** after the extra response. We have not supplied one fixed continuing use for every recipient at m+1. The difference between those two claims is important. The earlier positive construction supplies actual uses at m+2.
