# Where the effect must enter

29 December 2026 · Proposed automatic operation · [Argument](argument.md)

## The earlier activity

An older [serial receiver](../../experiments/continuity/evidence/serial.py) already works without a clock or a paired delivery. A delivered zero empties one local record into a common store. A newly active contact consumes everything there. In the [saved examples](../../experiments/continuity/evidence/deliveries.json), give site 0 two ones and site 3 a two. End 0, start 1 at 3, end 3, start 2 at 3. The next 2 at site 1 is above 5/3. Exchange the endings of 0 and 3. It is now below 5/2. All four local input histories agree between cases. The [earlier plan](../../experiments/continuity/evidence/Before-separate-arrivals.txt) explicitly recognises that a scanner could supply that order.

The [two-quality version](../../experiments/continuity/evidence/together.py) updates a joint indication at a given address. A later local contrast does not read that indication. Its [paired variant](../../experiments/continuity/evidence/paired.py) waits at the same address for an assured pair. In the [precedence work](../../experiments/inquiry/Selected-records.txt), order of receipt can matter under a promise about when a report can arrive. The [late marker](../../agenda/receipt.md) is assumed to refer to the same outside occurrence. [The last study](../count-together/README.md) gives two views together.

So an automatic effect across separate deliveries already exists. We need to separate the role of a contact's **route** from the use of its place in a sequence, and both from a shared outside occurrence.

## What we supply this time

Take two reference terminals L and R. Each can independently send a strength, 1 or 3, to its own end of an internal network after its outside switch has risen. Each has one stable strength. Sample it separately from the passages. A further contact can present a test strength at any time. There is no question sent to Ada. The ordinary activity is to apply a test strength to a previous reference when one reaches the comparator. We reuse the old [contrast operation](../../experiments/continuity/evidence/receiving.py) with one earlier amount. “Earlier” here refers to a switch rising. The two independent strengths may be sampled in either order. Which two terminals feed this device, and the use of a reference that has crossed to the opposite end, are design decisions.

The internal network starts with empty stores and closed gates. Each possible directed passage has a fixed connection to one gate. Its report opens the gate and leaves it open. There are two independent copies of this wiring, one carrying L's strength, one R's. A store that receives an amount keeps it. A gate passes a stored amount when both it and the amount are present, regardless of which arrived first. A previously empty store can then feed other open gates. A repeat of the same amount has no further effect. No step queries a history or knows when the outside movement ended.

If exactly one amount has reached the opposite end, a sample operates on that stored amount. Neither gives no comparison. Both inhibit the comparison as a conflict. A sample cannot be recalled. When a later sample arrives, it uses what has reached the two end stores by then. These controls are supplied. This is a new toy receiver. The old receiver supplied the numerical operation alone.

### What should happen before a test

Every amount that spreads has a chain of actually opened gates behind it. Trace back the first delivery to each newly occupied store. Conversely take any finite chain of opened gates from an installed reference. If every enabled transfer is eventually allowed through, the first store passes to the next, the next passes on, and the end is eventually reached. Induction gives both directions. A finite network has at most two first occupations per site. Use the same argument for propagation continuing during later independent reports.

The stored effect after propagation therefore depends on the available routes and reference inputs. It is unchanged under rearranging the arrivals of these same reports. This holds for any finite network and any internal order that gives each enabled transfer its turn. No promise about equal elapsed times follows. The examiner may inspect a settled configuration. There is no signal of settlement to the receiver.

With all grants intact and both strengths present, a directed route implies the earlier end's strength reaches the other. The other direction is impossible. In an unresolved case neither arrives. There is no procedure here to recognise an arbitrary inconsistent set. A cycle elsewhere can go undetected. Missing a strength can prevent use even when the outside order is settled.

## A comparison that can go either way

Use two ways from L to R. The upper is L, A, B, R. The lower is L, C, D, R. Both end strengths stay fixed at 1 on L and 3 on R. Deliver the same four outer connections in both cases.

- L to A and B to R.
- R to D and C to L.

The two internal wires make the difference.

| A and B | C and D | Crossed strength after propagation | Incoming 2 |
| --- | --- | --- | --- |
| A to B | C to D | L's 1 | Above |
| B to A | D to C | R's 3 | Below |
| B to A | C to D | Neither | No comparison |
| A to B | D to C | Both. The outside reports would form a circuit | Inhibited |

The fourth row is an injection into the receiver, impossible under the ordinary outside assumptions. In the first two rows every gate touching either end has exactly the same direction. The same list of undirected wires can be used in the same order. The individual directed inlets in the middle differ. A procedure using only receipt order without the direction cannot distinguish the rows. A procedure given all the inlet identities could.

Measure the amount entering the old contrast. Change each reference separately. Make the two references equal too, since the selected origin might then change without being apparent in an answer.

## How the earlier gates could matter

