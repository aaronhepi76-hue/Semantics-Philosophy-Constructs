# Why a yes-or-no comparison can need a detailed past

[Main answer](README.md) · [Different clocks in different groups](retention.md) · [Earlier memory argument](../../papers/what-must-survive.md)

These hand deductions concern what must remain distinguishable at a specified moment. The amounts depend on what may later arrive. They are separate bounds for different tasks.

## Even two fixed target counts can require many earlier distinctions

Fix a recurring reference of duration H. A tick has the same length within any one episode, both for the target and for that episode’s reference. Keep the target counts at four and two. Let the earlier reference last 2k ticks. Let the later one last j ticks. The two indices can independently take any integer value from one through N.

Each earlier tick lasts H/(2k) and each later tick lasts H/j. So the two targets last 2H/k and 2H/j. They are equal precisely when k = j.

Consider what has to survive after the first episode if there is no other route to its contents. If two different earlier values k and k′ leave the same state, let j equal k in both continuations. The future input is identical. Only the first comparison should indicate a match. Thus N different states are necessary. Keeping k suffices. This is the memory argument in *Computational Semantics*, Part XVI, derivation 15.

With unbounded positive integer choices there is no fixed finite bound. The argument does not presume that a real counter has unbounded range. It shows why the range of a sensor and what later comparisons are permitted have to be stated together.

## The earlier lamp can lose a distinction even when every report contains something

Take Y = (6,4), W = (5,4), and X either (4,2) or (4,3). Give the sequence **Y, Y, X, Y, Y, W**. Only in X do ticks last two units. Everywhere else they last one.

Every complete window of three reports the same common number, four, in both histories. Even preserving the entire sequence of those reports and all the tick lengths does not separate them. The penultimate window is X, Y, Y. Its common duration is four in one history and six in the other. The last window Y, Y, W has common duration four in both. A lamp that checks for an overlapping duration must light only in the first history.

The histories are distinguishable if the original opening gaps remain accessible. This example concerns exactly which summary was given to a later use. It leaves the [original comparison of numbers](../shared-example/README.md) intact.

## A stronger bound when every conversion comes late

Suppose each of three examples independently has one of the [fifteen local pairs](../../experiments/shared-example/README.md). The local pairs arrive before any conversion information. Once a summary has been made, the later reader gets that summary and the relative lengths of the three ticks. **Every positive rational pair of ratios can follow every triple.** No other route to the original pairs remains. The reader has to indicate whether there is any duration common to the three.

Under these assumptions **3,366 distinct summaries are necessary and sufficient for the 3,375 possible ordered triples**. The difference from the earlier 21-message result comes from what is being compared, which unit can change, and when the conversion arrives.

### Why

Write X, Y and Z for the three pairs of counts and a, b and c for the three tick lengths. An age x from X matches ages y from Y and z from Z when ax = by = cz. The later ratios b/a and c/a must then equal x/y and x/z. Thus the complete set of later conversions requiring a match for this triple is

    S = { (x/y, x/z) for x in X, y in Y, z in Z }.

Two different such sets can be separated by a pair of ratios belonging to one and absent from the other. Retaining the set would suffice. Only finitely many conversions can give a match. All other conversions give the same negative answer for every triple. It remains to count the different sets without assuming that every different triple requires one.

For a pair X, write w(X) for its larger member divided by its smaller. In S call the coordinates u and v. Take the largest value divided by the smallest for each quantity below, over all members of S.

| Quantity | Largest divided by smallest |
| --- | --- |
| u = x/y | P = w(X) × w(Y) |
| v = x/z | Q = w(X) × w(Z) |
| v/u = y/z | R = w(Y) × w(Z) |

The extrema are attained because the three choices in the definition of S are independent. We can recover w(X) as the positive square root of P × Q / R. The other two widths follow in the same way. Also min(u) × w(Y) = min(X) / min(Y), and min(v) × w(Z) = min(X) / min(Z). These ratios and widths recover all six numbers up to multiplying every one by a single common positive factor. Such multiplication leaves S unchanged.

Only three pairs of listed examples have equal widths. The possible enlargements are

| Smaller pair | Larger pair | Common multiplier |
| --- | --- | ---: |
| 4 and 2 | 6 and 3 | 3/2 |
| 6 and 4 | 9 and 6 | 3/2 |
| 4 and 3 | 8 and 6 | 2 |

To check completeness, a pair is (s + d, s) with a gap d of one, two or three and 4 − d ≤ s ≤ 6. The same multiplier must enlarge the gap. For a gap of one to become two only s = 3 fits both ranges. One to three is impossible. For two to become three only even s from two through four fit. This gives just the rows above.

Each of the three positions has two choices for an enlargement by 3/2. That gives eight triples with an enlarged counterpart. Just one triple can be doubled. No width occurs three times, so no class has a third triple. The number of different sets is therefore 15³ − 8 − 1 = 3,366.

The same bound already holds with **independent integer tick lengths from one through 81**. For any distinguishing pair (x/y, x/z) take the tick lengths to be yz, xz and xy. Each is a positive integer no larger than 81. Their ratios are exactly the ones required. This is sufficient, with no claim that 81 is the smallest range.

This counts distinguishable states at the handover, with a reader able to apply the supplied rule. The argument does not require Ada to write out sets of ratios, nor does it determine the storage needed at every earlier moment. A restricted range of conversions, a continuing connection to the earlier registers or earlier access to a conversion can change the bound.
