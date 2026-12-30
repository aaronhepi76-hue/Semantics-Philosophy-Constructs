# What would a complete description have to keep?

[Common rule and method](theory.md) · Deductions before trials

For any deterministic arrangement with a fixed boundary, declare its input operations and measured consequences. A state can be replaced by the function taking every permitted continuation to the resulting record. Equality of these functions is preserved after the same operation with the same immediate consequences, by prefixing it to the rest of any test. Conversely any exact deterministic replacement has to separate different functions. For a finite closed state space with a finite input alphabet, group states by their immediate responses to every operation. Repeatedly split a group if one operation takes members into different groups. After at most the number of states minus one strict refinements it stops. A split supplies a finite witness by prepending one operation. Stability gives equality for every finite length by induction. Include admissible actions or the history determining them in the state if permissions change. The field below has unbounded exact loads. A finite table argument alone would not settle it.

## A. Exact ordinary access for the field

All three intensities can be set independently, all future labelled pulses count, no load edits. The current pulses themselves are past. For n ≥ 3 and states reachable from blank, two states have identical ordinary futures **if and only if** these agree:

1. every link after subtracting the smallest off-diagonal load from every link,
2. the set of sites with positive current drive.

The set gives every next response. Equal pulses give identical load increments. One common offset cancels from all contrasts and persists. A different set separates immediately on all intermediate.

For the converse let H = Q′−Q be nonuniform. By symmetry, some row i is nonconstant, with entry j below that row's mean. Consider each past pulse group in the first history that contained i and at least one other. Keep i fixed and cyclically shift its d neighbours through all d−1 other positions. Force those groups in both copies, counting repeated groups as often as they occur. Including the original group, each neighbour has now shared its increment equally. Thus row i is uniform in the first copy, and the difference remains H. Force j alone, then all intermediate. Site i ties in the first and fires in the second. This is a common continuation derived by an examiner who knows one history. No device for discovering it is present in Ada. A history of length T needs at most (n−2)T+2 further steps. For n = 2 every row contrast is zero.

## B. Amount preserved and how long it may take to appear

Let m = n(n−1)/2 and L = lcm(1,…,n−2). From T frames and then a clearing frame the number N of different ordinary futures obeys

`choose(T+m,m) − choose(T,m) ≤ N ≤ (LT+1)^m − (LT)^m`.

Pair-only frames and empty fillers realise every integer table of sum at most T and minimum zero. Count all such tables before fixing the minimum and subtract the ones positive on every edge. For the upper bound discard full groups (uniform), leaving entries on a grid of spacing 1/L in [0,T], then subtract the minimum. The number grows as T to the power m−1 for each fixed n, with constants depending on n. It equals 1 + 3T(T+1)/2 at three sites because then only pairs and full groups add load. This counts distinguishable histories up to equivalence, without assuming a probability distribution or an internally readable list. Unbounded storage precision is a substantial grant.

No universal fixed length of test suffices. From blank give pair 12 a total (d−1)r times versus one more, clear, with r ≥ 1. Empty fillers may equalise length. In either affected row the contrast dD for any nonempty proper neighbour set starts with the same sign and magnitude at least (d−1)r. An added group involving the row changes this contrast by a−dh/k for a set of a neighbours, k other group members, h of them in that set. Its absolute value is at most d−1. Until r common frames have been given the signs therefore agree, and all other rows agree. Empty and full neighbour sets always tie. Force 13 for r frames, then all intermediate. Row 1 has dD equal to zero versus one. The first possible difference is step r+1.

## C. What changes under an edit?

The reachability condition matters. With three sites and only link 12 nonzero, load ½ versus 1, both cleared, all ordinary futures agree. Row differences change only by integers. A single half link is unreachable here. Contrast this with the uniform example in [the question review](questions.md), where an examiner resetting a link exposes a formerly invisible difference.

More generally, for a fixed arbitrary nonnegative symmetric table let A be a nonempty proper subset of row i's neighbours, a = |A|, c = aSᵢ−d Σ(j in A) Qᵢⱼ and u = gcd(aL,d)/L. We predict that the complete ordinary description for such tables is the positive-drive set together with **the ceiling of c/u for every i,A**. An update shifts c by a−dh/k or zero, always a multiple of u, and the ceiling determines positivity. Every multiple can be realised by common forced frames. The other cyclic shifts of an update give its negative for this contrast. A pair with a neighbour outside A contributes a. Two k-subsets of the d neighbours differing by exchanging one member of A with one outside it give a difference d/k for each 1 ≤ k ≤ d−1. The integer combinations of a and these fractions form exactly u times the integers (multiply by L and take the greatest common divisor). If ceilings differ, shift the smaller to (−u,0], then force A without i. Row i stays put. An intermediate there separates the two. This argument does not promise that the other row contrasts can be set independently.

## Falsification attempts

* Enumerate all distinct cleared tables through T = 6 for n = 3 and T = 4 for n = 4 using the actual possible pulse masks. For all pairs of distinct normalised tables at the final depths, generate the separating continuation and check the terminal observation. Include every one of the 3ⁿ next inputs in a smaller comparison of uncleared reachable states through two steps for n = 3,4. Look for inconsistent responses or next classes within a proposed class. Include uniform offsets and coincident drive masks with different pulses.
* For n = 3,4,5 and r = 1,…,4 try every possible sequence of common pulse masks up to the first predicted separating step, merging identical table increments and last masks. Every such mask can be forced. Call a difference at a given step if some intermediate can differ before that step's update. Record the earliest possible step and the specified witness. Use a contrast bound or equivalent reduction if needed and state exactly how much was enumerated.
* Try the reset example, the unreachable half link, and an explicit separating case across a ceiling boundary. Check the ceiling update prediction against a small grid of nonnegative edited tables at three and four sites, exact arithmetic. Any within-class divergence, failed witness, erroneous bound or earlier separation challenges the deduction or its implementation. An outside reader, an absolute change to a link, an extra intensity or finite rounding changes the question.
