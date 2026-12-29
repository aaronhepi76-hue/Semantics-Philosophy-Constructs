# What can a sense that missed both readings contribute?

29 December 2026 · [Question](../agenda/no-shared-sequence.md) · [The two-inlet calculation](../reports/a-missing-occasion/bounds.md) · [A different law for repeated samples](../reports/a-missing-occasion/stretches.md)

One part receives two contacts of the same kind, with a different private value at each. A second receives one contact of that kind. A third is insensitive to it. Can the order of the third part's other readings determine which private value reaches an activity of the second part?

**Yes. It can select any one of arbitrarily many contacts. There is a sharp limit on how few events can do this and a further limit on how many kinds of event the parts must be able to distinguish.**

## Start with five events

The following lists arrive separately. A mark gives a kind of event. It gives no serial number.

| Inlet | Earlier record | A variation |
| --- | --- | --- |
| A | a b a | a b a |
| B | c a c | c a c |
| C | b c c | c c b |

Suppose at most five events could have contributed to these reports. Each inlet can miss any event, can register an event at most once and preserves source order. Every recorded mark describes its event faithfully. Two reports of the same kind need not describe the same event.

A requires two events of kind a and one of kind b. B requires two of kind c. All five places are accounted for. B's a must therefore belong to one of A's events. A and B alone allow either. In the history **c a b a c**, B could have observed the first a or the second. Even C's first two reports, b c in one case and c c in the other, still admit that very same history and both uses of B.

Now let the third report reach C. In the first column the b preceded both occurrences of c. B's a was between them. Thus it followed b and **must belong to the second a on A**. The history a b c a c works. In the second column b followed both c events. Now B's a is **the first a on A**, and c a c b a works.

Even if every other part could repeat C's three readings correctly, none of C's reports would supply the value of either earlier a. C can contribute the distinction that determines which value to use.

## General conditions

A word is a finite ordered list of marks. Use any number of inlets and a finite nonempty alphabet. An event gives one common mark and may give different private contents at different inlets. All private contents in these arguments can occur independently of the other reports, subject to their own marks. There is no constraint between markers on successive events. Participation can be any subset of the inlets. After a common reset the number of events in scope has an upper bound K. A history can be shorter than K. On each inlet sampling respects source order, delivery respects sampling order, and pending reports can still arrive. There is no shared delivery clock.

In particular we have **supplied** a common source, the bound, common mark meanings, fidelity, order and the limit on repeat sampling. We grant no address of a particular occurrence. The third inlet in the example has no a. It can even have no physical means of registering a. A guaranteed blind spot and a chance omission give the same restriction on an observed record here.

An inlet's record fits a source word when we can assign its reports to strictly increasing positions with the right marks. A history explaining all the reports consists of a word and such an assignment for each inlet. This criterion is exact at a prefix. Necessity follows from the grants. For sufficiency let the events happen, sample at the indicated positions and delay the readings as necessary. All other contacts may be missed. Every requested cross-inlet delivery order preserving the separate records is attainable. Entirely unreported events can pad a short history to K. If a proposed law imposes a reliable end, fixed delays, less freedom of participation or interference from waiting to act, check those constraints separately.

This admits the same records as giving every inlet a common set of opportunities and allowing arbitrary losses without marks. These data cannot establish which of those two mechanisms gave rise to the records. There is no explanation here of how the shared reference to a class of event arose.

## One spare event

Write L for the least length of a source word fitting all the records. This is an examiner's bound. Every fitting history of length at most K counts, however long.

* For K below L the records conflict.
* For K above L **no specified pair of readings on different inlets is forced to concern the same event**. In fact for any one specified reading there is a fitting history in which that event is reported by no other inlet.
* Hence a forced coincidence in a possible record requires K = L. Equality alone does not settle the coincidence, as A and B in the five-event example already show.

Take a history of length L. If the specified reading shares its event, insert one more event of the same kind immediately next to it. Transfer just that reading to the new event. All the local orders, private contents and reports are unchanged. This proves the second statement. It works on an open prefix and for any finite number of inlets. Each reading can be separated this way **one at a time**. A single history need not separate all of them. For example two inlets both reporting a a and K = 3 have at least one event in common. No particular pair is forced.

In contrast, the separation of two observations can survive arbitrarily much slack. Give A an a followed by n copies of b. Give B n copies of b followed by a. For n ≥ 2 a b…b a realises the records in n + 2 events, and any use of a single a would need n occurrences of b on *both* sides. Putting B's a first costs at least 2n + 2. Until the cap reaches 2n + 1 even the strict order of the two a events is forced. With no finite upper restriction there is no forced cross-inlet identity or order. Concatenate the inlet words in any order.

