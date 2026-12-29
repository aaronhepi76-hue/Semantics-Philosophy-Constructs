# Can Ada compare durations without a common clock?

28 December 2026 · Revised answer and timing check · No clock experiment

[Reading copy](Read.pdf) · [Offline edition](Read.html) · [First answer](first-answer.md) · [Corrections and limits](audit.md) · [Original proposal](../../agenda/before-alignment.md) · [Reports](../README.md)

**Yes. For instance, Ada could register that each activity took a third as long as a separate event that lasts equally long on both occasions.** She need never be told how long a second lasts. Even two clocks that agree perfectly about their relative rates can leave her unable to tell whether two intervals lasted equally long.

By a common clock I mean one counter whose ticks both activities use. A repeated event of fixed duration would still give them a **common standard**. If we let every process that could connect the occasions change freely, the general answer becomes no.

The hardest part is easy to miss. We can establish a relation between two clocks **today** and still be missing a relation between **today and yesterday**.

Here is the general test I would apply. Take everything still able to affect the comparison. Could exactly that have reached Ada both when the durations were equal and when they differed? If so, the same automatic response must fail in at least one case if it has to give a definite answer. If every possible history behind an attainable record agrees, the answer is determined. We would still have to show how a particular operation made use of the difference.

## What changed my answer

Imagine that, yesterday, one tick of A lasted one unit and a tick of B lasted two. Both clocks counted during an activity. A counted four, B counted two. The activity lasted four units.

Today A again counts four and B counts two. Here are two possible histories. The units in the last columns are available to the investigator alone.

| What happened today | A counted | B counted | Length of one A tick | Length of one B tick | Duration today |
| --- | ---: | ---: | ---: | ---: | ---: |
| Both ran as before | 4 | 2 | 1 | 2 | 4 |
| Both took twice as long per tick | 4 | 2 | 2 | 4 | 8 |

B takes twice as long per tick as A throughout. Every count agrees. Even a check of one clock against the other during each activity gives exactly the same answer. In the second history both clocks can return to their original rates before any further check.

Suppose Ada gets only the counts and the order of the contacts. Her starting condition and every other influence on her comparison are the same. She cannot make a different automatic response in the two histories. If she registers a match in the first, she must register a false match in the second. She could instead leave both cases unresolved. The loss forces an inability to distinguish them. A false match also depends on what the response does with that loss.

My first answer was too loose about which relative rate had to persist. To compare yesterday’s four A ticks with today’s two B ticks we need the relation between **yesterday’s A tick and today’s B tick**. A relation between A and B at each moment is insufficient.

## What could supply the missing relation?

Suppose a separate event recurs in each episode. It leaves a count on the same clock that measures the activity we want to compare. In this example the separate event lasts twelve units on both occasions. The target and this reference use the same tick length within each occasion. Assume that the starts and stops fall exactly on tick boundaries. The mechanism connects each pair of counts while both are available.

Yesterday the target took four A ticks and the reference twelve. The target lasted a third as long as the reference. Today the target took two B ticks.

* If the reference took six B ticks, today’s target lasted a third as long as that reference. The two targets lasted equally long.
* If the reference took three B ticks, today’s target lasted two thirds as long. It lasted twice as long as yesterday’s.

An automatic operation could receive the two counts together, retain their proportion and compare it with the next proportion. The number twelve in the investigator’s units need never reach Ada. The same operation works if the whole pair of local measurements is transferred to a different clock of constant rate.

**What if the reference slows down too?** If its duration doubles today to twenty-four units and B now takes four units per tick, the reference again takes six B ticks. The two targets now last four and eight units. The comparison of proportions still gives a match. We have located a dependency on the relation between the references. We have yet to account for what keeps that relation in place.

Two clocks can also measure one shared event. They need no agreement on when zero was. That event can give a relation between the tick lengths during the event. To carry it across separate later measurements we still need a condition linking those measurements. [Exact condition, mistaken pairings and hidden timing](transfer.md)

## Can a correct comparison come too late?

Suppose an automatic mechanism has to emit one pulse after the same interval as yesterday’s four-unit activity. It can act only at a local tick. If the trip finishes before today’s activity starts, the earlier fraction and today’s trip count give the number of local ticks to wait. A third of six gives two. A third of three gives one.

