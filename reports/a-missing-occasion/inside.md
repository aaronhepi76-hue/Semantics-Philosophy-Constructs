# Can a pulse matter if neither path sends it on?

There is a further connection in the [earlier wire materials](../../experiments/reading-count/evidence/earlier/wire/stream.py). I followed it because the first comparison stops at the detector. This is a deduction about the existing circuit called Near. The five inputs and the spacing below are our own contrasts. There is no claim that the earlier study ran them.

Take one detector with the same thresholds of 5 and 3. A pulse reaches **two paths**. Each draws on a supply that takes time to recover. Both spend some of it even when they fail to send a current. With one detector they start with equal supplies and always spend equal amounts, regardless of success. One can also retain some voltage from an unsuccessful attempt. The other clears it. Use the existing setting AK with a fresh circuit and equally spaced steps of one quarter of the circuit's time unit.

| What we give the detector | Pulses it makes | Current on first path | Current on second |
| --- | --- | --- | --- |
| 7 3 7 3 7 | 1 0 1 0 1 | 1 0 0 0 0 | 1 0 0 0 0 |
| 7 4 7 3 7 | 1 0 0 0 1 | 1 0 0 0 1 | 1 0 0 0 1 |

Follow the middle 7. In the first history the preceding 3 has restored readiness. The pulse draws on both paths. Neither has recovered enough to transmit. In the second history the 4 left the contact unable to pulse. Neither path is called on to spend anything at that instant.

Now give both the last 3 and 7. The detector pulses in both histories. **Only the paths that escaped the earlier expenditure send a current.** Both outgoing histories agreed up to this last step. The last level and the last detector pulse agree too.

Disable the sample at step 2 instead of giving 4, while still allowing the step to take place. The result is the second row again. The state of this circuit agrees from step 2 onwards for 4 and for the disabled sample. No common continuation can tell them apart through this circuit.

## What does this buy us?

A difference can have done work at a contact, already affected two further processes, and still have no distinguishing effect in their outgoing currents so far. Here the first path even retains some voltage that the second lacks. The second path shows that this particular later difference can occur without the residual voltage.

The examiner can see both the detector pulses and the currents in the return from Near. An observer of just the currents has a narrower view. Nothing in this derivation connects a new listener to them or gives either path a judgement that a report went missing. The circuit controls whether another signal goes forward. We still have to explain how a later process assigns it to a particular earlier occurrence.

## When exactly can the middle pulse stay hidden?

This calculation is optional. Use the mathematical rules of the device with exact real numbers. The values in the table above are inputs. The numbers below are the internal drives that have to reach **0.48** to send current.

Let p be the time between steps. Let t = 2p be the interval from one 7 to the next and x = exp(-t). During t the part still missing from a full supply is multiplied by x. A pulse spends 0.7 of the recovered supply. The first pulse sends a current and leaves 0.3 in each path.

- At the middle 7, if called, the available drive is **u = 0.7 - 0.49x**. Both paths stay silent precisely if x exceeds 22/49.
- With no middle pulse the final drive is **w = 0.7 - 0.49x²**. Both send a current if x² is at most 22/49.
- A silent middle pulse spends u. This lowers the final drive from fresh supply by 0.7ux. The second path then has **v = w - 0.7ux**. The first has **v + u × 0.01^t**, since part of the voltage remains. The caret denotes a power. At a quarter unit between steps the final drives are about 0.349 and 0.389, against 0.520 without that middle pulse.

Could the retained voltage make the first path send a current anyway? In the silent range it cannot. Since 0.01^t is at most x⁴, its final drive is bounded above by

**0.7 - 0.49x - 0.147x² + (0.7 - 0.49x)x⁴.**

This falls as x increases from 22/49 to 1. Its derivative is -0.49 - 0.294x + x³(2.8 - 2.45x). The positive term reaches its maximum at x = 6/7, where it is less than 0.45. Even at 22/49 the bound is below 0.471. The second path has still less drive.

Combining the first two conditions, the invisible middle pulse changes both final currents exactly when **p is at least ln(49/22) divided by 4 and less than ln(49/22) divided by 2**. This is roughly 0.20 to 0.40 in these units. At shorter spacings neither history gives a final current. At longer ones the middle pulse is already visible. Equality at the lower endpoint counts because reaching threshold sends current. The upper endpoint is excluded for the same reason. The stored numerical operations use finite precision, so the endpoint statement concerns the equations.