Changing the grant on repeated observations can also undo the five-event conclusion. In the first column let the two c reports on C come from one event. In c a b a c let C take b and sample the last c twice. B can now have used the first a. No change to the delivered record would reveal the violation to a receiver applying the old law.

## How little will do for arbitrary selection?

Keep the record at A fixed, with exactly r ≥ 2 occurrences of a. Keep B fixed, with exactly one a. Let a third record C vary, with no a at all. Each record must be shorter than K. Require that for every rank j from 1 to r some possible C forces B's a to be A's jth a in every fitting history. All other marks may repeat and may be common to any inlets. Use no other restrictions on placements or private content.

> The least possible K is 2r + 1. The least alphabet size is three. Both bounds can be met together while changing only the order of C's marks.

For sufficiency use A with r copies of a separated by single b's. Use B = c a c. Let C give j − 1 copies of b, then c c, then r − j copies of b. Allow 2r + 1 events. A and B already require r of a, r − 1 of b and two of c. C therefore places both c events in the gap after the first j − 1 b events and before the remaining ones. B's a lies in that gap. A has just one such a. Inserting one c immediately before and one immediately after A's jth a gives a witness. The r private values on A can be varied freely.

For necessity, first note that two different selecting records C cannot be obtained one from the other just by deleting marks. Every fit for the longer would still be a fit for the shorter. With only one mark other than a, all C records are related in this way. At least two other marks are needed.

Next, A must have a separator between any two consecutive occurrences of a. Otherwise choose a history selecting one of those two. Move the other occurrence of a immediately next to the selected one, keeping their order on A. Only A registered that other occurrence since B had just one a and C none. B can now sample the other instead. Its other reports remain possible. Thus A has length at least 2r − 1, so K must be at least 2r. B needs at least one report on either side of its a. Without the preceding one it could always switch from selecting the last to the first. Without the following one it could switch in the opposite direction.

Suppose K = 2r. A has exactly one intervening mark per gap, say s₁ through sᵣ₋₁, and no other reports. Only one event outside A can occur.

1. In a history selecting the first a, the preceding part of B must fit before A begins, so it is a single mark x. In a history selecting the last, its following part is likewise a single mark y. Thus B is x a y.
2. With the first a selected the sole extra event is the initial x. The mark y must occur at s₁ and nowhere later. Otherwise B could use the second a. With the last selected, x must occur at sᵣ₋₁ and nowhere earlier.
3. For r ≥ 3 an interior selection now needs an extra x before it and an extra y after it. There is room for only one extra event. For r = 2 we have x = s₁ = y. Erasing all a events gives exactly the same list x x in both endpoint histories. A C with no a that can fit either history therefore fits both.

This rules out K = 2r. The argument uses no assumption that a separator on A must be invisible to B.

## Individually indispensable inlets

The third inlet need not be the last one that matters. Here is a different sharp family for the *number of contributors*. Take A and B to report a single a each. Add h ≥ 2 further inlets, all blind to a. Put D = h − 1 and M = (h − 1)D. For each i from 0 through h − 1 give one such inlet

> iD copies of b, then c, then M − iD copies of b.

Use a cap of M + h + 1. Every word fitting the other inlets needs at least M + h events apart from the a's. If all h c reports concern distinct events the bound follows from counting. If reports i and j with i < j share a c, there must be at least jD b's before it and M − iD after it. This needs at least M + D copies of b and one c, again M + h events.

Place c once at every indicated gap in M copies of b. One a can be placed anywhere. This meets the bound and forces both original inlets to have registered that one a. Removing **any** additional inlet permits deletion of its c event and insertion of a second a instead. Every proper subset retaining both target inlets now permits separation. No additional inlet saw either a. Their joint contribution need not even fix where the shared event occurred.

Thus no fixed limit on the number of inlets in each independent comparison can suffice to settle this by looking for one subgroup that forces the coincidence. This does not rule out a circuit of two-input operations carrying a joint calculation.

## How large can the indispensable set be?

Here is a stronger result. The number of additional inlets that can each be individually necessary to force one pair can grow exponentially in K, even for a fixed alphabet. This concerns the amount of **separate evidence**. Its implications for time depend on how inputs are accessed.

