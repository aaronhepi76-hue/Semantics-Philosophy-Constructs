# What can a rhythm tell us about a network?

31 December 2026 · A deduction extending [the two binary recipients](when-a-return-is-needed.md) · [What is an Ada?](../reports/ada-as-a-whole/README.md)

If a pulse comes back every third step, has the system acquired a clock? Look first at everything else that could be counting. There is one setting in which we can rule out **every** one-way network of single bits, however many parts it has. There are other settings in which even a solitary part can do it.

## The earlier example

Two stores each retain a single bit. A high sets both to 1. On low, A writes 1 if the old bits agree, and B writes 1 if both were zero. Otherwise they write zero. Both use the old bits. After one high, repeating a fixed low gives

    11 → 10 → 00 → 11 → …

A's own bit before the update sends the left level when zero and the right level otherwise. Offer fresh left zero and right one on every step. A now gives a pulse record of least period three, including silence in the record. No one reads a joint state to produce A's response. With the two exchange paths removed and a missing bit read as zero, each store alternates.

Both rules and their timing were supplied. The period is a consequence of their interaction. A single store with three states can give the same ordinary response. A different design can use a returning copy that clears on high. A third possibility would be a physical source already varying with period three. We need an argument for precisely which alternatives the behaviour excludes.

## A restriction for any finite arrangement of finite parts

Suppose every outside input and all scheduling information repeat one fixed finite block. Measure periods in whole blocks. The output of a block can be an entire ordered list of readings, including silences at named positions. Do not discard silent blocks or count only successful transmissions. The least eventual period is the smallest positive integer \(q\) such that after some finite prefix each block's output equals the output \(q\) blocks later.

Assume the same deterministic rules operate throughout. Count all retained state. Wires with delayed messages, queues, phases, retained changes to a rule and the output reader's own memory count too. We need a fixed finite bound on each state set. A within-block calculation can be complicated, provided that it is well defined, has no additional hidden memory and always completes. The repeating block may begin after any preparation.

Draw an arrow whenever one part can influence another's next state or block output. Include all paths for every allowed setting. Merge into one group all parts which can reach one another along arrows. Single parts outside any mutual route form their own groups. Between groups arrows can now lead only forward. Include the observed outlet at the end, adding a one-state reader when needed. Ignore groups with no route to that outlet. Let \(m_C\) bound the number of joint states of group \(C\) at block boundaries. A product of the member capacities is safe.

**Claim.** Fix the preparation and repeating block. For each group there is an integer \(r_C\) between 1 and \(m_C\) such that the least eventual period of the outlet divides

\[
\operatorname{lcm}_{\text{paths ending at the outlet}}\ \prod_{C\text{ on path}}r_C.
\]

Here the least common multiple is the first positive number divisible by every listed path product. The same \(r_C\) applies on every path passing through \(C\).

In particular, for every prime \(p\), the number of factors of \(p\) in the least period cannot exceed

\[
\max_{\text{paths to the outlet}}\ \sum_{C\text{ on path}}\lfloor\log_p m_C\rfloor.
\]

For a given prime this is a bound along a **single path**. Different primes may use different paths. Parallel counters of two and three can give a joint period of six. A hundred separate three-state counters side by side cannot supply the two factors of three needed for a least eventual period of nine if no path passes through more than one of them and all the rest of the path has fewer than three states per group.

## Proof

Proceed in the order of the groups. For a group with no earlier neighbours the outside block repeats. At its boundaries a fixed function acts on at most \(m_C\) states. A state must recur and from then on the state and output repeat with some period \(r_C\le m_C\).

For any later group take \(P\) to be the least common multiple of the periods already **assigned** to its direct predecessors. These periods cover their whole relevant state and all their transmissions. Once their finite prefixes have ended, the sequence arriving in \(P\) consecutive blocks repeats. At that phase every \(P\) blocks the group again follows one fixed function of its state. It settles into a cycle of \(r_C\le m_C\) applications of that function. The assigned period for the group in blocks is \(P r_C\), which need not be its least period. From a repeated state and repeated inputs, everything within those blocks also repeats.

Expanding this recurrence gives the displayed least common multiple, since multiplying every number by the same positive integer multiplies their least common multiple by that integer. The least eventual period divides any eventual period by division with remainder. Counting factors of a prime takes a maximum across a least common multiple and a sum across a product. This gives the second bound.

For one-way binary stores each factor is 1 or 2. No finite number suffices for least eventual period three. For a network made entirely of bits with no hidden storage, a least eventual period divisible by a prime \(p\) requires some mutually connected group on a path to the reader with at least \(\lceil\log_2 p\rceil\) bits. This names a necessary resource. It cannot locate a particular returning wire.

## Which of these periods can actually be made?

The prime bounds separately can be too generous. One three-state part meets the separate bounds for the factors 2 and 3 but cannot yield period six. The first formula accounts for this because there is only one choice of \(r_C\) for the part.

Under stronger communication grants the **divisibility test in the first formula is exact**. Treat every group as a freely programmable register with \(m_C\) possible values. Permit each group to forward all earlier states it receives together with its own old state through a finite acyclic calculation in the same block. Give the observer all values thus reaching the outlet. These are stronger permissions than a single incoming bit or a specified activation rule.

Choose any one \(r_C\) within each capacity. Use just that many register values starting at zero. Count modulo \(r_C\), incrementing whenever all strict ancestors' registers are simultaneously zero at the start of the block. Sources increment every block. Forwarding a state twice has no effect on the zero test.

At a source the all-zero returns are exactly multiples of its chosen period. Inductively, the strict ancestors of \(C\) are all zero exactly at multiples of the common predecessor period \(P\). At block starts numbered \(0,P,2P,\ldots\) the value of \(C\) is therefore \(0,1,2,\ldots\) modulo \(r_C\). The entire ancestral group including \(C\) returns to zero exactly at multiples of \(P r_C\). Its deterministic trajectory repeats from its initial state. The joint outlet record has exactly the period of the first formula. A reader of the joint record can identify the position in its cycle because no two visited states before the return are identical. It can emit a single bit every \(q\) blocks for any divisor \(q\) of that period. This reader is part of the extra grant.

Two serial registers of three values can therefore give a least period of nine under these grants. Any number of parallel, like registers feeding only a memoryless reader cannot. Neither conclusion states that an Ada with fixed local rules will realise every period allowed by its storage.

## What could refute a proposed mechanism?

* If an exactly specified finite mechanism gives a least eventual period outside its bound, at least one of the proposed rules, arrows, state counts, input conditions, time units or derivations is wrong.
* An observed finite run by itself rarely secures that premise. For any fixed finite desired list a sufficiently long one-way chain of bits, initialised appropriately, can shift out just that list. With a known joint bound \(M\), a deterministic constant-block transition has already entered its cycle after \(M\) blocks. If \(L\) is a common multiple of the allowed path products, the two outputs at block starts \(M\) and \(M+L\) must agree, numbering the first block zero. One disagreement would be decisive under those grants.
* The result cannot be applied to exact strengths that keep growing unless a finite, behaviourally sufficient description of their reachable states has first been given for this use. A pulse period alone is insufficient to infer an internal state period of the same length. A schedule, an external rhythm, changing thresholds or an omitted delay can each invalidate the comparison.

This is a deduction about possible organisations. It describes how a network can make a new rhythm visible at one part. A programmer can implement an explicit counter, as in the construction above. The mere appearance of a rhythm cannot establish that any part represents a number, has a theory of time or is trying to explain its behaviour.