Take L, Middle, R on a line. Open Middle to R before L to Middle. After the second arrives it can now pass an amount through the waiting first gate. Reverse the arrival order. A waiting amount at Middle can now be forwarded by the second gate. Prevent the effect of either contact from persisting and the consequence can disappear. This is mutual dependence of the **use** on two effects. No later contact changes a past passage. The forward relay does not show feedback into both senses.

Consider two competing procedures.

- An alternative gate offers a transfer only of what is present when the gate opens. It cannot use a strength that arrives later. With strengths already available, it works in the forward arrival order on this line if the first transfer arrives before the second opening but fails in the reverse order.
- A procedure stores the open gates and reads the original strengths. On each test it follows all currently open paths afresh. This agrees on **every** ordinary comparison after propagation, by the preceding proof. It needs no earlier occupation of intermediate stores.

Hold the full delivered word fixed. Delay a single internal transfer, sample before it reaches its destination, let it through and sample again. The first use should differ from late reconstruction even though the same exterior reports have arrived. In another comparison, let the wave through, then sever an upstream gate before sampling while leaving the filled stores untouched. The late procedure reads the same altered gates and original sources, with no uncut copy. In the relay the amount should persist. A late procedure with an independent log might still agree. Interrupt the occupied end store itself at use and restore it. Inspect both the control of the comparison and the actual operand.

The relevant distinction is between the gate recording a report, a transfer that was possible, a transfer that had already occurred, and a strength subsequently read. An output common to two procedures establishes none of those times.

## Relation to Computational Semantics

In [the working text](../../sources/README.md#computational-semantics), Part II, lines 125–193, a restriction on compatible values is distinguished from the effect of an intervention. Both directions must be considered on a stated scope to assert a downstream relation. Our switch proof restricts histories. It cannot itself establish the receiver's operations. We will examine the direction from reference amount to numerical registration and the reverse at a single use. Setting the report cannot alter the stored amount in this construction. The display of a relation is itself variable with the earlier amount fixed. No broad claim about an external object of observation follows from that local fact.

[Programme](../../agenda/before-a-row.md) · [World](argument.md)

## Added before testing. A relay that carries no amount

Give a rival a private connection to each original, stable source. A gate passes only an occupied signal along each of the two tracks. When the signal first reaches the opposite end, copy the original amount directly to its final store. Keep that amount there. Give the rival the same store cuts, gates and delays.

The same positions are occupied step for step. Whenever the rival fetches an amount, its source still has the amount that would have travelled in the ordinary relay. Both final stores therefore agree in both constructions, including during propagation. The earlier delay, cut, terminal substitution and restoration tests cannot alone establish that a numerical amount passed through Middle.

Let L's 1 reach Middle. Isolate the incoming line there. Before opening Middle to R, replace only Middle's occupied amount by 3 without changing occupancy, the level at L or any gate setting between the two compared preparations. A test of 2 should then be below in the amount relay and above in the rival. Give the rival an idle location for the substituted digit if needed. Conversely change just the original from 1 to 3 after the same isolation. The amount relay should keep 1 and the rival should fetch 3. Restore both on fresh copies. These are deliberate changes to internal locations outside the ordinary run. Record the actual transmitted input and distinguish a digit carried as far as Middle from its onward use.

Even these tests do not exclude a machine with other access and arbitrary compensating rules. They discriminate the stated mechanisms. A claim that a local effect reached a later comparison does not need all intervening processes to carry its whole content.

### Where the timing is supplied

The opposite-end stores are two local comparator latches. Placing an amount in the final one includes any travel to the comparator. The sample is one local operation. A fill either precedes it there or follows it. There is no poll of separated stores or common sampling signal. These provisions matter especially for the injected conflict. A comparison after just one fill can differ from a later inhibited response. In an ordinary history a forced direction cannot reverse as reports are added. Reversals above compare different histories.

The first edition at e7b535e was corrected to use one live cell per source and send only permission even beyond the first crossing. See [the repairs](results.md#7-corrections-and-additional-checks).

The earlier description of the opening-only rival succeeding in forward order needs one extra condition. The strength must already have reached Middle when the second gate opens. Even with forward delivery, delay the first transfer past that opening and the rival fails. Compare with the persistent gates after the same delay. When comparing first uses take two copies with the same first sample and different prior transfer schedules. Also keep the later sample in the ordinary device.

### A shortcut using the two middle wires

The four rows admit a procedure that just reads A to B as permission for L and D to C as permission for R. Reverse only B to R in the first row. The inputs are consistent but neither end can now be reached from the other. The shortcut would still use L. Check the other outer directions too. For instance start with the fourth row. Reverse C to L alone and L can supply R. Instead reverse B to R alone and R can supply L. Both central directions agree between these legal records.

An independent pulse generator can activate the same inlets with no common switch at all. A fully split Middle can do so too. The internal influence survives the loss of the outside interpretation. This is one way the receiver could be entirely faithful to its construction and still be an unreliable guide to the order in its surroundings.
