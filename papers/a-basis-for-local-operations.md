# A candidate basis for local operations

30 December 2026 · [The scope of the question](../agenda/candidate-basis.md) · [What has to survive?](which-parts-have-to-communicate.md) · [A grouping made in use](a-grouping-made-before-use.md)

## Where to begin

Suppose an event changes a detector without any immediate outward response. A later event has a different effect as a result. There has to be something that can vary, some means by which the first difference can still matter, and an occasion for it to affect a further operation. We have said very little about how to build one. In particular, calling the whole thing “memory” does not explain how a new connection comes to be used.

There are three different questions.

* Which work recurs, such as preserving two contributions for separate withdrawal?
* From which parts could we assemble a machine that does it?
* What must *every* suitable machine preserve or be able to affect?

A recurring job need not be an elementary part. A convenient part need not be indispensable. An indispensable distinction can reside in a pattern of connections without a cell carrying its name.

## One stock of parts, and what comes with it

Take finitely many local machines, with finite states, finite kinds of input and finitely many possible local effects at a step. A contact can stand for an internally delivered result as well as an external event. Keep the boundary of each local step explicit. Here is one choice for constructing them.

| Provision | Exact role |
| --- | --- |
| Distinguishable contact | Make a local difference available, encoded in one or more two-valued lines. Whether a low reading is delivered or silence occurs is a property of this boundary. |
| Retained bit | Hold its value until a local update replaces it. Its previous value is available to the update. |
| Joint operation | Given two bits return 0 only when both are 1. This is usually called NAND. |
| Connections | Let a result enter a specified later use. It may enter several, including another local update. Distinguish places of delivery and permit a return path where the construction requires one. |

Constant levels, initial contents, available contacts, their local order, the limits of a step and the facilities for delivery are grants. For a finite circuit, a local update reads old bits, lets a finite cycle-free circuit settle, then commits its new bits and enabled effects together. A return path crosses a store or delivery boundary. A changing contact during this operation would need a different account. No joint tick between machines is required. A receiving apparatus for a continuous quantity, an atomic write and a path which tells one inlet from another are substantive engineering provisions.

No primitive says “same object”, “group these observations”, “invent a rule” or “choose a useful conjecture”. Nor do we get contacts with correct identities by declaring lines to be different. Which line is reached is itself part of what needs explaining in some constructions.

## Rules of construction

1. **Use one result twice.** Fork a line to two inlets. With the same bit on both inputs of the joint operation, it negates that bit. Negating the result of a joint operation gives AND. Applying the joint operation to two negated bits gives OR.
2. **Distinguish and compare.** To recognize a particular pattern, negate the positions where the pattern calls for zero and take the AND of all positions. A pair of bits agrees when both are one or both zero. For longer names require agreement at every position. A supplied representation determines which comparison this effects.
3. **Let a result decide what can enter another operation.** For a control bit c, combine (c AND x) with ((negated c) AND y) by OR. If c is set, x gets through. Otherwise y does. Use an old retained bit for y and a new reading for x to write selectively. Apply the same construction to several addressed places. An address which changes during operation can change which old result a later step uses, with every physical route fixed in advance.
4. **Feed a consequence back.** A later result can alter a retained enable bit that controls the next contact. A detector can clear its readiness on a high reading and rearm on a low one without reporting the low. A bounded sequence of such updates can also be laid out as a forward chain. This behaviour alone does not establish a literal loop in the apparatus.
5. **Preserve a relation.** In a finite construction one can give a bit to each initially permitted row. Keep a row only while it agrees with every pin. Enable a value if some surviving row has that value there. Use the *same* row for several tests that require the same assignment. Two tests each succeeding on some row need not succeed on any one row together. This device is expensive and often unnecessary. A separate construction using [counts and connections](a-grouping-made-before-use.md) illustrates why.
6. **Recover after a change of conditions.** If a named restriction can be withdrawn, keep its contribution, or information sufficient to reconstruct the effects of removing it. For each row take the AND over restrictions of “inactive or admits this row”. Change an active bit and recompute. Simply clearing failed rows irreversibly loses possible restorations. Nothing here determines which restriction *ought* to be withdrawn.

These are constructive examples. There are other choices of parts. Stable attentional selection, a single continuing individual or persistent identity across two unnamed inlets has not been assumed as a consequence of the examples.

## What can be established in general?

