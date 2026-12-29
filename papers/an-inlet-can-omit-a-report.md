# When the inlet that never saw it can lose reports

29 December 2026 · [Base result and grants](without-a-complete-inlet.md)

In the smallest family the contribution of the third inlet C is fragile. Let it lose one of the two c reports. The remaining c could be the earlier one or the later one. It can now lie in the indicated gap while B's a belongs to any one of the r gaps. For a different selection before that gap let the reported c be the second, and put the first before the selected a. Reverse these roles for a selection after the gap. A missing b also loses the selection because that b could lie on either side of the two c's.

This is a different restriction from allowing another possible event. The latter prevents a forced pairing altogether when there is already room for the same records in fewer events. Here we keep the upper bound fixed and consider further marks missed by C.

## A construction with any finite tolerance

Use r ≥ 2 possible values on A and tolerate the deletion of any q ≥ 0 reports from C. Put u = q + 1. In the earlier family replace each b and each c wherever it occurs by u copies of itself. Leave the a's unchanged.

* A has r copies of a with u copies of b in every intervening gap.
* B has u copies of c, then one a, then u more copies of c.
* To force rank j, C has (j − 1)u copies of b, then 2u copies of c, then (r − j)u copies of b.
* The cap is K = r + (r + 1)u.

A and B still account for all events by their separate counts. In particular, all the c events are known to B. At least one c before B's a and at least one after it must be in the delivered portion of C, since at most q of its stated reports have been removed. So all of C's remaining initial b's precede the selected a and all of its final b's follow it. At least (j − 1)u − q occur before and at least (r − j)u − q after. The b count before A's selected a must be a multiple of u and so must the count after it. The only possibility is rank j. Place the 2u c events around the jth a to witness every deletion pattern.

## A matching lower bound when the other marks are disjoint

Keep A and B fixed with r and one occurrences of a respectively. All their other marks belong to disjoint alphabets. C is blind to a. Require a C for each rank that still forces that rank after deletion of any set of at most q reports of C. Allow arbitrary other alphabets, repetitions and record lengths consistent with the grants. The cap just given is the least possible under these conditions.

First consider any consecutive occurrences of a on A. Select the earlier one. Suppose there were at most q intervening reports on A. Delete from C exactly its reports of the events giving those intervening reports. B registered none of those events by disjointness. Move those events, in A order, to just before the selected a. Move the earlier of A's two a reports to an extra a event at the beginning of this moved group, using the previous event of A's later a for that purpose. This event had no other reported use. Now A's later a uses the very event of B's a. The same A, B and remaining C still fit the same number of events, contradicting the promised selection. Thus every gap on A requires at least u reports.

Next select the last a. If B had at most q reports before its a, delete C's reports of just those events. None was used by A. Move them in order to the very beginning and let B use the first a instead. B's subsequent reports still follow it. This contradicts the required selection. The reverse argument using the first selection forces at least u reports after B's a. Since the outside marks of A and B are disjoint their counts add. There must be at least r + (r − 1)u + 2u events, as claimed.

This is a bound for protecting the correspondence when C can suffer the specified omissions. It makes no assertion that an automatic device should prefer histories with fewer omissions. It does not allow the reported portion of A or B to disappear.

## Sharing another kind can reduce the requirement

The disjointness restriction in that lower bound is consequential. I considered extending the bound to arbitrary overlaps. The following counterexample works for every q ≥ 1. It trades a further shared kind x for fewer events. Subscripts in the argument locate occurrences for us. No inlet receives them.

Put u = q + 1 as before, take r = 2n, and use the four marks a,b,x,y. Write powers for repeated marks. Supply

> A = x (a b^u a x)^n
>
> B = y^u x y^u a y^u x y^u
>
> K = 2n + nu + n + 1 + 4u.

A sees one a immediately on each side of each block of u b's. Suppress the a's for the moment, leaving

> x₀ b^u x₁ b^u x₂ … b^u xₙ.

To select the a immediately **after** block i, use that last string for C with just one substitution. Replace xᵢ₋₁ b^u xᵢ by

> y^u xᵢ₋₁ b^u y^(2u) xᵢ y^u.

There is a witness. Use the full A, inserting the first and last groups of y's as shown and dividing the central group equally about the chosen a. B can take those y's, the two displayed x events and that a. Every allowed deletion from C is possible with the same events.

A's required counts and B's count of y already exhaust K. In particular all x events come from A, all y events from B and all b events occur in A's ordered blocks. Consider the delivered b reports of C from the first i blocks. Each still precedes at least 3u − q = 2u + 1 reports of y. Only 2u y events follow B's a, so all these b's precede it. Each delivered b of the remaining blocks follows at least 4u − q = 3u + 1 reports of y. Only 3u y events precede B's right x, so all these later b's follow that x.

It follows that the number of b events before B's a and the number before its right x are each between iu − q and iu + q. For the lower bound use the number of delivered b's in the first i blocks. For the upper bound subtract the delivered later b's from the fixed total. Both counts must be multiples of u by A's order, since B uses one of A's a events and one of its x events. The only such number in that interval is iu. The right x must be xᵢ. Of the a events following exactly iu b's, the one before xᵢ is the required one.

Both A and B read the same in reverse. Reverse the construction for block n + 1 − i to select the a immediately **before** block i. Reversing also preserves the deletion condition. Thus every a can be selected while C never receives any a, and each C has the same counts before deletions.

The saving relative to the disjoint bound is (n − 3)u − n − 1. At n = 8 and one permitted deletion the shared construction uses 49 events, against the sharp bound of 50 with disjoint surrounding marks. The saving is positive for every larger q at n = 8. This establishes a failure of the extension. It does not determine the least possible cap for arbitrary overlaps.

**Arithmetic correction after 3e5c1a5.** I had printed 66 and 67 in this example. The counts at n = 8 and u = 2 are 16 for a, 16 for b, 9 for x, 8 for y. They add to 49. In the disjoint case the bound is 16 + 17 × 2 = 50. Using 66 for the shared construction would leave room to split the very event whose identity was at issue. The one-event difference survives. The intended test is at 49 with 50 as a control.
