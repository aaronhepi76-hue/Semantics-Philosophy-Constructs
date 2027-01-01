# How much of a route can disappear?

1 January 2027 · [Plain account](../reports/which-activity/README.md) · [Starting question](../agenda/which-activity.md) · [A mechanism](stopping-without-the-setting.md)

Suppose we can lose **every individual address**. Pick any returned reading. As far as one particular part can tell, that reading might have come from any of the earlier activities. Could the part nevertheless direct a correction to precisely the activity in difficulty?

For one specified family of cases, yes. We can derive the structure of the remaining possibilities *before specifying the shape of the machine*. We can also say when even forgetting the difference between **two** routes is too much.

## 1. What is fixed in this argument

There are n ongoing activities. Each arose from one comparison of a first reading 0 and a second reading 0 or 1. An earlier setting of Same is represented by 0, Different by 1. It is possible for a comparison to have gone either way on either pair of readings.

The stored second readings come back faithfully, once each, in n positions. A route p takes a **return position to the activity from which it came**. It is a permutation. A preliminary state can depend on the route alone. Imagine the pieces have moved under covers and the state has been formed from consequences of that motion. The covers then open. The later part gets only this state, the settings in activity order and the readings in return order. We first grant it both complete arrays. This makes an impossibility stronger. A construction with weaker senses needs a separate argument.

The part controls fixed separate stops. No local setting at a stop changes which instruction will work. No observations can be made of the consequences before committing. Success means stopping exactly the activities where the actual setting disagrees with the old second reading. We initially require **exactly one** such discrepancy. The investigator requires it. The part is given no label saying which comparison was wrong.

A single preliminary state has to work across **all** allowed contents on **each** route it represents. We call these routes a class. If the same route can leave several states, each state it can leave must pass the test. The availability of those states cannot depend on the contents. These restrictions do real work. A state prepared after comparing the contents, a still engaged clutch or a second source of motion information changes the problem.

Here is a short guide to the notation.

- R is the set of return positions carrying 1. Its size is r, with 0 < r < n.
- S is the set of activities that registered Different.
- pR is the set of activities whose second reading was 1. Membership in exactly one of S and pR gives the required stops. We write this operation as S △ pR.
- For example, pR = {A,C} and S = {A} require a stop at C.

One mistake permits S to be one smaller or one larger than pR. The next result holds even when we restrict attention to just one of these sizes, as long as all the contents of that size consistent with the promise are possible.

## 2. Exactly when two routes can share a state

**First test.** Routes p and q conflict precisely if some allowed R of size r makes pR and qR differ by the removal of one activity and the addition of another.

For such a pair take S to be what the two sets have in common. One stop is due on either route, at different places. If more settings must be 1, take their union instead. In the other direction, if the same S requires two different single stops, changing the first stop into the second makes exactly this exchange. If zero mistakes are also allowed, the result is unchanged. With |S| = r a single discrepancy is impossible, and no stop is due on any fitting route.

**Cycle test.** Follow p and then return through q in reverse. This gives a permutation of the return positions. Write its cycles, counting an unchanged position as a cycle of length one. The routes can share a state exactly when **all cycles have the same length d, and d divides r**. This includes d = 1 when the routes agree.

To see why, colour the positions of R. The exchange above occurs exactly when one coloured position leads to an uncoloured position. There must be a single partially coloured cycle with one consecutive nonempty run of colour. The other cycles must each be entirely coloured or entirely clear. Thus some ordering of the cycles has the cut after position r strictly inside a cycle. Conversely, cutting there, colouring all the preceding cycles and the initial run of the cut cycle gives the desired exchange.

Suppose no ordering works. In every order the cut falls at a boundary. Fix one such order. Move any cycle on the left to the end of that side and any on the right to the start of that side. Now exchange these two neighbours. If their lengths differ, the cut moves inside one of them. So every left length equals every right length. Both sides are nonempty. All lengths agree and divide r. The converse follows since every boundary in every order is then spaced d positions apart.

