# Can the first comparison leave the whole order behind?

1 January 2027 · Computational Semantics and Fable Inquiry

[Offline edition](Read.html) · [Plain text](Read.txt) · [What was wrong with the first question?](../../agenda/which-completion.md) · [Earlier report](../which-activity/README.md)

Suppose the same part of Ada compares the same two readings three times. Each comparison gives Same. Three different activities, A, B and C, take one result apiece. All keep working.

Later something must happen at whichever activity took the first result. Is there anything left that could make this possible?

In the construction below we have a curious answer. **If the first recipient can always be identified, the whole order must still be available somewhere in the arrangement.** And yet a part that senses that arrangement can be quite incapable of distinguishing second from third at the time it acts.

This is a deduction about a family of possible machines. I have not run a new experiment.

## 1. Why three?

In [the preceding inquiry](../which-activity/README.md), each place made only one comparison. Identifying the place gave us the act for free. This time we reuse the same place.

Our first proposal used two activities. Let A take the first result and B the second. Then exchange them.

There is a shortcut. Remember only the last recipient and service the other one. It works even if everything the first transfer wrote into that particular memory has been erased by the second.

With three, let A then B then C take the results. Now change that to B then A then C. The last recipient has stayed the same. The required service has changed. A record of the last recipient alone cannot work here.

There is still a subtler possibility. A record of *all* later recipients would identify the first by elimination. So even if the right activity receives service, we cannot simply say the later part has returned to the first act. We have to look at what was left and what it used.

## 2. Give every activity the same amount of contact

Each activity has a small local memory. When the source completes a comparison, an operation takes place at every memory. It can leave the previous value exactly as it was.

- The one where the result is taken makes an **accepting change**.
- The others make an **ordinary change**.

It is the same pair of operations at A, B and C. Each gets one accepting operation and two ordinary operations. For instance the ordinary one leaves 00 at 00. They all start alike. They might start in any of their possible states. The later part is never told which one.

For now the changes are **reversible**. This means that, given which operation happened, two different starting states always finish in different states. The local part itself need never go backwards.

We supplied a way for the work at the source to affect every site, including the ones that did not take that result. We also supplied the common start, the end of the passage, and the connection between accepting the result and the local change. Nothing counts passing seconds. If the source does nothing, these parts keep still.

## 3. Try two bits of memory at each activity

Each local memory has two marks. The possible states are 00, 01, 10 and 11.

An ordinary change compares the marks. Put 0 in the first position if they agreed, 1 if they differed. Put the old first mark in the second position. An accepting change does exactly that, then reverses the new first mark.

| Before | Ordinary change | Accepting change |
| --- | --- | --- |
| 00 | 00 | 10 |
| 01 | 10 | 00 |
| 10 | 11 | 01 |
| 11 | 01 | 11 |

Start at 00. Let A, B and C take the results in that order.

| After | A | B | C |
| --- | --- | --- | --- |
| The first comparison | 10 | 00 | 00 |
| The second comparison | 11 | 10 | 00 |
| The third comparison | 01 | 11 | 10 |

Now look at **just the first mark** at each site. A gives 0. B and C give 1. The site with the different mark is the one that took the first result.

Try a different starting condition. Here are all four. This time the columns refer to whichever activity took each result.

| Common start | First recipient | Second recipient | Third recipient | First marks only |
| --- | --- | --- | --- | --- |
| 00 | 01 | 11 | 10 | 0,1,1 |
| 01 | 00 | 10 | 11 | 0,1,1 |
| 10 | 11 | 01 | 00 | 1,0,0 |
| 11 | 10 | 00 | 01 | 1,0,0 |

Notice three different things.

1. **Look down any column of complete states.** Every state occurs. If all we have is the complete state at A, even knowing it perfectly leaves open every place A could have occupied in the order.
2. **Look along a row.** The one state missing from the row tells us which row it is. Given that row, the full state at each activity tells us which turn it took.
3. **Look only at the first marks.** We can always pick out the first activity. Exchange the two later activities. Every one of these readings agrees with what it was before.

A gate could direct service to an activity when its reading differs from both others. No part needs to reconstruct the entire order to perform that operation.

## 4. Why the whole order has to be there