A general upper bound follows just from subsequences. Hold the two target records fixed and restrict attention to the effect of the others on the pair for the present act. Discard a duplicate auxiliary record or any that can be obtained by deleting marks from another. The retained records impose exactly the same restrictions on words. Their own placements can be chosen independently once the word is fixed. This removal is only for the present comparison. The discarded inlets might receive new contacts later or have private uses.

Take a common witness of length at most K and choose one placement of each retained auxiliary record. No two sets of positions can contain one another. When the auxiliaries are blind to the disputed mark there are at most K − 1 positions available. Among N positions the number of such incomparable sets is at most choose(N, floor(N/2)). Indeed a uniformly ordered list of the N positions has a given s-element subset as its initial set with frequency 1/choose(N,s). At most one of the retained sets is an initial set in each order. Adding these fractions gives at most one, proving the bound. For unrestricted auxiliaries take N = K.

### A lower bound with only five marks

The following construction uses x for the disputed mark, a and b for two other marks, and c and d as separators. A superscript denotes repetition. For m ≥ 1 set K = 7m. Use target records

> A = a^(2m) x and B = b^(2m) x.

There are four further fixed records. For each of the four strings p = aa, bb, cab, cba, take the record consisting of m copies of p separated by cd. Finally include one inlet for each of the 2^m choices of a word z of length m in a and b. That inlet reports

> z₁ c z₂ c … zₘ c.

**Why the two x reports must coincide.** Suppose they do not. The minimum counts of a, b, c, d and x are respectively 2m, 2m, 2m − 1, m − 1 and 2, already totalling K. Erase x. Since the four fixed records all use every d, these d events separate m blocks. The records using aa and bb require at least two of each letter in each block. Thus there are exactly two of each. The two other records require two c events in each block except the last, where they require one. Those counts too are exact.

In every block, after the first c and before the second c or the end, the list must contain both ab and ba as subsequences. That takes at least three letters. In each nonfinal block the records with aa and bb also require all four letters before the second c. Hence there is no letter after that c and before d to help with the next block. At most one a or b precedes the first c. For each block i choose zᵢ to be a letter missing before that first c. Try to place the record for z by always taking the earliest possible next mark. This leaves at least as much room as any later choice. In each block before the last, its pair must take the second c. In the last block there is no second c. The record cannot fit. This refutes a separation of the x's.

**Why every one of the 2^m inlets matters.** Remove the inlet for any one choice z. Denote the other letter by a bar. Form block i as

> bar(zᵢ) c zᵢ bar(zᵢ) zᵢ.

Put cd between successive blocks and append xx. The four fixed records fit. The targets can use different x events. Every other binary record agrees with z until its first difference. Its agreeing pairs can use the second c of each preceding block. At the first difference it can take the leading letter and first c of that block. Fit the remaining pairs one each in the three-letter tails and following c's, starting at that same block and ending at block m − 1. The omitted record was the only obstruction. With all inlets present, replace the final xx by cx. Now the omitted record fits too, and the two targets share the x. Every record is shorter than K.

For example take m = 1. Four non-target letters a, a, b, b must accommodate both orders ab and ba after c. With only one c there is room for at most one letter before it, yet two additional inlets require ac and bc. Giving them a second c uses the event which would have allowed two x's.

For any K ≥ 7 put m = floor(K/7). Prefix each of the four fixed records with K − 7m extra copies of d. Under separation the exact count of d increases by that amount. All four records still use every d and need the same numbers of a, b and c in the blocks after the added prefix. Nothing else fits before the added d's except possible x events, which are erased in the argument. Prefix the same d's to the witnesses. Thus at least 2^floor(K/7) auxiliary records can each be indispensable. The other four fixed records need not all be indispensable. The upper and lower bounds establish exponential growth, leaving the best constants open.

### A lower bound on reading the input

A qualification after 2c81bbe. Assume a deterministic exact reader starting with the lengths and random access to each record, paying for every individual mark inspected. Allow repeated records, with no promise that the input list is exhaustive. On the full instance it must inspect each of the m × 2^m binary choices. Otherwise change an unread a to b or b to a. This leaves a duplicate of another record and removes exactly the original restriction. Its omission witness admits separation of the two x events, but the reader would make the very same observations and return the same answer. At m = 1 replace ac with bc. The word bcabaxx suffices. This reads as a lower bound exponential in K, linear in the size of the displayed binary records. It makes no assertion about parallel depth, the cost after preprocessing or a promised list supplied in a special representation.

## How a receiver could do it

