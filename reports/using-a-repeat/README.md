# What did Ada register the first time?

1 January 2027 · Computational Semantics and Fable Inquiry

[Offline edition](Read.html) · [Plain text](Read.txt)

[Earlier evidence](records.md) · [How the question changed](../../agenda/using-a-repeat.md) · [Full argument](../../papers/remembering-a-mistake.md)

Suppose Ada received 0 and then 0. Something went wrong in the comparison. She registered **Different**.

Later she encounters an accurate record of those two readings. She can now compare them correctly. But the more interesting fact about the earlier occasion has gone missing from this account. **What could she encounter now that would tell her she registered Different?**

I thought we might have to give her a separate record of her earlier answer. There is another possibility. How that comparison prepared her for a subsequent activity can itself preserve the answer. Whether it must do so depends on what might happen next.

## 1. A result that can vanish as soon as it is used

First consider a much simpler receiver. It interrupts a drive exactly on an immediate repeat. On a first or changed reading the drive passes. Every next value is possible. Its own state is its only access to the past.

If the only values are 0 and 1, it needs three possible states between contacts. They are no previous reading, a previous 0 and a previous 1. To see why no two will do, try giving the same next reading to two of those states. There is always a reading that must interrupt the drive in one case and let it through in the other.

With exactly three states, **after 0 and after 0, 0 the receiver must be in exactly the same state**. It needs one state for each of the three earlier conditions. That leaves only one for a previous 0. The two histories had different effects on the drive. The receiver has lost that distinction. What the drive affected may still carry it.

If the same receiver must stay ready for further contacts and also make its latest result available afterwards, it needs five states. The previous 0 can now be a repeat or a first or changed reading. The same holds for 1. There is still the unused start. The [proof](../../papers/acting-on-a-repeat.md) covers any finite number of values and inlets, with the conditions on their access.

### Have we seen anything like this in Ada?

