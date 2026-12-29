# Must two contacts concern the same occasion to constrain one another?

29 December 2026 · Argument before testing · [Proposed comparisons](../../agenda/before-a-row.md)

A switch starts down and stays up after rising. While it is up, a small pulse can leave it. At the other end of the wire the pulse can get through only while that switch is still down. A pulse that gets through can take an arbitrarily long time to reach the recipient. Some pulses never arrive.

Put three such switches in a line. Call them Left, Middle and Right.

- A pulse from Left got through Middle.
- A pulse from Middle got through Right.

Consider the **two things Middle had to do**. It had to be down when the first pulse got through. It had to be up when the second pulse left. It could not have done both on the same occasion. Its rise separates the two.

That is precisely why these two records together require Left to have risen before Right, if both rose. Either record alone permits the opposite order. The second report could arrive first. We need never have measured how long anything took.

We can now put two different claims at risk.

1. In this world two passage reports can force an order of the outside changes because the incoming passage at Middle must precede its outgoing release.
2. A receiver can let those contacts alter which earlier strength enters an actual comparison, before anyone asks it about an order. The physical connection may settle late or fail to reach that use.

Without further reports the two readings do not themselves exclude one another. See [the later distinction](two-meanings.md). The first claim could hold without a receiver. The second could hold with two independent pulse generators and no outside switches at all.

## What has been supplied?

Take any finite network of distinct switches joined by wires. Each switch starts down. Once up, it stays up. For the order calculation take every switch to rise eventually at a distinct, freely chosen position in the order. A finite history need not have finished. Unchanged switches may simply rise later. There is no beginning signal, deadline, fixed interval, guaranteed delivery or announcement of the end.

Each wire allows passage in either direction, with a separate inlet at the receiver for each direction. A high switch **can** release a pulse along a wire. The far switch passes that pulse only while low. The passage is local. No comparison reads both switches at the same instant. Any finite number of emissions or none is possible. Travel takes positive time, with no common lower or upper bound, and a passed pulse can wait before delivery. Releases, passages and receptions can all be distinct. Assume independent operation, no spurious reports and fixed wiring. Unless a restriction is explicitly added, silence tells us nothing.

On each arrival the toy receiver gets activity at one inlet. It receives no switch states, passage dates, sender labels in a message, mates or list of predecessors. **The inlet itself identifies a directed wire.** Its access to orientation and stable places is substantial. Lumping the two directions or confusing which Middle is involved would change the result. A wire does not announce which other wire it will combine with.

There is a shared physical condition, the state of Middle, acting at different moments. We grant its persistence and the sensitivity of each end of a wire. We have not explained their origin. What is absent is an assignment of individual samples to a common exposure. It would be a mistake to describe this as starting without any shared structure.

## Why something has to survive

Fix the later act, including its inputs and whether it occurs. In a deterministic construction, follow all influences back from it. Hold the other influences fixed. If changing a contact can change this act, some difference from that contact must still reach it, even if only through its effect on what another part is ready to do. The surroundings can carry the difference back. If all possible routes have identical effects before the act, the same remaining operations on the same inputs give the same act. This is a necessary condition. A wire drawn between two parts does not show that a difference actually got through.

There is a particular difficulty when arrival order can vary. Take a finite set of operations with specified causal prerequisites. Permit **every** ordering that respects them. Give the recipient no other access to the scheduling. Specify an operation U in that set, treating an unused opportunity as a possible outcome too.

If U must give exactly the same result in every ordering, it cannot require an independent contact that can always be placed after U. Schedule just the prerequisites of U, then U, then everything else. For two settings to be compared, this common early performance must be possible with the very same prior influences. No later contact can change that performance. If the activity cannot happen before the other contact has an effect, **a prerequisite has been introduced**. That can be an ordinary physical fact about the device.

More precisely, independence of schedule is equivalent to invariance of the specified result under every reachable swap of adjacent operations with no required order, with the rest of the schedule fixed. To transform one legal order into another, bring the next wanted operation forward. All the operations it passes are incomparable to it. Repeat. If any two results differ, at least one such swap separates them. Include swaps across U itself. Two deposits may commute while one arrives too late to be spent. This argument compares fixed sets with fixed prerequisites. A change that creates new operations needs its own analysis.

Consequently we predict a stable selection **after the effects reach the comparison**. We do not predict an identical first response to a sample that can overtake them. Nor can Ada detect that every possible future arrival has occurred.

## What can constrain an outside interpretation?

A motor response can combine two inputs regardless of their external origins. To exclude an outside possibility we need a restriction on how the contacts could have arisen. If every history of one channel can accompany every history of the others with either answer to the specific outside comparison, none of those records decides it. The [older placement argument](../count-together/argument.md#a-limit-with-no-joint-schedule) gives one example.

Here is a broader limit. Take an outside system described by a finite diagram of possible states and moves. Start at a permitted state. At any visit to a state allow each sense to sample from its specified range independently and repeatedly, or to miss the visit altogether. No limit on unobserved moves, no prescribed last state, no disturbance from sampling. Preserve only the local order of each record.

Put two states in the same region if each can be reached from the other. Once the system leaves such a region it cannot return. A finite family of records fits a single movement of the system **exactly when** there is one possible route through regions from an allowed start such that each record, separately, can place its readings in order along that route, allowing repeats. A reading can be placed in a region if some state there can produce it.

Necessity follows by tracing the actual route. For sufficiency, in each region visit the required states one by one in any interleaving preserving each sense's order. Paths inside the region let us do that and then reach the exit used by the route. Extra visits can be missed. Thus no common sampling occasions are needed, even in this construction of a possible outside history.

If the entire accessible system is one such region, any locally available readings in any finite orders can coexist. This concerns compatibility of records. A sample can still identify a property at the instant of sampling. The result also says nothing about a fixed number of moves, deadlines, compulsory samples, or operations that change what can be visited. The receiver below does not run this mathematical construction.

## The exact outside condition for switches

Draw an arrow from x to y for each report of a passage from x through y. Repetitions do not add restrictions in this model. A report implies

> x rose before release, release preceded passage, and passage preceded the rise of y.

Consequently a closed directed circuit of arrows is impossible. Conversely if there is no directed circuit, every ordering of the rises respecting the arrows can produce the records. Raise the switches in that order. For each arrow arrange its releases after its source rises and its passages before its destination rises. There is room for any finite number. Delay the deliveries until the necessary passages have occurred and present them in any specified order. A switch that supplies an independent strength can release that reading separately after rising. The investigator may choose this construction without giving the receiver any of its order.

For two distinct ends L and R the result follows.

- A directed route from L to R forces L earlier.
- A directed route from R to L forces R earlier.
- Without either route both orders are possible. Add the desired ordering as an extra arrow. No circuit is created. Repeatedly take a switch with no incoming arrow among those left. Such a switch exists, since following predecessors forever in a finite set would close a circuit. The resulting order works for the original observations.
- A circuit anywhere is a conflict with the grants. It supplies no true order by default.

These are standard facts about finite partial orders. Their application here depends on the converse construction with actual passages and delays. Even a single direct connection can settle an order if its operation is sound. Conversely an arbitrarily long chain can be indispensable. Delete any one link in a simple directed chain and both orders of its ends become possible. The number of switches, wires, receptors, reports and distinct times need not agree.

The arrivals themselves can be unrelated in time. But in a directed chain the **passages** have a necessary order. This gives us something stronger than grouping by proximity. It also shows where the explanation would fail if the middle of the chain could be used twice under different conditions.

[What would undo the order?](limits.md) · [How it could enter a comparison](receiver.md)
