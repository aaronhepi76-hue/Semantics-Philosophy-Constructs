# Would it follow if there were one more place?

29 December 2026 · [Question and decision](../agenda/another-place.md) · [The earlier correction](../reports/later-contacts/README.md#what-changed-when-we-let-the-acts-use-the-new-names)

A movement took P to Q. An utterance says that the same movement takes W to X. P and Q are different places. W and X name different places. Does X mean Q?

If there are just two places, even these rows do not settle it. The places could exchange. In that case W could be Q and X could be P. Add the report Q → Q. Now W must be P and X must be Q. Add room for a third place R, keeping those three rows unchanged. W could be R, with X at P. The movements R → P → Q → Q would fit.

This is also a correction to the two-arrow shorthand in the [question](../agenda/another-place.md). Without a further condition the two arrows by themselves **never** forced the unexchanged match in that example. We need to identify what the inventory contributed before we remove it.

## When every position already has a name

Let two parts each name all n positions exactly once. Their possible matches form a nonempty set R of bijections. Another history gives S. Assume we are free to consider any two such sets. The act is directed **from an old name to an old place**. If only one destination remains the act goes there. Otherwise it stays open.

A point requires an entry in one part to refer to the same position as an entry in a different part. Allow only tests compatible with **both** histories. A blank part supplies n distinct local names that can be placed in any order. It reports no facts about movement. It need not know anything about the two earlier histories.

Without the blank part even all compatible point tests together can miss a difference, as the [leaf example](after-the-sources-close.md#if-only-compatible-points-can-arrive) shows. With just one blank part, **any two different sets of matches can be distinguished using at most n − 1 points together**. This is sharp for n ≥ 3 even if more independent blank parts are allowed. With two places no points are needed, and with one there are no two different nonempty sets.

### Why one blank suffices

Choose a match p present in R but absent in S, interchanging the histories if necessary. Fix as many pairs from p as possible while leaving at least one match q in S. Suppose m names remain unpointed. We must have m ≥ 2, since the last place would otherwise be forced. At each such name every surviving S match differs from p. An agreement would have allowed us to fix one more pair.

Pick one unpointed name w. Of the m remaining places, reserve the two that p and q give to w. Point w and each of the other m − 2 remaining places to **distinct** entries of the blank part. Both p and q still extend to placements of the blank. Now w can only go to one of the two reserved places. In S only q's place is possible. In R p's place remains possible. The directions therefore differ, even if R is open.

We used n − m direct points and m − 1 points to the blank. The comparisons depend on the records under examination. There is no claim that the recipient can choose the distinguishing test, or that all tests can be made in a single run.

### Why fewer can fail

Take S to be all permutations without a fixed point and R to be those same permutations together with identity. A distinguishing test must retain identity and at least one fixed-point-free permutation. If identity is removed, the histories become identical.

Group the entries connected by the points. A group cannot contain two entries from one part. Nor can it contain both an old name and an old place. Identity and a fixed-point-free permutation could not both obey such a demand. With k points, there are at most k groups of size at least two. Write A for the old names touched and B for the old places touched. Then |A| + |B| ≤ k.

Suppose k ≤ n − 2. Every fixed-point-free permutation sending all of A outside B extends to the blank parts. Give the groups containing an old entry their prescribed positions. These are distinct. Give the other connected groups different unused positions. There is room because there are at most k groups. Complete each blank list separately.

For any requested old name at least two destinations are possible even under the extra restriction on A. If either A or B is empty, any nonfixed destination extends to a cycle through all entries. Otherwise reserve any nonfixed destination for the requested name, outside B if it lies in A. There are at least two choices since at least |A| + 2 places lie outside B. Place the remaining members of A one at a time outside B, avoiding used places and their own positions. The same count leaves room at each step. At least two names remain unassigned, since |B| ≥ 1. Complete by any bijection on the remainder and remove each fixed point by exchanging its image with another remaining image. Such an exchange removes the fixed point and creates none. This proves that every act is open under both histories.

The lower example concerns arbitrary possible match sets. It does not require, or establish, that this particular pair was generated by two partial tables of a single operation. The [two-table result](after-the-sources-close.md#a-much-smaller-bound-for-two-incomplete-records) has different premises.

## When the lists need not be complete

Now each part can name just some positions. Local names in a part remain distinct. Allow arbitrarily many finite positions. An operation is a deterministic function shared across parts. An observed row gives its result on a specified tuple of named entries. No other requirements such as reversibility or one-to-one output are assumed. The same name within a part is persistent across its rows. A constant can be treated as a function with no arguments. Include any cross-part points given to the recipient.

An old direction is definite at a particular place only if every possible arrangement places the name there. There may be just one possible **familiar** place and also the possibility of an unrepresented one. The direction must remain open in that case. In the following we also distinguish “known to be outside the familiar list” where relevant.

There is a direct procedure for any finite record. It is the ordinary rule for closing equalities under functions, often called *congruence closure*.

1. Start with each local entry separate. Join entries already equated by points.
2. If two rows use the same operation on arguments that are now equal in their respective positions, join the results. Repeat until nothing changes. Constants have equal argument lists automatically.
3. If two distinct entries of any one part have been joined, the reports conflict. Otherwise the groups give **exactly** the equalities forced by the reports.

Every join follows by equality or by the assumed determinism. For the converse give each remaining group a different position. The rows are now single-valued. Complete missing rows arbitrarily, adding a position if necessary for an empty universe. This is a possible arrangement. It keeps every two different groups separate at once. This proof also gives a separation test. Tentatively join any two entries and repeat. They must be different exactly when the proposed join produces a conflict, provided the original reports were consistent.

There are some immediate consequences.

* Without points or constants, locally consistent reports of positive-arity operations can always be placed on disjoint sets. No cross-part equality follows. Yet separation can follow. P → P rules out W = P if W → X and W and X are distinct.
* Given W = P, the rows P → Q and W → X force X = Q, whatever the number of unreported positions. That derived connection is new. The common input and the shared operation were granted. Giving the same role to two independently ungrounded operations would make the reasoning unsound about their subjects.
* With extra blank names, compress every path of points that links old entries into ordinary equalities among the old entries. The distinctness of blank entries may impose additional inequalities. If compatible, they cannot force a further positive identification under these premises. The same construction by separate groups already honours them. But they **can** be used to rule out every member of a familiar list. A recipient able to report known absence may expose that difference.

The argument is for positive deterministic rows. A requirement that something was caused by **one of a particular group** of actions is a further restriction. That will matter below.

## How much spare room matters?

Take exactly two old lists of n entries each, in a world of n + s positions, with one freely placed blank list of n entries available for pointing. Consider acts from an old name to an old place. For s ≥ n the two old lists have room to remain completely separate whenever the forced equalities permit it. After closing the old equalities as above, at most 2n classes need positions. Any compatible extra inequalities from the one blank are respected by assigning these classes distinct positions. Unattached blank entries can use positions not already used within their own list. Consequently the blank adds no further **forced destination** beyond the equalities obtained by compressing the paths of points. Known absence, if reported separately, still requires care.

For **every** s from 1 through n − 1 there are histories where a blank can force an additional old direction. One shared movement suffices. Here is a construction.

Write m = n − s. Make m places fixed in each history. Of those, m − 1 are common. The last is P in the first history and Q in the second. For s ≥ 2 let the remaining s places form a cycle. For s = 1 let the last remaining place go to a fixed place. In the word list, make m + 1 names fixed and let every other name go to a fixed name.

Only fixed names can meet fixed places, and these are the only possible coincidences. A cycle of length at least two cannot meet a trajectory that reaches a fixed point. For s = 1 all names are fixed. At least m positions have to be shared since there are 2n entries altogether and n + s positions. Every fixed place must therefore take a different fixed name. Every such assignment works, by identifying just the chosen pairs and taking the union of the two movements.

Every old point compatible with both histories uses one of the common fixed places. If k such places have been assigned, m + 1 − k fixed names remain for m − k fixed places. Every unassigned fixed name could be placed or left outside. Nonfixed names are known to be outside in both. The ordinary old acts therefore agree under all shared legal tests.

Point to all m − 1 common places, leaving two fixed names W and X. Point X and P to distinct entries of the blank. In the first history W must go to P. In the second it could go to Q or remain outside. This new test is compatible with both histories. At s = n − 1 only two points are needed.

This boundary concerns a single freely placed blank, the stated acts, and the given finite records. More cross-linked parts under a finite limit can themselves demand more positions. No statement that every enlargement of a sense must help follows.

## Which provision should we examine next?

With unrestricted space, reporting that only one **known** place survives does not establish where a name belongs. What could exclude an unseen alternative? One possibility is a physical restriction on the causes of a change during an activity. It can apply to a few entries even when there is no complete list of things in the world. [Can a change do it?](which-switch-could-have-moved.md)
