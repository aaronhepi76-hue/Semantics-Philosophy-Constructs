# Which earlier arrival?

**How a later report can find its place in Ada's record**

Computational Semantics and Fable Inquiry · 30 December 2026

[What we asked](../../agenda/without-an-address.md) · [What we ran](../../experiments/anonymous-reports/README.md) · [The earlier basis](../candidate-basis/README.md)

**Ada can form an address without receiving one.** What makes it possible is that using one earlier arrival for a report can leave too little room for other reports. The receiver can register that consequence without working out which particular arrivals supplied those other reports.

The strongest case needs no measurement of time. It does need one process to be affected by the order in which contacts from two different inlets reach it. We can now say which earlier effect mattered to a later act in that construction.

## 1. Try the simplest case

Imagine two arrivals, a red one and a green one. A second inlet then registers a zero. The zero could have come from either.

We supply two restrictions. Each arrival can give at most one report. Each colour can give at most one **one**. A report carries no colour. Reports may arrive in either order and some arrivals may never report.

Another red arrives. Then two ones.

1. The ones need different colours. One must have come from the green arrival.
2. The green arrival cannot also have given the zero.
3. The second red arrived after the zero. That leaves the first red.

Which one came from the green arrival? Either. **The two reports that located the zero can themselves remain unlocated.**

There is something unsatisfactory about stopping here. The colour of the third arrival happens to match the answer. Did we give the machine a different way of reading the address straight off the next signal? If we have only seen that one example, we cannot tell.

## 2. Keep each sequence exactly the same

Give Ada six arrivals. We use letters for their signals. Call their local places A to F, in the order she receives them. Only the examiner uses these names.

| Place | A | B | C | D | E | F |
| --- | --- | --- | --- | --- | --- | --- |
| Signal | U | X | Y | Z | X | Y |

The report inlet always gives **1 1 0 1 1**. The zero always comes after the first four arrivals. At that point Ada has received four different signals and two ones. Both histories have exactly the same next arrival, X.

| History | Before the zero | At the zero | Afterwards | Earlier place |
| --- | --- | --- | --- | --- |
| First | U X Y Z 1 1 | 0 | X 1 1 Y | B |
| Second | U X 1 1 Y Z | 0 | X Y 1 1 | C |

Read each row from left to right. A digit is a report. A letter is an arrival.

**First history.** When the last one arrives, only X has occurred twice. Four ones need four different kinds. The only U, the only Y and the only Z so far must each have given a one. That leaves X for the zero. Only the first X was present when the zero arrived. Its place is B.

**Second history.** The first two ones arrived when only U and X were present. They took both places between them. The zero must therefore belong to Y or Z. The last two ones need Y and Z between them, since U and X have already given their ones. There is only one Z. That rules it out for the zero. Only the first Y had arrived in time. Its place is C.

In both histories the zero stays open until the fourth one. Every one still has more than one possible origin at the end. In one history Ada then uses B. In the other she uses C.

## 3. Which earlier difference did Ada use?

The first comparison still left a shortcut. At the fourth one, five arrivals had occurred in one history and six in the other. We crossed the earlier and later orders to remove it.

| Before the zero | Then 0 X 1 1 Y | Then 0 X Y 1 1 |
| --- | --- | --- |
| U X Y Z 1 1 | B | B or C |
| U X 1 1 Y Z | Conflict | C |

**Read down the right column.** From the zero onwards every contact agrees. Where the first two ones occurred in the earlier order determines whether the device uses C or leaves the connection open.

We inspected the two states immediately before the zero. The signals, their places, the number of ones and how many could have reported all agreed. Just one stored set differed. In the upper case all four places were still available for a zero. In the lower case A and B had been excluded.

We exchanged that set between the two states and continued with identical contacts. The device that had been leaving the connection open now read C. The other made no read. We then separated the two earlier exclusions.

* Restore A alone. The comparison still reads C.
* Restore B alone. The altered device now admits B and C. No comparison occurs. The original physical conditions still require C. We changed what Ada retained, leaving the contacts intact.
* Replay the original contacts with no alteration. C is read again.

A further comparison avoids deliberately restoring a place. Give the receiver U X 1 1 Y Z or U 1 X Y Z 1 before the zero. At that stage the two ordinary states differ at B alone. Exchange just this one difference, continue with 0 X Y 1 1, and the C read follows the exchange under all 64 possible settings of the six independent stored bits. This extra case allows the first one to have an individual address.

