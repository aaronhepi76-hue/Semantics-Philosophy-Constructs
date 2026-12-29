# How can a sense that missed both contacts determine which one Ada uses?

29 December 2026 · [Original question](../../agenda/no-shared-sequence.md) · [Predictions and corrections before the trial](../../agenda/no-shared-sequence-test.md) · [Proofs](../../papers/without-a-complete-inlet.md) · [Try it](../../experiments/incomplete-inlets/README.md)

A contact at position 10. Another at 20. The word *add* reached another part of the machine. One of those physical contacts occurred at the time of the word. Which one?

There is a sense in this machine that cannot register either contact. **Changing the order of its own readings can nevertheless change which contact Ada uses.** The same construction can make any one of an arbitrarily large number of contacts available.

## What we provided

A common source can release up to five events after reset. A sense can miss any of them. It can report an event once at most, and preserves their order. Reports from separate senses can arrive in any order. No sense is promised another report.

We gave the senses a way to register three kinds of event. Different events can be of the same kind. We supplied the correspondence between these kinds in the three senses. That is a substantial assumption.

| Sense | Its own readings | The part available for comparison |
| --- | --- | --- |
| Physical | A light at 10, a different intensity elsewhere, a light at 20 | a b a |
| Language | please add now | c a c |
| Arithmetic | 2 + 1, then 3 − 1, then 3 − 1 | b c c |

The integrator gets just those marks, one at a time, with the inlet they came from. It receives neither a number for the event nor a relation between particular readings. The physical part retains both positions. The language part supplies addition. The arithmetic part supplies the sum of its three results, seven. In this construction the arithmetic sense can register only b or c.

## Why the order matters

The physical readings require two a events and one b. The language readings require two c events. That accounts for all five possible events. So *add* belongs to one of the two a events. At this point either works. In the order c a b a c the word can belong to either a.

Now include the arithmetic readings.

* With **b c c**, both c events followed b. The word was between the two c events. So the word followed b. Only the contact at **20** did that.
* With **c c b**, the word preceded b. Only the contact at **10** did that.
* With **c b c**, either still fits. The arithmetic sum remains seven throughout.

No order of arrival was favoured. No sense saw the complete sequence. For the first two completed records the whole event order follows anyway. It is a b c a c or c a c b a respectively. These are different source histories. Holding fixed the actual events and the sampling of both the physical and language inlets could never give opposite forced pairings. A record from another sense determined which physical entry was relevant by restricting where the *other* events could have occurred.

## What the recipient actually formed

After each delivery a supplied procedure represents all possible ways to advance through the separate lists within the event limit. It computes, for each report, which already delivered reports of another sense can be its partners and whether it could lack one. It retains the lists. Separate sets of possible partners need not describe jointly possible combinations.

Consider the [two orders in the last two records](../../experiments/incomplete-inlets/evidence/arrivals.json). Suppose the reports already received are a b a, c a, and b c. The word has arrived. It could concern either contact or neither. The latter is possible in a b a c a, with the word on the last a. There is no promise that the instruction will be completed.

| Next report | What has become available before the final report |
| --- | --- |
| The language inlet gets *now* | There must be a partner. Both entries remain possible. |
| The arithmetic inlet gets its second result of two | There must be a partner. It must be the second entry. |

After both deliveries the second entry is fixed in either case. In **560 of the 1,680** orders for this input, the connection was fixed on delivery eight. It took nine in the others. For c c b it took nine in all 1,680 orders. These are counts of possible orders. They say nothing about how often each would arise. The movement waited for the private inputs in every case. At delivery eight both a b c a c and a b c c a can still fit the early determination. The ninth calculation replaces the eighth in the original apparatus. Having the result at eight and using that particular calculation are different claims. An established link survives for the specified report. A later word can change the subject. On c a c b a, let B register a further *add* at the final event. Its first *add* still belongs with entry 1. The new one belongs with entry 2. The four words together no longer make a valid instruction for this device.

## How we know what made the difference to the movement

The earlier part sends the positions, operation, sum and a reference to an entry. The remaining part can no longer consult the mark sequences. Two releases cause it to move first to the selected position plus seven, then back to the selected position. The procedure gives a reference two uses. Did both uses actually depend on it?

| Intervention with the same earlier inputs | First destination | Return |
| --- | ---: | ---: |
| Leave the second entry selected | 27 | 20 |
| Select the first entry before both movements | 17 | 10 |
| Change the reference only between movements | 27 | 10 |
| Change the second position from 20 to 19 only between movements | 27 | 19 |
| Redirect the first movement alone | 17 | 20 |
| Change the first position alone to 11 | 27 | 20 |
| Change the reference and restore it before either movement | 27 | 20 |

A return calculated by subtracting seven from the outgoing position fails the redirection test. A return to a position saved at the first use fails the change to 19. A second independent calculation from the old readings would need a route to them. Inspect the [actual transfers and reads](../../experiments/incomplete-inlets/evidence/acts.json) and the [connections between the parts](../../experiments/incomplete-inlets/evidence/rail.py). Changing a private position after transfer is an intervention on the stored entry. It does not change what was originally sensed.

