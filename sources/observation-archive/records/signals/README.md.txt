# What can a program sense?

Imagine an agent waiting for a message. A second copy arrives while the agent is busy. Is there anything in its world by which it could tell that the message came twice?

This is a question about what reaches the agent, before we ask what it makes of the message. It applies equally well if the message comes from another process or from a part of the agent itself. The sender and recipient can live in a single program.

## Where would its senses be?

First draw a boundary around the part whose access is in question. A completely deterministic program can contain both an agent and a world. Change a part of the simulated world while holding the receiving side fixed. Does a different signal reach the agent? Then hold the world fixed and change or interrupt just the means of reporting it. These two checks distinguish a possible sensing path from the mere fact that two variables happen to agree. A third check asks what the recipient actually did with the signal.

| What might reach it | One possible contact | What the contact alone leaves open |
|---|---|---|
| State | Current bytes in an exposed cell | Whether the same bytes were written again |
| An event | A callback runs, even with no arguments | How many earlier events the sender combined |
| Timing | Ticks from a particular clock | How much time passed while that clock was suspended |
| Its own action | An acknowledgement from the execution path | Whether something else would have produced the same result |
| Its own condition | A signal from a full internal queue | What caused the backlog |

These are candidate routes. They need not each be a separate organ. A program file supplied as text is one possible input. The behaviour of running code is another. Receiving a diagnostic message also means receiving the work of whoever supplied the diagnostic. Its meaning cannot be credited to the recipient from delivery alone.

## A flag and a queue

I sent the same notice through two ordinary Python channels. The first reader waits for a flag, clears it when it wakes and waits again. The second takes items from a queue. Nothing in the notice says how often it was sent.

| Posting history | Flag wakes | Queue deliveries |
|---|---:|---:|
| Once | 1 | 1 |
| Twice before either reader runs | 1 | 2 |
| Twice with a chance to finish reading between them | 2 | 2 |

A flag that is already set stays set. An unbounded queue without other readers keeps both items. For the question “Did anything arrive since the last clearing?” the flag suffices under these conditions. For “Did it arrive twice?” it can fail. Counting two queue entries still cannot tell a repeated delivery of one request from two separate requests with the same contents.

There is a further loss. Suppose the examiner gets the two ordered lists of readings but nothing that lines them up. A single post followed by a pair and a pair followed by a single post give exactly the same lists. There are two wakes and three items in each case. The relation between their times would have to reach the examiner too. This statement is about the two separate lists. It would be a different experiment to provide the order of all events on a common clock.

The readers actually ran. I supplied the timing of the posts and the opportunities to read. The apparatus counted the wakes and deliveries. Neither reader was asked to count, diagnose a gap or identify a sender. The queue loses an item when read. We can distinguish the operation that opens or consumes a channel from the receipt of what crosses it.

## What a second sample can reveal

Imagine two names, L and R, through which the agent can read and write. Both initially yield zero. The same command goes to four small Python programs. It writes one through L. Each program uses two distinct one-byte views of a single two-byte buffer.

| Arrangement chosen by the examiner | After the first assignment | Assignment targets in order | At the end of the command |
|---|---|---|---|
| Two independent bytes | 1, 0 | L | 1, 0 |
| Two views of the same byte | 1, 1 | L | 1, 1 |
| Two distinct bytes, with a copy to the other | 1, 0 | L, R | 1, 1 |
| Two views of one byte, with a redundant second write | 1, 1 | L, R | 1, 1 |

Every row has two different view objects with the same parent buffer. Neither fact tells us whether the two views cover the same position. The recipients of the values get only pairs of integers. The third column is an optional signal at the completion of each assignment. The table brings the different connections together for us.

**Can patient investigation with the original connection settle the question?** Let the agent issue any succession of reads or writes of zero or one through either name. Give it the last column after every command. In the last three rows, a read leaves the pair unchanged and a write of v always ends at (v, v). They start alike. By induction they stay alike for every command sequence, even when the choice of the next command depends on every answer so far. The last two rows also issue exactly the same target pulses. Running for longer and remembering every such signal cannot distinguish these two cases.

**Move the same two contacts earlier.** After the first assignment but before any second one, the two last rows come apart. There was no need for a new type of value or a signal announcing “these names share a byte.” Timing exposed a difference. That opportunity is supplied by the instrument designer. An agent confined to completed operations has no such opportunity. Rewriting the value already there can hide the difference even at the earlier contact.

These results assume the four stated arrangements, no other writers and only the stated channels. The views are ordinary Python objects. Their positions, source listing, processing time and the intervening samples are kept out of the end-only connection. No claim is made about all programs or about what is detectable by a debugger. A channel that delivers a live reference instead of a copied value can change what a client can do as well as what it can receive.

