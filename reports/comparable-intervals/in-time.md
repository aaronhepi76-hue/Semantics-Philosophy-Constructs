# Could the comparison guide an act in time?

28 December 2026 · Further deduction after the two readings, checked separately · Before a clock experiment

[Main answer](README.md) · [Original proposal](../../agenda/before-alignment.md) · [The earlier active use of marks](../passage/README.md)

**A comparison can be exact and still arrive too late to guide the act it concerns.** There are two reasons for separating these cases. An earlier process might have discarded part of its history. Or the first contact that distinguishes the two clocks might still be on its way. Perfect retention does nothing to remedy the second loss of opportunity.

## What was supplied

Yesterday’s clock A measured an activity of four ticks and a separate round trip of twelve ticks. Each A tick lasted one of our units. The only record carried forward is the fraction one third. More generally let the earlier activity last d units, a positive multiple of four. What survives is its fraction d/12. The earlier action can be shorter or longer than the separate reference.

Today the same trip still takes twelve units. A new activity begins at a marked start. The required response is a single pulse after as much time has passed since that start as yesterday’s activity lasted. Only local tick boundaries are opportunities to act. B’s tick lasts either two or four units throughout today’s measurements. Either possibility can follow any earlier activity. Tick boundaries, including the beginning of the trip, are exact. All counts and retained fractions needed for the particular cases fit.

The automatic recipient has the earlier fraction, local starts and ticks, the departure and return contacts, and whatever it can retain from these. When two records agree, neither timing between contacts nor a separate waiting process gives it any other influence that varies across histories. The response changes no earlier contacts. We require the act to occur on time, with no earlier or extra pulses. We supply the rule below. Neither an instruction naming the right tick nor our external units enter the recipient.

## Place the same trip at two different times

| Tick duration today | Ticks for the trip | Tick required to repeat yesterday’s four units |
| --- | ---: | ---: |
| Two of our units | 6 | 2 |
| Four of our units | 3 | 1 |

**Trip completed before the new activity starts.** Multiply the retained one third by the local count for the trip. That gives two ticks or one. Count from the new start and emit once at that position. A different earlier wait changes the pulse. If the earlier activity lasted eight units, its fraction would be two thirds and the same operation would give four ticks or two.

**Trip starts with the new activity.** At today’s first tick both histories have just the same earlier fraction, the same starts, one tick and no return. In one history four units have passed. The pulse is due now. In the other only two units have passed. A pulse now would be early. No deterministic operation with that access can meet the requirement in both. Later, either completed trip lets the recipient work out exactly which tick was required.

## What if the activity lasts longer?

With the trip starting at the new start, the local records must agree before tick three. At tick three the trip ends in one history and in the other it continues. With a prior activity of sixteen units the pulse is due at tick four or eight. In either history the return now arrives before the pulse is due. The same multiplication works. The clocks and the travel times were left alone. Only the earlier duration changed.

For each allowed d, the earliest required tick is d/4. With sufficient counting and retention for the chosen range, this gives an exact boundary for this example.

* If the return contact can affect an act on the tick on which it arrives, the task is possible for d at least twelve. A return at three or six can determine the act by the required tick. For d below twelve the earlier of the two required acts precedes the first possible difference.
* If the return can first affect the next tick, twelve itself fails. At the decision for tick three, both histories are still identical. Sixteen is the first allowed duration that works.

The statement concerns the possible responses for each retained fraction. An architecture required to handle the entire range including four cannot succeed throughout in the simultaneous-start arrangement.

## A way to get the right pulse while ignoring yesterday

For a twelve-unit activity under immediate access, an ordinary connection could pass the return contact straight through to the output. It would always produce the correct pulse on that one task. It need never consult yesterday’s fraction. Keep today’s trip and clock unchanged and change yesterday’s activity to sixteen. Passing the return straight through would now act too soon. A mechanism that used the earlier fraction by the supplied rule would wait. This separates the two accounts of the pulse. Other ways of making the same distinction remain possible.

For a direct check of the timing boundary, put k = d/4. The required pulse positions are k and 2k, with returns at three and six respectively. The times left after each return, in local ticks, are k − 3 and 2 × (k − 3). Both allow immediate action from k = 3 onwards. Both allow a one-tick delay from k = 4 onwards. Before the first usable difference, a test for the absence of a return cannot distinguish the histories either. If such a test could already affect the act at tick three, that would itself be immediate access.

[The specific check on this extension](audit.md#could-a-late-answer-still-guide-an-earlier-act)

## What this adds

A later observer might give a completely accurate account of which tick the pulse belonged to. It would be a mistake to attribute the same access to the process that had to act earlier. We should look for **the first difference that can affect the act**, and compare it with the first opportunity at which the required acts differ.

Using one clock for today’s trip and target, a faithful reference, the representation of a fraction, the operation and the required response are supplied. These make a conditional example of timing passing from one activity to another possible. No run has shown that Ada constructed this comparison, that she selected a repeatable event, or that a physical mechanism could respond without delay. The investigator asks the question.
