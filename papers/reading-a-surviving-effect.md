# How much has to survive to recognise that a registration occurred?

31 December 2026 · [Plain account](../reports/memory-as-environment/README.md) · [Existing records](../reports/memory-as-environment/records.md) · [Starting question](../agenda/memory-as-environment.md)

These are deductions about access. No trial was conducted. Every ability to distinguish below means **a rule exists that gives the required result for every admitted history**. The existence of that rule does not establish which operation a machine performs or what its use concerns.

## 1. The scope of a claim about loss

At a specified time let a required distinction T depend on the history so far. An observer has a stated initial condition and certain permitted contacts. Fix one procedure for the observer. A record includes the information it actually receives, including any end signal. It excludes the examiner’s choice of history and any timing the observer does not receive.

An unrestricted final reader of that record can give T exactly if and only if any two histories giving the same record require the same T. Necessity holds because the reader gets one input. For sufficiency assign that common answer to each attainable record. This is a statement about a mapping. For finite tables it is a finite construction. For arbitrary infinite domains it gives no general assurance of an effective procedure, feasible resources or an explanation.

If the procedure must choose what to inspect, **one permitted procedure** must work across all histories, including its stopping rule. Distinct experiments that separate each pair need not compose on one actual occasion. A destructive inspection may remove another possibility. See [one chance to tell](one-chance-to-tell.md).

Suppose two pasts leave equal complete states and all remaining accessible sources react identically to every permitted sequence of operations. If the observer makes its next move from what it has received, it makes the same move in the two cases. The replies agree. Repeat. No exact procedure of this kind can report a difference between those pasts. For a guarantee with nondeterministic replies, a common complete course requiring opposite answers already defeats that procedure. This argument does not apply if the environment retains another difference that a permitted move can expose.

## 2. How much can a fresh contact reveal?

Consider a device that has admitted or bypassed a classification for each passing piece. In the admitted case the earlier setting moved that piece down one of several paths. A mechanical catch remained under load until handover. In bypass there is no contribution from this piece. A selected piece can be released without disturbing the others.

Let d be the amount removed with that piece. Let m be the load held elsewhere, constant during this one release. The receiver gets only two bounded readings of the total, in order. Their underlying levels are

    before = m + d
    after  = m.

A completed release with d = 0 is signalled just as a completed release with positive d is. There is no hidden indication of d. We allow every nonnegative integer m independently of d. For a fixed finite mechanism use the actual allowed pairs instead.

For the first result, both readings use the **same** fixed sensor c. Each level gives one of finitely many distinct indications. This model bounds how many indications can be given. It does not require saturation at high input. A periodic contact is permitted.

### Proposition 1. Occurrence

Let d be zero or a member of a nonempty set D of positive integer amounts. Exact detection of whether d was positive is possible precisely when

    c(m + d) differs from c(m) for every allowed m and positive d.

If the indications agree for one positive d, that pair of readings is identical to the pair from zero release at the same m. Conversely, unequal indications then mean there was a release of load. This proves both directions. It uses the availability of a zero release at each such m.

Any number of simultaneous sensors with the same availability can be treated as one joint indication. Count attainable combinations, including any dependence between sensors. Separate unsynchronised contacts require their own access account.

### Proposition 2. A yes or no result can require many intermediate distinctions

Suppose D consists of every amount from 1 through k. Assume k is positive. Every k + 1 consecutive levels must have different indications. Any two of them differ by a possible release, so Proposition 1 applies at the lower of the two. This condition is also sufficient.

At least k + 1 indications are required. With exactly that many, slide a window of k + 1 levels forward by one. The new indication must be the one just dropped. Consequently c repeats every k + 1 levels, in some fixed order, and such a sensor works.

**At that minimum the full pair determines d**, including zero. Number the indications in the order in which they occur starting at level zero. Count forward cyclically from the second indication to the first, using zero steps for equality. Exactly d steps are required. The receiver may nevertheless use only equality. The information available at its two contacts and the difference it actually registers can be unequal.

With k = 2, the order A B C A B C gives the following readings.

| Other load | Nothing removed | One removed | Two removed |
| --- | --- | --- | --- |
| 0 | A then A | B then A | C then A |
| 1 | B then B | C then B | A then B |
| 2 | C then C | A then C | B then C |