Return to U X 1 1 Y Z. The final one would have excluded A anyway. **The exclusion of B before the zero existed made a difference to the later use.** At that earlier stage there was no zero to attach, and no particular one had acquired its own address.

We also found a [one-place difference](../../experiments/anonymous-reports/evidence/readout.json) where every one stays unlocated. Compare U X Y 1 1 1 Z W and U X 1 1 Y Z W 1. The stored sets differ only at C. Follow both with 0 Y Z 1 1. One reads D, the other does not read. Exchanging the difference at C exchanges the read under all 128 settings of the seven earlier bits.

This is an effect on a particular operation. At activation the clock-free device fetches an independent bit kept at the installed place and compares it with the constant zero. The zero event affects which place can be used. No separate memory of the report bit is read at this comparison. The input to the comparison was recorded. Redirecting the installed address changed the read. A fresh calculation from the original input can give the same ordinary answer and ignore the altered internal connection. A final output alone would have left both accounts open.

[The actual transfers and the four histories](../../experiments/anonymous-reports/evidence/order_use.json) · [The receiving mechanism](../../experiments/anonymous-reports/evidence/interleaved.py) · [Controls added before running](../../agenda/without-an-address-order.md)

## 4. The rule that applies to any number of kinds

Take a record with a single zero, a known limit on the number of ones from each kind and no expiry. An arrival gives at most one report. Keep every assignment possible subject to those restrictions and the order of contact.

At each one, count how many ones the arrivals so far could supply if no place had to be set aside for a zero. For each kind count its arrivals up to its allowance. Add the results.

* If the number of ones exceeds this supply, there is a conflict.
* If the number equals the supply, each kind whose arrivals are still within its allowance must give a one from every one of its places so far. Exclude those places from use by a zero. The exclusion persists even if the kind occurs again.
* When a zero arrives, only earlier places still available to it can be its origin. Later exclusions can narrow this set. Once there is only one, use it. On any conflict suppress the route.

Why is nothing more required? Set aside one possible place for the zero. Doing so can reduce the supply of ones by at most one. It matters at precisely those equalities where the place was already present and its kind had no spare arrival. If the place survives, each successive one can still take an unused place within its allowance. That gives a history in which the zero really did belong there.

This calculation also tells us when such contacts have nothing further to offer. Once a kind has more arrivals than its allowance, its **surviving** candidates can no longer be excluded. At the first equality after the zero, all remaining candidates become permanent under this law. If two remain, no further arrivals and ones of the stipulated kind can distinguish them.

There is a converse worth noticing. Let r different kinds arrive once each. Receive a zero. **Any of those r places could become the only one left.** Repeat its kind and supply r ones, with the limit one per kind. Through the first r − 1 ones all r original places still fit. The last one settles the address. The r ones can still exchange places freely.

The receiver need not store every possible order of sending. It must retain enough about the earlier order to respond to the permitted continuations. With r fixed signal names, each of the r factorial orders must leave distinguishable effects in this last example. Any two orders disagree on the position of some name. The same continuation using that name demands different addresses. For six kinds this requires 720 distinguishable preparations. A device can simply retain the one order it received.

[Proof, future possibilities and assumptions](../../papers/a-place-without-a-clock.md) · [Independent check over interleavings](../../experiments/anonymous-reports/evidence/order_checks.json)

## 5. Why another sense can change what is possible

Suppose instead that the recipient has a reliable way of registering age. The earlier contacts have already arrived at distinct integer ticks. At most one report arrives per tick. Every legal future tick is available. It knows the shortest and longest possible delay. There are no restrictions on values. Every assignment to distinct eligible earlier places is permitted, arrivals may stay silent and reports may overtake one another.

With A, B and C as earlier places, the first report could concern A or B. Each of the next two could concern B or C. Together the last two need both B and C. That settles the first at A. Again the later two remain interchangeable.

But this law has a different consequence. **At the instant a report arrives, at most one place could ever become its sole address.** The earliest genuinely possible place survives every feasible continuation. The receiver can retain that place and delay using it. Sometimes there is no possible continuation that settles the matter.

Here is how to find out what could survive every future of this kind. On paper put the reports in increasing order of place, giving each the earliest eligible place after the preceding one. This is possible on a feasible record because the two ends of each age range only advance. Let the last place used be P. Now allow every order again, restricting all current reports to places up to P.

Every assignment still possible after that restriction can survive any feasible continuation. Sort a witness for the longer record. Its future reports all lie beyond P, leaving room to substitute any of the retained assignments. Conversely, at the current receipt, let every place beyond P report at its last permitted tick. This is a single possible continuation that requires all those places. It eliminates everything that could have been eliminated. The receiver need never be able to bring that continuation about.

