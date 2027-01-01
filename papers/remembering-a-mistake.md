# Can Ada remember a mistaken comparison?

1 January 2027 · [Question and conditions that could defeat it](../agenda/using-a-repeat.md#extension--could-the-part-detect-a-past-mistake) · [What the older records show](../reports/using-a-repeat/records.md) · [Memory and an earlier observation](../reports/memory-as-environment/README.md)

Two readings were 0 and 0. An earlier part registered **Different**. Its movement was blocked. A later part encounters the same two readings.

It can now apply a correct comparison and get **Same**. What would let it register **that the earlier part had registered Different**? What if all we require is that a subsequent operation stop when there is a clash?

These are different requirements. Whether the second forces the information needed for the first can depend on whether there is a **third possible reading**.

This is a deduction about designed alternatives. We have no new observation of a machine making or noticing this mistake.

## 1. Locate the earlier act independently

A passage through the device produces two registered readings x and y from the same finite set V of q ≥ 2 values. They may be inaccurate about the external source. We judge agreement only against those **registered readings**.

An early comparator normally enters one of two settings, Same or Different. The two settings enable distinct paths. An error before the setting takes effect can reverse which one is entered. Define the actual result by this setting, independently of what the later part will do. With an unobstructed movement, changing the setting changes the path taken. Blocking both motors can leave that setting intact. Sending a command that fails to set either path is a third case, taken up in section 7.

Here are the grants for the main argument.

1. Either setting can be made for every pair of readings. Ordinary and reversed comparisons are both possible. Neither setting is exempt from error.
2. A later part is prepared by the first reading x and the effect of the actual setting. Its **entire** preparation P is a deterministic function of only those two things. Changing y while holding x and the actual setting fixed leaves P unchanged. No change of timing, movement or further input reveals y or the fault earlier.
3. After that preparation is complete it receives a faithful return of y from a separate memory. This is the second **old** reading, encountered later. The comparator had both readings when it operated. This part has never received y on its own before this return. There is no other way to consult the past.
4. The later part is to prevent a passage exactly when the setting actually entered conflicts with x and y. No question or justification is requested of it.

We give the designer access to a consequence of the setting. It would be circular to claim on this basis that the machine discovered which past comparison mattered or invented an error test. We ask whether the **later preparation** has to keep the identity of that setting after its direct effect has ended. The wiring below has no separate report of the setting at that point.

A procedure supplied only with x, y and motor success fails at once. Let the earlier readings be 0 and 0 and block both motors. The recorded setting can still be right or wrong. The required later effects are opposite.

## 2. The smallest case where the comparison can disappear

Use only 0 and 1. The following are all possible earlier preparations as described by us.

| Earlier x | What was actually entered | Later reading allowed to pass |
| --- | --- | --- |
| 0 | Same | 0 |
| 1 | Different | 0 |
| 1 | Same | 1 |
| 0 | Different | 1 |

A part with one bit can meet the requirement. Set it to x. The actual Different path reverses it. The actual Same path leaves it alone. When y reaches the part, allow it to pass just when it agrees with the bit. To see that both bit states are needed, hold x at 0 and present y = 0 after each possible setting.

After the first two histories the bit is 0. Which comparison did the machine make? Either is possible. **Even the pair consisting of that bit and the returned y cannot settle it.** Give both histories y = 1. In the first, Same was wrong about 0 and 1. In the second, Different was wrong about 1 and 1. Both result in an interruption.

The receiver can therefore respond exactly to every clash while being unable to say which of the two earlier settings was made. There is no need for the original value x to survive separately either. The bit preserves which further reading would be consistent with the earlier act. A larger machine could preserve more.

## 3. What a third value changes

Now let y also have the value 2. Compare precisely the two histories just merged.

| Earlier x | Actual setting | y = 0 | y = 1 | y = 2 |
| --- | --- | --- | --- | --- |
| 0 | Same | Pass | Stop | Stop |
| 1 | Different | Pass | Stop | Pass |

A return of 2 separates them. It differs from 0 and from 1. It cannot be consistent both with having entered Same about the first pair and with having entered Different about the second.

**For q ≥ 3, every exact preparation under section 1 must distinguish all 2q combinations of the first value and the actual setting.**

For Same at x the allowed returns form the one-element set {x}. For Different at x they are all of V except x. The one-element sets are different from each other. So are the sets with one missing element. For q ≥ 3 they are also of different sizes across the two kinds. Hence any two distinct combinations disagree about at least one permitted later y.

If both combinations left exactly the same preparation, give that same y to both. A fixed operation would have to both permit and stop its passage. Conversely retaining the allowed set suffices. With q = 3 exactly six preparations are needed. No knowledge of a label attached to a particular state was assumed.

There is no change in the number of possible earlier comparisons. There is no change in the binary demand on the later part. **The additional possible use of its preparation has made a distinction between earlier acts compulsory.** Even on an occasion when 2 never arrives, merging those two histories in advance would fail the job.

This is an informational statement. A fixed assignment of meanings to whole states is possible under the stated rule. It does not follow that a subsequent part can get at the whole state, that it actually reads the earlier result or that this is what it takes the state to concern.

## 4. The general condition behind the three-value example

Suppose the correct earlier classification is any fixed two-way rule of x and y. Write down the list of correct outcomes for each x as y ranges over **all** its possible returns. If the actual setting is the first class, the permitted returns are just the places in the list marked with that class. If it is the second, they are exactly the complementary set.

Group earlier cases together whenever they permit exactly the same set of returns. One preparation per different set suffices. Any difference between two sets provides a common later input requiring opposite responses. This proves the minimum and says precisely which distinction a minimum device can lose.

In particular **an earlier difference of setting can disappear in an exact device if and only if two rows of correct outcomes are opposite at every position**. For a particular pair of earlier cases with opposite settings, the corresponding rows have to be complementary for that pair to merge. This concerns the preparation before the later reading. It assumes the same full range of later returns after every case.

The turning point at three belongs to equality. It does not hold for every classification with three values. For example, divide the three values into two nonempty classes and compare only their classes. Opposite classes give complementary rows again. This explains why counting the number of distinct signals alone cannot settle how much of the past becomes available.

## 5. How a further part could observe the earlier result

Build the allowed set from q paths. The first reading prepares just its corresponding path. The Same branch preserves the preparations. The Different branch exchanges open and closed at every path. Both effects are driven by the actual settings before either motor succeeds. The separate return of y tries only the path for y. Give each contact a definite open or closed response. The successful passage of y need not involve identifying which of the two settings was originally made.

There is now an arrangement a different activity could encounter. Remove access to the original readings and the comparison. Consider a short interval **before** the paths are reset or used up.

- **One path.** Choose any one path independently of the history. Finding it open fits Same at its own value and Different at another value. Finding it closed fits the converse. No exact recovery from that contact is possible.
- **Two paths.** Both open would settle Different. Both closed would settle Same. But open then closed fits Same at the first place and Different at the second. This also defeats any adaptive two-contact procedure. After the first open, take the path that procedure would try next. If it is different, the pair just given applies. Repeating the first contact supplies no further distinction.
- **Three distinct paths, when q ≥ 3.** At most one can be open after Same. At most one can be closed after Different. A majority of open contacts therefore identifies Different. A majority of closed contacts identifies Same. The reader need know only that the three paths are distinct and their settings have held still. It need not know the earlier x or y. This is exact in the worst case among procedures that can inspect one path per contact.
- **One different kind of sense.** If each open path contributes one unit to an otherwise unloaded bar, a detector responding to at least two units distinguishes the two settings at once for q ≥ 3. This changes what can be sensed. Give it an unknown extra load or unequal contributions and the threshold needs a new argument.

For q = 2 even complete access to this arrangement leaves both possible settings for each reachable pattern. For q ≥ 3 a single selected path can still be insufficient even when the whole arrangement uniquely identifies the earlier setting. If trying one path destroys the entire arrangement before another contact, the three-contact operation has lost its means.

### Give the result an independent use

Suppose each earlier setting loads its own return spring. Even a jammed motor leaves that load. A later service pulse must be directed to the spring of the setting that occurred. The service part has no contact with the springs before directing the pulse. For this comparison we also assume the spring load has no effect on the probes.

Use the three encounters to prepare one of two return routes. Close access to the paths. Now supply the same service pulse in either case. This gives a separate operation using the proposed new registration. A correct classification of the original readings would sometimes service the wrong spring. A response to whichever motor moved would fail on a jam.

The springs give an independent consequence by which an investigator can check the later route. They are extra storage **outside the access of the component being counted**. Let the service part feel the springs themselves and a simpler route might suffice.

The probes also give a way of registering an earlier **mistake** accurately. Let x and y both be 0 but enter Different. For three paths ordered 0, 1, 2, the pattern is closed, open, open. The later registration selects Different, accurately. The earlier one was wrong. A separate test of y = 0 would interrupt the passage.

**Recovering the setting and detecting a mistake can fail separately.** Keep x = 0 and the actual setting Different. Whether y was 0 or 1, the same three paths are closed, open, open and the same spring needs service. Only for y = 0 was the earlier registration wrong. No number of contacts with this arrangement alone can detect that difference. In section 2 the converse was possible. The part could detect every clash while the earlier setting was lost.

If a further activity needs both distinctions, joining the two results for this same passage would give it the actual setting and whether that setting conflicted with the earlier readings. All four combinations occur. Neither answer alone can substitute for the other. If they concern different passages the inference fails.

This would be a genuine advance over merely repeating the correct calculation. The distinction controlling service can survive when the first readings, the setting and the probes have ceased to be available to the service part. The comparison, paths, three-contact access and reason for service were supplied. No claim that this organisation has emerged follows.

## 6. Where could the account be wrong?

Keep the earlier setting fixed and change one path from open to closed in the last example. The pattern becomes closed, closed, open. That is an ordinary pattern for Same at 2. All three contacts may report their current paths perfectly. The service part will now select Same and fail the earlier setting. Another inspection of the two original zeros could agree with its answer and still misreport what happened.

Three different accounts are at stake.

1. The later registration follows whether the original readings agreed. Vary the actual branch alone with the same two readings. The proposed mechanism changes its service route. A correct recalculation does not.
2. The later registration follows whichever motor moved. Keep both blocked and vary the branch. The proposed mechanism still changes its service route.
3. The later registration follows which way the majority of the inspected paths currently stand. The proposed mechanism **does** this. A device that we describe exclusively in those terms and that uses the same service wiring agrees even on the damaged case.

The third account remains live. We have located a failure relative to a separately specified service requirement. The alternatives “wrong about the earlier act” and “right about the current paths, followed by inappropriate use” can describe the same physical history. No further output of that unchanged mechanism will choose between them just because we have given them different names.

We can ask a narrower causal question. Interrupt the proposed later registration after probing and before service. If there is no further route and the service pulse is fixed, switching that registration alone should switch the service destination. A direct connection from the earlier setting, a surviving second copy or a new poll of the paths could defeat the inference. No such intervention has been run.

### Stable damage

Suppose at most e **paths** have changed since preparation, each remaining in its altered state during inspection. Any such set of changes is allowed, e ≥ 0. No path identifier or other information about the damaged set is supplied except that the receiver can visit distinct positions. For q ≥ 2, exact recovery of which setting occurred from the paths alone is possible precisely when **q ≥ 2e + 3**. At that threshold or above, **2e + 3** is also the least number of separate path inspections that can guarantee recovery in the worst case. The earlier requirement of fault-free comparison with y was a different job.

In that many distinct inspections, Same can give at most e + 1 open paths and Different at most e + 1 closed ones. Majority works.

For the limit on q, take Same at one position and Different at a second position. The ordinary patterns agree at those two positions and differ at all q − 2 others. If q − 2 ≤ 2e, divide the differing positions into two sets with at most e members each. Change the first set in one history and the second in the other. The resulting patterns are identical.

For the limit on inspections with sufficiently many paths, answer the first 2e + 2 distinct probes alternately open and closed, consistently on revisits. Any resulting set of e + 1 open and e + 1 closed answers fits Same with its one open path at the first open position and at most e other openings caused by damage. It also fits Different with its one closed path at the first closed position and at most e other closures caused by damage. Any shorter prefix can be extended to such a list. Thus choosing a later probe according to earlier replies cannot guarantee fewer. The two completed patterns could have been fixed before inspection.

Even one damaged path can defeat the **other** job however many values there are. Compare Same at 0 with Same at 1. Close the sole open path in each case. Both arrangements now have every path closed. The actual branch is still Same in both histories. A return of 0 should pass in the first and stop in the second. No inspection of the whole damaged arrangement and that return can settle which response is required.

A single wrong drive of **all** the paths by the comparison can exceed this damage allowance. More contacts of the same damaged pattern need not help.

## 7. Remove the grants one at a time

- **No error possible.** A constant pass suffices. Observing no interrupts in such cases is silent about the proposed capability.
- **A third value exists but cannot return.** If only 0 and 1 can return after the two cases of section 3, they can still merge for this job. If different cases permit different returns, a common distinguishing return needs to be demonstrated.
- **The earlier preparation gets information about y by another route.** It could store a single precomputed clash and deliver it later. Knowing only the time at which the final action occurred does not locate the comparison.
- **A missing setting.** A default open path that remains unchanged on Same can remain unchanged on failure to set either way. In that case there is no distinction in the paths. If a missing setting must always interrupt and failures are possible for every x and y, the permitted set for failure is empty. That adds exactly one required preparation to the section 2 or 3 count. It needs an independent physical consequence of completion. A simple design keeps every path blocked until a setting actually completes, retaining x upstream until then. This grants the coupling. It does not explain it away.
- **A different result is being sought.** A discrepancy between two historical readings and the earlier comparison says nothing by itself about the external marks. If both readings were mistaken, a correct agreement test can still be useless for the external task.

We have a reason for distinguishing three things. A prior act can constrain what a part could do. A further part can have access to a difference left by that act. A further part can actually register and use that difference. What the registration is about, and whether an activity can identify an earlier act as **its own**, require more. Nothing in this argument gives Ada a conjecture, a criticism of an explanation, or grounds for deciding which component to blame.
