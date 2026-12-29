# How can the order change?

29 December 2026 · Predictions on paper · [World and assumptions](argument.md)

Keep the two readings to be compared fixed. A set of reports forces Left before Right. Three changes to that situation are easy to confuse.

| What changes? | What would defeat the conclusion? | What to count |
| --- | --- | --- |
| Some reports never reach the recipient. | Both orders become possible. | How many directed connections must be lost to break every route? |
| The same wires report under a different legal history. | The **opposite** order becomes compulsory. | How many wires must change direction between two such histories? |
| A few switches can drop and rise again. | The opposite outside order becomes possible with **every report unchanged**. | How many intermediate switches would have to be able to reset? |

For the first two counts take one effective report per reporting wire. Repetition would require distinguishing removal of one copy from removal of all its copies. The first and third counts concern a given consistent record. The second minimises over pairs on one fixed layout of reporting wires.

## Losing a report

With a consistent set of reports, removing some can never force the opposite order. The original history remains possible. A deletion makes the order open exactly when it breaks every directed route from Left to Right. Both statements follow from [the outside condition](argument.md#the-exact-outside-condition-for-switches).

## Reversing a forced comparison

Take a finite simple undirected graph of reporting wires. Orient every wire once in each history and require both orientations to be free of directed circuits. Count the wires pointing different ways. For disconnected ends there is no forced comparison. Otherwise the following rule gives the **least** cost of forcing opposite orders.

1. If the two ends are neighbours, count one.
2. If deleting some intermediate switch would separate the ends, split there. Work from the first end to that switch and from it to the other end. Add the two counts. Use just each end's remaining connected part and the separating switch.
3. Otherwise count two.

Any branches hanging off a separating switch without either end can be left alike. The rule works whichever separator we use first.

### Why a single remote reversal cannot suffice

Suppose only the wire x to y changes. Any route forcing L before R must use it, since an unchanged route would survive. So we have unchanged paths from L to x and from y to R. In the opposite history we similarly have unchanged paths from R to y and from x to L. A path can have length zero. As the unchanged arrows contain no circuit, we must have L equal to x and R equal to y. Only a direct wire can do this alone.

A direct wire suffices. Put the ends next to each other in an order of all rises and exchange them. Every other wire keeps its orientation.

### Why the counts add

Every simple route between the ends must pass through a separating switch. For either direction, both parts must carry that same direction along some route. Their wires are disjoint. The sum is therefore a lower bound. Choose best pairs of orientations for the parts independently, with the corresponding directions. Their union has no directed circuit since a simple circuit crossing the join would have to visit the separating switch twice. Each combined orientation has an order of rises. The bound is attained.

### Why two suffice without a separator

When the ends are nonadjacent and no one intermediate switch separates them, two paths exist with no common intermediate switch. This is the two-path case of the vertex form of Menger's theorem. A short argument is given below. Shorten each path past any extra neighbour of L on it so that only its first step is to a neighbour of L.

Write the first path from its first neighbour all the way to R. Continue back on the second path, stopping at its neighbour of L. These are distinct vertices with no other neighbour of L between those two neighbours. Put all unused vertices before this list. Place L immediately before the list in one order and immediately after it in the other.

In the first order the first path leads from L to R. In the second the reversed second path leads from R to L. The only edges whose directions change are the two between L and its neighbours on the list. Other edges, including any extra edges between the paths, cause no problem because each orientation comes from an actual order.

### The path fact used here

To check the two-path assertion, replace each intermediate switch by an entrance and exit joined in that direction with capacity one. A wire allows two units in each direction from the exit at one end to the entrance at the other. Leave L and R unsplit. Send a unit along a path from L to R. Seek a second path using any capacity left, allowing one to undo a previous use by travelling backwards on it.

If no second path exists, mark everything reachable from L in these remaining directions. Every original edge going out of the marked set is full and no flow comes in, since either would otherwise give a further step. The net flow out is one. Thus exactly one unit of capacity crosses out. It must be the inside of a single switch. Its removal would separate the ends, contrary to the assumption. So a second unit can be sent, cancelling any backwards uses. Following positive flow from L and dropping circuits yields two paths to R. They cannot share the inside of a switch. The same argument with larger wire capacities and successive units proves the finite disjoint-path count used below.

## Keeping every report while defeating the conclusion

Keep L and R reliable. Allow a specified set S of other switches each to rise, drop once and rise again. No timing commitments are added. A pulse already sent can survive its source dropping. A passage needs its destination down only at the instant of passage.

**Exactly the restrictions among the remaining switches obtained by deleting S and its incident arrows still have to be met.** Here the issue is possible orders of the remaining rises, with endpoints reliable. We have only the wire reports and independent endpoint levels, no report of the reset itself.

Necessity follows on wires joining two reliable switches. To see sufficiency, raise the switches of S early. Let them send all their required pulses. Hold those pulses in transit while all of S drop. Pass them while all switches are low. Now let the remaining switches rise in any order respecting their own arrows, making their required emissions. All those destined for S can pass while S stays low. Finally raise S again. Deliver all passed pulses in the required order. For an originally acyclic record one can even arrange a switch in S to send to a destination in S before the latter's first rise by following their internal order.

Thus a consistent record forcing L before R withstands every choice of up to f resetting internal switches exactly when every set of at most f internal switches misses some directed L to R route. A direct report between reliable ends is immune to this fault. Without a direct wire this is equivalent to having **at least f + 1 routes with no common internal switches between any two of them**. Use the preceding flow argument on the directed graph with wire capacities greater than the number of vertices. This is a condition on the information. A receiver need not test it.

### The smallest reversal of the outside order

Ordinary. Left rises, its pulse passes through Middle, Middle rises, its pulse passes through Right, Right rises.

With one reset. Middle rises, its pulse passes through Right, Right rises, Middle drops, Left rises, its pulse passes through Middle, Middle rises again.

In both cases delay the reports, then deliver Left through Middle and Middle through Right. The end levels can be exactly alike. The order of the two passages differs. Nothing carrying that difference has to reach the receiver.

### Why length and redundancy differ

A line of ten wires needs ten reversed reports to compel the opposite order, yet one missing wire or one resetting intermediate switch can destroy the original conclusion. Two routes whose interiors never meet can force the order despite one resetting switch. Many different routes through one common intermediate switch cannot. A third case has two independent ways of reaching Middle and two independent ways of leaving it. Here a single lost wire can be harmless even though a single reset is enough.

These distinctions do not measure how well Ada performs. They tell the investigator which changes can possibly discriminate the explanations.

[How it could enter a comparison](receiver.md) · [Programme](../../agenda/before-a-row.md)

## Added before testing. How far away can both changes be?

One might read the minimum of two as applying even if every report touching L and R had to remain the same. A square with opposite ends already disproves that reading. Every wire touches one of the two ends. The original minimum allowed their reports to change.

Here is the sharper question. Fix a positive integer r. Keep the reporting wires fixed. Keep the direction of every wire with **at least one end fewer than r steps from L or R**. Distances count wires in the undirected reporting graph, ignoring direction. Thus the first r steps of any route out of either end are protected. The reference levels and local receipts on these wires can be the same.

**The least number of switches allowing opposite orders to be forced is 4r + 2. Exactly two changed directions can suffice at that size.** The minimum is over layouts and consistent pairs of orientations. Particular layouts can still forbid the reversal.

Take a simple directed path P from L to R in one history, and a simple directed path Q from R to L in the other. Each needs at least 2r + 1 steps. Otherwise all of it would be fixed and the opposite path would close a directed circuit. On P take the first r interior switches reached from L and the first r interior switches reached back from R. Those two groups are disjoint. The same is true of Q.

No switch in either group on P can appear anywhere on Q. In the first group a fixed directed path leads to it from L. Q would lead from it back to L. In the second group a fixed path leads from it to R, whereas Q leads to it from R. Both would make circuits in the second history. Thus the four groups need 4r distinct interior switches.

To attain the bound, put two paths of 2r + 1 wires each between L and R with disjoint interiors and no other wires. Point every outer wire of the first path towards R along the path. Point every outer wire of the second towards L. With both central wires pointing along their respective paths from L towards R, only the first path works. Reverse just the two central wires. Now only the second works. Neither history contains a directed circuit. One changed direction cannot suffice by the single-wire argument.

For r = 1 this gives the six-switch example. For r = 2 it gives ten. The limit concerns the unaltered reports around the endpoints. The subsequent **internal** arrival of a strength at an endpoint had better change, or this particular relay could not use the difference.
