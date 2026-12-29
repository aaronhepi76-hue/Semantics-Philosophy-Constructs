# What can a further incomplete sense distinguish?

29 December 2026 · [The question](../agenda/private-kinds.md) · [Seven and eight events](private-kinds.md) · [Independent placements](without-a-dictionary.md)

The conditions are those of [the selection problem](private-kinds.md#exactly-what-is-given). This paper concerns the information available in principle. A mechanism that stores less can still produce the same answer on particular inputs.

## Represent just what repeats

Write 0 for the first mark on an inlet, 1 for the next different mark and so on. Thus dog, leaf, dog and high, low, high both have pattern 010. This means the first and last reports on **each** inlet agree in kind while the middle one differs. The two zeros on different inlets need have nothing in common.

A possible source itself has a pattern T. A local pattern P fits T when some increasing subsequence has **exactly** P's pattern of repetitions. The subsequence 20 has pattern 01. Equalities and inequalities both matter. Independent local renaming makes this test necessary and sufficient. For a finite event cap K use all patterns of length K. Entirely missed events can pad shorter sources. This convention does not require the source to have used up its allowance.

Fix a report of B and ask about its partner at A. At each possible T separately:

1. Each inlet must fit. Collect all positions the B report can occupy in T over its possible placements.
2. At a position where that B report can occur, collect every A report that could occupy that position and include absence if any placement of A misses it.
3. Take the union over those positions and then over all possible T. The empty set indicates conflict. An outcome of absence concerns reports already delivered, so it can change as further reports arrive.

This is a specialization of the [earlier result](without-a-dictionary.md#the-exact-effect-of-adding-a-presentation). At fixed T every choice of one placement per inlet is admissible. A further independent inlet can rule out a whole T. It cannot choose among those placements in T. In particular a forced pair requires each of the two specified reports to occupy one and the same unique position **within each surviving T**. Otherwise hold one placement fixed and vary the other. No claim that positions across different possible T have the same number is required.

A spare event still splits a forced pair. In any explanation using fewer than K events, duplicate the event in question and transfer one report to it. This preserves local repetition. Conversely, fitting exactly at the limit need not settle any particular pair.

## A test for what no independent witness can settle

Suppose some T supports the desired coincidence at position t. Remove **every** event of the kind at t and name the remaining pattern X. The result is incomplete. Call V a rival if A and B can be placed in it with any other partner or no partner at all. It may even be T itself with a different placement.

> Some new record can force the specified link while in its actual witness missing the entire kind if and only if some such X fits no rival.

Any truthful record with that omission fits X. If X fits a rival, so will the shorter record. Conversely if X fits no rival, use X itself at the new inlet. It was obtained in a possible witnessing history, and no rival can accommodate it. Nothing about which kind it missed need be given to the recipient.

This argument also covers any number of further independent inlets that **all** miss the kind in a **single** witnessing history. If their combination forces the link, that one X can do so too. Restrictions on the new inlet's length, contents or access beyond the stated omissions can break the substitution. In particular we cannot amalgamate evidence drawn from different actual witnesses by this argument.

For opposite selections with fixed A and B and actual omissions at C, consider each possible target rank in turn. Collect every subpattern of such an X absent from all rivals of that rank. Keep just the sorted counts of the distinct marks in each successful subpattern. A common count list across all ranks is necessary and sufficient to realise them by reordering one fixed multiset at C. Independent names can be assigned to match counts. This statement allows **different underlying correspondences in different histories**.

To keep the actual settings fixed too, use the witnessing positions. Name the event kinds in order of first appearance while reading the chosen events of A followed by B. Keep this entire joint pattern of A and B. For each such named kind keep its count at C, including zero, and append the sorted positive counts of kinds C alone encountered. Equal descriptions permit the same actual correspondences. First match the named kinds, then the remaining kinds with equal counts. The converse follows by reading off those names and counts from any common actual conventions with A and B fixed and C reordered. The receiver still considers **all** physically permitted alternatives to each record separately. This is a way for the examiner to compare two settings, not prior knowledge for the receiver.

## When the same arrangement of marks is a permanent obstruction

If the local A pattern has a placement of B that sends B's designated report elsewhere, B may always copy that placement inside the actual placement of A. No further independent inlet can force the desired A contact while preserving consistency. For the earlier common-name example, both local patterns are 010. B can simply copy A. A third sense can give any number of reports without overcoming that particular obstruction.

A more general test works whether or not anyone is blind to the kind. Take a positive K and let D(T) be the set of distinct patterns obtained by deleting exactly one position from T and renaming in local order. Every shorter possible inlet fits T exactly when it fits at least one of these patterns. A new inlet may report up to K − 1 times.

If every source supporting a particular outcome has its D contained in the D of some rival, **no number of independent incomplete inlets** can ever force that outcome with consistency. Each group of further records that fits a supporting source then fits a rival too. Otherwise choose a supporting T for which this fails, and supply the members of its D on separate inlets. At most K are needed. Any V fitting every one must have D(V) containing D(T), since all the probes have length K − 1. No rival remains.

This is a possibility under a rich supply of possible further inlets. Their joint complementary coverage is a large grant. One must not assume any actual system will have it.

## Exactly what has to survive for later reports

Fix A, B, the old operation and the indices about which the output is required. Old records are closed. New inlets may arrive one at a time, each independently placed in the same part of history. Each gives a pattern of length less than K. The recipient must give the exact possible partners including absence, or conflict, at any such cut. An incompatible test is allowed, and there is no other access to the past.

For each possible outcome j collect the sets D(T) from the old sources supporting j. Keep only sets maximal under inclusion, separately for each j. With no supporting sources keep an empty family.

* A new inlet with pattern P removes a set if no member contains P as a pattern. A removed set could not have supported that outcome. A subset discarded earlier could never outlast a superset. Nonempty families tell us the remaining outcomes.
* Suppose the maximal sets differ for j between two histories. On one side there is a set contained in none on the other side. Otherwise by inclusion in both directions and maximality the families would be identical. Give all members of that set on separate inlets. The first history permits j, the other does not. This includes the possibility that the other history gives a conflict.
* Thus these families, up to any recoding, specify exactly the distinctions the transfer needs for this service. A mechanism could retain the entire past or an equally discriminating summary. The result does not require a particular internal representation.

With at most **one** new inlet only the union of the sets in each family matters. A differing member itself distinguishes the unions. More generally, for h further inlets keep the sets of at most h members that occur **together** in some D for j. These distinguish exactly the same cases as the h-inlet service. To answer a list of shorter probes, select one member containing each probe and test whether these members can occur together. Conversely any differing set of at most h members is itself a separating list. Include the empty set for a present possible outcome. For h ≥ K this reduces to the unrestricted case.

## A difference only two further inlets can expose

Let K = 4. On A two marks agree. On B there are two different marks. The subject is the second. An earlier C is either 010 or 011. All digits stand for local equality patterns.

Under either earlier record, after **any one** further incomplete record, B's second report could meet A's first or its second, or have no partner. To see this, the three source patterns below all fit both earlier alternatives. Taken together their subsequences have every length-three pattern 000, 001, 010, 011 and 012.

| Source | Positions on A | Where B's second can go, for first / second / neither |
| --- | --- | --- |
| 0100 | 3, 4 | 3 / 4 / 2 |
| 0101 | 2, 4 | 2 / 4 / 3 |
| 0121 | 2, 4 | 2 / 4 / 3 |

But suppose **two** further inlets give 001 and 012. Both earlier histories are still possible. They now differ in the link available.

Three different kinds are required, and also a repeated kind. So exactly one pair repeats, and its second occurrence is before position four since 001 must fit.

* With C = 010 the pair must span a different kind, so it is at 1 and 3. The pattern is 0102. B's second report cannot meet A's first, because there is no earlier position. It can meet the second or lack a partner.
* With C = 011 the pair must have a different kind before it. It is at 2 and 3. The pattern is 0112. All three outcomes remain possible.

With K = 3 the only substantive incomplete probes are an equal pair and an unequal pair. If either is already required by an older inlet, its combination with the other imposes exactly what adding the other alone imposes. The common result is the intersection of the two individual outcome sets. If neither is required, all old records have at most one report. A mixed source with a repeat allows every old link outcome for the two designated reports. The same intersection rule applies. Smaller K cannot give two substantive tests. Thus four is the least K for this difference.

The example survives a requirement that all later records be trustworthy. The full necessity argument above uses permission to expose conflict. It makes no assertion of necessity when the old inlets themselves can continue reporting. Repeated use of a name within one such inlet constrains its earlier placement. Treating the extension as an independent new inlet can lose that relation.

## What bounds the size of this calculation?

It is possible to do better than examining all patterns of length K when even one inlet has missed few reports. Suppose its delivered record has length K − g and contains q different local marks. Ignore what other inlets called them. Fix names for these q marks just as labels in the calculation.

1. Insert g places anywhere in that record. For each such place choose one of the old kinds or one of at most g new kinds. Keep the resulting patterns up to renaming. There are at most choose(K,g) × (q + g)^g attempts. This includes every possible source by taking the places outside any actual embedding. The empty insertion has one assignment.
2. For each such source with m kinds, at most q + g, fit every other inlet **independently**. With l observed kinds an inlet has at most m × (m − 1) × … × (m − l + 1) possible translations and no fit if l > m. For a particular translation its repetitions reduce to ordinary marks. Taking the earliest possible next mark in sequence tests existence, since taking it later could never add room.
3. For one pair of reports, keep possible positions and absence at each source as above. To check whether one specified report can use a position, match the prefix strictly before it and the suffix strictly after it. To check absence, skip the position and try the whole record. This also handles an inlet that provided the initial pattern. **Reconsider its placements** in the source. The gap choices that generated a source need not be the only placements. Collect the results from every fitting translation. Combine across inlets only at fixed source.

With g and q bounded, this calculation for a given comparison is polynomial in K, and linear in the number of inlets for the independent checks at each source. The output for every pair can itself grow quadratically in the number of inlets. For the arbitrary-r family in [the selection paper](private-kinds.md#any-number-of-candidates-with-fixed-settings), A has g = 2 and q = 4. The bound therefore applies for every r. The full family of patterns without a near-complete view can be very large. This is a sufficient condition for tractability, with no claim of a necessary one.

With repeated arrivals, a later list may be a better starting point than the earlier one. Changing this computational starting point does not authorise discarding alternative placements or treating the starting inlet as a supplied clock.
