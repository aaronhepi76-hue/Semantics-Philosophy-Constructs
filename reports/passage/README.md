# What can reach a later activity?

28 December 2026 · Computational Semantics and Fable Inquiry

[Try the cases offline](Read.html) · [Corrections and limits](review.md) · [Earlier comparison](../after-use/README.md) · [Plan before the test](../../agenda/before-passage.md) · [Study and replay](../../experiments/one-path/README.md) · [Reports](../README.md)

**A distinction that matters to perception can disappear without ever reaching the next activity.** Even when it does reach that activity, the recipient may have only one occasion on which to record it.

Here is how we separated the two problems.

## What the earlier process still contained

Two openings occur. One sends a delayed reading. When the reading arrives, we can measure the time since each opening. An example might give **5 and 4**. Five ticks have passed since the first opening and four since the second.

Ada has a supplied rule. Within one group of examples, keep the ages present in each of the latest three. An old comparison relies on five. It can be repeated only while five remains in common. We previously showed that the comparison can fall silent in two histories that give exactly the same answers so far.

In the table each cell gives the ages of the two openings in one example. The following are the last three examples after the same initial activity.

| Earlier history | Oldest | Middle | Latest | In all three | In the last two |
| --- | --- | --- | --- | --- | --- |
| First | 6 and 5 | 6 and 4 | 5 and 4 | Nothing | **4** |
| Second | 6 and 4 | 6 and 5 | 5 and 4 | Nothing | **5** |

The table is ours. The later activities receive neither the old pairs nor the last column. We ran two later activities, each starting at the original use and receiving one report on each scheduled occasion.

* The **first** makes a mark if the old comparison delivers a value. In these two histories the comparison delivers either 1 or nothing.
* The **second** is given an extra report of the current common ages. Each reported age starts a timer. A mark appears when that timer fires. This supplies a use for a common age even when it is irrelevant to the old comparison.

The earlier marks of each activity are identical across the histories. The underlying raw contacts differ. [The record before anything else arrived](../../experiments/one-path/evidence/before.json) contains both.

## One new reading can reveal the difference or end the opportunity

A new example displaces the oldest. Now only the last column of the earlier table and the new example determine the common age. The first history can retain 4. The second can retain 5. Neither has to retain anything.

| New ages | First history now admits | Second history now admits | Which recipient gets a different mark? |
| --- | --- | --- | --- |
| 5 and 4 | 4 | 5 | Both. Only the second history resumes the old comparison. |
| 6 and 4 | 4 | Nothing | Only the recipient given the common ages. Both comparisons are silent. |
| 8 and 6 | Nothing | Nothing | Neither. |

We varied this next example across every pair available in the apparatus. Of 15 different pairs, six revealed the difference through the old comparison, five further pairs revealed it through the added report alone, and four revealed it to neither. These counts describe the possible inputs. They assign no probabilities. [Ordinary deliveries](../../experiments/one-path/evidence/paths.csv)

### Why waiting longer cannot always help

Let one further example arrive in both histories. The latest three now consist of **5 and 4**, the same first new example and the same second new example. The two arrangements are identical. Every identical continuation now gives identical responses.

If the relevant activity missed the one differing report, it cannot retrieve the distinction from the later reports. If it made a mark then and kept it, that mark can still differ after the lower process has become identical. In the [control runs](../../experiments/one-path/evidence/edits.csv), exchanging the report exchanged the immediate marks. Withholding that report eliminated the difference. Disabling storage left the immediate marks as they were and eliminated their later availability.

This is a claim about **access**. In the third row above, a version storing three full examples still has different old rows for one cycle. Another version retaining only counts of consecutive appearances already has identical internal contents for this group. Both have exactly the same remaining ordinary responses. Direct access to the stored rows could tell them apart during that cycle. No such access was given to the later activities.

### Did the report identify the earlier history?

We kept the new input the same in those comparisons. The recipient could not see it. When it varies, the marks can fit either history. Give the first history 6 and 5, and the second 6 and 4. Neither reports a common age. Then give both 8 and 6. The reports still agree and no later identical inputs can separate them again. [The counterexample and the limits of this inference](review.md)

## What did the recipient do with the old mark?

