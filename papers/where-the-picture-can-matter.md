# Where can a pixel make a difference?

31 December 2026 · Computational Semantics and Fable Inquiry

[The moving pictures](../reports/detailed-video/README.md) · [Step through one arrival](../reports/detailed-video/One-arrival.html) · [What one isolated site can reveal](what-one-site-can-reveal.md) · [Study and records](../experiments/ada-detail/README.md)

There are two different senses in which a past event can be out of reach.

* The event has had too little time to get here.
* The event changed something here. Every later use available to the recipient still has exactly the same result.

The first depends on the routes between Adas. The second depends on what their internal connections do and what the screen can show them. Consider one particular construction.

## The rule

Put one Ada at each place on a finite rectangular grid. Each has four sites, N, E, S and W. Each site receives brightness from a pixel `s` steps away in its direction. All sites use the same positive integer `s`. A missing pixel gives low. The wire to a site comes from the facing site one step away. It carries the preceding pulse. There is no wrapping across edges.

Low forces silence. High forces firing. An intermediate reading permits firing when a pulse comes down that wire or when the following internal comparison is positive. Let `R` be the sum of the site's three strengths. Let `m` of the other sites have fired in the preceding instant. Let `B` be the sum of its strengths to those `m` sites.

    Difference = m R − 3 B

Firing on internal grounds requires a strictly positive difference. One neighbour alone therefore elicits a response when its strength is below the row average. Compute all pulses before changing any strengths. If `k` sites fire, for `k ≥ 2` each pair among them gains `1/(k−1)`. Start with zero strengths and pulses. One operation takes one picture time. All these rules are supplied.

## I. The limit on travel

Change one pixel at time zero. Keep the previous state and all other light fixed. Measure distance in horizontal and vertical steps. After `t` further picture times a state difference can occur only within

    s + floor(t/2)

of that pixel. With several input differences, take the union of their separate ranges. This includes cases where several changes are jointly necessary.

**Reason.** Trace any changed pulse or strength back through its possible causes until an optical difference is reached. A new strength cannot change another pulse in the instant that writes it. The only moves between centres are wires. In a consecutive run of wire moves the receiving site sends straight back across the same wire, or a cut stops it. Such a run advances by at most one step. Between advancing runs there must be a local step. If a local step precedes the first crossing, each net step costs at least two ticks. If the first run starts immediately, its first crossing is towards the changed pixel. An odd first run loses one step of distance, and an even one ends where it began. All following advances still cost a local step and a crossing each. The initial optical contact was `s` steps away. This proves the bound.

This is narrower than adding one pixel per tick. It is a limit on **possible influence**. Almost every change might die out much sooner. A change of the wiring could invalidate it.

**Attainment at spacing one.** [The pre-trial construction](../agenda/detailed-video/reach.md) primes each interior Ada along one horizontal line so that its only nonzero strengths are NE and NW, each one. In one copy a fresh S pulse at column zero is followed by intermediate light at E and W. In the other a dark frame intervenes. Both E and W fire in the first copy only. At each new column to the right, W first receives the previous column's E. E can then fire locally one instant later. Before W arrives there, neither site can have been reached from farther right. Thus W at column `d ≥ 1` first changes on visit `2d−1`, numbering the intermediate visits from zero.

The extra light given on this last visit forces S in both copies. WS is written in only one. The original altered pixel was `d+1` steps away. The later of its two differing exposures was `2d` ticks earlier, so the bound is reached. After disconnection and darkness a fresh S followed by intermediate W gives silence where WS was written and a pulse in the other copy. The recipient's own four brightness histories were identical across the films.

The [finite checks](../experiments/ada-detail/evidence/witness.json) used `d = 1, 2, 5, 12`. They include ending one visit early and cutting at every possible intervening vertical line. Freezing the primed strengths allows arrival and removes the later difference. Reopening the last write alone restores it. Propagation, writing and a later consequence can be separated experimentally.

## II. An exact test for future consequences

Now give both reachable fields a common dark picture. It erases all pulses. Call a site available if its optical pixel lies on the screen. Keep the same geometry and the same fixed set of wires in both copies. For this question allow **every** subsequent common sequence of pictures with independent low, intermediate and high values at each pixel. Compare all future pulses by time, centre and site. The sequences need not resemble a natural movie.

