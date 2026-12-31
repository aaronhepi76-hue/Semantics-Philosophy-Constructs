# An alternative with a single directed axis

31 December 2026 · Proposed general argument before trials. [Question and scope](scope.md) · [Individual step calculation](../../papers/one-number.md)

A distinction between north and south, leaving both horizontal directions indistinguishable, may suffice for the exact mixed use of two identical marks. Neither a horizontal orientation nor consistent quarter-turn signs are supplied. Treat this as a separate grant. Use the vertical change along a step, in its early-to-late order, as one of three supplied kinds −1, 0 or 1. Reports from a point to its incident contacts may be identical. Keep the actual geometry and any coordinate labels out of the receiver.

## The two levels to compare

A variable step is one which some complete movement uses and some omits. Assume for the moment that both marks are variable and no mixed movement is possible. A complete movement uses both and another uses neither. The marked sources are distinct. The marked destinations are distinct too.

Keep all individually possible steps and remove the two marks temporarily. **No remaining path joins the endpoints of either mark.** Otherwise that path, chosen simple, and the one mark form an even cycle containing exactly one mark. Put strictly positive weights on all individually possible steps by averaging all complete movements. Their sum at a point is one. The two marked weights are equal by the assumption. Change the weights alternately by a sufficiently small positive and negative rational amount around the cycle. Every point still has sum one and no step has negative weight. But now the two marked weights differ. By scaling and decomposing into complete movements as in the [class argument](../without-a-start/local.md), some complete movement must treat the marks differently. This is a contradiction.

Take a movement using both and one using neither. The steps which differ form disjoint alternating cycles. Both marks must occur in the same such cycle, or changing just one cycle would produce a mixed movement. Along this cycle the two marks have the same alternating parity. Thus deleting them leaves paths from the earlier endpoint of each mark to the later endpoint of the **other** mark. These paths are in separate components by the previous paragraph.

## Why the sources cannot have equal records

Write \(u_1v_1,u_2v_2\) for the two marks, earlier end first. Start every point with the time role and whether it is an endpoint of a mark, with the vertical change of that mark if so. Allow only the unmarked possible steps to transmit for this comparison. At each round retain the previous record with the multiset of pairs (vertical change, neighbouring record). Each vertex can correct the sign of a change using its own time role.

Suppose the two source records agreed through 2K rounds. Choose a simple path in the first component from \(u_1\) to \(v_2\). A path of length at most \(2K-1\) suffices. By equality of nested records, follow the same sequence of signed vertical changes from \(u_2\), ending at a marked destination. This is a walk and need not be simple. It must end at \(v_1\), the only marked destination in the second component.

Use x and y coordinates in the proof alone. The vertical changes along the marks are equal. The walks have equal net vertical displacement. Thus
\[
 y(v_1)-y(u_1)=y(v_2)-y(u_2),\qquad
 y(v_2)-y(u_1)=y(v_1)-y(u_2).
\]
Consequently the two sources are at the same height. At **every** corresponding time on the two walks the heights agree. The two current points have the same time role and lie in disjoint components. Since every point of that role has the same spatial parity, their horizontal separation is at least two. It cannot reverse sign in one simultaneous unit step without becoming zero. The walks keep their left-to-right order. The two marks themselves must also preserve this order, for exactly the same reason. But the walks end at one another's marked destinations. This contradicts preservation of the order.

The receiver never sees this left-to-right order. Its inability to be reversed is the reason that **some local records have to differ**.

## How to act on the result

First compute all the individual permissions. A possible step is compulsory precisely when its earlier end has no other possible step. All other possible steps are variable. The following cases can be distinguished by broadcasting the presence or absence of each status among the two marks across the original contacts for a common 2K rounds.

