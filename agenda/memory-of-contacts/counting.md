# Exactly how many different futures does one use have?

Follow-up hand interpretation after efd6768 · 30 December 2026. [Initial comparison](../automatic-suppression/ordinary-memory.md) · [Earlier bound with free contacts](../../papers/what-one-site-can-reveal.md)

At ten blocks the [record of ordinary contacts](../../experiments/memory-of-contacts/evidence/ordinary.json) contains 1,024 words leading to 56 distinct complete physical states, and 558 distinct records of past j pulses paired with picture counts. What do the **actual roles** require? These three numbers alone do not answer.

## Proposed calculation for 13 and 15

Keep only histories and continuations of the declared two pictures, always starting in C before the first of the corrected blocks. Compare states after exactly t completed blocks. Put two in the same class for a role if every common finite sequence of pictures gives the same subsequent sequence at that role. This is a question about what needs to be retained from the past, without access to that past afterwards. Do not use further arbitrary probes in this definition.

After t≥2, I expect the following exact counts.

| What must agree | Number of classes at this age |
| --- | ---: |
| Complete physical state | 1 + t(t+1)/2 |
| First response p | 3 |
| Second response g | 1 + ceil(t/2) |
| Both p and g | 2 + ceil(t/2) |

At t=1 all four counts are two. At t=0 all are one.

Let n be the number of leading 13s, z the total number of 13s.

* All 13. A single state. The next 13 gives p=1,g=0.
* First 15 immediate. The two values r,m are z,t and z ranges from 0 through t−1. All t states transmit p=1 on 13 only and g=1 on every picture.
* First 15 after n≥1 with n<t. Then r=n, m=max(0,t−2n), with z from n through t−1. All later p are zero. There are d=max(0,2n−t) more zeros of g before ones forever. There are t−n physical states with the same delay for this n.

The counts z,r,m follow directly from the total at o, and the 4j and 6j strengths. Given t they also determine the whole state. Sum the three groups for the physical count. For g merge the second group with d=0 from the third. Group one can be kept at zero by giving only 13, so it stays separate. For p distinguish groups one and two by giving 15 then 13. Group three differs from them on the next 13. For the two uses together group one remains separate, the second cannot merge with the third, and the third divides into exactly ceil(t/2) values of d. These tests witness every necessary separation. No terminal 37 is permitted.

A striking possibility is that **one fixed continuation**, t copies of 13, exposes every inequivalence of both uses together at age t≥2. It exposes all d since d≤t−2, and distinguishes the other groups by p and g. It cannot separate every physical state. It cannot even separate groups one and two by p alone. This is a test the investigator could give without identifying the unknown state or selecting a different future for each pair. It is distinct from an operation the field has itself constructed.

## A restriction on what we should call unbounded

For a fixed finite number of sites, a finite beginning, a finite list of allowed blocks of bounded length repeated arbitrarily, a fixed designated pulse output and the ordinary update rule, I conjecture a simple alternative. Either a fixed finite set of states suffices for exact future responses or the number of **bits** needed in the worst case up to age T grows as log(T+2). In this statement the replacement has to remain correct however long the sequence continues. There is no free clock. Count the maximum storage actually reached through histories of at most T blocks. The memory bound is for an economical exact replacement, not every implementation.

The upper bound follows from the old table calculation. Each connection strength changes by bounded multiples of a fixed rational unit. The number of entries is fixed and each is at most linear in T. Store the pulses, counts and sufficient temporary arithmetic. Fixed initial rational values need only fixed extra precision. More generally the initial values can be included if their threshold comparisons with the resulting grid have an effective fixed description.

For the lower bound consider the set of classes for all permitted finite histories, with all common finite continuations allowed. Stipulate every string of the given block alphabet is permitted. The replacement must emit the current output on the transition before reading a further input and cannot consult old emissions. If there are finitely many classes the finite transition table on them suffices. Otherwise the shortest paths to these classes have arbitrarily large lengths, as the alphabet is finite. The first T+1 vertices of any shortest path to distance at least T are all distinct. If any class occurred twice we could remove the intervening segment. Those T+1 states require logarithmically many bits in every exact replacement, counting all storage. Their ages can differ. The earlier examples have the stronger property of a lower bound **at a single known age** and within a fixed multiple of that age.

