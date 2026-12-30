# What an anonymous report can change

30 December 2026 · [Question](../agenda/without-an-address.md) · [Two kinds and pairs](an-address-from-the-other-reports.md) · [Earlier addressed result](a-grouping-made-before-use.md)

## Same eight arrivals, different jobs

The receiver can distinguish eight early places A through H. Four showed each signal. Each kind conceals two zeros and two ones. The marks may be renamed throughout. There are 70 possible signal strings, or **35** different divisions of the places into two kinds once the names are discarded.

How many distinguishable preparations are required **after the eight early contacts, before any return**? Count everything that can affect future use, including retained wires and external records still accessible. Allow a receiver built in advance for the job. Assume equivalent signal names, a fixed early time pattern, no other usable differences, no later access to erased inputs and exact deterministic responses. A response may be a set of enabled operations. These are functional requirements. The number of distinguishable preparations need not measure the number of stored cells, the work per contact or the ease of making the preparation.

Use the same timing as in [the worked example](an-address-from-the-other-reports.md). For now permit reports only with eligible pairs AB, CD, EF, GH. Any subcollection may occur, including two reports per pair. They arrive in the local order allowed by the times. No report identifies its place within the pair. Require the answer at every permitted prefix. For a compatible job no response is prescribed on an impossible input. The additional conflict job requires an indication of impossibility there.

| What the recipient must be ready to make available | Up to one receipt | Up to two | Three or more allowed, up to eight |
| --- | ---: | ---: | ---: |
| Possible covered values at each earlier place | 1 | 28 | 28 |
| Possible places for each receipt, compatible inputs only | 1 | 1 | 25 |
| Possible places for each receipt, with conflict indication | 1 | 1 | 28 |

For covered values, requiring conflict as well makes no change here. We count the preparations for the job across **all** permitted inputs. We can derive each number before making a device.

## Counting the divisions

There are three possibilities.

| Uniform pairs of each kind | Mixed pairs | Divisions |
| ---: | ---: | ---: |
| 0 | 4 | 8 |
| 1 | 2 | 24 |
| 2 | 0 | 3 |

Four mixed pairs allow two orientations each, with a common reversal immaterial. For one uniform pair of each kind, choose which two pairs are uniform in six ways. Regard the earlier uniform kind as X. Choose which place is X in each of the two mixed pairs. With only uniform pairs, divide four pairs into two groups of two without naming the groups.

The eight all-mixed divisions are interchangeable for all three jobs. In each pair changing which place has which kind gives the same possibilities up to exchanging those places. Both places already have identical separate possibilities. To see this, exchange the places in **every** pair in a completion. This preserves the counts and the anonymous receipts while reversing every orientation. Either place can have sent any particular report. This argument concerns the listed jobs. It does not preserve every possible joint claim about the earlier values.

## Why 28 for covered values?

With just one receipt, either place in its pair could have supplied it. A second copy of that value is still available even in the kind that supplied it. Every individual place still admits either bit.

Give two zeros from the same pair P. Both its places are zero. If P is uniform the two other places of its kind must be one. If mixed, each kind still has a spare zero and every other place admits either bit. All preparations permit this input. Whenever P is uniform the response to these two contacts therefore identifies the entire division. For any two different divisions with at least one uniform pair between them, pick such a P in one. Their answers differ. This separates all 27 divisions with a uniform pair from each other and from the interchangeable eight. Keep a name for the division in the first 27 cases and a single common state for the rest. This attains 28.

## Why 25 for addresses, then 28 if conflict matters?

Any two reports fit and either eligible place can supply either of its own pair's receipts. Each kind has at least two copies of either bit. No preparation need be distinguished for this job yet.

With three receipts available, give 00 in a uniform pair P and 0 in a different mixed pair Q. The single zero must come from the place in Q opposite in kind to P. The time order of P and Q does not matter. This separates the 24 divisions with both types of pair.

* Different uniform pairs? Choose P uniform in the first and mixed in the second. Choose Q mixed in the first. In the second, P has used one zero of each kind. Either place in Q could supply the third zero.
* Same uniform pairs, different assignments to the mixed places? Some Q must differ in which place is of P's kind. That changes the only possible place for the single zero.

For a comparison with an all-mixed division the same three reports work. For a comparison with an all-uniform division choose one of the two mixed Q in the first that is of the other kind from P in the all-uniform division. At least one exists since only one other pair there can be of P's kind. This keeps the comparison feasible on both sides. No single origin ever emerges in either of the two extreme classes, all mixed or all uniform. On compatible inputs one state suffices for these eleven divisions together. Hence 24 + 1.

