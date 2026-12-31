# Exactly when does losing the time of a visit matter?

31 December 2026 · Proposed extension after [the eight-place exception](dense.md), before testing it. Reader here means a mathematical recipient granted an operation. The two prepared fields so far do not perform this operation.

Consider an even ring n=2q≥8 with k lights. Grant a legal film with a **unique** assignment, both 0 and 1 currently lit, and the total \(h_i=A_i+B_i\) at each place. All we want is agreement of the incoming steps at this pair. We already know that k≤q suffices for a determination from totals. With a unique assignment k≤n−2.

## Conjecture

The totals and eligibility leave both answers possible exactly when all three hold.

1. No place was dark on both visits.
2. Every maximal consecutive run of places visited twice has even length.
3. At least one of the two target places was visited twice.

Treat a single visit as one registration either early or late. In the ambiguous case let d=n−k. There are 2d single visits and d≥2.

## Reason

Suppose two films give opposite answers. Edge counts in each satisfy \(h_i=f_{i-1}+f_i\). At the target edge they differ by one, so their difference alternates between +1 and −1 around the ring. Take the smaller count at each edge. The remainder in each film then consists of one or the other alternating collection of disjoint edges that cover the ring. Call those two collections D and D′. The common smaller counts must give degree \(h_i-1\) at each place. No place can be unvisited. The common edges S pair the double visits, so each such run has even size. If both targets have only single visits in the last picture neither was an old position, so neither could have sent a light across. The third condition follows.

Conversely choose S by pairing off the successive double visits. Superimpose D or D′ on S. A doubled edge can be realised by an exchange. Every other component is a path between two single visits, starting and ending with an edge of the alternating cover. Each path has odd length and can be directed either way. Its internal places acquire one earlier and one later visit each. The end places acquire opposite times.

Label a single visit by which of the two [assignment cycles](dense.md) contains it. Earlier even places and later odd places belong to one cycle, and earlier odd and later even places to the other. The two ends of each path thus have the same label. Reversing the path changes both labels. A mixture of labels is necessary and sufficient for both assignment cycles to be incomplete. This is exactly the uniqueness promise.

With d≥2 paths and at most one single target, we can satisfy its known time and choose a mixture in either construction. Both give legal films with unique assignment, and their target counts differ by one. Taking S to consist of k−q disjoint edges including 01 constructs an ambiguous example at every count q+1 through n−2.

## The missing information

In cyclic order along the single visits the two possible covers pair either the first with the second, the third with the fourth and so on, or the second with the third and so on around the end. A consecutive pair in this list has opposite spatial parity. A pair with the same **time** has unlike cycle labels, so cannot be paired in the true cover. There must be such a pair, since complete alternation of times would give just one label. Which cover is excluded is a sufficient bit to pass on. Both answers occur, so a constant message cannot suffice on all ambiguous cases. This does not count the work needed to get the bit.

### How many individual times?

Suppose the complete set of totals is supplied and we can read a selected single visit's time. Count the one eligible target time as already read if it is a single visit. The proposed sharp worst case on each ambiguous pattern is d such individual readings **including** this one.

Index the 2d single visits starting at that known target if present. Read alternate entries up to d−1 of them, looking for a change of label. If they are identical, the last alternate label differs. Otherwise every label would have to be the same, since in either pairing every other entry has a partner in the alternate list. At a difference, read the intervening entry. Its label matches just one side and gives the pairing. At most d distinct readings have been used. With fewer than d, a run of identical answers in cycle labels always leaves at least one unobserved pair in each pairing. Either can be completed without uniformity, retaining any given target time. Thus even adaptive inspection can need d.

### How far from the target?

Instead suppose times are available in one contiguous window about the target pair, with all totals known everywhere. If three or more single visits are hidden they contain a whole pair in each pairing. A common visible label pattern, for instance all the same, can be completed in either way. With at most two hidden, compatibility with both pairings would make every visible label the same by alternating the equalities from the two pairings along the visible run. In at least one pairing no whole pair is hidden. Its complete assignment would then have a uniform label, contrary to uniqueness.

Thus radius q−2 suffices. At q−3 put all k−q edges of S inside a tiling of the n−4 visible columns, one touching the target, leaving four single visits hidden. This attains the bound even with the full spatial pattern of visit counts given. The d individual readings and the fixed window solve differently constrained problems.

## What to try to refute

Group every legal, uniquely assigned, eligible film on even rings from eight through at least twelve by its vector of totals. Predict exactly which groups have both answers. For each ambiguous group verify the two possible pairings, the informative single visits and the sharp number of individual readings. Independently optimise only the **examiner's** decision tree for small d as a check on the lower bound. Compare the predicted criterion to actual answers shared with and without each window. Challenge fixed k under dense occupancy. Include a hole-free pattern failing the even-run criterion, and two films with the same entire last picture wherever possible. A distinct first picture with the **same** totals and last picture is impossible, since subtraction would reconstruct it. Keep this impossibility distinct from the earlier fixed-final lower bound, where the omitted totals were not supplied.

Neither a count nor a sufficient bit of the examiner is evidence that a field saves that bit. No analogue of a question or a deliberate search is assigned to a visual site.
