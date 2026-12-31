# Same positions and same direction-free turns

31 December 2026 · Before trials under the [revised question](scope.md). Proposed negative result for the second class, including one bit telling horizontal from vertical contacts.

Keep both occupied pictures fixed. Earlier points have even coordinate sum. Later points have odd sum. Coordinates are for construction and checking only. Take east as increasing x and south as increasing y. Include every integer point on the following paths and every unit axial contact among those points.

* Begin at (0,0). Take east 4, south 2, east 2, south 2, east 2, south 4, reaching (8,8). Continue by taking the **same lengths in the same order**, with all directions reversed. This closes a loop of length 32.
* At (−2,0) go west 4, south 2, east 2, south 2, east 2, north 4. This closes a loop of length 16. Rotate this loop through half a turn about (4,4) for a second one starting at (10,8).
* Include (−1,0) between the left loop and the long loop, with a leaf at (−1,−1). Include the two rotated points (9,8) and (9,9) at the other end.

There are 68 points, 34 per time. All loops are simple and induced. In the middle the first half follows the upper and right sides of a rising sequence of corners in these coordinates. The second half lies below and to the left, touching it only at the two ends. The run lengths are doubled from a grid, so disjoint runs cannot create contacts at distance one. The outer loops lie in x≤−2 and x≥10. At x=−1 the leaf's two horizontal neighbours are absent, and the midpoint at y=0 has exactly the two intended horizontal neighbours. The far end is its half-turn copy.

In A mark the first step of each outer loop. In B mark the first step of each half of the long loop. Always mark both alike. The leaves must pair with their adjacent middle points. Therefore the links to the attachments cannot be used. Each small loop and the long loop can each use either alternating set, independently. This gives eight movements. In A the counts of zero, one and two marked uses are 2,4,2. In B the two marked steps are 16 steps apart along the one loop. They have to agree, giving 4,0,4.

## What can be supplied without changing this failure?

Take as abstract types two 16-step circuits P and Q and a shared midpoint linked to the start of each and to a leaf. The first link of P is marked. In each film project the marked loops onto P, the unmarked loops onto Q. Follow their indices modulo 16. Project both midpoints to the same midpoint type. Do the same with the leaves. Every type has two preimages in each film. So does every type of link.

The time roles follow parity of the index, with an earlier start on every loop. Each loop repeats the same sequence of horizontal and vertical lengths 4,2,2,2,2,4. At each attachment the midpoint is opposite to the first outgoing step. At the midpoint the two loop contacts are opposite, while the leaf points along the other axis. Every meeting above an abstract type therefore has the same assignment of kinds, time roles, marks and straight versus turning relations. The two sides of a bend need not agree in their handedness.

Induct from the supplied conditions. Each incident contact of each type has a corresponding contact, even when the rule can route differently depending on the entering contact. A local rule respecting these relations therefore produces the same message on every copy of a given directed type. The same is true for retained states. Every record agrees at corresponding places forever. A required common result cannot differ. This refutes universal recovery of the mixed condition in this class. The argument permits independently reflecting a local frame as long as horizontal stays horizontal and vertical stays vertical. It does not permit a global reader identifying the two copies, or a new act that names one copy uniquely.

## What it would take to refute the comparison

An extra contact, missing point, orientation bit accidentally available, difference in roles, different incident relation, or unequal number of instances of a type would require revisiting the example. A local response that distinguishes the two films at corresponding places under the listed grants would refute the proof. A machine responding to a different labelled contact on the same numbered picture need not count as such an example.
