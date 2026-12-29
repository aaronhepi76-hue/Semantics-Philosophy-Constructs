# A narrower question about recovery

28 December 2026 · After the first continuation, before computing the counts

The first test has already run. In the last-three version we saw the permitted ages after C,C,A,B,A become empty, 6, 4, empty and 5. A use that stopped when its age disappeared could resume. An altered operand came back changed. The all-history version never recovered. C has the same timing in both hidden pasts. These results were known when we added this comparison.

We already have two working implementations of the three-example rule, one retaining three sets, the other counting consecutive appearances of the ages in the latest set. On the previous 15 possible age pairs the earlier omission study counted 3,375 ordered triples. It concerned freely chosen deletions. A fixed oldest-first expiry changes the demand.

## Ask what must be distinguished **after** at least three examples

Hold the return duration fixed. An ordinary cycle is permitted before any further example. Apply the last-three rule. Keep the original operands, their observed age and the use's class fixed separately. New examples can be any of the 15 reachable pairs, including repetitions. Neither their order nor the current clock will be available outside the state we count.

1. If the only demand is whether five still serves this use, I predict exactly four distinguishable states. Retain how many of the latest consecutive examples contain five, capped at three. Two different lengths can be separated by enough examples containing five to bring the larger to three. A current use separates three from two. I expect just three states if a further example is required before the first demand. With an all-history rule, only continued presence versus absence matters to this use.
2. If every age might be used, store such a count only for each member of the latest pair. At most 15 × 9 such states are possible. I expect fewer because not all consecutive counts can coexist when an age occurs in only one allowable pair. Count the reachable states. Any pair of distinct records must give different admissions now or after at most two repetitions of some allowable pair. Test against direct intersections and compare with the distinctions of freely specified omissions.
3. Determine whether it is enough to remember just the **current** common ages to continue under the new rule. Find two reachable triples with the same current intersection but a different result under the same continuation. If there is no such pair, a claim that this demand requires extra distinctions fails. A witness with the same current ages and the same last example would be stronger.
4. Check the earlier forecast for assignments directly using the measured pulse contacts, including equal assignments, and compare separately addressed deposits with their count. If a stored ordering bit suffices only because another trace supplies the assignment, the sufficiency test is defective.

Where possible, give the actual continuation separating states. A mismatch with the direct rule, inaccessible pairs needed to distinguish states, or a smaller working representation for the same demands would contradict the corresponding prediction. These are claims about distinctions within a supplied operation. There is no universal memory requirement or objective to minimise Ada here.
