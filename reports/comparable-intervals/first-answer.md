# Can Ada compare two durations without a common clock?

28 December 2026 · First answer, revision 1 · No clock experiment

[Question left by the lamp](../../agenda/before-alignment.md) · [Which differences reach another process?](../passage/README.md) · [The last shared example](../shared-example/README.md)

**I think she can, under specifiable conditions.** One way is for both clocks to register the same stretch of activity. Another is for the order in which two activities affect one another to exclude every duration relation except one. I expect the more interesting difficulty to be whether the relation established on one occasion still applies on another, and what survives long enough to use it.

## Which comparison?

A clock counts repetitions of a local process. I can ask whether two counts agree, whether the intervals lasted equally long, or whether the readings concerned the same occurrence. Two different occurrences can last equally long. Two clocks can count differently during one occurrence. A comparison of duration alone cannot identify a sender.

I use the time in a toy construction to define actual duration. No operation in Ada can read that time. Assume positive tick lengths, complete counts, exact endpoints and no rounding for the numerical argument. Shifting the zero on a clock leaves every elapsed count unchanged. Changing its rate can change every comparison below.

The recipient starts in a specified condition. Count everything capable of affecting it, including when it is called, anything it has retained, the timing of deliveries and any process that continues to change while it waits. In the examples where I say that it receives only records, it has no additional way to measure the gaps.

## What the counts can settle

Four ticks here and four there can represent four units each, or four and eight. The recipient can receive exactly the same two numbers. A necessary condition for an always correct comparison is that **every permitted history giving the same available record gives the same answer**. Otherwise the same deterministic operation in the same state would have to respond differently to what is identical for it. For a finite set of records one could supply a table when this condition holds. This is the identification argument of [Computational Semantics, Part VII](../semantics-audit.md#what-a-reading-settles). It says nothing about the origin of a suitable operation.

More precisely, suppose the first and second counts are positive numbers of ticks m and n. Let a and b be the durations of their respective ticks, constant during each measured interval. The durations match precisely when b divided by a is m divided by n. Ask which values of b divided by a remain possible given the whole record and all the actual constraints.

* Only that value remains. Equality follows.
* That value is excluded. Inequality follows, even if several rates remain possible.
* That value and others remain. The record leaves the comparison open.

Consider four ticks against one. If the second tick could last either one or two first ticks, the first interval must be longer. An exact conversion is unnecessary for that distinction.

## How might an ordinary event help?

Suppose two local counters run while a single contact is closed. The same closing and reopening start and stop both counts, or delays on each route are equal at its two ends. One counts six, the other three. The second tick took twice as long during this event. Four first ticks can now be compared with two second ticks. They represent equal durations if that relative scale holds for the two target intervals. Neither the absolute duration of the contact nor the setting of either clock is required.

The contact need never last that long again. A repeated event of fixed duration is a different provision from one event received in common. With strictly separate episodes and no overlap or retained connection, the first construction may be unavailable. Repeated references whose durations stand in a known relation provide another route.

An operation could store the two reference counts and compare the first target count times the second reference count with the second target count times the first reference count. In the example both products are twelve. The designer supplied the start and stop conditions, the means of retaining the counts and this comparison. The shared event supplies a relation between the counts. Agreement alone does not show that the two receivers registered the same event.

If the second clock changes after the common contact, identical records can accompany different durations. Keep the reference counts six and three and the target counts four and two. Let the first tick last one unit throughout. The second tick lasts two units at the reference and either two or four at its target. The targets last four and four or four and eight. The second clock can recover before another common contact. Even two agreeing checks, one before and one after, can miss what happened in between.

## Can a relation arise without counting the same interval?

The [working manuscript](../../sources/README.md), Part XVI, derivation 16, lines 1904–1942, already answers part of this. The desk sends a letter. An activity in the other office begins after that letter arrives and ends before the return letter reaches the desk. The activity lasted less time than the entire round trip. The order of effects settles this strict inequality without synchronising clocks. Applying the bound to a later occasion requires that the relevant conditions persist.

Here is a stronger conditional case I propose. It uses two local mechanisms and positive travel times. A and B denote the two mechanisms. An A tick lasts one unit in our description. B takes two of its own ticks to complete an activity. The recipient registers the following order and local marks, without the travel times.

1. At A’s zero a signal leaves. Its arrival starts B. B immediately sends a reply which reaches A at tick one.
2. At tick four A sends another signal. B registers it before the end of its two ticks.
3. B sends an end signal at that end. It reaches A at tick five.

B began after A’s zero and before its one. B finished after A’s four and before its five. Thus B lasted **more than three and less than five** A ticks. If each B tick lasts exactly one, two or three A ticks and is unchanged during the activity, the only possible duration is four. Its duration therefore equals the first four A ticks. No label saying the durations match travelled between the mechanisms.

Where did equality come from? The order and the restricted alternatives together. Allow a B tick of one and three quarters as well. Here are two possible histories on paper.

| Event, in A units visible to the investigator | First history | Second history |
| --- | ---: | ---: |
| B starts | 0.5 | 0.75 |
| First reply reaches A | 1 | 1 |
| B completes one tick | 2.5 | 2.5 |
| A sends again | 4 | 4 |
| B receives this signal | 4.125 | 4.125 |
| B finishes | 4.5 | 4.25 |
| End signal reaches A | 5 | 5 |

All four journeys take positive time. B only records the arrival between its first and second ticks, with no measurement of the fraction of a tick. Nothing at either end measures the travel times separately. The same delivered marks and order now allow B durations of four and three and a half. This is an argument about possible histories. It is not a run. This exchange compares overlapping activities. For separate later targets it supplies a calibration only if the relative scale carries over.

## A difficulty upstream of the clocks

Our earlier lamp used ages already found to be common to three examples. In a changed construction allow each example its own clock. Suppose each first-example tick lasts two units and the remaining ticks one unit. Give the first example the pair 5 and 2 in one history and 5 and 3 in another. Give both histories 6 and 4, then 7 and 4. These are permitted local pairs from [the previous study](../../experiments/shared-example/README.md).

If we first retain only the common **numbers**, both histories leave an empty report. Now disclose all the clock rates. Is there a duration common to all three examples?

In the first history the first pair lasted ten and four units. Four occurs throughout. In the other it lasted ten and six. Neither occurs throughout. The very same empty report and the very same later clock information require different answers. This assumes a fresh reader of that summary with no other access to the examples. The old experiments did not vary their units.

**My prediction is that there are two separate ways this can fail.** The relation between the units may be missing. Or an earlier operation may already have discarded what a perfectly good relation would have allowed a later operation to compare.

## What belongs to Ada?

The model might register individual contacts and ticks, distinguish an arrival before a closure, and use that distinction together with a retained count from another episode. This gives possible roles to sensing, observing and perceptual organisation. No explanatory question has to occur in any of them. The proposed operations have not yet run. We chose the contacts and possible rates and made the deductions.

An alleged counterexample must keep the same access. An accessible transit time, a continuously running process or an earlier report could distinguish histories I have called identical. If the claimed histories cannot occur under the actual timing and delivery rules, the corresponding argument fails. If the reference conditions hold and the proposed products nevertheless misclassify durations, the proposed sufficient condition needs correction. If the original individual registrations can still matter after the empty report, their loss has not been demonstrated for that recipient.

Before writing a harness I would settle whether the recipient gets individual counts with their conditions of measurement or only the already combined report. That difference can determine whether any later comparison of the clocks will help.
