# Did we establish nine necessary operations?

[All reports](README.md) · [The three roles](sensing-observing-perceiving/01-roles.md) · [Sources](../sources/README.md#bridge-and-roles)

The first preconditions study removes each proposed operation from one working design. The subsequent proof and refinement studies ask how far the resulting failures generalise. Several claims already change between those studies. This review keeps the later qualifications and asks a further question. **What has to be distinguishable for this use, and how many ways could that distinction be provided?**

## What remains of the list

The left column follows the nine entries in *Refined Sensing & Observing Preconditions*, lines 21 to 35. The right column gives my reading. These are questions about the whole route from contact to use. Their placement in the earlier table does not oblige us to implement nine separate parts.

| Earlier proposal | What I would require and when |
| --- | --- |
| S1. Convert a variation into a signal | If an answer must differ, something differing between the histories must reach the operation. It could be a relation received directly. There is no need for a separate reading of every contributor. |
| S2. Keep channels apart | Keep enough to recover the required relation. If two nonnegative integers are equal or the second exceeds the first by one, the sum alone recovers both. If either can exceed the other, 1 and 2 in the two orders collide. |
| S3. Indicate operating limits | If darkness and a failed delivery require different treatment, retain some difference between them. A controlled read, a second contact or a guarantee of working delivery may suffice. A single saturated value need not say whether the level rose further. |
| S4. Expose settings and feedback | Vary the actual setting separately from the command. A known adjustment fixed by earlier readings can be inferred. Unreported independent changes can defeat the same use. A fixed contact may already suffice. |
| O1. Preserve origin, order and gaps | Save the distinctions of origin or timing that change the answer. Separate wires and lossless call order can supply some of them. An unannounced loss can destroy that equivalence. A repeated value alone need not indicate another delivery. |
| O2. Retain or look again | A transient difference required after it disappears must leave an accessible effect. A stable source may be re-examined. Neither fact locates the memory in observation. |
| O3. Compare a pair | A claim unchanged under every common positive scaling and shift can depend only on order and equality for a single pair of unrestricted readings. Which part computes the answer and how much of this order it needs are separate questions. |
| O4. Compare comparisons | For some questions about two times, the two orders alone lose necessary information. Relative magnitudes can matter. A direct operation on the four readings may suffice. |
| O5. Keep a record for different uses | Check all required uses, their timing and the combinations of omissions. A single value may suffice for several uses. A read that clears a trace may prevent a second use. Separate consumers are necessary only where the activity actually calls for them. |

## Three arguments that change the conclusion

### A fixed comparison can survive a limited set of changes

A lamp contributes two units when on. One contact reads total light and the other background. Let D be the first reading less the second. Hold a condition fixed during the encounter.

| Condition | D when off | D when on |
| --- | --- | --- |
| Ordinary | 0 | 2 |
| Both polarities reversed | 0 | -2 |
| Double scale, same added offset | 0 | 4 |
| One extra unit at the first contact | 1 | 3 |

The same rule works throughout. Call the lamp on when the magnitude of D is at least two. The [reconstruction](../experiments/sensor-limits/README.md) covers 144 two-time histories under these particular rules. The reviewer devised this rule after learning the conditions. This is evidence that such a rule exists. A claim about how a learner could obtain it requires another argument.

If an extra **two** units may be added on the first connection when off, an off lamp with that addition can give the complete pair of readings an ordinary on lamp gives. A guarantee then fails. If a decision on D alone must be unchanged under **every** positive rescaling, it cannot distinguish 1 from 3 either. The conflict belongs to that stronger demand. A finite successful rule settles neither of the larger questions.

### Being unchanged under a transformation does not locate an operation

Two ordered pairs of numbers with the same order can be related by positive scaling and common shift. For unequal numbers divide the new difference by the old, then choose a shift that makes the first entries agree. The second entries now agree as well. For equal entries a shift suffices. Different orders cannot be related in this way. Thus an answer unchanged by all such transformations is a function of the order. It might use only equality, ignore order altogether for a constant question, or depend on all three possibilities. This argument concerns what the answer can distinguish.

Now compare two times. Allow independent common shifts at each time but the same positive scaling at both. The within-time differences both acquire the same positive factor. Their ordered pair, considered up to this common factor, characterises the transformations. A comparison of the two differences can therefore tell whether the excess grew. The readings (2,0) followed by (4,2) have a steady excess. Follow (2,0) by (5,1) instead and it grew. In both histories the first channel exceeds the second at both times and both channels rose.

The sign of growth answers one question. It does not capture every invariant. Excesses (1,2) and (1,3) both grow but only the first doubles. A test of doubling is also unchanged by the allowed transformations. Allow the scale to vary separately at the two times and even that conclusion can fail. This qualifies the general reading of the earlier T09 and T10 results without disputing the cancellation calculation.

### A failure of identification does not mark the start of perception

A moving source and three lamps switched on in succession may give the same complete record. Any operation restricted to that record inherits the ambiguity. A recipient might follow one history, keep several open, make a mistake or obtain a further observation. Perceptual organisation could already have been involved in making this record available. A different task can require organisation even when only one history fits.

The earlier boundary examples show a limit to what the evidence determines. They leave the attribution of a perceptual role to be established separately. The same caution applies in reverse. Better outside information about which arrangement is correct need never change the perceptual work of a recipient that cannot use it.

## What should be retained from the earlier programme?

The durable gain is a way of challenging a proposed necessity. Give the exact question, remove the proposed contribution, find two cases that now agree in every available respect but require different answers, and then look for another arrangement that could preserve the distinction. A successful alternative defeats the necessity of the original means. An impossibility argument for the evidence available to all admitted alternatives is stronger.

See [the general condition](../papers/what-must-survive.md), [the source comparison](semantics-audit.md) and [the proposed episode record](../agenda/episode.md).