With **more** indications and a different arrangement, occurrence need not give amount. Start with A B C and then repeat A D B C indefinitely. Each three successive indications differ. The readings B then A arise from m = 0 with d = 1 and from m = 3 with d = 2. This four-indication sensor is not a refinement of the three-indication one. The example does not imply that adding a reading while preserving the original sensor loses information.

A bounded ordered sensor whose response can only increase with the load eventually gives the same indication to consecutive levels. It cannot do this exact job over unrestricted m. A finite field with a limited range of other holdings can be easier. If m is always zero, a single threshold at one suffices for every k. A detector of the *change itself* has been given another kind of input.

### Proposition 3. The first effect must persist somewhere

Allow the first contact to leave any state r(n) for total n. Put **all** surviving effects of that contact that could affect the answer into this state. After release allow an arbitrarily capable inspection of m, even one that depends on r. Exclude other routes from the earlier load. The same k + 1 lower bound holds for the number of possible states r.

If r(m) = r(m + d) for some allowed positive d, then both histories also present the same final m. Even an exact second inspection cannot restore the difference. Apply the consecutive-level argument to r. Thus a yes or no answer can require at least k + 1 distinct preparations **before** the second opportunity.

This bound is attained. Keep the position in the repeating cycle of k + 1 indications. For the second contact it suffices to test whether the current position equals the one retained. This last test can be binary if its sensitivity changes with r. It does not have to deliver the position to a second register. With two fixed, separately encoded readings, the second reading by itself also needs at least k + 1 indications. Compare the same initial level m + d with final levels m and m + d.

Here is the hidden resource in a tempting alternative. A device which sets a flag whenever a catch actually drops has access to the event of change. It bypasses the restriction to two total levels. The lower bound is a consequence of the specified access, never a lower bound on the complexity of every way of observing.

### Proposition 4. Exactly when a two-valued indication suffices

There is a two-valued fixed sensor for occurrence precisely when the **same number of halvings** can turn every member of D into an odd integer. Halving zero times is allowed.

For a working two-valued sensor, advancing by any allowed positive amount must reverse the indication wherever one starts. Suppose a and b in D take different numbers of halvings to become odd. Reach their least common multiple by advancing repeatedly by a or repeatedly by b from zero. One path has an odd number of advances, the other an even number. The final indications would disagree at one level. Impossible.

Conversely let u be the common power of two removed by the halvings. Mark u levels with A, the next u with B, and repeat. Each permitted amount advances by an odd number of whole blocks and reverses the indication. This proves sufficiency even for an unbounded set D.

For 1 and 3, alternate every level. For 2 and 6, alternate every two levels. For 1 and 2, no two-valued pattern works. The number of possible release sizes alone gives a poor account of the required sensitivity.

## 3. If the other holdings can change

These results change when the recipient cannot isolate one contribution. This section gives an exact bound for a particular disturbance. The selected amount is either zero or one fixed positive integer h. Unrelated holdings can shift by any integer e from −r to r, independently. Assume r is a nonnegative integer. Permit every integer m at least r. The two levels are now

    before = m + d
    after  = m + e.

If h is at most 2r, even exact numerical readings can fail. Start both cases at N at least h + r. In the zero case take e = −r. In the positive case take m = N − h and e = h − r. Both end at N − r. If h exceeds 2r the ranges of possible drops, −r through r and h − r through h + r, are disjoint. Exact levels suffice.

### Proposition 5. How much must remain after the first contact?

Assume h exceeds 2r. As in Proposition 3 allow arbitrary access to the final level after keeping a finite state from the first. Write

    a = h − 2r,      b = h + 2r.

Then the least number of distinct first states is

    1 + ceil(b / a),

where ceil means round up to the next integer if needed.

**Which first levels must be separated?** Consider any two sufficiently high initial levels N and N + s with s positive. The smaller with no release and the larger with release h can end at the same level precisely when the two intervals of possible final levels overlap. This means a ≤ s ≤ b. With the larger as the zero case there is no overlap. So each pair at one of these distances must leave different states. Conversely, if these separations are respected at every level, one first state and one exact final level cannot fit both kinds of release. They suffice.