## What can it sense about itself?

Distinguish sending a command, having it accepted, executing it and getting the requested result.

* An agent requests a write of one to L and the write occurs.
* The agent makes the same request, it is rejected, and another writer puts one in L.

The request, the destination pulse and the final value agree. A contact at the acceptance gate separates these two cases. Now allow the command to be accepted and then fail, with the other writer stepping in. Even the acceptance contact can agree. In this model a contact on the agent's execution path before it joins the other writer's path would distinguish which writer acted. Proving that the result depended on that action would require another comparison, including what the other writer would have done in its absence.

Sensing some of one's own activity requires a route from that activity to a recipient. The existence of the variable in the program does not settle which parts receive it. In the earlier Ada desk model, a quiet visit raised an access count from five to six without changing a connection weight. Exchanging just the count in 32 matched comparisons left the next two openings, priorities, transmission signals and weights unchanged. Restoring the supply at the transmitting cell could change the next pulse. The count recorded something. Its influence on those particular choices was a separate question.

## How far does it generalise?

For one specified recipient and time, describe two circumstances that require different answers. Could everything available to that recipient be identical? Include any retained state, other inputs and timing information it actually has. One such pair defeats a guarantee. This leaves open statistical inference, a helpful future action and other routes. If the readings always separate the cases, we still have to show what an actual part can do with the difference.

* **Touch.** On an ideal rigid bar with end supports, a downward load of two units at the centre produces one unit of reaction at each end. So does one unit at each end. A contact at the centre distinguishes the pressure patterns. Even a full pressure pattern could come from one forked implement or two separate tips. Counting patches and counting objects pose different questions.
* **Hearing.** In the previous idealised microphone test, summing the two pressure streams could lose the side of origin. The separate streams and an earlier pulse from the midpoint preserved it when the delays remained fixed. Let those delays change and the same evidence can fit both sides.
* **Program text.** In the earlier byte experiment the data lines held their values between transfers. Omitting two repeated writes of A left all 3,444 sampled data values unchanged. A separate line that changed on each transfer exposed the omission for just one tick.
* **Running code.** A call, a return, a change in an exposed register, an exception or the activation of a callback can be a source of input. A program can also receive the same pressure samples as a microphone listener, or live entirely among messages and cells. The available distinctions depend on the connections. An agent with no incoming path from a varying outside quantity cannot find out which value it took from the mere fact of being implemented by that computer.

This is the identification test from Part VII of the author's *Computational Semantics*, applied at an interface. Part II uses “observation” for a reporting relation that can itself be changed. The current question about a first judgement goes further. Here the apparatus is supplied and the comparisons are the investigator's. Nothing in these checks establishes an agent's discovery, understanding or felt experience.

## Reproduce the comparisons

Use Python 3.10 or later with assertions enabled. I used CPython 3.12.14. The programs use the standard library and work offline. Run them from the unpacked study directory.

~~~sh
python3 -ISB notices.py
python3 -ISB study.py L1 R1 read R0
python3 -ISB check.py
~~~

The five public commands are `read`, `L0`, `L1`, `R0` and `R1`. Each example starts from zero. The four storage arrangements and the exposure at each phase are implemented in `contacts.py`. The clocked phase samples are delivered even on a read. The separate target pulses are collected within each command, so an empty list presumes a known end of the command.

* `BEFORE.md` and `BURSTS.md` record what was anticipated and when a comparison was added. Their digests are local consistency checks without independent timestamps.
* `study.py` produces `signals.json`. For each pair of arrangements and each of six choices of exposed signals, it gives a distinguishing command sequence or a set of state pairs closed under all commands. The same file contains the two-writer and bar cases. Support reactions are recorded doubled to avoid fractions.
* `notices.py` produces `notices.json`. Both readers start waiting before the first burst. The sender makes no coroutine handoff inside a burst and waits for both readers to finish between bursts. The records include every ordered grouping of up to four posts under this rule. They make no claim about arbitrary scheduling or bounded queues.
* `check.py` recreates both files separately. It checks the finite certificates against a second account of the transition rules, the force and moment balances, the two-writer cases and the expected flag and queue traces. These checks are internal. Neither the experiment nor the checks modify Ada.
* `prior/` contains the original pressure and bus data from *What can a sense afford to miss?*, and the desk comparisons from *When did the flash get through?*. The files were checked against their earlier manifests. The checker re-examines these records without executing the old workers.

See the Python documentation on [event flags](https://docs.python.org/3/library/asyncio-sync.html#event), [queues](https://docs.python.org/3/library/asyncio-queue.html#queue) and [memory views](https://docs.python.org/3/library/stdtypes.html#memory-views) for the operations used here.
