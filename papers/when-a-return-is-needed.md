# When can a return do something a one-way connection cannot?

30 December 2026 · [Shared definitions and first example](what-a-partner-can-preserve.md) · [The question](../agenda/two-adas.md)

In both examples each recipient gets the same mark and fresh left and right levels on each contact. Its private old bit alone directs one of those levels to its pulse outlet. A zero directs the left. Independently the two recipients update from the old bits and the mark. Unless specified the rules are fixed. A missing partner supplies a zero. Each starts at zero. We examine A's act. The paired descriptions below are ours. Neither machine can read a pair of states at its pulse outlet.

## 1. Has the same position come round again?

Imagine a surface presenting three positions in turn. It advances exactly one step per reading. There are no names on the positions. A high marks the currently presented position for future reference, replacing any earlier reference. At each subsequent contact use the left value if this is the marked position again and the right one otherwise. If this contact is also high, use the **previous** reference before marking the present position. Before the first mark either use is acceptable.

The mathematically required left uses occur 3, 6, 9, … steps after the most recent earlier high. The length three is a designer's premise. This is a possible physical interpretation of an input law. We work entirely with symbolic readings.

On a high both write 1. On a low A writes 1 when the two old bits agree. B writes 1 when both old bits are low. Otherwise each writes 0. These two rules differ only on a low with both stores high. With an absent partner each always toggles on low and sets on high.

A high puts the pair at 11. Consecutive lows take it through

    11 → 10 → 00 → 11 → …

A's own bit is low precisely after 2, 5, 8, … such lows. The **next** use is therefore left at exactly the required contacts. This proves the law across arbitrary renewals. We can replace B by a delay **that also clears on a mark**, given a different rule at A. On a mark write 10. On lows let A write 0 just when both were high and let B copy A. Then 10 → 11 → 01 → 10 gives the same required A bits. A central device with three states also suffices. It needs three, since any two phases make different demands within the next three steps.

### What a strict delay cannot do

If B must copy the old A bit even on high, histories 10 and 11 have to leave the same pair 11. A has to be high just after the first mark and after either possible second step. B has copied the first high. One more low now requires opposite next acts. The reading after 100 is at the marked place. The reading after 110 is not. This defeats even an arbitrary fixed recoding of A alone. The reset above is essential to that particular rival.

There is also a simpler rival to the original mechanism. On **every** ordinarily reachable pair 00, 11, 10, B could write the opposite of A on a low, and 1 on a high, ignoring its own bit. The missing state 01 makes this tempting reading of the mechanism testable. In state 11, deliver a 0 in place of A's outgoing 1 to B for one low. The specified B writes 0 while the rival writes 1. With normal links on the next low, A should receive the difference. The edited input at B need not describe the actual outside situation.

### How far could a one-way explanation go?

Allow any finite number n ≥ 1 of independently updated binary stores. Each can be influenced by itself and earlier stores in a fixed ordering, directly or indirectly. The stores may use different, arbitrary fixed rules. The external input, including **both fresh levels**, repeats one fixed block. There is no other source of variation. If the schedule has phases they must repeat with that block or count towards the state. Wires carry no information from one block to another except through the counted bits. A final reader may examine the entire state.

**The eventual period in blocks is a power of two.** Composing steps for one block retains the same order of dependence. Suppose the first few bits have settled into a cycle of length p after t blocks. Follow the next bit once every p blocks. From a fixed phase it sees the same function of one bit every time. That function is constant, identity or reversal. A constant makes the extended record periodic within p more blocks. Identity or reversal requires no additional settling and preserves or doubles the period. Start with p = 1 and t = 0 for the empty collection.

More precisely, if the period after n bits is 2^k, then t ≤ (n−k)2^k. At most n−k additions could have increased t, each by at most the final period. Consequently t ≤ 2^(n−1), since j ≤ 2^(j−1) for positive integers j. The value 0 for j = 0 is harmless. To reach the first bound, count with k bits through their 2^k states. Start at zero. Whenever the counter wraps, shift a one into a chain of n−k bits initially all low. Faster counter bits come first in the order. For k = 0 shift at every step. The last initial low disappears after exactly (n−k)2^k blocks.

