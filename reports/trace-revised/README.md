# Did she register the change?

1 January 2027 · [Illustrated report](Read.html) · [Plain text](Read.txt) · [The reader](../ada-as-a-whole/Trace.html#occasion) · [Reproduce the checks](replay.md)

Suppose Ada receives **0, then 1, then 0**.

At the first change she could enter the value she just left, 0. At the second she could replace that entry with 1. So at the end the entry would say 1.

There is a second way of arriving at 1. Keep track of whether both values have appeared. If they have, give the opposite of the last value received.

These two operations give the same answer on **every** binary sequence when each change is entered. The second can give the answer without ever making the first entry.

There is a measurable difference even before we interrupt anything. Consider 01 and 10. Append 0 to both. The last value left is 1 in both histories, but only 01 has to make a new entry on that final step. At a known stopping point, a device that only owes the final answer can get by with three states. A device that must also issue each write as it happens needs four while it is still receiving readings. [The assumptions and proof](../../papers/which-change-was-entered.md)

## 1. Where their answers separate

Leave the readings alone. Let the second change reach the comparison but prevent it from replacing the first entry. Now the surviving entry says 0. Recalculating from the three readings still gives 1.

[Change which entries are made](../ada-as-a-whole/Trace.html#occasion)

The first result concerns an earlier act. The second concerns the changes in the signal. The act can fail to keep up with the signal. That difference gives us a way to ask whether a later activity depends on what was actually registered.

There is a limit. Suppose a third device has a record of every interruption. It could recalculate the surviving value too. So we can rule out an explanation using only the readings. We still need to establish which information reached the later activity and how it used it. [The complete argument](../../papers/which-change-was-entered.md)

## 2. What if the entry itself never changes?

Add one more reading. We now have **0, 1, 0, 1**. Register the first change and miss the second. The entry says 0.

When the last 1 arrives, the value just left is 0 again. The operation could write 0 over 0. It could also leave the entry alone. We could watch the value after every delivery and still fail to tell these histories apart.

[Which writes can this record hide?](../ada-as-a-whole/Trace.html#writes)

Here I have deliberately assumed there is a write whenever an offer is enabled. If we were trying to find out whether a machine actually does this, that assumption would settle our question for us. A rival could check the content first and skip every redundant write. Both devices would correct any mismatch we introduced **before** that check. A change **after** the decision but before its effect might distinguish them, if such an opportunity exists.

[How much an entire record can conceal, and what is already in the archive](../../papers/when-writing-changes-nothing.md)

## 3. A mistake about two unknown values

I was trying to improve the reader's treatment of missing information. It had stopped when a number was missing even though the argument needed only that two copies of the number had to agree.

This led to a different problem. Two starting values each pass through the same unknown operation twice. One ends at 0, the other at 1. The starting values must differ. I wrote in the draft that either order was possible on two values. That was wrong.

There are only four rules on 0 and 1. Two are constant, so they cannot give different final answers. The rule that returns its input preserves the order. The rule that exchanges 0 and 1 **also** preserves it when applied twice. The starts have to be 0 and 1 in that order. We still cannot tell which rule acted.

With three values, either starting position can have any of them. Yet only five ordered pairs are possible. The unequal pair (1,0) still fails. A fourth value lets a single rule exchange the starts in two steps.

[See all the possible pairs](../ada-as-a-whole/Trace.html#starts) · [What was supplied in the four rows](../../papers/can-two-blanks-be-equal.md) · [The proof for any number of steps](../../papers/which-order-survives.md)

The correction matters. Listing every value that each position could have taken, even with a note that they must differ, can discard a real restriction on how they could occur together. The reader can now show these combinations for any selected two blanks after a completed finite search. Two at a time need not capture an entire arrangement.

## 4. Can another reading tell us what the first one was?

Under those same binary conditions, a first delivery of 0 leaves the starting value uncertain. A later delivery of 1 rules out the constant rules. So we can now tell that the earlier delivery started at 0. We never went back to its source.

For a finite set of values, allow every sequence of starts. Apply one unknown function a fixed positive number of times on each occasion. See only the deliveries. An individual start can be settled exactly when **every possible value has appeared among the deliveries and every possible cycle length divides the number of applications**. The possible cycle lengths run from one to the number of values. Three values require a multiple of six applications, four a multiple of twelve.

This is a result about a very particular set of conditions. If the operation can change from occasion to occasion, even a complete set of deliveries need not settle the first value. [The proof and its limits](../../papers/when-the-next-reading-settles-it.md)

Now separate the first three binary deliveries from the fourth. Let the earlier part send just one message. The later part must return the starting value when determined and give a separate reply when it remains open.

[Compare the three uses](../ada-as-a-whole/Trace.html#messages)

The fewest possible messages are three for the latest delivery, four for one earlier position fixed in advance, and eight for any of the three earlier positions if the selection is made later. These numbers count possible messages. Three binary digits are enough to distinguish eight of them. The last use requires the order, even though the later operation returns only one value.

The operation in section 1 avoids supplying a position to the later process. The most recent successful entry determines which earlier delivery matters. With two symbols there are three possible final messages, including no entry. With interruptions, the part that compares deliveries and updates the entry can need six states while it is still working. It receives each new value and permission to enter a change. It needs the latest delivery **and** what was last entered. Those can vary separately.

Move the comparison outside the part we are counting. Let that part receive the new value and a signal that says whether a write **actually occurred**. Three states now suffice throughout. When a write succeeds, save the opposite of the new value. Otherwise leave the entry alone. The incoming signal already carries the result of work done elsewhere.

## 5. How this changes the account of Ada

We should distinguish four statements.

1. A change reached an operation.
2. The operation registered something on that occasion.
3. A later activity could work out what that registration would have been under ordinary conditions.
4. A later activity received a consequence of the actual registration and used it.

The first two can come apart at the point of entry. The third can hold with no preserved entry. The fourth could hold because the registration altered a later response, even if no later activity encountered the entry as an input.

For [memory to supply a fresh contact](../memory-as-environment/README.md), we have been looking for a surviving source, a later access to it and a new difference taken up in that later activity. We now have a sharper reason for separating the act of registering from the value that would normally have been registered. If the question is what Ada observed, we need cases where those can diverge. The binary example supplies a comparison. It leaves open what makes that earlier act the subject of the later observation.

**What was supplied.** The readings arrive in order. The common function, number of applications and allowed alternatives are given in the mathematical problem. We also give the update, suppression and stopping conditions. The requested uses are ours.

**What was constructed.** The investigator's reader derives exclusions, produces example assignments and groups early histories by what later replies require. The earlier Ada machines remain as they were. No new Ada experiment was conducted.

**What I infer.** A complete account of memory for this layer needs to say which distinctions can be formed, which ones have to remain accessible while an activity is still changing, and which survive into a later use. Asking how much information remains at the end alone misses the middle question. None of this requires Ada to criticise an explanation or justify a belief.

## 6. What the reader can now check

The [earlier challenges](../breaking-trace/README.md) remain reproducible. The three principal changes are these.

- **A missing number.** In the archived arrival case, two records demand different replies from the same step. If both are copies of one value, hiding both numbers cannot rescue that instruction. If they are independent and their ranges are unknown, the conclusion stays open. With one visible copy the common source pins the other to 24. [Inspect the copies](../ada-as-a-whole/Trace.html#copies)
- **An effect attributed to the wrong order.** The reader checks the fifth response before and after an interruption within each order. It retains the reported effect separately. A disagreement or an unavailable comparison flags the claims depending on it. A matching entry elsewhere cannot repair the missing comparison. A claim using a different continuation additionally requires the precise assignment of its two orders. Swapping those orders can leave both fifth-bit comparisons intact.
- **An instruction whose meaning changed.** The reader recognises a short explicit list of complete instructions in the two-switch table. It can distinguish a requirement to agree from a requirement to differ. A new qualification it cannot interpret leaves the requirement unavailable.

The [worksheet](../ada-as-a-whole/Trace.html#blanks) separates an impossible task from a real requirement that two values differ. [The returning pairs](../ada-as-a-whole/Trace.html#pairs) show how giving a later activity a different input can remove its need for a distinction. A task that permits a common message need never have been implemented that way.

A review exposed a further error. When one blank had a known range and the other had none, I had let the known range stand for both. That range can rule out candidates. It cannot establish that a surviving candidate is available to both. The corrected worksheet keeps that case open.

The browser works offline. It can download review notices. The repository rechecks those notices before keeping a warning in project memory. The review follows named premises and recorded dependencies. A newly written interpretation still requires a separate assessment.

[How to check the revision](replay.md) · [The original questions](../../agenda/trace-revision.md) · [What followed from the correction](../../agenda/what-the-missing-values-allow.md)
