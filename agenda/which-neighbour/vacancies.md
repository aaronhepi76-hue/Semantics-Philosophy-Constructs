# What if Ada never had to keep all the links?

31 December 2026 · Deduction before any trials. [Proposed field](field.md) · [Two different uses](scope.md)

Consider all the different ways the later picture could affect the **same** group of receiving places, with the earlier picture held fixed. It is too easy to distinguish films by whether each later place is lit. So fix a collection T of newly lit positions that are present in every film being compared, with the earlier neighbours on both sides lit in each case. How many different simultaneous answers about the possible earlier neighbours of T can be needed? What could an earlier colour make visible?

## A single missing place

Walk through the earlier positions by steps of two round the ring. In one such cycle take a maximal run of l consecutive occupied earlier positions bordered by vacancies. Their later neighbours form a list of l+1 distinct positions, one on each side and one shared by each successive pair. No other run can use any of those places. Every early light has to move, so **exactly one place in that list must remain empty**. Conversely every choice of the empty place works. Match successively from the ends towards the vacancy. This uses every earlier light once. The list and its two ends are our description. The preparation gives no orientation to a site.

If the entire earlier cycle is lit, every corresponding later position must be occupied. Both coverings are possible and no change in that later part is available. Thus in a film in which the earlier picture is fixed, the complete later variation is a product of choices of one hole per incomplete run. There is no need for an additional choice of link per light as an information requirement. It is still open which actual representation the field uses.

## How many uses can change together?

Number the list from 0 to l. A test position is always internal to such a list, unless it belongs to a full cycle. If slot j is in T, the permitted predecessor is on one side for a vacancy before j and the other for a vacancy after j. A slot in T cannot itself be vacant. Delete the slots in T from the later list and count the remaining nonempty stretches. Write this count as g. There is exactly **one response pattern per stretch**. Moving the hole inside a stretch has no effect anywhere in T. Moving it across any tested slot changes the answer there. A list with no tested slot contributes one pattern. The exact total over all runs is the product of g. Fixed full cycles contribute a factor of one.

The same result can be observed with **just two early colours**. Alternate the colours along each incomplete run in the order used for the calculation. At any target slot the two candidate colours then differ. Keep those early colours fixed for all the comparisons. Every different vector of permitted earlier neighbours now produces a different pattern of colours in T. A full cycle can be left in one colour. This argument uses the guaranteed arrival of every target, so differences in which targets are occupied cannot explain the count.

## A sharp upper bound on the whole ring

At least g−1 tested slots are needed to separate g possible stretches. The list itself must have at least \(2g-1\) slots, so at least \(2g-2\) earlier lights are needed in the run. All targets are newly lit and hence occupy positions **different from every earlier light**. Distinct runs have disjoint earlier sets and disjoint later lists. Consequently
\[
 3\sum (g-1)\le n,\qquad \prod g\le 2^{\lfloor n/3\rfloor}.
\]
The first count is spatial and uses the novelty of the target. The second follows from \(g\le2^{g-1}\). No bound on internal circuit size has been used.

Write \(b=\lfloor n/3\rfloor\) and assume n≥7. I expect the exact largest number of simultaneous response patterns, over choices of the fixed earlier picture and eligible T, to be

| Ring length | Most patterns |
| --- | --- |
| 3b | \(2^b\) |
| 3b+1 | \(3\cdot 2^{b-2}\) |
| 3b+2 | \(2^b\) |

For 3b and 3b+2 put b targets three places apart, apart from one gap of five instead of three for 3b+2. Light exactly their earlier neighbours. Each pair of earlier lights can leave the vacancy on the outside on either side of its target and move the other way into that target. The groups cannot interfere. A target's possible later slots are the target and the two positions two steps away. These triples are disjoint since no two targets differ by two or four around the ring. For n=8 the same argument covers the two targets.

For 3b+1 use one gap of four instead of three. Exactly two target triples now share an outer place. They make a single run with four earlier lights and five possible later places. With the two targets held present, the three remaining places give three different patterns, as claimed. The other b−2 triples remain independent.

To exceed this count would require b units in the sum of \(g-1\), each on a different run with \(g=2\). Indeed the first factor with \(g\ge3\) costs at least a factor \(3/4\) in the upper bound since \(g/2^{g-1}\le3/4\). Select a variable target from each of the b runs. Two selected targets cannot be adjacent since each was originally dark with both neighbours bright. They cannot be two apart since they would share an earlier place. They cannot be four apart since an earlier neighbour of each would share a possible later place, putting the two into the same run. Yet b gaps of at least three adding up to 3b+1 require exactly one gap of four. This is impossible.

## What the count says about memory

At a time before use, suppose a deterministic recipient has no more film-dependent input and must still produce the complete response pattern on T. Histories leading to different patterns must leave it in different states. These counts give that many necessary distinguishable states for the corresponding families. They concern everything still available to that recipient, including any remaining pictures, signalling sites or outside storage. With a fixed earlier picture and fixed targets a single choice of stretch for each run also suffices as a mathematical record. The calculation itself does not build that record. Brightness away from T can and must differ in these comparisons.

There are two different restrictions here. Holding A fixed makes the one-vacancy account possible. Wanting every member of T to be newly lit restricts how many independent changes can fit on the ring. The sharp claim does **not** assume that the later neighbours of each target remain identical. The [radius problem](radius.md) investigates identical local readings separately. A stronger joint requirement would need another bound.