**Silence can remove an opportunity without changing a single current possibility.** Let A and B arrive at ticks 0 and 2. Delays can be 4 through 7 ticks. The lone receipt at 6 could belong to either. A report at 9 could only be B, forcing the earlier one to A. If tick 9 goes by in silence, the earlier alternatives still stand. The opportunity to tell them apart this way is gone. Other future senses or interventions might still distinguish them.

[The complete timing argument, including elapsed silence](../../papers/which-arrival-can-still-have-reported.md) · [Release and timing checks](../../experiments/anonymous-reports/evidence/timing_checks.json)

## 6. What would be lost if only the addresses went forward?

Return to the [earlier study of eight arrivals](../candidate-basis/README.md). Each of two signals occurs four times. Among the four of either kind, two conceal zeros and two conceal ones. An earlier contact may later report its concealed value once. The earlier study gave that report its address. Here we remove it.

In the absence of any further restriction, receiving **all** the anonymous values in arbitrary order could leave every earlier arrangement possible. Each arrangement has exactly the required counts. Take each value from a different place that has it. The two histories can then be identical at the input, although a particular report actually came from different places.

Now let timing narrow each report to one of four pairs AB, CD, EF or GH. It never says which place in the pair sent it.

| Place | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Signal | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 |

Give the receiver two reports from the pair CD and nothing else.

| Reports | Possible origins in order | What remains possible at G? |
| --- | --- | --- |
| 0 then 0 | CD or DC | 1 |
| 1 then 1 | CD or DC | 0 |
| 0 then 1 | CD or DC | 0 or 1 |

C, D and G have the same signal. The first row uses both zeros of that kind. The second uses both ones. The third leaves either possible at G. **Even a complete list of the possible orders of origin is identical across all three.** Anything passed forward that preserves only those orders loses the distinction at G.

Here is another comparison, this time with an actual address. Use the same five receipt times in both rows.

| AB | CD | EF | All individually settled reports | G |
| --- | --- | --- | --- | --- |
| 1 | 00 | 11 | At receipt 5 the first report settles at A with value 1 | 1 |
| 1 | 01 | 11 | At receipt 5 the first report settles at A with value 1 | 0 |

The two ones from EF rule out B for the initial one. In the first case CD uses both zeros for A's kind. In the second, A and one of CD use both ones. An earlier device that receives only the settled report still allows both values at G. No recipient of that same restricted history, however sophisticated, can give the two different required answers without some additional difference reaching it.

The effect also runs in the other direction. With 0 then 1 from AB, two zeros from CD force the first report to **B**. Two ones instead force it to **A**. The entire past through AB and all timing agree. This would have been impossible under the timing-only result. The law relating the covered values changes which assignments are allowed.

We first replayed the settled reports from the examiner's records. We then connected the receivers directly. The new operation reads the installed place and retained bit when an address first becomes available. Changing only the place moves the delivery. Changing only the stored bit changes the delivered value. Erasing the examiner's copy record leaves the direct delivery intact. Changing an old bit at the sender after delivery leaves the recipient's earlier contribution intact.

For these early signals there are 1,743 feasible records with the four fixed pairs, counting equivalent times once. In 1,078 of them the old receiver, given every individually settled report, still permits a value somewhere that the first receiver has already excluded. How much of this is due to the information sent, and how much to what the recipient does with it?

Consider a uniquely placed zero. If the other place in its pair had the same value, the two places could exchange senders, including which one stayed silent. So the other place **must** have a one. The older device treats each received value as an ordinary assertion. It overlooks what follows from the fact that the sender was able to locate it.

There are 49 distinct ordered lists of place and bit delivered in these records. Give a recipient just those calls, the early signals and the known rules. Give it no additional information from the time of delivery or from unlocated reports. Collect all records producing each list. This tells us exactly which separate values remain possible on that information. For this one arrangement, adding the opposite bit at each partner and applying the two counts gives those same possibilities on all 49 lists.

That recovers 64 records in full. In **1,014** records, even this use of the calls permits a value that the original inputs exclude. The distinction between information lost in transmission and information present but unused is measurable here. These are counts of constructed cases, with no probability attached to them.

[What the calls disclose](../../experiments/anonymous-reports/evidence/readout.json) · [Direct transfer checks](../../experiments/anonymous-reports/evidence/transfer.json) · [How the count works](../../papers/an-address-from-the-other-reports.md) · [Examiner’s replay to the old receiver](../../experiments/anonymous-reports/evidence/connections.json) · [What the restricted channel loses](../../experiments/anonymous-reports/evidence/views.json)