* With no variable mark, exactly one use is possible precisely when one is compulsory and one impossible.
* With just one variable mark the answer is always yes. With two variables that touch at either end the answer is also yes. The common endpoint can count two marks.
* With two variables with disjoint ends, compute the records above. If their source records agree through 2K, the preceding argument forces a mixed movement. If they differ, the difference itself can distinguish the two marks. Assign the two roles by the order of the records in a supplied common alphabet and run the [two omission operations](../../papers/one-number.md#when-the-marks-can-be-told-apart). Since each mark is variable, either omission leaves a legal graph. A mark is used without the other exactly when the ordinary individual operation permits it after omission of the other. Take the disjunction. Reverse the order of the two roles and this disjunction is unchanged.

The original communication links remain available even after a step is excluded from movement. No special coordinating point is needed. Preassigned times, a provision for encoding and comparing reports, and a common time at which a later contact can be affected are required. This construction must still be distinguished from supplying a different label to the two marks before the calculation.

## How much to remember

There is no requirement to build the strings explicitly. Use class numbers common to the connected original film. Begin with fixed small integers for the initial labels. At a refinement let each point form a tuple consisting of its previous number and up to four pairs of signed change and neighbouring number, sorted. Preserve multiplicity. The degree bound is four. Provided the current numbers are in a range of order K, there are \(O(K^5)\) possible tuples. A common schedule runs through **all** these tuples in a supplied order. At each one, flood just the fact that some point currently has that tuple over the original graph for 2K rounds. Keep the old tuples fixed until this sweep ends. Every point can count the positive floods, remembering the rank of its own tuple in the set actually present. Use these ranks for the next update. No more than 2K distinct tuples are present. The initial fixed alphabet can also be included in this bound by a constant factor.

Equal ranks therefore mean exactly equal nested records in the film. The rank is a class, which can have many members. After 2K refinements a final sweep across ranks can find the least and greatest occupied marked-source ranks by the same broadcasts. When these differ, just those at the marked steps suffice for the two distinct roles. Every register and fixed schedule counter needs only \(O(\log(K+1))\) bits. This existence argument gives a long common duration. A checker may deduplicate and rank the full tuples directly, but must identify when it does so. Such a checker would not be the proposed local implementation.

For a second implementation, in each sweep select the least **unranked tuple**, retaining all ties. On every site put its own still unranked tuple or a distinguished larger dummy value. Pass the minimum seen so far to every neighbour on the original graph on each of 2K rounds. The minimum over that component has then arrived everywhere. Give all its owners that sweep's number. Run 2K such sweeps whether or not any real tuple remains. Equal tuples never get different ranks. The procedure changes the schedule, not the refinement partition or order. A minimum broadcast and a maximum broadcast also give the two marked-source ranks. Use this version for literal comparisons. An initial supply of an order on the **alphabet of data** is different from an initial order on the **places**.

## A strictly binary comparison of supplied step kinds

The proof uses the equality of changes of **a coordinate**, not the name of any axial direction. For a unit axial step, the change in \(x+y\) is always +1 or −1. Supply only that single bit in early-to-late order. The sensor groups two neighbouring headings together and the other two together. It does not give either coordinate or even the horizontal/vertical label. There is still a fixed alignment across places.

Apply the proof with height \(x+y\) in place of y. At equal heights, different points have different integer x coordinates. Two simultaneous steps with the same change in height both change x by either 0 or 1 for a positive change, or by 0 or −1 for a negative change. Their x separation changes by at most one. Hence the walkers still cannot exchange order without meeting, and neither can the two marked steps. All conclusions about individual status, unequal reports and the omission tests carry over. This binary partition and the three-way vertical partition are different grants. The first need not be a function of the second.

This suggests a tighter comparison. One bit partitioning the four directions into two **opposite** pairs is just horizontal versus vertical, retained even in the proposed failure. One bit distinguishing two **adjacent** pairs suffices. The number of kinds is the same. The relations they preserve are different. This is a conjecture about aligned contact kinds. A single common convention is a provision in both cases.
