# Counting what one use can still distinguish

Computational Semantics and Fable Inquiry · 30 December 2026

[The example in words](../reports/memory-of-contacts/counts.md) · [First calculation and refutations](../agenda/memory-of-contacts/counting.md) · [Companion proof for j](memory-of-two-pulses.md) · [Tests](../experiments/memory-of-contacts/evidence/classes.json)

Two histories are interchangeable for a given use when every common continuation gives exactly the same subsequent outputs for that use. The list of allowable continuations is fixed and is the same after both. We count the resulting classes **at a common age** first. We then give a bound on storage including histories of different ages. The two questions are distinct.

## 1. Exact counts for the two pictures

Keep 13 and 15 and the two outputs p and g of the [companion proof](memory-of-two-pulses.md). For a prefix of length t>0 let n count the leading 13s and z all 13s. Let r,m count earlier p,g. These determine the whole state at the boundary when t and z are known. Picture and sender changes depend only on the numbers of each picture. The only other variable changes come from joint 4j and 6j activity. The last pulse set is fixed. Conversely the total at o equals 2+z and the strengths at 4j and 6j give r and m with t known. Thus different triples (z,r,m) give physically different states.

| Past | Possible z | (r,m) | Future p | Future g |
| --- | --- | --- | --- | --- |
| n=t | t | (t,0) | Ordinary | Quiet on all 13s, and can change after a 15 |
| n=0 | 0,…,t−1 | (z,t) | Protected | Always present |
| 1≤n<t | n,…,t−1 | (n,max(0,t−2n)) | Lost | d=max(0,2n−t) more zeros, then always present |

All possibilities are realised. The second and third rows cannot have equal m. The first is separated by z. The third row determines n from r. Each pair (n,z) therefore corresponds to one complete state at this age. For t≥2 we get

| What counts | Number at t |
| --- | ---: |
| Picture histories | 2^t |
| Histories of p and g paired with z | 1 + 2^(t−1) + t(t−1)/2 |
| Complete physical states | 1 + t(t+1)/2 |
| Future responses p alone | 3 |
| Future responses g alone | 1 + ceil(t/2) |
| Future responses p and g together | 2 + ceil(t/2) |

For the second row of counts, the protected group records the later pictures exactly through p. In the lost group each n fixes both pulse sequences and is determined by the number of earlier p. There are t−n different z. The all-13 case adds one. For physical states sum 1+t and the same t−n terms. For p the three rows of the first table are all distinct. In the lost group, d takes ceil(t/2) values including zero. For g alone merge zero remaining wait with the protected case. The all-13 case stays separate because it can keep g quiet indefinitely. In the joint comparison the protected case is separated again through p. Distinct waits require different futures. At t=1 all six counts equal two. At t=0 all equal one.

These are available distinctions. They imply lower bounds on replacement memory. A machine without a clock may need to distinguish additional histories of different ages.

## 2. Shortest single future that exposes all differences at a given age

Here the examiner fixes **one** further word before being told the actual past. Require the resulting output sequences to be different for every two different classes of the stated comparison. This is stronger than having a test for each pair. For t≥2 the following lengths are minimal.

| Comparison | One suitable word | Length |
| --- | --- | ---: |
| p alone | 13,15,13 | 3 |
| g alone | t−1 copies of 13 | t−1 |
| Sequence of paired outputs | L copies of 13, where L=max(1,t−3) | L |
| Each response viewed separately using the same word | L copies of 13 then 15,13 | max(3,t−1) |

For p, distinguish Ordinary from Lost with a 13 before the first 15, and Ordinary from Protected with a 13 after the first 15. For g the all-13 prefix remains silent for at least t further blocks even if the next picture is 15. The largest d is t−2, so the last remaining lost history must be given t−1 pictures to distinguish it from this ordinary prefix.