Thus **no fixed finite collection of such one-way binary stores** can keep giving A's required act forever, even with an unrestricted final reading of the stores. After a mark give only lows, constantly offering 0 on the left and 1 on the right. The required pulses have least period three. Any period of the whole state must also be a period of the later pulses. No power of two is a multiple of three. A changing clock input, a counter of three with its own internal feedback or a change of permitted storage alters the result.

### A finite pair that defeats *every* two-bit one-way redesign

Write F for the effect of a low with fixed levels. With two bits any ordered construction satisfies F² = F⁶ as maps, since the transient lasts at most two steps and the eventual period divides four. Therefore these pasts leave **the same complete state** in every such construction. The levels are constant throughout.

    00 1 000000
    000000 1 00

The two possible runs of lows have identical effects on either side of the mark, whatever the high does. In our reciprocal pair the final states are 11 and 00. Disconnect both and offer a new left zero and right one. A's pulse differs. This is stronger than a failure of the particular cut wires.

There is such a pair for every n ≥ 1. Put m = 2^(n−1) and exchange runs of m and m + 2^n lows on either side of a single high. Both run lengths reach the periodic part in any n-bit ordered construction and differ by a multiple of its period. The second length equals 3m. In the reciprocal device it leaves 11. The first leaves either 10 or 00. If A's bit agrees after these histories, append one low before disconnection. The states 10 and 11 then become 00 and 10. This separates the next act. The histories here depend on n. A long enough chain can store the entirety of any **fixed** finite input.

### Where must a cycle be?

Group the stores that can affect one another through directed paths. Order these groups from earlier to later influence. Consider only those with paths to the act. Measure least eventual periods **in whole input blocks**, at a fixed phase within each. A three-contact input could itself supply a three-contact output rhythm. A group of s binary stores, sampled once per settled period of all earlier groups, follows one deterministic map on at most 2^s states. Its eventual cycle multiplies that earlier period by a factor at most 2^s. Thus a prime divisor r of the least eventual period of the act requires a group in this past with 2^s ≥ r. No particular last reader need lie in the group. With arbitrary rules and full access within a group that many states suffice for a cycle of length r. Single-store self-dependence is allowed throughout. This is a statement about the counted realization, not a new principle of perception.

## 2. Could the partner always be a delay?

If we change A's rule, the first example permits a strict delay. The second permits a delay that clears on a high. The following construction distinguishes two recipients that each need information about **both** old states from a device that only copies a signal back, even with an arbitrary rule at the other end.

Here the local mechanism suggested the description of the job. We give that origin explicitly. This is a mathematical example of what is possible. It provides no independent evidence that a learner would encounter or invent such a job.

### A distinction in the order of contacts

Use the left value until a high has occurred. After the first high, two counts describe the past.

- How many low readings have occurred since the first high?
- How many highs come consecutively at the very end, possibly none?

When **both counts are odd**, direct the next left value. Otherwise direct the right. Neither Ada receives a count. The distinction is operational even when the selected values happen to coincide. An outside requirement could prescribe just the pulse for every permitted pair of levels. Levels 0 and 1 expose the full route.

With an absent or low partner both rules retain the old bit on a low and reverse it on a high. When the partner is high A sets its bit high. B does the same except when its own bit is already high and the new mark is low. B then clears it. Again the two local tables differ on a single row and the isolated recipients cannot be told apart by any isolated stream.

| Meaning after receipt | Pair | Low next | High next |
| --- | --- | --- | --- |
| No high yet | 00 | 00 | 11 |
| Even low count after first high | 11 | 10 | 11 |
| Odd low count, even final run | 10 | 11 | 01 |
| Odd low count, odd final run | 01 | 11 | 10 |

Apply the two rules to get each column. A low ends a run and, after the first high, reverses the parity of the low count. A high changes the parity of the run, which affects the act only in the odd low condition. Thus the four descriptions are preserved. A's old bit directs exactly the required act for any next contact.

### One contribution travels out and comes back

These four histories all have three highs. The third and fourth rows control for copying a fixed input and for ignoring B's own state.

| First five | Pair there | After another 0 | Then another 1 | A at next contact |
| --- | --- | --- | --- | --- |
| 00111 | 11 | 10 | 01 | Left |
| 01101 | 01 | 11 | 11 | Right |
| 11001 | 11 | 10 | 01 | Left |
| 01011 | 10 | 11 | 11 | Right |

At the first cut the two isolated bits are both 1 for all four rows. The two identical pairs should each be 11 and the two one-way cases individually constant across these pasts. Joining the isolated machines then is too late.

