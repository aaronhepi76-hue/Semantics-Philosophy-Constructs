# When the examiner can also see the current table

[Follow-up when the table is supplied only at the end](late-table.md)

30 December 2026 · [Question and scope](scope.md) · [Without the table](omissions.md)

For each possible end table, how many **additional** summary values could be needed? The examiner knows k and m. No pulse or table in an earlier cycle is supplied after the summary was made. Initially take the encoding question at the final boundary, allowing full access to the history while preparing this encoding. Distinguish updating with a current table always available from receiving a table only upon the final query.

## What is already present?

For a recipient i, the boundary count rᵢ comes from the table. The number sᵢ of successful activities is QᵢS−1/m−k. There is one forced Si increase per cycle, and one per successful activity at i. Thus the total number nᵢ of actual receipts is rᵢ+sᵢ. Other gains due to successful activities are sᵢ(m−1) at iC. These relations follow from the [complete cycle](../../papers/what-the-recipients-retain.md#sufficiency-with-continued-use).

Subtract the supplied preparation, fixed changes and the changes due to these successes. What remains on the pairs of the recipients together with C is a table G. Each receipt subset U≠∅ has contributed 1/|U| on every pair of C and U and zero elsewhere. Empty receipt contributes zero. Write this contribution as E(U). Thus G is the sum of these E over the history. Its recipient row totals are nᵢ. Last pulses are the prescribed SC at the end of a nonempty run. At fixed k, equality of G and r is equivalent to equality of full final states. Crucially, G can restrict what combinations of individual receipt positions are simultaneously possible.

## Queries limited to actual receipts

Since r is available, at each site we need only the list of q=min(p,r) positions at which the capped floors rise. For a specific r the number of possible lists is at most C(k−r+q,q). Across r this is largest for r=min(p,⌊k/2⌋). Write M for that maximum, C(k,min(p,⌊k/2⌋)). It is 1 if no deletions can be named.

In the worst case **Mᵐ values are necessary and sufficient**. To see necessity, allow everyone to receive on every cycle. At each site independently choose the indicated number of cycles for the count to rise. Give one activity at all other cycles. The same final field is obtained for every combination, since both G and r agree. All named positions are legal, and [the earlier separating queries](omissions.md) apply. An upper bound is obtained by numbering lists conditional on the counts. A common total budget suffices to separate the histories.

Here and below the number of values required means the largest number needed at any one table. Labels may be reused at other tables. With the old and new current tables always available, a conditional label can be decoded before the update, the list updated and the result encoded again at the new table. This establishes an information bound at boundaries. It does not specify how a human or Ada would make these encodings.

## Arbitrary named positions

With just one varying recipient and all other receipts absent, take its fixed totals n and r, p≥1, r≥1. Put q=min(p,r). When w actual receipts remain after the last zero there must be room for n−w earlier receipts before the first of these w. Thus the exact number of additional summary values at this table is

`sum for r≤w≤n of C(k−n+w,w) C(w−r+q−1,q−1).`

The first factor chooses the positions W, skipping the first n−w cycles. The second chooses the positions where the capped floor increases after its first rise, leaving room for r−q uncapped increases later. Realise the n−w early receipts by consuming them immediately, then choose rises on W as in [the construction](omissions.md). All of these histories have the same G and r. Different W or rise lists are separated by the same deletions as before. If r=0 or p=0 a single value suffices.

For p=1 the greatest number at fixed n≥1 is attained at r=1. Summing gives C(k+1,n)−1. The overall maximum for k≥1 is C(k+1,⌊(k+1)/2⌋)−1. The one-position requirement can still cost exponentially many labels even after providing the complete present field.

### The joint restriction

For fixed G and r with several recipients and nonzero p, choose sets Wᵢ of sizes wᵢ≥rᵢ for every positive count. With count zero use only the empty Wᵢ. Retain a tuple of these sets if and only if they can be completed to a simultaneous receipt history giving G. A completion adds exactly nᵢ−wᵢ receipts strictly before the first position of Wᵢ, with no restriction on positions for a zero count. This condition is about possible pasts. Nothing in the current field performs that test.

For each such tuple multiply C(wᵢ−rᵢ+qᵢ−1,qᵢ−1) over the positive counts, using qᵢ=min(p,rᵢ). Sum these products over the retained tuples. This is the exact number of summary values needed at that table. Each completion admits every choice of the rise lists, by choosing successful activities independently. Completions are not counted separately, since differences before the last zero have no effect on any of the queries. With tables always available a conditional label can again be updated via the sets and lists.

For instance let two sites each receive once in two cycles and let each still have count one. Each alone admits two positions. But G already says whether they were together. On either specified table only two position pairs work, instead of four. So raising the one-site fixed-table answer to a power need not be exact for arbitrary named positions.
