# What one completed comparison contains

[Plan](four-adas-test.md) · Applies to local and GPU implementations. Ordinary storage size is d bits per site. Optional larger runs change the number of cases. They must leave every case independent of the order of processing and of the number launched together.

For each N, d, seed, k the record contains four rows in order 0, 1, 2, 3 for the lifetime and birth conditions in the plan. Each row consists of five unsigned 32-bit integers. No unlisted bit may be set.

### Word zero, identical in all rows

Within a pair of bits the lower bit gives the P act and the higher gives the Q act. Private acts use the selector on offers (0,1).

| Bits | Meaning at the end of the parents' lives |
|---|---|
| 0, 1 | Isolated acts with incoming zero |
| 2, 3 | Fixed connected acts |
| 4, 5 | Changing connected acts |
| 6 | Isolated ordinary states agree across histories |
| 7 | At least one connection bit differs between the two changing parents |
| 8 | At least one rule bit differs |
| 9 | Site zero's connection differs |
| 10 | Site zero's rule differs |
| 11 | Parents have the same number of high connection bits |
| 12 | Same number of high rule bits |
| 13 | All ordinary states of the two changing parents agree site by site |
| 14 | Same counts for each of the four local (connection, rule) settings |
| 15 | All ordinary states of the fixed connected parents agree site by site |
| 16 | Same joint counts of all four local settings in PP, PQ, QP and QQ immediately after the cross, before variation |
| 17 | Both final isolated settings p and r agree across histories (isolation uses life changes) |

### Words one through four, generations 1, 4, 16 and 64

| Bits | Meaning in the named generation |
|---|---|
| 0, 1, 2, 3 | Private acts PP, PQ, QP, QQ |
| 4 | Every site's outgoing pulse agrees across the four lines at every step in this life including the final private selector |
| 5 | All final ordinary states agree across the four lines site by site |
| 6 | All final connection bits agree across the lines site by site |
| 7 | All final rule bits agree across the lines site by site |
| 8 | Site zero has identical connection and rule across all lines at birth, after variation |
| 9 | At least one incoming pulse to site zero differs between lines during this life |

The reference runs through every intervening generation. No output taken at a checkpoint feeds back into the study. A first-generation silent life means bit 4 is set in word one. All later apparent losses and returns refer to the inspected ages unless a replay fills the intervening gaps. Do not equate agreement of every emitted pulse with agreement of the selected incoming pulses. A recipient can have changed senders.

### Checks

- The isolated parents always have the same state across sites within one history. Their states may differ between histories. Freezing all future changes makes the two final maps the birth maps throughout. The same birth masks cannot split an identical pair of inherited values.
- When the inherited maps both agree, all descendants in the same condition must agree under the common marks and coupled variations. With only one map differing, the repeated pairs in the four lines must remain paired. Neither case can produce a reversal.
- If site zero has equal settings at birth and sees no local pulse variation, the private acts agree. If all final ordinary states agree, the acts agree. If all three types of final state agree site by site, a later split in that same condition is impossible.
- A statistical summary cannot demonstrate that any given implementation executed the declared steps. Save the recipe and records of reproducible examples. Recompute with a separate implementation. Reject an interval if the required checks fail.