If the maximum horizon is announced, a machine can sometimes merge histories which only much later yield different outputs. For unbounded required state count let S(H) be the least number of states of a deterministic transition table correct only through H complete blocks. S(H) is nondecreasing, and bounded S(H) would imply an exact finite table by finiteness of the set of tables of a given size. Whenever S(H+1)>S(H), machines for H and H+1 agree through H and must differ on some word of length H+1. On a disjoint union of their states, repeatedly grouping states by agreement of output words through length k, strict refinement must continue until they separate. That takes no more than S(H)+S(H+1)−1 steps. Hence S(H+1)≥(H+2)/2 at infinitely many horizons. This last claim gives a subsequence. Do not infer the same lower bound for every H in arbitrary restricted tasks. The direct families give stronger claims in their settings.

## Attempts to disprove this

Compare all actual prefixes without merging any and count full states through t=10 from the record. For t up to at least 20 run a separate calculation on reachable complete states, merging only identical states. Measure classes using explicit suffixes, including repeated 13, one 15 then 13, and all shorter alternatives where feasible. Try to separate two states with a predicted common response by a word the formulas did not use. A different count, separation of a merged pair, failure of the fixed continuation or a failure of the general quantifiers would require correcting the corresponding claim. Any free external integer, undisclosed history, unbounded block, new scale factor or differently restricted future changes the question.

## After independent review and before the additional checks

The JSON table gives aggregates. Its first program visited every word but did not retain every boundary in the saved record. Regenerate those prefixes without merging. Check the memberships as well as the totals. Through age t>0 the number **at t** of pulse histories paired with picture counts should be 1 + 2^(t−1) + t(t−1)/2. In the protected group, p gives the subsequent pictures exactly. The all-13 case adds one. For each other n the pulses are fixed but z has t−n possibilities. At t=3 the words 15 13 15 and 15 15 13 should have different past pulse records and one complete state.

For each t=2 through 20 compare the proposed classifications with the actual output sequences. Include continuations to twice the age if needed, and short arbitrary futures after each candidate merger. Use the following stronger predictions. All lengths are of the common, nonadaptive suffix, chosen for the known age without knowing the state.

* For p alone 13,15,13 is shortest. To distinguish the lost condition from the all-13 history requires a 13 before the first 15. To distinguish the latter from the protected case there must be a 15 followed by 13.
* For g alone, t−1 further 13s suffice. Nothing shorter separates delay t−2 from the all-13 history.
* For the joint pair, **max(1,t−3)** repetitions of 13 suffice. At t≥5 the two longest delays are t−2 and t−4. Both give p=0 and cannot differ at g until the shorter expires. Ages two to four require just one. Testing two outputs jointly can need fewer intervening contacts than testing the second alone.
* To distinguish each role viewed on its own from one shared future, **13 repeated max(1,t−3) times then 15 then 13** should be shortest, length max(3,t−1). The all-13 past still gives no g throughout this suffix. The bounds for the separate roles apply together.
* For the proposed horizon bound restrict both alphabets to be finite. At a strict jump, S(H)≤S(H+1)−1 implies the slightly stronger S(H+1)≥ceil((H+3)/2). This says nothing about access to a clock. For t=0 the two-state and higher counts are unnecessary. At t=1 the pair and g each need one input, p needs 15 then 13.

Retain the mathematics separately from what the field does. A field pulse distinguishing two pasts does not establish that it computed a partition or carried out a test. A mismatch on any of the stated cases retires the relevant claim.

## Additional checks after the report at 83dec8e

The first calculation did not test the word 13 15 13 directly above age nine. The longer combined word was checked there. Check this three-picture word at every age from two to twenty and verify the exact members of its p groups. Include the age-one word 15 13 as well. The lower bound comes from the argument, not a stored length. In the earlier modified group comparison the two common cases were both of length three. Repeat the original calculation at length eight as well and compare all nine common (length, original count) pairs. Any unmatched value or missing case defeats the claimed agreement.

The [earlier independent record](../../experiments/memory-of-contacts/evidence/ordinary_reference.json) already separates 15 and low 4 on a terminal 37 at age three. An examiner replay for n=1 and 2 recovered the same inputs at 2 and j. Keep the common range from age four and include the smaller exception in the report.
