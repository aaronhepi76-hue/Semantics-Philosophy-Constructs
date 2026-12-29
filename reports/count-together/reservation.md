# When does an eligible partner have to be left out?

29 December 2026 · Further deductions before the test · [Bounds](limits.md)

**Consider a group of earlier readings that between them can go to exactly as many places as there are readings in the group.** Every one of those places is needed. An earlier reading outside that group cannot go to any of them, even if it could reach the place in isolation.

Is this just one reason a possible-looking link can fail? Under finite one-to-one continuation it is the **only** reason. This gives a general explanation of the exclusion, with one or many contacts and any arrangement of possible destinations. It requires a feasible complete assignment, equal finite numbers on the two sides and no further conditions on a combination of links. It does not require a ring.

Finiteness matters. With destinations 0, 1, 2 and so on indefinitely, let each numbered old reading reach its own number or the next one. Add an old reading that reaches only 0. The numbered readings have as many possible destinations as members in the sense of infinite cardinality. Nevertheless all can move up one place and leave 0 for the extra reading.

## Why the converse holds

Take a complete assignment. Consider an eligible link from an earlier reading u to the place currently supplied by another reading v. Begin with v. Include the old suppliers of every place v can reach. Repeat from the readings just included until no more can enter. This is a finite set.

- If it contains u, there is a chain from v to u. Let each reading on the chain take the next one's place. Give u the place originally held by v. We have just made a complete assignment containing the link.
- If it omits u, every place any member can reach is already assigned to another member or itself. The reachable places are exactly as numerous as the members. This group needs v's place and excludes u.

This is a form of the classical matching argument, equivalent to the [cycle test](limits.md). It also gives a precise account of necessity for a **particular** old contribution. At least one candidate for a destination must survive. If every other candidate is excluded by such a group, that one must supply it. Different groups can explain different exclusions. More than one surviving link can give the same sign.

The group need never have a name in the mechanism. The comparison, the use of the assignment and the examiner's reason for ruling out another assignment are distinct. In the existing Circle, enumeration of legal assignments does the work.

## When does repeatedly taking a sole option suffice?

The simple procedure uses a pair as soon as an old site has one remaining destination or a destination has one remaining supplier. Remove those two sites and continue. Such a step is necessary in every complete assignment. On a feasible input, when the procedure can go no further, every remaining site has at least two options.

On rings of at least six places, **up to four lights**, all links then remaining really can be used individually. Suppose some cannot. The preceding argument gives a group occupying exactly its own destinations and excluding some outside link. Each old member needs at least two choices, so the group contains at least two old sites. Each destination outside the group needs at least two suppliers, all from outside. With at most four old sites left this forces two inside and two outside.

Each old site inside can reach both destinations inside. Each outside destination can be reached from both outside old sites. On this ring the only two old sites sharing two destinations are adjacent, and those destinations are those same two sites. Therefore both groups have identical old and new positions. Any proposed link across the groups could simply be exchanged with its reverse, with everyone else staying. This contradicts the exclusion.

## A consequence for six places

Five occupied places leave one vacancy. If the old and new vacancy agree, any eligible movement can be paired with its reverse. The same holds for six occupied places. Otherwise start at the site about to become vacant. Shift everyone from there up to the previously vacant place by one step along either arc between the vacancies. Everyone off that arc can stay. This realises every directed edge along either such shift. A reverse move between two interior neighbours can be made by exchanging them while shifting along the other arc. This covers every individually eligible movement.

Thus for **every feasible step** of this six-place rule, repeatedly acting on sole options suffices for individual links. As long as later eligibility depends on position alone, the same holds for the collection of possible records at a single site at any later time, keeping count, total and visits together within each record. Continue each earlier record along every individually possible link, taking unions at each site. A legal past containing that record can be combined with any compatible full movement using that link. Conversely every legal path uses one of those links. This proves the claim by induction. Conflict detection is a separate requirement.

When jointly attainable reports matter this argument stops. From sites 1 and 2 back to 1 and 2, either previous light can reach either place. With opening amounts 1 and 3 and then 2 at both places, each site permits either above or below. The two increases cannot occur together. The two decreases cannot occur together either. A consumer that combines the separate lists freely would admit both spurious pairs.

## Five lights can defeat this procedure elsewhere

Consider eight places in a ring. The old sites are 0, 1, 2, 4, 5. The new sites are 0, 1, 3, 4, 5. Every site on both sides has at least two options. No sole option can start the procedure. Yet the two old sites 0 and 1 between them can occupy only 0 and 1. Both are needed. So the old 2 cannot supply 1. It has to supply 3. The old 4 therefore cannot supply 3 either. The assignment in which all others stay shows that the step is possible.

Give 2 the opening strength 1, and every other occupied place 2 throughout. At 1 the comparison under the supplied rule must be equality. A reader permitting 2 as well adds an increase. Exactly the same obstruction works on larger even rings. This is a mathematical example outside the six-place implementation. The missing constraint concerns groups, even when there is no uncertainty about the incoming values.