This surprised me more than the example. We asked only for the first. Why should the distinction between second and third have to survive?

Suppose the complete states at the second and third recipients could finish alike. Give each of those finished states one more ordinary change on paper. They must still agree.

But they have now each had an ordinary change at the beginning, followed by three changes. In the last three, one took the result first and the other took it second. Both started those last three changes in the same new condition. That is an allowed start. So we would have found a passage where the first and second recipients finished alike. Exchanging them would leave every state unchanged and require opposite service. That is impossible.

The same argument works with any two turns among any number of activities. All their complete states must differ. Could two starting conditions give us the very same collection of states arranged in a different order? Reversibility means that a different start always gives a different state at the first recipient. We could then place the collection identically at A, B, C and the other sites and still require different service. That too is impossible.

So the collection of full states fixes the starting condition. Knowing the start and the state at a given site settles which turn that site took. **This is what the arrangement makes available in principle.** The contact in section 3 loses the difference between the later recipients and some of the information about the start. The first marks cannot distinguish the starts 00 and 01.

The [general proof](../../papers/first-and-all-the-others.md) also gives an example where a change can erase information. There, even perfect inspection of the final states can leave the last two recipients interchangeable.

## 5. Let the same sense make another observation

Go back to the first example. Give the service part one extra ability. It can let the ordinary change happen once more at every site, without another acceptance. It can then use exactly the same sense again.

| | A | B | C |
| --- | --- | --- | --- |
| State after the three transfers | 01 | 11 | 10 |
| First mark at this contact | 0 | 1 | 1 |
| State after the extra ordinary change | 10 | 01 | 11 |
| First mark at the next contact | 1 | 0 | 1 |

The first contact singles out A. The next singles out B. If B and C had taken the other order, it would have singled out C. The same kind of sense, operating in the same way, can now expose a distinction it could not register earlier.

There was a difference in what B and C retained **before** that last change. We had already established that there had to be. The additional change let it affect the part of memory that the sense can reach. Repeating the contact while leaving everything still would do nothing.

How general is this? Write n for the number of activities. Keep all starting conditions possible, the two operations reversible and identical across activities, every order possible, and the same sense limited to a single bit per activity. For n at least three we obtained the following results.

- The smallest number of local states that permits exact first service is 2 raised to the power n − 1. If the sense could read the entire local state, only n + 1 would be needed. At five activities these numbers are sixteen and six.
- At that smallest size for a one-bit sense, n − 1 consecutive sets of readings, starting with the first, always suffice for the **whole** order if a suitable reader records them. One fewer cannot guarantee it.

These counts concern the consequences of supplying particular kinds of access. They are not targets for Ada.

## 6. Can a difference be lost to an observer forever?

There is a limit to what could still be missing. At every size the first contact gives the first recipient. Set that recipient aside. The next contact singles out the next recipient among the rest whenever at least three remain. This continues down to the final pair. Those two give opposite marks. Which mark now goes with the earlier of them? If we knew the initial state we could tell. If the start is unknown, the previous contacts may or may not have settled it.

We found two histories of a larger construction with **different common starting conditions** in which the last two recipients exchange places. Read the first mark. Let the ordinary change happen. Read it again. Keep going for as long as you like. Every reading at every site agrees in the two histories. The order still differs.

In those very histories, return to the moment just after the original three transfers. Before any extra ordinary changes, let A accept a further result. Then let another activity accept one, so A makes an ordinary change. The original sense at A gives 1 in one history and 0 in the other. The timing matters. If two ordinary changes intervene before A accepts, this same test gives 0 in both histories. The [worked example](../../papers/another-contact-with-the-same-place.md) gives the complete rules. It is the range of possible contacts that has changed.

We can go further. Suppose we can direct fresh completions one at a time to whichever activities we choose, with repetitions allowed. We can retain the replies. In the finite reversible family, if the first recipient was always identifiable from the first readings, **one finite schedule fixed in advance can expose the whole earlier order, for every possible start and assignment**. We can even restore all the local memories afterwards. That says nothing about undoing any other work the new results set in motion.

