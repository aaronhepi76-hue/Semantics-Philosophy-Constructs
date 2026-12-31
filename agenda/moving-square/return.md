# When going round one loop settles a different step

31 December 2026 · Proposed theory, before trials. [Which space?](scope.md) · [Reduction](lines.md) · [Earlier rule](../which-neighbour/field.md)

## What can remain unsettled?

Take any finite simple graph of potential steps between early and late points. Work with a legal film, so every point can be used exactly once in a complete movement. The two sides and this law are grants. An ordinary loop here is a simple cycle without a repeated vertex except where it closes. Reversing its description gives the same loop.

**Conjecture.** If no step belongs to two different loops, the possibilities for the entire movement reduce to compulsory single steps and disjoint even loops. Each remaining loop contributes precisely two independent possibilities. Within one loop, changing any one selected step changes the selection at every point around it. Across loops either possibility can be changed while the others are held fixed. These are differences between legal movements of named earlier positions. Equal colours might make some or all of the difference invisible.

This class is usually called a cactus, allowing several connected components here. There is no assumption that cycles must be separate at the start. The scope includes branches, chains of arbitrary lengths and different cycles meeting at the same point. The supply of complete closed pictures is essential.

## A proposed way of obtaining the reduction

Maintain a set of blocked potential steps. Initially block those missing either end. Do these two operations on the surviving steps, adding every new block together at the end of a round.

1. If an occupied point has only one live step, block that step's competitors at the other end.
2. At a point v, follow a live step and continue through successive points with exactly two live steps, always by the other step. If the line comes back to v, block every other step at v except the two by which the line left and returned.

A competitor here means another potential step sharing an end. Rule 2 is new relative to the ring study. It needs a means of distinguishing return to the start from arrival at a different branch. There is no need to choose a movement. Use every possible start. An already isolated step and a free-standing cycle produce no new blocks. Ignore isolated places missing from a picture.

**Soundness on any legal film.** In the first rule the step is compulsory. In the second, the interior of a returning line has an odd number of vertices because the cycle is even. It cannot be covered without v. In fact the two incidences at v have opposite bits by [alternation](lines.md). An external step at v cannot be used. The two rules therefore preserve every complete movement even when they operate simultaneously. At least one movement continues to exist. Each changing round adds at least one block, so as many rounds as there are potential steps suffice.

**Why this suffices on the stated class.** At rest, every occupied point of degree one has a neighbour of degree one, or rule 1 would change something. Take any connected remainder with minimum degree two. In a cactus its blocks are bridges or single cycles. To see this, any additional path between distinct points of a cycle, disjoint from that cycle in its interior, would put one of its edges on two cycles. Removing the edges of a cycle therefore leaves distinct components at all its vertices. The usual tree of blocks and their shared vertices is a tree because a second connection would give just such a path or contradict a bridge. If there is more than one block, a leaf block has at most one vertex shared with the others. It cannot be a bridge by the minimum degree. It must therefore be a cycle with only one attachment. Rule 2 at this attachment would change something, which contradicts rest. Each remaining component must be a single cycle.

A single remaining step has to be used. A remaining cycle admits precisely its two alternating selections. Union across components proves the conjecture and gives exactly 2^c complete movements for c remaining cycles. This also gives a small description of joint restrictions. For any marked selections or exclusions, reject contradictions on the single steps and the blocked steps. On each remaining cycle all the conditions there must permit at least one common alternation. There is no further restriction between different cycles.

## A second argument, without the mechanism

Start from one legal movement M in a proof. The edges used in exactly one of M and any other movement form disjoint even cycles alternating in and out of M. Conversely exchanging those two sets of steps on any alternating cycle of M gives another movement. Two different alternating cycles of M meeting at a vertex would both use its unique M edge. In a cactus that is impossible. Thus all M-alternating cycles are disjoint and can be changed independently. A bridge is either always used or never used. No first movement is made available to the proposed apparatus.

This also identifies a larger class where the product description is valid. It is enough that different alternating cycles relative to some one M be disjoint in vertices. It is necessary for a decomposition of the union of all usable steps into isolated edges and vertex-disjoint cycles. The two local rules might fail to expose that decomposition. The example of two cycles with two connections in [the cases](cases.md) is intended to separate the two claims.

## The proposed boundary

The role of the occupied steps can be more restrictive than the visible outline or a count of holes. The shape of a reduced arrangement resolves some comparisons without telling us which rotation occurred, which individual continued, how long a signal needed to travel or what a physical circuit computed. The [field](relay.md) and [possible refutations](tests.md) address those different claims.
