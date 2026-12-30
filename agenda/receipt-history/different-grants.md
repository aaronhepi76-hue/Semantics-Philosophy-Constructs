# When a legal question already tells us part of the past

30 December 2026 · After review of [the proposed checks](checks.md) at 735a648. Add these distinctions before any trials.

## With the opportunities fixed

Suppose two histories give the same intact future and the same future for each single omission **at arbitrary positions**, with the same opportunities throughout the earlier history. They agree for **all** sets of omissions. At each site the intact count r and the set W follow from the intact and single answers. When W is empty no omission can leave a positive count. Otherwise immediately before the first member of W the intact count is zero. It is still zero under omissions. From then on W supplies the entire receipt history and the common opportunities give the rest of the calculation.

Consequently in the fixed-opportunities, [d+2 example](omissions.md#a-separation-at-each-order) a single deletion of the first noncommon receipt already gives a difference for unrestricted positions. Check this as well as the first separation at d on common **actual** receipts. That d+2 length is sharp for the latter. If at least d positions are common and k≤d+1, there is at most one differing position. One history has an extra receipt there. If the intact outputs agree, at some point from the extra receipt on the higher count must have reached zero, since only at zero can that initial one-unit advantage disappear. Removing any common receipts preserves the zero and the later counts agree. This argument compares future pulses after the boundary, not the earlier activity.

## Different meanings of a size at one table

At just one varying site, take histories with receipts and opportunities respectively (110,100), (110,010), (011,001). All give two receipts, one success and final count one, hence identical complete tables when other recipients never receive. The first two disagree on omitting the first receipt, but both agree with the last on all common legal queries. Their exact minimum is two labels.

With two recipients, k=3, r=(1,1), G=2E(AB), each receives on the same two cycles. Allow any positive budget p. In the histories at this one table there are

* **12** records if the legal domains count as information,
* **9** pairs of first-rise positions,
* **7** labels necessary and sufficient if only actual receipt omissions can be requested.

Indeed the off-diagonal entry forces two joint receipts. Their support is 12, 13 or 23. On any one support each site either loses its last count on omitting the earlier receipt or does not. All four bit pairs are possible. Omitting the later receipt always loses the count. Both possible positions of the first rise at each site can be independently realised on each support, so the union gives every pair of positions in {1,2,3}. Within a support the four bit pairs separate. The four on 12 also separate from each of the three on 23 whose pair differs from 11, by omitting the common second position at a single site. Seven labels are therefore required. Give the four on 13 the 12 labels with matching bit pairs. The 23 history with pair 11 can share any of those four labels, since its only overlaps with 12 or 13 are at their later receipt. Retain three further labels for the other 23 histories. This also works for multiple omissions. With count one the loss occurs as soon as any effective receipt is omitted.

A larger number of legal histories alone does not defeat the previous worst-case bound. One must establish the number of labels actually needed, for instance by pairwise separation on common legal requests. Check these cases independently. Test the unrestricted formulas with independent histories from the start rather than drawing just the promised examples.

## Equal groups and subsequent activity

The [Pasch trade](pairings.md) makes G equal regardless of the opportunities. It makes **full states** equal only when the final counts also agree, as they do with one activity per site per cycle. As a negative control keep the two written orders of triples and offer only site 3 a single activity in the first cycle. Site 3 receives on 1 and 4 versus 2 and 3, so its counts will be one and two. Check a common revealing continuation. For the first possible multiset ambiguity at four and five recipients we now have a [proof prediction of six](five.md).