## 7. What this changes in the candidate basis

The earlier result of 35 distinguishable preparations before later addressed readings stands. Removing the individual address changes the result in a way we can calculate. There are 35 possible divisions of eight places into two unnamed groups of four. Allow the receiver to retain anything, anywhere it can still use it. Ask how many preparations must remain distinguishable immediately after the early signals, when the later reports could still be any of those permitted.

| What must remain possible for a later process? | Fewest preparations | Fewest reports that must be allowed |
| --- | ---: | ---: |
| Give the possible origins of each receipt, on feasible inputs, with the four fixed pairs | 25 | 3 |
| Give those origins and detect impossible inputs | 28 | 3 |
| Give the possible covered values at every early place, with the four fixed pairs | 28 | 2 |
| Give the possible values when any neighbouring pair can give two reports | 35 | 2 |

Why does the last change matter? For any two different divisions, some neighbours agree in signal in one division and differ in the other. Let just those neighbours report two zeros. If they agree, they exhaust the zeros for their kind. If they differ, neither kind has exhausted its zeros. This distinguishes the preparations even though both reports can still exchange places. The availability of a **joint** future contact can require preserving an entire prior distinction without any individual report ever acquiring an address.

The [count and its limits](../../papers/what-an-anonymous-report-can-change.md) include a way to handle any number of kinds and disjoint sets of eligible places, even when a separate count for each kind fails. The [finite comparisons](../../experiments/anonymous-reports/evidence/preparations.json) examine each pair of preparations. These numbers apply to the jobs above. A real device may keep more.

## 8. Where sensing, observation and perception enter

The following is my interpretation of the constructions. The calculations do not establish a unique division of mental faculties.

* **Sensing.** The receiver can be affected by a signal, by a report and, in one construction, by elapsed ticks. Some physical differences do not change these contacts at all.
* **Observation.** The supplied operations let it register a recurrence, a difference, or that the ones so far need every place of a given kind. The earlier exclusion of B is an example of a distinction with an effect that outlasts the contact.
* **Perception.** The surviving relations determine which earlier contributions can enter a subsequent activity together. They may yield a single earlier occurrence. They may also settle a property while leaving the individual connections open.

An operation can contribute to more than one of these roles. The examples do not require three separate modules, a compulsory order of development or a question inside Ada.

**What we supplied.** Individuated contacts, local places to keep their effects, the limits on possible reports, the means of comparing signals, and a consequence of installing a place. The first construction gives the receiver access to relative order across inlets. The age construction gives it ticks. The paired construction gives it a shared count law and timing that narrows the possible places to two.

**What the receivers did.** They formed particular exclusions, availability sets and addresses under those provisions. On the checked paths, the address determined the earlier operand read by a comparison. The count receivers did this without storing a complete list of possible histories.

**What the investigator did.** We defined the job, calculated which future contacts could separate alternatives, generated hidden histories and varied the apparatus. We interpreted an address as concerning the earlier occurrence that produced a report. We did not establish recognition of an enduring external object, an independently invented law, or an act of criticism.

The conflict in the fourth ordering case is useful. Change the earlier order alone and B works. Change the later order alone and C works. An investigator can describe both changes. The occurrence of a conflict does not determine whether either order was wrongly registered or whether a transmission rule failed. Conversely, if two X arrivals can actually give ones in the first history, the zero can really have come from C while the unmodified receiver still reads B. No sensory difference need disclose that failure.

## 9. What I would carry forward

I would remove the requirement that every useful report must first be assigned to an individual place. An unresolved contribution may already have changed what another process can do. I would keep the requirement to preserve enough of those consequences for the later activities the machine has to support. The precise amount can change when we change what might arrive next.

The next missing step concerns **which relative order itself becomes available**. In the strongest example we supplied a process reached by both inlets. Keeping two complete sequences separately failed. Giving the process every event in one succession sufficed. How little has to pass from one process to the other, and at what stage, for the earlier exclusion to survive? The right column of the four histories gives a first test. Anything that leaves those two preparations alike before the common continuation cannot meet both demands if nothing else about their past can reach it later.

I would start there before giving either process a common record of every contact. This leaves the later problem of criticism in its own place. I see no reason from this result to revise the Semantics drastically or reorder the development of the agent.

[Evidence and replay guide](../../experiments/anonymous-reports/README.md) · [Project home](../../README.md)