Why? Group together states no possible later use of this sense can distinguish. Reversible operations still act reversibly on those groups. The first recipient can still be serviced, so the same argument from section 4 applies to the groups. They must still distinguish the whole order. A finite reversible change can be repeated until it restores the starting state. We can therefore take a reading that distinguishes two groups, restore the arrangement, and make a different contact with the same memory. [The proof](../../papers/another-contact-with-the-same-place.md#7-if-both-ordinary-change-and-acceptance-are-available-again) spells out the restrictions.

That schedule is available to an investigator given the rules and control of future deliveries. Ada has not invented it. Nothing says those events will happen on their own.

## 7. What this adds to our account of perception

We have a way to ask four separate questions of the same construction.

| Question | In the three-activity example |
| --- | --- |
| What can the sense encounter? | Just the first mark at each place. |
| What can an observation register from it? | Which place differs from the others. |
| What does the continuing arrangement preserve? | Enough to recover the order of all three transfers. |
| Which distinction actually directs the proposed service? | The position of the exceptional mark at that contact. |

A separate observation of a relation can be useful even though none of the individual readings identifies what we are interested in. And the conditions that made the observation possible can outlast the observation. This gives us a candidate part of an account of perception. It leaves open how the organisation arose and what makes any response a recognition of an earlier act as **one of Ada's own**.

We must still be able to say which act affected which activity. A copy of the selector's instruction could drive exactly the same extra change as actual acceptance while the deliveries are correct. Exchange the destinations of just the first and second deliveries after selection. Exchanging only later ones would leave first service unchanged. Keep the source, the power and the order of selector signals fixed. The proposed arrangement follows actual acceptance. The rival follows selection. This is a proposed intervention. A copy made after acceptance could still survive it.

The old [case with two identical openings](../late-reading/README.md#how-a-correct-answer-can-hide-the-mistake) is a reason to insist on that distinction. An ordinary result can look exactly right while its two parts come from different occasions. The earlier [common supply](../../papers/after-shared-use.md) could register a grouping while remaining unchanged when the two acts were exchanged. We gave the present construction access to the order through the local operations. We have not explained the origin of that access.

## 8. Does every activity have to receive every stroke?

I was going to leave this question open. There is already an answer for one useful restriction. A site takes its own result and sends an identical pulse to each of a fixed set of neighbours. No pulse is forwarded. The parts can sense the full local states at the end. It matters whether a pulse arrives before or after the receiving activity takes its own result. Simultaneous changes everywhere are unnecessary.

With three activities let A send only to B, B only to C, and C only to A. A local part has three positions in a circle, 0, 1, 2. On taking its result it doubles its position around the circle. On receiving a pulse it advances one. From a start of 0, doubling then advancing gives 1. Advancing then doubling gives 2. Each site has registered one pair's order if that pair's pulse was timely. The three sites together cover every pair. For A then B then C, the final positions are 1, 2, 2. Two sites finish alike. Three local states suffice here, where the earlier construction needed at least four. We changed how contact occurs, so the earlier bound no longer applies.

For **any number of activities** there is a precise answer in this family. Assume each pulse from an earlier acceptance arrives before the receiving site's acceptance. Under that assumption we can choose local rules that preserve who came first from any common start exactly when each pair is linked in at least one direction. If two sites have no connection, put them first and exchange them. Any common neighbour receives the same two identical pulses in either case. Nothing in the final array separates the histories. The [proof of the converse](../../papers/who-has-to-reach-whom.md) shows how the surviving contacts can suffice without identifying the senders of individual pulses.

There is a severe qualification. With A,B,C taking the results in that order, delay just the pulse from A to B until B has taken its own result. The three final readings become the ordinary ones for B,A,C. A later part can read every value correctly and still service the wrong activity.

There is also a way of testing whether the pulse comes from taking a result or from an earlier instruction to send it. [The last section of the proof](../../papers/who-has-to-reach-whom.md#which-event-sent-the-pulse) shows why exchanging deliveries by itself can fail to separate the two.

We have moved the question to a specific assumption about perception. **What could make the order in which contacts affect the receiving parts agree with the order of the earlier acts?** A direct connection alone cannot do it. A common pulse, a local interaction, and the delays between them are separate matters. I would examine this assumption against our [earlier results on timing](../../papers/what-the-gate-receives.md) before proposing an experiment.