For the pair, a 13 produces p on the first two rows of the first table and g separates those rows immediately. Among the remaining rows, when t≥5 the largest and second largest waits are t−2 and t−4. There can be no difference between them until the latter wait ends. That takes t−3 pictures. By then every shorter wait has ended as well. Ages two to four require only one 13. For the last comparison the two separate lower bounds hold simultaneously. The added 15 then 13 supplies the needed p separation, and the all-13 past still yields zero g throughout because its initial run is then longer. This last word need not be shortest for the joint comparison. At t=1 the shortest lengths are 2,1,1,2 respectively, using 15 then 13 for p and one 13 for g and the pair. An empty past needs no test.

The [field calculation](../experiments/memory-of-contacts/evidence/classes.py) compares membership, including every prefix through ten blocks, and exact future agreement through length twenty at ages one to twenty by recursive comparison. It also checks every shorter candidate word for ages one to nine. The unlimited-future claims rest on the argument above.

## 3. A bound which does not use the special pictures

Fix a finite number of sites, a fixed rational initial arrangement, the ordinary sharing rule and a finite alphabet of fixed blocks of contacts. Allow all words over those blocks. The output at each block is a fixed designated pulse or fixed finite list of such readings in that block. No external counter or free access to past observations is available. The replacement must work for every finite history and emit before the next block. Include all mutable storage and control states, whatever physical implementation is proposed.

**Either a finite deterministic replacement suffices, or the worst-case number of bits an economical exact replacement requires through histories of length at most T grows as log₂(T+2).** This latter statement gives matching upper and lower orders, without specifying an optimal coefficient.

For the upper bound, multiply the strengths by a fixed common denominator including all initial denominators and all group sizes minus one. Each entry is now an integer growing at most linearly in T. The number of entries is fixed. A bounded number of additional integers of the same order suffices to form all the signed sums. The previous pulses and position in the block have fixed size. This constructs the upper bound directly.

For the lower bound, group all histories by the [identical future criterion](what-one-site-can-reveal.md). Equivalent histories give the same output on the next block, and move to equivalent histories. If there are finitely many groups, their transition table suffices. Otherwise there are classes at arbitrarily large minimum distance from the beginning, since the alphabet is finite. Take a shortest path to any class at distance at least T. Its first T+1 vertices are distinct. A repetition would let us omit the intervening segment and reach the same class sooner. Therefore any exact replacement must reach at least T+1 different configurations by age T. Encoding those configurations costs at least log₂(T+1) bits in a fixed-width encoding, up to an additive constant if varying lengths are permitted. The ages on this path may differ. Section 1 gives stronger statements at equal ages for one particular family.

### An announced last block

If the machine may be redesigned for each finite horizon, the shortest-path argument does not give the same lower bound at that horizon. Some distinctions may require much longer continuations. Let S(H) be the fewest states of a deterministic transition table correct through H blocks. Require total transitions, fixed finite input and output alphabets and no free clock.

S(H) is nondecreasing. A uniform bound would give only finitely many tables up to renaming. One would work for arbitrarily large horizons and hence for all. If no finite table works there must therefore be infinitely many strict jumps. At any jump, the minimal tables for H and H+1 agree from their starts through H and must differ by H+1. Otherwise the smaller would have sufficed through H+1.

Take their disjoint union. Start with all states together. At step k+1 split states by their output for each input and the step k classes of the successors. This gives precisely agreement on all words through length k+1, and equality of successive partitions precludes any later split. Thus reaching the first disagreement at H+1 requires H+1 strict refinements. There are at most S(H)+S(H+1)−1 such refinements. Using S(H)≤S(H+1)−1 gives

`S(H+1) ≥ ceil((H+3)/2)`

at these jumps. This is a bound along an infinite subsequence. In contrast the equal-age witnesses in the companion proof give a linear lower bound in states for every sufficiently large announced horizon in their own settings.

These bounds can change if the number of sites grows, a block has unbounded size, an unseen archive is free, permissions change with the history or the rule changes the precision required at every step. A finite number of exact real or integer registers is not a finite number of configurations.