The same sum with a different order gave a different connection. Conversely, keeping a b a and using *add it now* with arithmetic marks b c c or b c b kept the first entry fixed while the sum changed from seven to eight. The destinations changed from 17 to 18 and the return stayed at 10. The link at a b a / a b c / b c c was used even though the order of all events was still open. The possibilities are a b a c c, a b c a c and a b c c a. The sum here is six plus the count of b on the arithmetic inlet. Computing it from the expressions in the actual procedure cannot show that the marks alone lack that information. Changing *add* to *subtract* in the original case gave 13 then 20.

With two entries both storing 10 and with c b c, a separate consumer could move to 17. The part requiring a particular reference stayed still. A determinate result can be available without a determinate contributor.

## Did the earlier calculation itself reach the motor?

The first apparatus can determine the second entry before receiving *now*. It replaces this calculation when *now* arrives. On that path the [earlier calculation](../../agenda/keeping-the-first-connection.md) could disappear without changing the act.

We added a second arrangement. The first time a particular report has a definite partner, a register takes that partner. It refuses a further write for the same report. Each subsequent delivery still reaches the ordinary comparison. A conflict disables the stored reference and a different language operation changes the subject. The transfer takes its reference from this register.

| Held inputs and private values, changed calculation | Original apparatus | First result retained |
| --- | --- | --- |
| No change | 27 then 20 | 27 then 20 |
| Send 1 instead of 2 from the calculation at delivery eight, before the register can take it | 27 then 20 | 17 then 10 |
| Send 1 instead of 2 from the calculation at delivery nine, before transfer | 17 then 10 | 27 then 20 |
| Insert an extra b on A before the final word | No movement | No movement |
| Insert an extra c on A instead | 27 then 20 | 27 then 20 |

The last two rows change actual inputs. In both the language, sum and two stored positions are ready. The extra b would require six events and breaks the grant. The reference remains stored but disabled. The extra c fits the very same five events as before. A change to the stored reference before this c survived both that delivery and the word.

On the separate *add it now* path the first write selected entry 1. Exchanging its input produced the reverse difference. Across all 1,680 orders of each of these two records and of the c c b case there was one positive write per run and both versions sent identical packets when undisturbed. In the two early cases that write took place on delivery eight in 560 orders apiece. [The writes and the two transfers](../../experiments/incomplete-inlets/evidence/early.json) and [the rule for every write](../../experiments/incomplete-inlets/evidence/first.py) matter. A device allowed to overwrite a value whenever the two agree can pass simple exchanges.

This gives two examples with identical ordinary behaviour and different sources for the same later act. It shows how the first result itself can do work while the recipient remains sensitive to conflict. The retention rule was supplied expressly for this purpose.

## What would undo it?

Give the source one extra release and keep exactly the original records. In a b a c a c the word can belong to a third a. There need be no matching physical contact at all. The receiver allowed this. A rule favouring the least possible number of events would have hidden it.

Keep the original limit but allow a single event to trigger the arithmetic sense twice. In c a b a c the word can concern the **first** contact. The arithmetic sense receives b and reports the final c twice. Every raw input to the receiver is identical to the case in which the second contact is required. The unchanged receiver still used the **second** entry. It received no contradiction.

This is a systematic misattachment relative to the actual source. We can identify the connection the recipient used. We cannot infer that Ada recognises a violation or has an explanation of the source. The [earlier work on misattachment](../another-place/README.md) makes a related distinction with a different sampling rule.

## How far this goes

For any finite number of inlets with this law, a **single unused allowance** above the least number of events required by the records suffices to separate any specified reading from all the others. Duplicate its event and transfer that one reading to the duplicate. This can be done for any one reading in turn. It may be impossible to separate all readings simultaneously. Equality at the bound is necessary and insufficient by itself for a particular coincidence.

For r candidate contacts of the same kind, keep the physical and word records fixed. Let a third, always blind to that kind, select any of the r by the order of its other readings. With all three records shorter than the event limit, the [sharp minimum](../../papers/without-a-complete-inlet.md#how-little-will-do-for-arbitrary-selection) is **2r + 1 events and three kinds** for r at least two. More repetitions can [tolerate a prescribed number of omissions](../../papers/an-inlet-can-omit-a-report.md). In a different family even exponentially many further inlets can each be indispensable to one link. An exact sequential reader can even have to inspect exponentially many input marks in the event cap. This can be linear in the amount of input. It tells us neither how long a parallel calculation must take nor that one has to enumerate all combinations.

We designed the operations, the duties and the examples. The design did not name the winning entry. Which entry became available and when is a property of a particular encounter under that design. The distinction matters whenever the question concerns what the machine does for itself. Nothing at this stage requires it to originate the means by which it does it.

One grant still deserves attention. We told all three senses what counted as the same **kind** of event. Can they still make use of the same **occurrence** when each recognises repetition only in its own terms?