**Construction.** Any given finite deterministic local transition, including the output it is to deliver, can be assembled from the same stock. Encode each local state and input with finitely many bits. Recognize every allowed pair of old state and contact as above. For each new-state bit, take the OR of just those recognizers for which that bit should be set. Do the same for message, destination and enable bits, using constants where necessary. Unused encodings can have an explicit default. Store the result. This gives exactly the specified step on all admitted inputs. More copies of the same parts suffice for each finite size.

Connect these machines at the named delivery points, preserving the original scheduling possibilities, initial state, channel behaviour and acts. Induction on a finite sequence of local steps gives the same encoded state and the same deliveries at those boundaries. Setting a named delivery to a different admitted value before its consumption is covered, provided this edit and its continuations are within the local specification. Internal edits at an undeclared point are **not** covered. A route that had to be open to intervention has to be preserved or exposed explicitly. A device producing the right last bit without making the required delivery need not meet the specification.

This result assumes one bounded finite list of effects per local step in each installation. Simultaneous writes by several agents to a shared cell require an order or a joint operation with a specified law. Arbitrarily long external queues can supply extra memory. They are not created by a finite circuit. For an account of a fixed interpreter with extensible storage see [the earlier construction](a-machine-for-many-senses.md). This finite construction by itself shows neither why a recipient has a particular law nor that it can assemble a new program. An investigator can encode an entire answer table in its wiring.

**Indispensabilities under restrictions.**

* If two admitted histories require different subsequent effects after the same continuation, *some accessible difference* must persist until use. With all other traces, outside sources and opportunities for reconstruction closed, two identical states give identical effects by induction. This conclusion changes when a new contact can disclose the difference. It does not require a memory organ.
* If varying a remote contact alone must alter a result, some route of influence is necessary. Include the environment, available timing and common causes of access in the account. For an exact job we can give [both directions of the test](which-parts-have-to-communicate.md).
* If every operation is restricted to copying, constants, negation and exclusive OR, every bit at a fixed step is a sum modulo two of inputs and a constant. This remains true through stores under a fixed input-independent schedule, by substitution. Compare four cases 00, 01, 10, 11 with all else held fixed. Each input bit and each constant contributes an even number of ones in total. AND produces exactly one. Some additional ability is necessary for that job. An input-dependent decision to take an extra step could itself supply that ability. No particular gate has been forced.
* Suppose a single delivered bit has to affect two separate sinks. In a finite arrangement where each result has **one fixed possible successor across inputs and executions**, each operation produces only one result, and there is no reread, source repetition, common exposure, timing channel or other side effect, follow the unique possible successor at each stage. Only one terminal sink can lie at the end of this chain. Reading a store twice, changing a state while sending an output or broadcasting relaxes the restriction. So does input-dependent routing. The first proposal said too little here. Initialize two terminal bits to (0,1). On input 0 toggle the second, on 1 toggle the first. One pulse per execution leaves both bits equal to the input. Neither sink detects silence. Both outcomes depend on the input even though no pulse is copied.
* A fixed directed acyclic arrangement with a bounded number of single-use steps per influence cannot preserve a difference through arbitrarily many **successive transfers**. That statement does not rule out a retained value read once much later. Recurrence, fresh storage, renewed contact and unrolling for a bounded task have to be distinguished.

These arguments are conditional. In particular they do not make every enduring regularity an elementary ability, or fix the number or order of anatomical modules.

## What this says about the three roles

A sense is the route by which some conditions can make a difference to a recipient, with its limits and possible changes of readiness. An observation is a particular automatic determination made with what has become available, for example that the new signal matches an earlier one. A perceptual arrangement lets such determinations constrain what further operations can do together, for example which other position is affected when a value arrives. A signal comparison can presuppose an already available way of keeping its two terms apart. That distinction can be supplied at a contact or itself be the result of earlier perceptual work.

These are proposed ways to identify contributions in a construction. A single process can play several roles. A pair of readings forced to agree by an examiner's calculation need never have been compared in Ada. A comparison already made can fail to reach the activity where it would matter. A challenge to this account would be a case in which assigning these roles predicts a particular dependence yet changing only that dependence leaves the use intact with all proposed alternative routes excluded.

The [Semantics](../sources/README.md#computational-semantics) distinguishes capacities available to a thinker from the terms used to evaluate its work. Its discussion of particular connections and later use in parts X and XIII suggests a test. Identify what made a specific connection available and where the very result was used, with the background operations held fixed. It does not follow that the stock here suffices for the invention of a problem, an explanation or a criticism.
