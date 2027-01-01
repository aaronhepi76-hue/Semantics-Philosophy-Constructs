# Which earlier contacts count?

1 January 2027 · [Immediate repeats](acting-on-a-repeat.md) · [A related limit on networks](what-a-rhythm-requires.md)

A receiver can be sensitive to an occurrence anywhere in its past, or just the last two contacts. Which requires it to remember more?

For two possible values the answer is **four states for the entire past and five for the last two**. To recognise anything seen before, retain the set of values seen so far. The possibilities are neither, only 0, only 1 and both. To recognise a match among the last two, there is a further distinction. After 01 or 10 either next value would be a repeat. Deliver 0, then 1. The last 1 still counts as a repeat after 01. It comes too late after 10.

Being able to discard older information can require keeping track of **which information is about to expire**.

## 1. One argument for many forms of repetition

Use one inlet, q ≥ 2 different readings, any finite sequence and a deterministic recipient with no independent record, position number or clock. Each effective arrival supplies a single setting. Fix a set D of positive distances. On a new contact, act exactly when an equal earlier value exists at one of those distances. The immediately preceding contact is at distance one. The set of distances states the job we have given the recipient. A researcher specified it.

Here are some choices.

| Which contacts count? | D |
| --- | --- |
| Just the previous one | 1 |
| The last three | 1, 2, 3 |
| Any earlier one | All positive distances |
| The same position on a cycle of three | 3, 6, 9, … |
| Just the third one back | 3 |

Stop after a particular history. For each possible value x, list the future contact numbers at which **some x already in that history** would qualify. Future contact 1 is the very next one. The lists may be infinite. They describe a mathematical distinction, independently of how it is implemented.

If D is arbitrary, these lists give an abstract state description. To make the exact rule effective on all finite inputs, membership in D must be decidable. Otherwise one could decide whether n belongs to D by supplying x, then n−1 copies of another value, then x again. Conversely, a membership procedure and an unbounded record of past contacts suffice for finite histories. The finite machines below use only fixed finite information.

For example, if the last three count, after 100 the old 1 qualifies only at the next contact. The most recent 0 qualifies at each of the next three. The less recent 0 adds nothing to this list.

**The minimum number of states is exactly the number of different reachable collections of lists.**

- A collection suffices. When x arrives, act if 1 is in its old list. Delete 1 and reduce every larger number by one in all lists. Add all members of D to the list for x. The old occurrences have advanced one step and a new x has entered.
- Each difference matters. If two lists for x differ at future number t, give t−1 copies of any other value, then x. No intervening x can account for a match. Exactly one of the two histories now requires the act. No common state can serve both histories.

This gives two consequences. First, the entire history can be replaced by a much smaller description for some uses. Second, knowing the effect of **every possible next contact** can still be insufficient to keep acting correctly. The opening 01 and 10 have the same answers tomorrow but different ones the following day.

For any finite number of independently addressed inlets that advance only on their own contacts, take the product of the respective counts. Every tuple of reachable local histories can be formed by interleaving the histories. A separating continuation can be sent entirely to one inlet. This argument presumes those addresses and that freedom. It does not infer them.

## 2. When is a finite receiver possible?

Exactly when membership in D eventually repeats with a finite period. This includes finite D, which is eventually always absent. The claim holds for q ≥ 2.

**Necessity.** Give one x and then k copies of some other value y. In a finite machine, repeating the same y eventually cycles through the same states. At each such state consider the effect a new x would have. It must occur exactly when k + 1 belongs to D. Those answers must eventually cycle as well.

**Sufficiency.** An old occurrence of x with **a** contacts after it contributes precisely those positive future numbers t for which **a + t** belongs to D. An eventual period leaves only finitely many distinct lists from individual occurrences. Before the period starts, there are finitely many possibilities for a. After it starts only the remainder of a in the period matters. Unions of a finite collection have finitely many possibilities. Section 1 now gives a finite receiver.