In one [older study](records.md#3-a-current-comparison-can-vanish-from-the-comparing-part) the right side received 2. If its earlier 2 was present, the receiver gave Level. Clear the earlier indications and the same incoming 2 gave First. Restore them and it gave Level. From the way the receiver works we can tell that the two copies were left in the same internal state after that contact. The investigator received the difference as it happened.

So an earlier click really had occurred in a case where the response was First. This is a reason to be careful about that word. It can mean that the active comparison had no earlier value available.

A [different machine](records.md#4-an-internal-recipient-can-use-the-result) did something further with a repeated pair of a place and a signal. It marked a plate. Interrupting that connection left the plate blank even though the repeated pair was still detected. The set recording earlier pairs acquired no new member. The plate changed.

Those observations belong to separate machines. Neither shows Ada observing her own earlier comparison.

## 2. Is the earlier comparison needed to detect a clash?

Return to the mistake. There are two readings and an actual earlier setting, Same or Different. It can be wrong either way. The setting directs one of two paths. The subsequent movement can fail independently. This lets us distinguish what was registered from whether it was right and whether anything moved.

Think about a second part of Ada. It receives the first value and is affected by the actual comparison. Direct access to both then ends. Later it will encounter a faithful record of the second value. It must interrupt an activity exactly when that value conflicts with the earlier comparison. Every return is possible after every preparation. We have given this part no earlier information about the second value except through the comparison itself.

Take two possible histories.

| First reading | What was registered | Which second reading would be consistent, given only 0 and 1? |
| --- | --- | --- |
| 0 | Same | 0 |
| 1 | Different | 0 |

In both cases it can prepare to let 0 through and stop 1. That is all it needs. It can lose **both** the first value and which comparison was made. Let the second reading turn out to be 1. Both earlier comparisons were wrong. The part can interrupt correctly in both cases and still be unable to distinguish those two mistakes.

Now change **one condition**. The second reading could also have been 2.

| First reading | What was registered | What to do if 2 returns |
| --- | --- | --- |
| 0 | Same | Stop. 2 differs from 0. |
| 1 | Different | Pass. 2 differs from 1. |

The two histories can no longer leave the same preparation. If they did, the same 2 would have to produce opposite effects.

This holds for every pair of earlier histories with different settings. A Same setting permits just one later value. A Different setting permits every value except one. With three possible values, one and two are different numbers of permitted returns. With just two possible values, each setting permits one.

**The mere possibility of a third return can force the preservation of the earlier comparison, even on a passage where the third value never arrives.** This requires the third return really to be possible after either preparation. Merely adding a third mark somewhere in the environment does nothing.

## 3. How could another part get at it?

Give the part three paths, one for each possible later value. Let the first reading open only its own path. A Same setting keeps that arrangement. A Different setting reverses which paths are open.

For example, with first reading 0 the arrangement would be as follows.

| What was registered | Path 0 | Path 1 | Path 2 |
| --- | --- | --- | --- |
| Same | Open | Closed | Closed |
| Different | Closed | Open | Open |

The returning value tries just its own path. Nothing needs to identify the earlier comparison separately to stop a conflicting passage.

Now let a further part make contact with the arrangement. It has neither original reading. It cannot see which setting was made. One open path fits either history for a suitable first reading. Even finding one open and one closed leaves both possible.

Three **distinct** contacts suffice if the arrangement remains steady. At least two open means Different. At least two closed means Same. This still works with more paths. A different sense responding to the total number open could do it in one contact.

Give that later registration work to do. Suppose the earlier setting had loaded one of two springs. A servicing pulse must go back to the one that was loaded, even if the motor jammed. The service part cannot inspect the springs before sending its pulse. After sensing the three paths it prepares a return route. Remove all access to the paths and then let the pulse arrive.

Return to 0 and 0 with an erroneous Different. The three paths are closed, open, open. The later part correctly prepares the route for Different. A fresh correct comparison of 0 and 0 would service the wrong spring.

**Does the servicing part thereby know there was a mistake?** Keep 0 as the first reading and Different as the actual setting. Change the second reading from 0 to 1. All three paths stay as they were. The servicing part routes the pulse exactly as before. The first passage contained a mistake and the second did not. Nothing this part can encounter tells them apart.

So either ability can exist without the other. A part can detect a mistake having lost which comparison was made. A different part can recover the comparison having no way to tell whether it was a mistake.

This is a proposed mechanism. **We have supplied** the link from setting to paths, the separate memory of the second reading, distinct contacts and the service requirement. The particular arrangement and the later return route would be formed before service. The explanation of which past act they concern is ours.

## 4. What might we still be attributing to Ada?

Keep the earlier mistaken setting fixed. Close one of those two open paths. The later part now encounters a perfectly ordinary arrangement with one open path. It can register that present condition accurately and send the pulse to the wrong spring.

We have identified a failure of the service. Where was the error? A mistaken registration of the past and an accurate registration of the present put to an inappropriate use can describe the same events. The service result alone cannot decide between them.

The [full argument](../../papers/remembering-a-mistake.md) gives further conditions under which the construction fails, and how many contacts it would take if some paths could be damaged before inspection. Even one damaged path can defeat the clash test. Let the only open path close. Whether it was the path for 0 or the path for 1, all are now closed. A return of 0 should pass in one case and stop in the other. It also explains why this particular turning point at three belongs to equality. Three possible inputs grouped into just two relevant classes can still behave like two.

## 5. What this changes in our theory

**Sensing.** A part can be affected by which path is open. Its range matters. Contact with one path, contact with three distinct paths and a response to the total are different means of access to the same arrangement.

**Perception.** The arrangement prepared by the earlier contacts organises the uses of later ones. A fixed incoming 2 can pass or be stopped depending on what was previously registered. Which three paths belong to one continuing arrangement is given here. We have not explained how Ada could establish that relation herself.

**Observation.** A further part could register a difference for this particular passage and use it after the original arrangement has gone. In the service construction there is a specific way in which a later registration could be accurate about an earlier mistake. The distinction between one reporting operation and another needs an account of their connection. Calling them both observations does not supply that connection.

This gives us three separate questions to take into other constructions.

1. What information **must** the earlier activity preserve to do its job?
2. Which part can **encounter** that information through its actual senses?
3. Which difference does that part **register and use** before the subsequent outcome?

The second can fail even when the first succeeds. The third can fail even when both earlier conditions hold.

For a possible explainer, a new solution to the original problem can erase a distinction needed to criticise an earlier solution. The old activity may have left just what is needed in the way it prepared something else to work. An automatic interruption can occur without anything identifying which mistake was made, still less explaining it.

Two other [deductions about time](../../papers/which-repetitions-count.md) and [copies](../../papers/a-copy-or-a-repeat.md) limit the reading. What counts as a repeat depends on which past contacts are still eligible. A fresh delivery can be a copy of an older observation. The source of a new contact needs its own account.

## 6. Can Ada observe the memory while it changes?

A single opening is first at A and then at B. If a part inspects A and then B, it finds two openings in succession. It could take this to mean Different even though there was only ever one opening.

Suppose the paths can trade places. The connection from a returning value travels with its path. The inspecting part can sense only whether a path at a fixed place is open or closed. There are three places. The lone opening or lone closure can change place at most once. Either setting permits any initial place and any such move in any gap. No movement is reported. The same earlier setting continues to govern the arrangement.

**Temporarily suppress the last place where an opening was found. Do the same, separately, for a closure.** At least one of the three places is always available. Each new reply replaces the temporary suppression for its own kind. There is no need to detect a move.

Now suppose a single opening is encountered a second time. It has to be somewhere else, so it has moved. It cannot be encountered a third time because that would require another move. Conversely, a single closure cannot be encountered three times either.

After five contacts one reply must have occurred at least three times. If it is open, the earlier setting was Different. If closed, it was Same.

Could any order have done this? **No fixed order of five or even six contacts suffices on these three sites.** Seven suffice. The [proof](../../papers/observing-moving-memory.md) covers any known maximum number of moves. Feedback changes which distinctions can be reached with the same means of contact. One more place already removes that advantage here. With a single move allowed, the fixed order A B C D A suffices. More generally, allow **every succession of positions with at most m moves after either setting**. The least number of contacts with feedback is then 2m + 3. A fixed order on three places needs 4m + 3. It can match the shorter count exactly when at least m + 3 places are available.

The freedom to move matters. If a move could occur only between the first two contacts, we could ignore the first and inspect the three places once each afterwards. Four contacts would be enough.

Now allow any finite succession of positions followed by rest. Now there is no procedure guaranteed to decide correctly and stop. At any finite commitment, two opposite earlier settings could have given all the same replies and then held still. Yet a part that keeps revising its service route can eventually be right for good. It may never receive anything announcing that this has happened. A regular pattern of movement can restore the possibility of a definite answer even if Ada has no idea how many moves there will be.

## 7. What we still supplied

The earlier question was whether another delivery that leaves a value unchanged can matter. The old records already establish that it can. A new experiment simply showing another response would cover ground we have crossed.

A more exact question has taken its place. Suppose one part can recover that a comparison was Different. Another detects a mistake. What connects those results to **the same comparison**?

Consider two comparisons, one Same and one Different. Exactly one was wrong. A list of settings and a separate report that one was wrong leave it open which comparison was wrong. We could hand Ada matching positions on two lists. That would give her the connection we mean to investigate.

That example has a weakness. With exactly one error, the two correct answers must be alike. Finding that either pair of readings agreed would settle that Different was wrong, even if Ada could not say which pair she had encountered.

Take **two separate acts of Same** instead. Both first readings are 0. In one history the second readings are 0 and 1. In the other, 1 and 0. Each history has the same list of actual settings, the same unpaired readings and exactly one mistake. The earlier acts prepared separate activities. Which activity should be interrupted changes.

This pair tests what would let an interruption reach the right activity. Even success would leave a simpler possibility. If each activity still receives its own second reading, interrupting the one with 1 would work without consulting either setting. To investigate use of the earlier setting itself, hold those second readings fixed and change the settings. For example, changing **both** to Different reverses which activity should be interrupted.

This is where I would resume. Look for some ongoing effect of the earlier operation that could constrain both later activities. Keep the investigator's labels and any report of success out of the recipient's reach. For **each** proposed way of inspecting the memory, try to exchange the affected activity while preserving all the replies obtainable that way. The defeating histories can be different for different procedures.

Finding a separate useful inspection for each pair of histories would still leave a gap. Suppose Ada can inspect only one of two switches and must register whether they agree. Every pair requiring opposite answers differs at a switch. Whichever one she inspects, the other could be either way. We need a single procedure that works across the admitted histories. Then we need to find out what the recipient actually uses.

This inquiry used existing records and deductions on paper. No new Ada experiment ran.