Two such fields give the same pulses on every continuation exactly when these descriptions match at every centre.

| Available sites | What must match |
| --- | --- |
| Zero, one or two | Nothing in the strengths |
| Three | All three strengths among available sites |
| Four | The six strengths after subtracting their smallest value from all six |

The same table describes a single disconnected recipient. In the connected field another centre can transmit a difference into a place whose own strengths match. In either case the comparison of whole fields is external. No Ada subtracts a minimum to make a report.

**Why equality suffices.** A missing site stays silent. All strengths incident to that site have always remained zero. With two available sites and strength `w`, the comparison with the only possible other site firing gives `w−3w ≤ 0`. No local firing can depend on that strength. A wire can still elicit a pulse. With three sites the rows agree exactly. With four sites a common addition `c` increases `mR` and `3B` by the same `3mc`. Equal pulses give equal deliveries and equal increments. This argument repeats indefinitely.

**Why a mismatch is detectable.** For distinct available sites `i,j`, let `D(i,j) = Rᵢ − 3wᵢⱼ`. If every such value agrees, the change in every available entry in one row must be one third of the change in its sum. With only two available entries, both changes must be zero. With three they are constant in a row. Each strength belongs to both ends, making the constants the same in all four rows.

Take an unequal `D`. In ordinary units any reachable `D` is a multiple of one half. To see this, a group containing `i` and at least one other site adds one to the row. Its contribution to the link to `j` can be zero, one, a half or a third. No other event alters that row. Pick a third available site `k`. Force `ik` to add one to `D`, or `ijk` to subtract one half. These two operations allow any positive or negative multiple of a half. Use them in both copies to bring the **smaller** value to zero, leaving the other positive. Force `j` alone, then give `i` intermediate. Other optical inputs at this centre are low on the test.

There is a difficulty. A common image feeds many recipients. A pulse arriving from a neighbour could make `i` fire in both copies. Suppose the centre is `p` and `i` faces in unit direction `u`. The facing neighbour's optical pixel on the preceding picture is `p+(1−s)u`. The high pixel forcing `j` is `s` steps from `p`. As `s−1 < s` these pixels differ. Leave all but that high pixel dark. This keeps the unwanted delivery quiet, even with all wires present. Thus there is a legal common film separating the two fields.

This last step is why a result for independent contact settings cannot be carried across to a shared image without checking the geometry.

## III. What a shorter test misses

At an interior centre there are 24 informative immediate comparisons. For each site leave just one of the other three firing, or the complementary pair, before an intermediate reading. Those signs determine every next local pulse for fixed strengths and specified deliveries. They cannot determine all future pulses once new writes are possible.

For example, one NE write and three NE writes give the same immediate responses. Make one NS write in each. At N the strengths towards E, S and W are now `(1,1,0)` and `(3,1,0)`. After dark, a single S gives differences `−1` and `+1` at N. The next intermediate N separates the cases.

Conversely, an examiner who can directly force a missing S can make a corner appear to contain a usable distinction. The [two-by-three example](../agenda/detailed-video/raster.md) changes the NE strength in a corner with only N and E available. Forcing the inaccessible S artificially separates its responses. No legal display can do so for that local change. A changed, accessible neighbour can still reach the corner by wire.

One shared picture usually cannot give S alone to every recipient. But three separate copies suffice for a particular practical test. Divide the rows into bands of height `s`, coloured 0, 1, 2 cyclically. For each colour take a fresh copy, disconnect, darken, light the next colour high, then the preceding colour intermediate. At every eligible centre of the chosen colour this forces S and then gives intermediate to N alone. The [display check](../agenda/detailed-video/three.md) measures the resulting pulse. The other immediate comparisons remain individual predictions on the large films.

## What this leaves open

Both results depend on the facing wires, internal comparison and permitted displays. The second also assumes unsaturated strengths for arbitrary continuations. The finite programs stay inside their integer range for the runs they perform. Neither theorem assigns a meaning such as motion to a difference, guarantees it will be encountered again or establishes that Ada can arrange a test. In particular nothing in the comparison of two prepared copies is a criticism formulated by a recipient.
