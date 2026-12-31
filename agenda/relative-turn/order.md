# A stronger claim about a single bit

31 December 2026 · [Initial two-mark argument](one-axis.md) · [Local grants](scope.md). A second conjecture for independent criticism before trials.

Here the apparatus receives **one bit on each permitted contact of the original film**, before any elimination. By permitted contact here we mean the spatially adjacent places at opposite times, whether or not a complete movement could use that step. The bit is high for either of two perpendicular headings and low for the other two. Always measure the heading from the earlier place towards the later. It is the same partition at every place. If y increases down, high can mean right or down, low left or up. Reflect the preparation vertically to use right or up instead. No individual axis label, angle between contacts, directed forwarding or name is needed. Equal reports are counted separately.

**Conjecture.** In a finite connected square-grid contact graph with the time roles and the common size bound, the full incidence of the steps can be reconstructed from repeated local records up to isomorphism preserving those roles and any additional given kinds. Even the total number of points need not be given exactly. No marks or initial distinguished point are necessary. Thus the earlier two-mark distinction is a special case. This statement concerns available information and a possible computation. It does not imply the recipient identifies its own unique position in the reconstruction or knows the drawing.

## Repeated records

Keep the entire original connected network. Initially use the two roles. Add any supplied kinds to the bit on each step. Repeat the earlier [refinement](../without-a-start/local.md) at least N times, for a supplied bound N on all points. Refine each point's record by its previous record and the multiset of pairs consisting of an incident step kind and the neighbour's previous record. The partition into equal records can split fewer than N times. After one round without splitting it never divides again. Retain multiplicities. In particular at this time each member of class i has the same number \(d_{ijr}\) of incident steps of kind r to members of class j.

By collecting such records over another N rounds each place can acquire this table for all classes. The table includes time roles and contact kinds. It contains no count of how many distinct distant sites had the same record. The operation is implementable with identical broadcasts. Class numbers and full local tables can be transmitted or relayed one part at a time under a common schedule. There is no claim that storing a whole table takes as few bits as one number.

For the proof use the height \(h=x+y\). On a step from earlier to later, that bit gives precisely whether h increases or decreases by one. For the opposite traversal negate its change. Every length at most N walk gives a word of signed changes, and the set of such words is determined by a nested record of depth N. The maximum total increase on these walks, including the empty walk, is the maximum height of the component minus the starting height. A highest point is reachable within N−1 steps, and telescoping rules out anything higher. Therefore **all places of a class lie at the same height**. No point needs to be told its height.

## An order which the apparatus does not receive

For each class i imagine its points in order of increasing x. There are no ties, since h is fixed in the class. Take one kind of step joining classes i and j. The h change is the same across all of them, treating i as source for this comparison. With a positive change the x change is zero or one. With a negative change it is zero or minus one. Thus two contacts leaving strictly ordered x positions can tie at a common destination, but they cannot reverse that order.

Write the indices of class i in increasing order, **each repeated \(d_{ijr}\) times**. Beside them write those of j, each repeated \(d_{jir}\) times. The only possible pairing is by equal positions in these two lists. To see this, sort actual pairs first by the index in i and then by the index in j. The second column too must be in increasing order with ties allowed. This is exactly the relation reconstructed by the two lists. Use the **same** index order for every occurrence of each class. There is no need to identify the real x coordinate of any index. The order used in the proof establishes why a reconstruction in abstract indices is valid.

The same argument holds for a separate choice of supplying vertical change −1,0,+1 rather than the bit. Within a common y and common time role, any two distinct x coordinates differ by at least two. Even when the x changes can be +1 or −1 their order cannot reverse. A consistent projection and this order constraint are the two properties used.

## The apparent need to be told how many

Write \(n_i\) for the number of points of a class. Counting the same steps from each end gives
\[
 n_i d_{ijr}=n_j d_{jir}.
\]
All nonempty classes are joined by this table since the graph is connected. Therefore the ratios fix all positive counts up to a common multiplier. A known number of marks, for instance exactly two, could fix the scale by counting marked ends at the earlier time. There is a stronger reason.

If all the counts had a common divisor d greater than one, split each list of points into d consecutive parts of equal size within that class. Along any nonempty relation ijr, the repetitions in the two extended lists give parts of equal length \(n_i d_{ijr}/d=n_j d_{jir}/d\). Every contact would stay within corresponding parts. Hence no point in part one would be connected by a path to any point in part two. That contradicts connectedness. The actual common divisor is one.

It thus suffices to take the smallest positive integer solution of the ratio equations. For instance search the finite table of counts with sum at most N and take the solution of least sum. The ratio and divisibility argument proves it is unique and correct, independently of the order in which classes are named. A one-point component is immediate. Now construct the step relations by the pairs of lists. The real layout supplies one correspondence proving the reconstruction. There is no need to provide it to the calculation.

## What follows, and what does not

This gives a finite construction at each point under the stated bounds. On the reconstructed graph an operation could, for example, list all complete movements and retain the attainable counts of a marked kind. A proof of availability does not establish that a directed field of pulses has carried out such listing. The [two-mark calculation](one-axis.md) addresses that case without a graph table. It will matter which is actually run.

An unmarked occurrence of a type may still be interchangeable with another occurrence to every recipient. The theorem is about the graph up to renaming, not its embedding in space, identifying the real individual, determining a true trajectory, or comparing separate disconnected fields. On a unit square with the even points earlier, the two later places (1,0) and (0,1) have identical records at every round for the x+y bit. The number of disconnected identical copies cannot be inferred from their local reports. Disconnected components after eliminating steps are a reason to keep the original contacts. A repeated wraparound space, two spatial dimensions perpendicular to height, arbitrary missing communication, independent reversals of the bit at different places, or motion without a known unit contact law falls outside this proof.

## A further restriction on the classes

For the binary projection, a step kind at a place permits at most two neighbours. Every nonzero count \(d_{ijr}\) is one or two. The successive ratios determining the class sizes are consequently powers of two. After normalising by their common divisor, at least one class has size one and every class size is a power of two. This deserves an explicit check. It is a consequence of a global convention and the contact structure. It does not supply a unique identifier for each individual.