In the first two rows the difference is entirely in A, then entirely in B, then entirely in A again. On the common low, let d be the value arriving from A. B's own old bit is 1. The pair becomes (1, 1−d). On the common high let r be the value arriving back from B. The pair becomes (r,1), whatever d was. Normally r = 1−d. Fixing that return should make the earlier transmission irrelevant to the next use. The fourth history holds A's first contribution at 1 but changes B's old state. The return now changes. The different positions in rows one and two are 2 and 4. In rows two and three they are 1 and 3. No recoding of a single fixed earlier input position can serve both distinctions.

### What can be proved about every implementation of this job?

The four conditions are necessary. They can occur at the same length three after 000, 011, 110, 101, respectively. At every greater length we can insert leading lows. Different A bits already require different acts on appropriate fresh values. For 00 versus 01 give a further low, then a distinguishing pair of values. For 10 versus 11 give a high, then the distinguishing values. In each case the first differing act follows from the table. We can hold the offered levels fixed at left 0 and right 1 throughout.

Any pair of binary stores without other persistent state must therefore encode these four conditions bijectively at every length from three on. Each old bit groups the four conditions into two pairs. A successor bit does the same at the next length. Suppose we could calculate one successor from just one old bit and the present mark. For that mark the two members of each old pair have to go to states that agree on the successor bit.

There are only three ways to divide four states into two pairs.

1. Group by the first column of bits in the table, {00,01} and {10,11}. On a low the two images are {00,11} and {11,10}. The common 11 would force three states into one new pair.
2. Group by the second bit, {00,10} and {01,11}. On a low the same two images result.
3. Group {00,11} and {01,10}. A low requires 00 and 10 together at the next length. A high requires 10 and 01 together there. These requirements are incompatible.

Even selecting which old bit to use by the incoming mark alone fails. On a high either of the first two groupings forces 11 together with 10 and 01. Only the third grouping remains possible for either mark, and its two requirements contradict each other. The coding at the next length cannot depend on the preceding mark unless the necessary dependence is itself stored or made available.

So **each successor must depend on both previous stores over the allowed inputs**. This excludes a one-way pair and an echo, even one allowed to transform an old signal according to the current mark. It concerns the dependence of the whole update. A physical box might receive a combination made elsewhere. The proof cannot locate a particular gate. For a fixed length, access to the length alone does not help here. The argument already applies to the transitions from lengths three to four and to distinguishing continuations through length six.

A single four-state receiver still suffices. With extra memory even one-way communication suffices. Let an upstream flag remember if a high has ever occurred. A has three conditions for the last three rows. Start A in the last, directing left. Before the flag is set it holds there on lows and moves to the second row at the first high. Thereafter A can use the last three rows alone.

This is a finite example of testing whether a transition can be divided between memories. In general, when all the available bit patterns are needed, try each assignment of the required conditions to them. A proposed set of inputs to a bit suffices exactly when any two conditions agreeing on those inputs give the same next value of that bit for the same fresh contact. Apply the same check to the act. The condition is necessary by equality of arguments and sufficient by filling in the corresponding local tables. If there are spare patterns, more than one pattern may realize a condition. Requiring a single assignment per condition can then be too restrictive.

## Further deduction about equal rules and unequal starts

After the trials I considered whether two **identical** binary recipients in the position example might only need different initial bits. Keep reciprocal old-value wiring, equal outside inputs, no other state and the same local rule at both ends. Let F be the effect of the repeated low at the fixed levels. Exchanging the two bits before applying F has exactly the same effect as exchanging them afterwards.

The equal pairs 00 and 11 must therefore remain within that set. On those two states any map enters a period of one or two within one step. For the two unequal pairs 01 and 10 there are only two cases. Both enter the equal set at the first step, or their images are distinct unequal pairs and F permutes the two. From **any** initial pair, therefore, F² = F⁶. This holds even for equal rules designed expressly for this comparison.

It follows that the two nine-contact position histories also defeat every such identical pair, however it was initialized in common across the two histories. Recall that each low run is either two or six. The two runs can exchange places around any fixed high update. In this wiring at least one local entry must differ, and the example needs only one. An asymmetric wire, an extra stage of memory, receiving the new level instead of the old or an outside indication of phase changes the problem.