There are two quite different finite procedures. Both return the set of possible partners in A for any specified delivered report on B. They also include a distinct possibility of **no delivered partner**, if that is possible. A conflict is different from that possibility. Nothing in the procedures requires a question from the receiver. It can update the relation automatically on each arrival.

### Work with the inlets

Give each inlet one counter indicating how many of its reports have been placed. Start all counters at zero. In one step advance any nonempty set of counters by one provided the reports they pass have the same mark. A step represents one contributing event. No step need advance every counter. Stop at the vector of delivered lengths.

Each path to that end describes exactly one placement after suppressing entirely missed events. Conversely every placement yields such a path. Find the fewest steps from the start to each vector and the fewest steps from each vector to the end. The counters can only increase, so these numbers can be calculated in order and then in reverse order. A proposed step can occur in some admissible history exactly if

> distance to its start + 1 + distance from its end ≤ K.

Read all such steps that pass the specified B report. If a step passes an A report, add that local index. Otherwise add the no-partner alternative. Prefix and suffix paths reaching the bound can always be joined at the step since the counter vector says exactly what remains. No assumption about a shortest *actual* history enters. The calculation deliberately includes steps which occur only on longer histories.

This procedure has a number of vectors equal to the product of the inlet lengths each increased by one. At each vector it may need to test many sets of counters. It need not list all paths. For fixed inlet count its size grows polynomially with the lengths. A private group can describe its own steps and counters, allowing an event to pass it by. To compose two groups, advance either group alone or both on an equal mark. An advance must name which local reports are passed. Computing distances only within separate groups and equating their step numbers would reintroduce the missing common sequence.

### Work with possible source words

When the alphabet and K are small it can be convenient to work in the other direction. Keep every word of length K into which each inlet can be placed. Padding with missed events makes this exact. For each word an inlet can update its earliest possible endpoint upon receiving another mark. Advance just to the next occurrence of that mark after the previous endpoint, beginning before the word. If none exists this inlet excludes the word. The earliest placement always leaves the largest remainder. To keep the possible placements of a particular reading too, retain the local reports or the information below.

Take any position t in a surviving word and an inlet with n reports. Let f be the greatest length of its initial portion that fits strictly before t. Let g be the greatest length of its ending portion fitting strictly after t. These numbers follow by scanning forwards and backwards, respectively.

* Report j on this inlet can be at t exactly if its mark agrees there and n − g ≤ j ≤ f + 1, with j between 1 and n. The reports on either side fit independently.
* The inlet can have no report there exactly if f + g ≥ n. In that case just split the reports into a fitting beginning and ending.
* Otherwise f + g = n − 1 because at least one placement exists. The inlet must use t and must use report f + 1 there.

Try every slot of B's specified report across the surviving words. Collect all possible indices on A and also the no-partner value whenever possible. The other inlets have already passed the word test. There is no further restriction on which ones can use a slot. This proves the result for any number of inlets. With bounded K and alphabet, each further inlet can test the same finite collection of words separately. A cost exponential in the number of inlets is therefore **not** implied by the example requiring many individually necessary records. Increasing K can be costly here.

### What becomes available?

Conflict means no history fits. One non-null index with no other alternative gives a particular link. Several indices and no null value mean the B event **must** have been reported on A, although the particular report remains unsettled. If every possible private value at those indices gives the same act, the act can be determined while the link remains open. The no-partner value means absence among the readings already delivered. Further deliveries can supply what is missing.

Every compatible extension restricts to a placement of the old reports. Consequently an already forced link survives any compatible continuation under the same cap, even if reports can still arrive. Further contacts can also remove the last possible history. A conclusion obtained only by assuming the cap will stay fixed does not cover a later change in that assumption.

### What must be passed on?

In the selection family, suppose the r private values at A are arbitrary, independent and taken from a set of v possibilities. A must leave one message before C is known. No other copy or later access to those values exists. A later act has to reproduce the selected value exactly. Then at least v^r messages are needed. Any two different lists disagree at a rank that a further C can select with exactly the same marks in both histories. Sending the ordered values suffices under the fixed A and B marks. This is the [earlier addressing argument](acting-together.md#how-much-of-an-early-record-must-cross) with the address made available by order.

If the values stay accessible, a reference to one of r entries is sufficient after the selection. If all r different references must work on arbitrary values, fewer than r possible references cannot suffice without another path. The two requirements are different. A reference can remain useful even after the precise reason why that entry was selected has vanished. Its usefulness depends on actual access to the entry.