Reading a saved strip was initially an act of the investigator. We added a separate automatic activity. After the next two examples the lower process is in the same situation in both histories. The later activity now lights a lamp if a timer fired at the same tick in the two most recent frames. We supplied that comparison and the alignment of the ticks.

First give both histories **5 and 4**. In one history the recipient marks tick four. In the other it marks tick five. Then give both **6 and 4**. This time they both mark tick four.

| | First history | Second history |
| --- | --- | --- |
| Saved mark | Tick four | Tick five |
| New mark | Tick four | Tick four |
| A mark on the same tick twice? | Yes | No |
| Lamp after exchanging only the saved marks | Off | On |

The number of marks in each frame is the same. A process that merely registers the presence of some mark in both frames lights both lamps. Giving both histories 6 and 5 as the second example instead reverses which lamp lights under the timing comparison.

Now use **5 and 4 twice**. The newer frame contains both ticks. Both lamps light. Blank the stored marks and both lamps go out. Equal results in the two histories concealed dependence on the earlier marks.

Finally give both **6 and 4**, then **5 and 4**. The old equality comparisons are silent in both histories on both occasions. The later lamp still lights in only one. Even the entire history of that old comparison cannot supply this difference here. A different way of transmitting the relevant fact could do so.

[Plan before the additional use](../../experiments/one-path/evidence/before-second-act.md) · [All 324 schedule pairs](../../experiments/one-path/evidence/lamp.csv)

## Why the investigator can know more than the recipient

The [previous calculation](../after-use/limits.md) found 129 distinguishable situations for the current and future common ages. For any two different situations there is some possible continuation that separates them. It does not follow that **one** continuation separates every pair.

Start a recipient now. It gets the full current common ages and all subsequent reports in a single group, with no prior log. Specify the same future in advance for every starting situation. Even the most revealing such future in this apparatus gives only **52 different sequences of reports** across the 129 situations.

Why? Say the old examples are X, Y, Z. A first addition T can reveal only ages that are in T and both Y and Z. A second addition U can reveal only ages in T, U and Z. At a third addition all of X, Y and Z have gone. Thus only the parts of the last two intersections that occur in T can directly affect the later reports. An interpreter who knows the permitted pairs can sometimes [deduce something about an age absent from T](review.md).

One continuation can still suffice for a narrower purpose. For the old use of five alone, two further examples both containing five, along with the present answer, separate all four possible lengths of the recent sequence containing five. If the very next example misses five, even that distinction can be lost.

### What extra power does copying the past buy?

The investigator can replay the same earlier situation on several copies and arrange a different continuation for each. In this particular apparatus six fixed continuations suffice to distinguish all 129 situations. Five cannot do it. [Proof and counts](../../experiments/one-path/README.md#why-six)

The six belong to the investigator's arrangement. They give no requirement for six senses, six models or six attempts by Ada. The result concerns the difference between all the ways a mechanism could respond and what one recipient can receive through a given activity.

## What this contributes to the Semantics

There are now four separate claims to check when we say that something has become available.

1. **A difference registered.** Changing the spacing altered two earlier registrations.
2. **A difference can still matter.** The two histories left different conditions for the next pairing while giving the same current answer.
3. **A difference actually reached another operation.** This depended on the next contact, the report supplied and the occasion on which it was received.
4. **The recipient can use that difference again.** In this test it needed some surviving effect of the earlier receipt once the lower histories coincided.

An investigator can establish the second by comparing possible futures. The third and fourth need evidence about the recipient in the actual sequence. An explanation of past perception may need a distinction that current perception itself has already ceased to need.

The designer supplied every operation here, including the extra age report and the reader's means of recording it. The constructed processes produced particular registrations, comparisons and marks. We selected the contrasts and interpreted them. None of these operations gives Ada a reason to doubt a pairing, an explanatory question or a way to originate one.

**The remaining distinction is between making a further use possible and supplying that very use.** The timer marks really did enter a second activity after the lower histories converged. We gave that activity its operation and the correspondence between positions in the two frames. No experiment here accounts for the origin of that correspondence or the later use.

[The next proposal](../../agenda/before-alignment.md) asks what would let counts in different episodes stand for equal durations. Shifting a clock’s zero leaves an elapsed interval unchanged. Giving the local ticks different lengths can leave both counts at four while the second interval lasts twice as long as the first. Giving the recipient the correct correspondence in advance would settle the issue we want to investigate.