**Why so many?** Take a + b consecutive sufficiently high levels. Regard their positions as running around a circle of length a + b. The distances a through b are unchanged as a set when one goes the other way around the circle. Fix one position of a particular state as position zero. The other possible positions of that state are 1 through a − 1 in either direction. For each positive i less than a, positions i and i − a cannot both have the state, since they are a apart. These pairs cover all the candidate positions. At most a positions can have any one state, counting zero. Covering a + b positions needs at least ceil((a + b)/a) states.

**Why enough?** Divide the levels into consecutive blocks of length a. Give the blocks cyclically the stated number of states. Two levels in one block differ by less than a. At the next block of the same state, even the closest pair differs by at least b + 1. Thus all required separations hold. The final level and the first state decide which kind of drop was possible. The test can be implemented by examining the two finite ranges of compatible starting levels for that final level. No extra record of the starting level is used.

At the first possible gap h = 2r + 1 the answer is 2h. Here even the **same** repeating 2h-indication sensor suffices for both contacts. Count the drop around the cycle. The two possible ranges consist of h consecutive positions each and are disjoint on that cycle. For r = 1, a release of two can be hidden. A release of three can be recognised, and its first contact must leave at least six possibilities. This last statement concerns an exact guarantee, with no extra information about the disturbance.

## 4. Which earlier passage does the release concern?

The load calculation alone says nothing about how the right contribution was isolated. Let n be a positive number of pending passages. Their earlier classifications could each have occurred or been bypassed independently. Write H(i) for that fact about passage i. Each catch remains with one passage until release. Suppose that for each release position j the preceding calculation has recovered an exact occurrence bit Y(j). A one-to-one correspondence p connects the positions back to the passages, so

    Y(j) = H(p(j)).

Give the reader all of Y and some information limiting p to a nonempty family P of correspondences. Permit every pattern H for every member of P. There are no other clues. These are generous permissions for a bound. A real reader may lack time to get all of Y.

### Proposition 6. Some facts about an individual survive uncertainty about the connection

For passage i the possible earlier results are exactly the Y values at positions that could have come from i. For each permitted p there is a matching history, obtained by assigning Y(j) to p(j) throughout. This proves both that every listed result is possible and that no other result is.

Hence the result for i is determined **if and only if those candidate positions agree**. The number of registrations is always determined. Knowing which release belonged to i can remain impossible even when the result for i is certain. With unrestricted permutations and a mixture of zeros and ones, no particular passage is settled. If all entries are ones, every passage is settled without settling a single pairing when n exceeds one.

For a guarantee for every pattern, any two possible correspondences that disagree on which position came from i defeat the guarantee. Put different values at those two positions. If every passage can be required, exact results for every pattern force a unique correspondence within each remaining family.

Suppose a description of the routing must be made from p alone, before seeing the results, and no link remains except this description. With unrestricted permutations and all passages potentially required, every one of the n! correspondences must give a different description. Giving the permutation suffices. If only one passage i will matter and it is known in advance, n descriptions of its position suffice and are necessary. Neither statement charges a mechanism this many messages if the original physical connections remain available. Nor does it apply to a description made after seeing Y.

### Proposition 7. The total is not where all the memory lives

If all n passage choices are independent and **after preparation** any one named passage can be selected for an exact answer, there must be at least 2ⁿ distinguishable complete preparations. Count everything the later procedure can use, including the catches and their attachments. Two different patterns differ somewhere. Select that same passage in both. If the preparations and remaining accessible resources were identical, Section 1 would forbid opposite answers.

One catch per passage, with a stable means of selecting it, supplies exactly the 2ⁿ patterns for this purpose. A single instrument can then be reused to read a selected catch. With n = 2 the patterns 10 and 01 have the same total. They differ in which release changes it. If the only resource left were the total, there would be no such selection. Releasing a catch is itself access to structure.

## What the argument leaves open

These results separate a state that can still make a difference, a permitted observation that can expose it, a procedure capable of the required distinctions and the use actually made of them. None singles out an earlier observation as the subject of a later operation. That proposal also owes an account of the [earlier activity, the connection and the use](../reports/memory-as-environment/README.md).
