# When the first failure fits the grid

31 December 2026 · [Return rule](../agenda/moving-square/return.md) · [Proposed minimum](../agenda/moving-square/minimum.md) · [Search](../agenda/moving-square/small-grid.md) · [Computation](../experiments/motion-topology/evidence/lattice.py) · [Record](../experiments/motion-topology/evidence/lattice.json)

**The smallest grid failure after the rules stop changing the graph has six earlier and six later lights.** Two filled two-by-three rectangles meet across just one contact. Up to translations, rotations, reflections and exchange of times there are three placements. On that contact the two local rules let a colour through that cannot actually get there under the stated law.

The investigator supplies finite positions at each of two times, one
point per occupied site at each time, with every point required exactly
once. Every axial unit contact between times is present. There is no
entry, exit, wrapping, extra restriction on combinations or motion of
another kind. The investigator compares the live steps at rest under
the simultaneous rules of [the proposed construction](../agenda/moving-square/return.md) with the
union of complete assignments on the initial contacts. An empty family
of assignments makes a film invalid. This is a mathematical check.
The assignments and the argument below are unavailable to the two
rules and no delivery mechanism is being run.

## An earlier read gives a different minimum

At most three earlier occupants imply that one of the two [complementary groups](../agenda/moving-square/cases.md) that exclude any impossible connection has size one. A singleton has one destination, so the first rule acts in the first round. On an induced chain with four early and four later points, number the seven links in order. One round blocks links two and six. The impossible link four is still live. The second round blocks it. See [the observed deliveries](../experiments/motion-topology/evidence/rival.json). The first minimum after **one** full round is therefore four. All the rest of this paper concerns the result after there are no more blocks.

## Why a smallest failure starts at rest

A single available step must be used. In a returning cycle the odd
number of interior vertices cannot be covered without the starting
point. The cycle must therefore use one of its two steps there. Both
rules preserve every movement. A changing application isolates its
pair or cycle, since that part has no other live exits. No simultaneous
application can block an internal step of this part. The pair is used
and a cycle permits either alternation, independently of the movement
on the rest. This also shows why later rounds leave the part alone.

Take a connected component at rest containing an individually
impossible live step. It is a legal film on its own and any movement
in it extends by fixed movements on the other components. It contains
no pair or cycle isolated by an application, since those have no bad
steps. Every deleted step touched such an isolated part. Consequently
no contact **between retained points** has ever been deleted. These
points alone make an induced film with the original failure. It has
minimum degree two and no returning cycle that would block a step.
Any smaller component obtained this way would contradict minimality.

Inside one connected component the parity of coordinate sum changes
with every step, just as the time class does. The two classes are
therefore the two parities, and spatial positions are distinct even
across times. Exchanging earlier and later reverses each movement
and commutes with both rules. It suffices to count spatial shapes.

## The lower bound by hand

For any impossible step in this component there is a group of earlier
points excluding its source that occupies exactly its own number of
destinations, including the target. To see this, fix one complete
movement. Start with the supplier of the target, then repeatedly add
the suppliers of all destinations reached by the group. If this ever
reached the source, transferring each point along a shortest such
chain to its successor's destination and closing by the disputed
step would use that step. Otherwise the closed group has just the
claimed property. The complementary late points likewise require
exactly the complementary suppliers. All crossings go from these
suppliers into the group's destinations. Both groups have size at
least two by minimum degree.

For at most five earlier points one group has size two. We can
exchange the two times so that this is the earlier group. Its two
points have both destinations in common, so the four form a unit
square. Place the two earlier points at (0,0) and (1,1). Their
outside neighbours (−1,0), (0,−1), (2,1) and (1,2) must all be
empty. Each of the other two corners needs an outside attachment,
or the cycle returns to the only attachment and blocks every
crossing. We need one outside point from each of

* (2,0), (1,−1) beside (1,0)
* (−1,1), (0,2) beside (0,1).

Any chosen pair is at Manhattan distance four. Every first step
towards the other endpoint enters the square or a forbidden site,
and so does every last step viewed backwards. Any path in the
complement between them must have length at least eight.
Each connected piece of the complement is balanced by the complete
movement. Every complementary late point requires at least two
neighbours there, so each piece has at least two points of each
time. With at most three of each left the complement is connected
and has at most six vertices. This is impossible.

## What six permits