Consequently recognising a match at distances 1, 2, 4, 8, 16 and so on, over arbitrary lengths, cannot be done exactly by any fixed finite-state recipient with these inputs. The gaps grow without bound while qualifying distances never end. This restriction belongs to the proposed job. It does not prevent studying any bounded history.

With only **one** possible reading the proof breaks. If D is nonempty with least member d, a match occurs on every contact after the first d. Count up to d and hold there. The d + 1 counts can be separated by how soon the act starts. Empty D needs one state.

## 3. Exact cost when contacts expire

Let the last w contacts count, w ≥ 1. For each value in that interval, retain only the age of its most recent occurrence. The latest contact has age 1. On a new contact, older ages advance by one, values beyond w disappear, and the new value takes age 1.

This is exactly the description from section 1. A present value of age a qualifies at the next w − a + 1 positions if no new occurrence intervenes. An absent value has an empty list.

Every nonempty record of distinct values at distinct ages including age 1 occurs. Fill any gaps with copies of the value at age 1. These copies cannot change its latest occurrence. With k present values, choose k−1 other ages from 2 through w. Assign k different values to the chosen ages in order. Include one empty state. The exact number is

**N(q,w) = 1 + Σ (q)ₖ C(w−1,k−1)**

where k runs from 1 to the smaller of q and w, C counts subsets and (q)ₖ is q × (q−1) × … × (q−k+1). For q = 2 this gives 2w + 1. With all earlier contacts allowed the exact count is instead 2^q, since every subset of the values can occur, and a next value in the difference separates any two.

### Can the retained ages tell us whether the last act occurred?

Sometimes they must, even in the smallest machine.

Take w = 3. After 100, the newest 0 has age 1 and the newest 1 has age 3. Which value was at age 2? A 1 would have given it age 2. Any third value would also have a latest age in the record. It had to be 0. The final 0 therefore repeated. A part with access to this preparation could recover that result even though there was no separate provision to retain it.

Now give one further 1.

| History | Latest 0 | Latest 1 | Did contact 3 repeat? | Did contact 4 repeat? |
| --- | --- | --- | --- | --- |
| 1001 | Age 2 | Age 1 | Yes | Yes |
| 1101 | Age 2 | Age 1 | No | Yes |
| 0001 | Age 2 | Age 1 | Yes | No |

The first two histories now end in the same state in **every minimum device for this job**, even with the same number of contacts and the same final response. The earlier result about contact 3 is no longer recoverable from that state. The last line shows that even the current result can fail to survive.

### Exactly which states force the latest result?

In any minimum device each collection of lists must have just one state. For w ≥ 2, a nonempty state forces a repeat exactly when **age 2 is missing and some age at least 3 is present**.

In that case there was a previous reading and it could only be a copy of the newest value, by the argument for 100. A record with just age 1 can come from a single contact. If age 2 is present, fill every older gap with its value and start the history at the oldest recorded age. This gives a history in which the latest value is new. Conversely every nonempty record can come from a repeat. Realise a full w positions by filling gaps with the newest value and put one more copy of that value immediately before the w positions. It counted at the final comparison but has just expired. No nonempty state forces a negative result. For w = 1 every nonempty state permits both.

For a receiver that must also make the latest repeat result available after each contact, split each ambiguous state in two and leave the other states alone. The split is necessary because the extra result can be requested immediately. It suffices because the next ordinary result and next age record are already determined. The total is **2N − 1 − F**, where F counts the nonempty states forcing a repeat. For w ≥ 2,

**F = Σ (q)ₖ C(w−2,k−1)**

for k from 2 to the smaller of q and w−1. These are just the earlier choices of ages avoiding 2 with at least two occupied ages. Empty sums are zero. For w = 1 use F = 0.

For two values and w = 3 the counts are seven to act and eleven to retain the latest result while continuing. Requiring the initial preparation to carry a third answer, “no contact yet”, would not change them. The empty state is already distinct.