Now start the trip with today’s activity. At the first tick Ada has the old fraction, a start, one tick and no reply. In the first history two units have passed and she must wait. In the second four units have passed and the pulse is due now. If nothing else can affect that act, no amount of memory can help. By the time the reply arrives, the comparison is exact in either history. The opportunity to act has passed.

Change yesterday’s duration to sixteen units. The two possible pulses are now due at tick eight or four. The replies arrive at six or three respectively. Both are early enough. **What a record settles afterwards and what it could have affected in time are different claims.** [The precise timing and a competing explanation of a correct pulse](in-time.md)

## Must there be a repeated reference?

Sometimes even the order of contacts is enough. Start an operation here. A signal from it starts another operation elsewhere. The second finishes and sends a reply. The reply arrives before the first finishes. With positive travel times, the second operation took less time. There is no need to convert either clock’s ticks.

This is the reasoning in the two offices of *Computational Semantics*, Part XVI, derivation 16. We can sometimes narrow the possible durations until only one remains among a restricted set. The restriction does real work. [What the signal order establishes](signals.md)

## What could perception have lost already?

Take three examples. Each gives two possible ages, measured from the two openings to the arrival of a reading. We want to know whether one duration occurs in every example. An age may belong to the opening that did not send the reading.

| Earlier operation | History A | History B |
| --- | --- | --- |
| First example in local ticks | 5 and 2 | 5 and 3 |
| Second example in local ticks | 6 and 4 | 6 and 4 |
| Third example in local ticks | 7 and 4 | 7 and 4 |
| Numbers found in all three | None | None |

Now suppose every tick in the first example lasted twice as long as a tick in either later example. The first pair of elapsed durations, in units of the later tick, becomes ten and four in A, ten and six in B. Four is common to all three examples only in A.

If a recipient kept only the empty report, even a perfect account of the clocks arriving later is too late. A different rule could have preserved the relevant distinction. **Learning how to compare the units and retaining what has to be compared are separate requirements.**

When any of a wide range of conversions can arrive after three examples, a reader may have to distinguish **3,366 different cases among 3,375 possible histories** just to answer yes or no. The proof concerns those particular later uses. With one unit throughout each group of three, an earlier report can be much shorter.

[What can be lost between groups of examples](retention.md) · [What can be lost inside one group](memory.md)

## What belongs to Ada?

Here is one possible division of the work. It is a proposal about roles. It does not prescribe three separate modules.

* **Sensing** exposes openings, closings and pulses within the range of the contacts. Two histories can differ in elapsed time and leave every such registration unchanged.
* **Observing** can register, for instance, that a pulse arrived before a contact closed, or that four local ticks occurred between two edges. The choice of edges matters.
* **Perceiving** can keep the count associated with its occasion and its means of measurement. That organisation can make a later comparison possible. It can also merge two cases a later use would separate.

The same processing step could contribute to more than one role. A sensor that already delivers a labelled duration has been given some of this organisation. The designer must account for it. No mechanism here has to originate a question, pronounce its clocks reliable, or understand why an inference follows.

## What I would test first

I would test whether a separate event can make the change visible. An example would be the time for a signal to travel out and back along a fixed path. If distance, speed and turnaround time stay the same, it gives the same duration. A local contact could count from departure to return. Using just one pending signal and the same counter for that event and its target would supply the pairing. That would answer what the pairing permits. Its origin would remain open.

Keep the two target counts fixed. Allow both clocks to slow together for one episode. Vary the travel time separately. With a fixed return time, a B counter should go from six to three ticks by the return, comparing the two versions of today. If that travel time doubles with the ticks and no other timing influence survives, the same registrations should conceal the change. Look for the first difference anywhere in the actual contacts, including any process that changes while it waits. Then hold the delivered counts fixed and break only the connection between a target and its own reference. Include a case in which they change channels together.

For timing an act, keep today’s clock and trip unchanged and vary yesterday’s activity from twelve to sixteen units. A direct connection from the return to the pulse would succeed for twelve with immediate access, even if every record from yesterday had been erased. For sixteen it would act too soon. This is the first comparison I would use to question an attribution of memory.

This is a proposal. **No clock experiment has been run.** The examples are deductions about specified access. The unresolved issue is which ordinary activity could actually supply and preserve a useful relation, how it could fail, and whether its effect reaches the later operation before the relevant distinction is lost.