## Do the two paths ever part company?

Yes. Continue the first row at quarter steps with **3 7 3 3 3 7**. The first two added levels produce another pulse that goes no further. On the last 7 only the path retaining voltage sends current.

For a hand check, after each pulse with fresh release J the remaining supply is 3J/7. At step 7, the new release is about 0.3389. The first path has about 0.3778 including residual voltage. Neither fires. Four steps later, one time unit has elapsed. The new release on both is 0.7 - (0.7 - 0.3J) × exp(-1) for J equal to that step 7 release. It lies between 0.4798 and 0.4799. The second path falls short of 0.48. The first adds about 0.00378 from its earlier voltage and crosses the threshold. For the close comparison use 0.606530 to 0.606531 for exp(-1/2) and 0.367879 to 0.367880 for exp(-1), for instance by bounding the alternating exponential series. The equal supplies make the role of retained voltage visible here.

## Has a pickup ever supplied Ada directly?

Yes, in a **separate** [comparison of X and Y](../../experiments/second-question/README.md). In the circuit above we followed two currents. Here the examiner sends the detector's last pulse bit, including a zero, straight to a waiting position in a specified row. No current from Near goes to this worker.

Eight supplied opening rows have X, Y and Z alike. The worker then makes three further sets of registrations. In the middle one she receives X followed by Y and makes a forecast for Z. In the last she receives X and Z and makes a forecast for Y. These forecasts are automatic consequences of the supplied rules. The following three histories are the first three cases in the [saved timing record](../../experiments/second-question/evidence/timed_comparison.json).

| Outside X and Y during the middle job | Entered X, Y | Last forecast for Y | Outside final Y |
| --- | --- | --- | --- |
| Both stay at 1 | 1, 1 | Open | 0 |
| Both switch from 1 to 0 | 1, 0 | 1 | 0 |
| Stay at 1 and 0 respectively | 1, 0 | 1 | 1 |

## The first and second cases isolate an effect

Only the middle Y reply differs among the inputs reaching the worker. Its detector samples **6.561, 0, 4, 6.561** in the first case. In the second, the zero is replaced by about **4.305**. Only zero restores readiness here. The same last voltage gives a pulse in the first case and none in the second. Both replies are delivered.

Before Y arrives, earlier rows 2, 3, 6 and 7 all contribute 1 to the forecast for Z, counting rows from zero. In the first case these rows still enter afterwards along with Y. In the second, the 0 on Y conflicts with all four rows and excludes them. Only Y contributes, giving 0. So recovery at a contact **can change which earlier rows contribute**. In the first case Y by itself would have given 1 too. Actual inclusion and necessity for the outcome come apart.

The last job gives a stronger control. X now gives 0 and Z gives 1 in both cases. Where the middle entries agreed, X and Z both contribute to the forecast for Y, leaving it open. Where they differed, X is barred and Z alone supplies 1. Restore just the permission for X to supply Y on a copy after the last replies. The contrary 0 reappears and the forecast opens again.

The worker rebuilds these permissions from the entered facts on each addition. What persists is the earlier entry. We need not suppose that a particular permission decision made during the middle job was stored and transmitted unchanged.

## The second and third cases isolate a limit

The examiner takes X early and Y late. Both cases give the same delivered readings and worker states after each job, including the forecast of 1. In the second case the **outside conditions** for X and Y agree at each of the four work frames. In the third they differ at each. This opposition concerns neither the opening rows nor every sampled voltage. Both selected contacts can finish at 6.561.

Even retaining every one of those replies cannot tell the worker whether the conditions disagreed at one time. The second and third cases have the same sampling schedule. For the distinct question of recovering the schedule from the replies, compare cases three and seven. X was taken early in both. Y was taken late in one and early in the other. Every input to the worker agrees. The procedure already treats the two replies as entries of the same job. It shows how a contact can alter which earlier contributions enter a forecast **given that grouping**. It supplies no account of how the two arrived in the same group to begin with.

[When no message arrives](delivery.md) · [Start](README.md)