All this is about a **correct** mechanism. Recovering the result the rule required and recovering what the actual comparison registered can come apart. [Suppose that comparison went wrong](remembering-a-mistake.md).

## 4. A rhythm in what could happen next

Consider a position on a three-place cycle. A contact advances the position by one without supplying a position label. An earlier value counts if it occurred on **any** previous visit to this position. Thus D consists of 3, 6, 9 and so on. The designer supplies the fact about distances. The receiver still has to produce the required acts from the stream.

Start with just one x, then repeat y indefinitely. After each of the three positions has received y once, every further y triggers the act. **The output settles.** But if instead the next contact were x, the act would occur just when the distance from the first x was divisible by three. The ability to respond has a rhythm of three even when the observed acts on that continuation have stopped varying.

For q values and a cycle of p positions the minimum number of states is

**(2^q − 1)^p + Σ q^j**, with j from 0 to p−1.

Order the positions relative to the next contact and keep the set of values already seen at each. After the first p contacts all sets are nonempty. Every such ordered collection occurs. Give each position as many visits as the largest set needs, repeating one of its own values for padding. Before a full cycle only j positions have been visited, in a fixed relative order, each with one value. This gives the sum. To expose a differing membership at a position, wait for it by supplying a value different from the one in question, then give the disputed value. This is precisely the separating continuation in section 1. For q = 2 and p = 3 the answer is 27 + 1 + 2 + 4 = 34.

The [earlier three-place construction](when-a-return-is-needed.md) kept the position of the **latest** high. Here a later occurrence at a different position must leave an earlier one available. The cited machine did not already do this job.

### Which connections could make that possible?

Suppose there are finitely many retained binary parts. Each sees the current contact and may consult its own old bit and any earlier bits in a fixed ordering. No later bit can influence an earlier one. An output can read the current contact and all the old bits. Every bit updates once per contact. All rules are fixed, with no external phase or hidden memory.

With these grants and q ≥ 2, an exact detector for D can be constructed **if and only if membership in D eventually repeats with a period that is a power of two**, including one.

For necessity consider again x followed by k copies of y. Under fixed y the first bit eventually settles or alternates. If the earlier bits eventually repeat every P steps, then at that phase a block of P steps acts on the next bit by one fixed map of two states. Its eventual period divides 2P in steps. Induct over every bit. The entire preparation, hence the act a hypothetical x could elicit, must have some eventual period that is a power of two. This is the [network period argument](what-a-rhythm-requires.md) applied to a possible next contact. Observing the steady response to y alone would never expose it.

For sufficiency take a period P = 2^r and a positive L such that from distance L onwards membership depends just on distance modulo P. Use an ordinary binary counter with the lowest bit first. Count contacts modulo P. A bit changes when all the lower old bits are 1. Keep the latest L−1 readings, with an unused mark for each empty place, in a chain that shifts by one per contact. Use later bits to keep, for each value and each position modulo P, whether it has appeared there far enough back to count under the periodic rule. At a contact numbered j by us, just before updating, these bits cover occurrences at indices up to j−L. The shorter chain covers indices j−L+1 through j−1 when present.

When updating, add the occurrence leaving the chain to the older record, using its position j−L+1 modulo P. For L = 1 add the current reading directly. Each older bit can retain itself or be set from earlier parts and the input. The output uses the old record, checking the short distances individually and the older ones by their remainder. No bit has to send information backwards.

For a cycle of three this construction with one-way binary parts is impossible. Two reciprocally connected bits with the [earlier low-input rule](what-a-rhythm-requires.md) applied on **every** contact can supply the sequence 00, 11, 10, 00. With access to both old bits, three banks can keep sets for the corresponding positions. Consult the selected bank before inserting the current value. This construction supplies a reader of both bits and the banks. It establishes sufficiency for that larger access, with no claim of minimal storage for these particular wires.

The requirement applies to a whole family of possible contacts. Finding identical outputs during a single repeated input would give no such proof about the wiring. An outside source that already indicated the position, or one part with three retained states, could change the conclusion.