**Several routes.** With one required set of stops per admissible situation, pairwise compatibility in a class suffices. For any common input, keep the routes that fit the promise. All give the same answer. This supplies a finite rule, possibly a very cumbersome one. It does not follow that an operating recipient examines a set of routes. With downstream gates allowing several commands per situation, use the [common-command test](what-the-gate-receives.md) instead.

### Consequences

1. Distinct compatible routes disagree at every individual position. Otherwise a length-one cycle would have to accompany a longer cycle. A class therefore has at most n members.
2. If the permitted nonconstant weights are collected in W, apply the test at every r in W. For all n! permutations the minimum number of states is n! exactly when n and all the numbers in W have no common divisor greater than one. If they have a common prime divisor p, arrange the n positions in circles of length p. Group routes by rotating every circle by the same amount before following the route. The p alternatives in each such group pass the test. This gives a saving. It need not be the largest saving.
3. If each value must occur at least k times, with k positive and n > 2k, the permitted weights include two consecutive numbers. Even a single wrong setting then requires the full distinction between routes. For n = 5, even restricting to three 1s already requires all 120 routes. Both settings can occur repeatedly by choosing |S| = 2. The same n! count in [the older argument](reading-a-surviving-effect.md#proposition-6-some-facts-about-an-individual-survive-uncertainty-about-the-connection) covered a different demand, with arbitrary contents and possible questions about each passage.
4. A list for each slot can miss all the useful information. Suppose the remaining routes include **every** bijection allowed by those individual lists. If two different routes could share a state they would differ by several disjoint equal cycles, since d divides r and r < n. Switch just one cycle. This still obeys the lists and is a bijection. It agrees with the first route somewhere and differs elsewhere. That is impossible in a working class. Under these premises any residual ambiguity needs a restriction on **combinations** of connections. After the contents arrive the situation can be different.

## 3. A geometry forced by what is still possible

Take r = 2 and n ≥ 3. The return has two 1s. It is enough to grant the cases with a single Different setting. The other 1 must then stop its activity. Suppose that within one working preliminary state **one particular slot could have come from any of the n activities**. This is uncertainty before disclosing the contents.

**Then n is a power of two.** After choosing names for the two sets of positions, the remaining routes are exactly all simultaneous flips of chosen binary coordinates. This is a conclusion about the possible correspondences. It asserts no square, wiring or binary register inside Ada.

Here is the proof.

1. Use one route in the class to name the return positions after their activities. That route now acts as the identity. Every other route is a set of disjoint exchanges that moves every position, by the cycle test. Performing it twice restores the identity.
2. Any two such operations commute. Following one by the other has order two for distinct operations, again by the cycle test. The inverse of their product is the product in reverse order. Since the product is its own inverse, the orders agree.
3. Include all compositions. They commute and each squares to the identity. The given slot can already reach every position. A composition that fixes it must fix every position, since we may commute the composition past any operation reaching that position. Thus exactly one composition sends this slot to any chosen position. All n already occur in the original class.
4. Start from the identity and add an operation outside the compositions obtained so far. It doubles their number. Each old composition gives one new composition by appending the new operation. An overlap would put that operation among the old ones. Continue until all are present. Hence n = 2 raised to the number of independent operations. Name each position by the choices of operations carrying the initial slot there. Performing another composition flips its selected coordinates everywhere.

The converse is constructive. On binary names let ⊕ mean adding corresponding bits with two 1s cancelling. Any route of the form u ↦ u ⊕ t sends the two marked return slots u and v to a pair whose difference u ⊕ v is unchanged. Given the one Different activity a, stop a ⊕ u ⊕ v. Every possible t can be left open in the preliminary state. This is a description in the chosen names. [How to form the useful relation from movements](stopping-without-the-setting.md) is a further question.

**What is forced on a second part?** Suppose the class is fixed as above. One part sees just the two marked positions. It must send an instruction before learning which single activity a registered Different. The receiver gets that instruction and a. The two positions can be shifted together to put either one at a. Therefore every pair can be met by every a. Distinct nonzero differences require different instructions, even on the same a. There are n − 1 differences. Sending the difference meets the bound. With exactly n − 1 instructions every exact scheme distinguishes just these differences, up to renaming. A larger scheme can preserve more. This claim needs the separation of access and the possible later demands. The earlier **motion** state counts something else.

### How many states for two marked returns?

Let b be the largest power of two dividing n, counting 1. Among all n! routes the least number of preliminary states for r = 2 is **n! divided by b**. This holds for all even weights together when they include 2.

The commuting operations in the proof still exist if no slot has every possible origin. Their compositions split the positions into groups reachable from one another. On each group the distinct restrictions act as in step 3, since anything fixing one position there fixes that whole group. Thus each group has size a power of two. At least one size is at most b, otherwise their sum would be divisible by twice b. The routes of the class give distinct images even of a position in that smallest group, so the class contains at most b routes. For the matching construction make blocks of b positions, give each block binary names and apply the same flip in every block. Group the n! routes by these b simultaneous changes. All nonidentity changes consist entirely of exchanges. Their cycle length divides every even weight.

For four activities there are 24 routes and six states suffice. They are the six permutations of the three divisions into two pairs. Each division is unchanged by the three simultaneous double exchanges. Exchanging just two positions leaves one division unchanged and exchanges the other two. Such exchanges generate all six permutations of the divisions. Hence the six states have four routes each.

## 4. What a second discrepancy does

Permit all contents at one fixed nonconstant weight r. Allow up to two discrepancies, and require **all and only** the discrepant activities to stop. Then **every pair of distinct routes conflicts**. This holds even if only exactly two discrepancies are permitted, for n ≥ 3.

If the first test already gives two sets differing by an exchange, the one-error witness works for the first demand. For exactly two, toggle one further common position in S outside those two different positions. The two required sets of stops stay distinct.

Otherwise all cycles have length d > 1 dividing r. Colour all of r/d − 1 cycles, one point in another cycle and all but one point in a further cycle. There are enough cycles since r < n. Now two coloured positions lead out. The two sets pR and qR differ in four places. Let S agree on the common positions and, of the four differing ones, include one from each of the two sides. Each route requires two stops and the two pairs of stops are disjoint.

For a four-place example take pR = {A,B}, qR = {C,D}, S = {A,C}. The stops must be B,D or A,C. The two routes can be the identity and the simultaneous exchange of A with C and B with D. The one-error scheme is unable to settle this demand even if we give it both complete arrays.

This is a limit on the **preliminary description** given this separation of access. A machine could preserve live connections, protect against a different set of changes, or wait to see the contents. A guarantee for arbitrary new demands has not followed from its success on the first one.

## 5. An optional check at six places

Two marked places and **balanced** contents become different problems beyond four. For six places and three marked returns the exact number of preliminary states for all routes and one discrepancy is **144**, compared with 360 for two marked returns and 720 for up to two discrepancies. Here is a hand proof for the first number. The other two follow above.

Name the places 1 to 6. Permutations act right to left in a product. A compatible class of size at least two can be renamed to include the identity and x = (123)(456). A further member using the same two triples must be the reverse of x on both, since it must disagree with x everywhere. Any other member has a triple containing two of 1,2,3. It must use one of the three reversed arrows between them. This excludes the reverse of x as a fellow member and allows at most three such mixed members, since no arrow can recur. The class has size at most five.

Take h = (123)(465), y = (165)(432). Use the class consisting of the identity, x, y, h y h⁻¹ and h² y h⁻². Conjugation by h cycles the last three and fixes x. The two remaining checks are x⁻¹ y = (153)(264) and y⁻¹ h y h⁻¹ = (143)(265). Thus every pair passes. The images of the pair {1,4} are 14, 25, 36, 23 and 56. These are an isolated pair and the four edges between {2,6} and {3,5}.

Partition the six labels into three pairs. Relabel the output of the class in three ways, using each chosen pair as the isolated pair once and taking all four edges between the other two pairs. The three classes together send {1,4} exactly once to each of the 15 pairs. For each class, compose its members on the right with the same permutation preserving {1,4} as a set. There are 2 × 24 = 48 choices. Every resulting class still passes the cycle test. Each route occurs exactly once, since its image of {1,4} singles out the original member and the remaining factor is then fixed. We obtain 3 × 48 = 144 classes of five. This attains the bound.

The state counts refer to what could be retained across this one separation in a finite machine. They count neither its total parts nor its time, the number of possible meanings, or the amount of work Ada did in an earlier study.

## 6. What if the machine has to update that state itself?

The distinction matters for a theory of formation. A description chosen after seeing the entire route can exploit a division into classes which cannot be maintained using that many states while the route is still changing.

Now the pieces start in their own positions. The recipient gets **each exact exchange** of two positions. All exchanges are possible, in arbitrary finite sequences. At any stage the movement may end, the state must be ready and the same single-error demand applies. No running clock, hidden log, look ahead, content or other information about the motion is available. The state is the whole store for updating, and its update is deterministic. Different sequences giving the same final route need not leave the same state. In the convention of section 1 an exchange g changes p to p g.

**At six sites with three 1s this requires 240 states.** The 144 states in section 5 suffice for the finished description but cannot suffice for this machine.

For each reachable state collect all routes that can have led to it. Choose a largest collection K. From this state perform any further permutation g by a fixed sequence of exchanges. The state reached must account for at least the collection K g, obtained by following the same continuation on every member. Since the size is maximal, its collection must be exactly K g. This is why the argument works even if the machine has several memories for the same route.

Let H be the permutations h with K h = K. Combining or reversing such changes stays in H. Two continuations g and f give the same collection exactly when g f⁻¹ belongs to H. Each collection therefore accounts for |H| of the n! continuations. There must be at least n! divided by |H| distinct states.

Pick any route p in K. For h in H, the routes p and p h both belong to K. Hence each nonidentity h has all cycles of one length dividing the number of 1s. At six sites with three 1s, that length must be three. No such h fixes a place. From each place the movements in H therefore reach exactly |H| different places. These areas of reach are disjoint or identical, so |H| divides six. Also the nonidentity elements come in distinct inverse pairs, so |H| is odd and at most three. The lower bound is 720 divided by three.

For sufficiency take H to consist of the identity and the two simultaneous rotations generated by (123)(456). Store which set H p contains the current route. The next exchange g takes that set to H p g, independent of which member was actual. Any two members differ by a relabelled member of H. They pass the cycle test. This gives 240 states that can actually be updated.

### The general count

For any nonempty set W of allowed nonconstant weights, let B be the largest divisor of n whose prime factors **each divide every weight** in W. If there are no such primes, B is 1. The exact number of states under the present timing and access assumptions is **n! divided by B**.

In the lower bound above |H| divides n by the same argument about reach. For each prime p dividing |H|, H contains an operation of order p. Here is a short proof of this standard fact. Consider lists of p elements of H whose product is the identity. The first p − 1 entries are free, so the count is divisible by p. Cyclically rotating such a list keeps its product equal to the identity. Every nonconstant list has p distinct rotations. Hence the number of constant lists is divisible by p too. One uses only the identity, so some other repeated element also has its pth power equal to the identity. Its order is p. By the cycle test p must divide every permitted weight. This proves |H| ≤ B.

For the upper bound, divide the positions into blocks of size B. Inside each block give positions one coordinate for each prime factor of B **with repetitions**. A coordinate for p takes p values arranged in a circle. Form H by shifting each coordinate independently, using the same shifts in every block. There are B such permutations. The period of a nonidentity shift at every position is the product of the distinct primes of its nonzero coordinates. That product divides every weight in W. Thus all sets H p of routes obey the cycle test and admit the update above. Here p denotes a route again.

On the square this gives six states, agreeing with the direct construction even though that construction needs less detailed movement signals. These are two different questions. If the proposed pulses no longer distinguish two exchanges whose effects need to differ, counting storage cannot repair the missing contact.