If conflict matters, two zeros in P and one in Q fail on an all-uniform division exactly when P and Q have the same kind. This separates its three divisions from each other and from all mixed. This gives 24 + 3 + 1. All lower bounds compare feasible responses on both sides unless conflict is expressly required. The arguments for merging preparations apply to every longer allowed list as well.

## How restrictive was the choice of pair?

Allow any specified collection of eligible pairs. A particular history still uses pairs that are disjoint or identical. Each allowed pair can by itself give two zeros. Let c be the number of the 35 divisions for which **every allowed pair** would be mixed. For the separate covered values at a budget of two or more receipts, the exact number of preparations is

    35 − c + (1 if c is positive, otherwise 0).

The same two zeros distinguish every other division. For any particular record in the c class, all represented pairs are mixed. The untouched places have equal numbers left of either kind. Pair them temporarily across kinds. No report came from either place in any of these temporary pairs, so this adds no restriction. Exchanging all pairs shows that a covered value at any one untouched place can also occur at a place of the other kind. Untouched places of the same kind may be exchanged freely. Thus every untouched place has the same separate possibilities. A permutation within represented pairs and among untouched places carries a completion in one such division to the corresponding one in any other. This proves the merger without giving the recipient an unobserved pairing.

In particular permit **any adjacent pair** to give the two zeros. With the same early ticks and delay, the first two receipt ticks for AB are 17, 18, for BC they are 19, 20, and so on through GH. Only the alternating division has every adjacent pair mixed. Hence c = 1 and **all 35 preparations are required again**. Another way to see this is that two different binary divisions must differ somewhere on whether neighbours agree. The two zeros there have different consequences. This last lower bound survives any extension allowing other eligible lists or overlaps, as long as these particular trials remain possible and carry the same information. Keeping the division still suffices under the same transmission rules.

This comparison reverses an easy inference. Every later report still lacks an individual address. The expanded range of **where two reports might jointly apply** restores the entire earlier memory requirement for covered values. In the distinguishing trials themselves the two zeros can always exchange origins. No individual report acquires an address.

## A more general calculation of possible values and origins

Take any finite number of signal kinds and known binary totals for each. Suppose the eligible lists are identical or disjoint, of any sizes. Call the distinct lists pools. Put unused places in one extra pool with no reports. As before the only constraints are these lists, the counts, truthful reports, at most one per place and arbitrary omissions. First reject a pool with more receipts than places.

A history is specified, as far as feasibility is concerned, by which earlier places have value zero. Each kind must have its prescribed number of zeros. A pool of size d receiving z zeros and o ones must have between z and d − o zeros. Conversely, with such an arrangement, give each report any unused matching place in its own pool. All can be accommodated. Thus these two sets of counts suffice jointly.

Here is a finite way of doing the check. Form one point per kind, one per pool and two extra points called start and end. Think of one unit as one place assigned zero.

1. Start sends the exact prescribed zero count to each kind.
2. From the kind of each earlier place to its pool allow zero or one unit, using a separate connection for each place.
3. Each pool sends from z through d − o units to end. Require end to return the sum of the prescribed zeros to start. Every point must send as much as it receives.

This is the standard integral circulation with lower and upper bounds. To see why integers suffice, start every connection at its lower bound. Each point with excess incoming flow has to send that excess on. Attach a temporary source sending those amounts to the excess points and a temporary sink receiving the deficits. Use the remaining capacities on the original connections. Send whole units along paths from temporary source to sink, allowing later paths to cancel units previously sent. If all demands are met, discard the temporary connections. If a path ceases to exist too soon, the points reachable from the temporary source have all outgoing capacity full and no cancellable incoming flow. No valid completion can cross that boundary in the required amount. This proves the test without an assumption of fractional places.

In a feasible arrangement the possible values at a place follow by fixing its connection first at zero flow and then at one and checking feasibility. There is a shorter equivalent check. A used unit can be removed exactly when the reverse of its connection lies on a directed cycle of permitted changes. An unused unit can be added exactly when its forward direction does. A cycle lets one unit go round. Conversely the difference between two integer solutions balances at every point, so it is a union of directed cycles. Respect both bounds, and distinguish parallel connections. In particular the two directions of a single capacity-one place cannot both be available.

A receipt of value v can have come from **every place in its pool at which v is still possible**. In a completion with v there, assign this receipt there first, then distribute the others. If more than one place can serve, the origin remains open. This is exact even when the places cannot all have v together. The [three-kind obstruction](an-address-from-the-other-reports.md) is decided by this test. The simple four counts belong to the two-kind case. Arbitrarily overlapping lists require a separate analysis.

The counting and flow arguments describe possible implementations. They tell us nothing by themselves about which connection a particular later act used. See the [predictions and controls](../agenda/without-an-address-test.md).