At six a connected complement of a two-point group would still have
only eight vertices. A disconnected complement would have two
balanced pieces of two points per time. Each would itself form a
unit square by the same common-neighbour argument. Each piece must
contact the first square and can have just one contact, since two
contacts between disjoint unit squares have opposite orientations.
The piece would then have a returning cycle. Thus no group of size
two can occur on either side at six.

This leaves three against three. In the first group every earlier
point has at least two internal contacts. If a destination has only
one internal contact then the other two earlier points have just
two destinations between them. This would be a forbidden group
of size two. The same argument in reverse applies to the other
piece. Each piece is therefore a three-by-three bipartite graph of
minimum degree two. Its missing edges are a partial matching, which
extends to a perfect matching in the complete bipartite graph.
Removing that perfect matching from the complete graph gives a
six-cycle in the piece. A simple unit lattice six-cycle takes two
steps each way on one axis and one each way on the other. Its six
vertices fill a two-by-three rectangle and the induced contacts
include the middle rung.

Two disjoint filled rectangles in contact have one contiguous
interval of contacts across parallel sides. Adjacent contacts reverse
temporal orientation. Thus the two rectangles must have a single
contact. Up to rotations, translations and reflections, the lengths
of their contacting sides form one of the unordered pairs (2,2),
(2,3), (3,3). Each pair determines the placement since the sides
overlap at one end only. The connecting step is the unique bridge,
so the three pairs distinguish the shapes.

For example fill x = 0,1 and y = 0,1,2 on the left and x = 2,3
and y = 2,3,4 on the right. With even sum earlier the sole connecting
step runs from (2,2) to (1,2). Each rectangle has seven links. Its
two middle points both have degree at least three and every cycle
in the rectangle passes through both. No cycle can use a bridge.
Neither rule blocks anything. Both rectangles balance internally,
so the connecting step is impossible. Each has three movements,
given by the three parallel rungs or by a pair of parallel side
steps on either end square and the opposite end rung. All fourteen
internal links occur among the nine combined movements.

## Census and follow-up

From the repository root run `python3 -ISB tools/replay.py motion-topology` with the standard library. The study includes [the lattice comparison](../experiments/motion-topology/evidence/lattice.py).
The search takes the lexicographically first point as (0,0), then
processes a queue of occupied points. At each point it assigns all
undecided neighbours as occupied or empty. It requires at least two
occupied neighbours here, no point before the origin and at most
seven points of either parity. Every target shape supplies exactly
one such sequence of choices. Connectivity ensures that the queue
visits it all. The search tests equal parity counts when the queue
ends. It checks that each translated shape occurs once and that
all eight symmetries occur before grouping them. Counting a shape
once identifies the exchange of times as well. Complete movements
come from direct assignment, independently of the two rules.

| Earlier | Up to translation | Shapes | Legal | Legal and initially at rest | Failures after rules |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1 | 1 | 1 | 1 | 0 |
| 3 | 2 | 1 | 1 | 1 | 0 |
| 4 | 11 | 4 | 4 | 3 | 0 |
| 5 | 72 | 13 | 13 | 6 | 0 |
| 6 | 530 | 83 | 83 | 28 | 3 |
| 7 | 4,014 | 532 | 531 | 119 | 35 |

All columns concern connected balanced shapes of minimum degree
two. From the third column onward rotations and reflections are
also identified. Every failure in the table was at rest initially.
The reduction justifies the unrestricted minimum. The table does
not count arbitrary films with added points, separate components
or initial leaves.

The three smallest shapes all fail at a bridge. A subsequent check
asked whether an impossible surviving step can itself lie on a live
cycle. The check deletes just that step in a copy of the live graph
and tests reachability between its ends. Among these shapes through
seven, one shape at seven has this property. A dot is empty, a hash
occupied. Read x rightwards and y downwards from zero, even sum early.

```
.###
.###
####
##..
##..
```

The lower left two-by-three rectangle needs all its own destinations.
The contacts from (1,1) and (2,2) into (1,2) are both impossible.
Both belong to the unit square with fourth point (2,1). The two
middle points of the lower rectangle have degree three. In the
upper three-by-three square the centre has degree four and each
side midpoint has degree three. Every cycle includes at least two
branch points. There are 19 live steps and 12 complete movements.
This is a first example for an impossible step on a cycle. Removing the shared corner disconnects the two regions.

[What the field did on these films](../experiments/motion-topology/evidence/missed.json) · [Read the report](../reports/moving-square/README.md)
