# Was a comparison passed on, or made again?

29 December 2026 · [Question and scope](act-on-the-result.md) · [Copy result](../papers/what-a-pair-can-carry.md) · [A relation under different forms](../papers/making-a-relation-available.md)

## What we think

Any record from which an arbitrary reader can recover a specified family of answers must separate inputs requiring different answers. This was [already known](../papers/what-must-survive.md). With binary entries, independent inputs and restrictions involving at most two entries apiece, much more follows. Every old input essential to those answers has to be copied somewhere, possibly inverted. A procedure which can obtain just one bit about a chosen comparison then cannot always act correctly. Adding an idle state in the right places can make the result available as a single bit. It can also be borne by a relation between two bits without a fixed letter for either answer.

The arguments are already written. These checks seek counterexamples and mistakes in applying them. The examples in the papers and the small cases below are known by derivation. Numerical agreement gives them no epistemic warrant.

### What would conflict with the static account?

1. A total relation between independent binary inputs and possible binary records, closed under coordinatewise majority, which allowed exact recovery on every form without an essential copy. Also check the stronger claim of a legal common filling for every group agreeing on the copies. Examine every relation with two input and two record bits and some further shapes. Compare literal wires directly with the information an unrestricted reader could recover. Include variable extra bits and constrained inputs as negative controls. Check the separate limit on a single fetch when an arbitrary later reader has a perfect selector.
2. A pair construction with any hidden binary entries and only one extra three-state place which gave a binary difference report or merged even one of its equal-answer pairs while preserving exact reading. The proofs remove binary entries. Test the reduced cases independently. Establish the exact coverage by boxes for a single report, compare all direct fillings of the two-place construction and try to remove an operative link. Treat the proof, not any bounded enumeration of diagrams, as the basis of the universal claim.
3. An error in the preservation test on small examples. Check the three-letter reply graph with and without permission to fix the key input, the four-bit even relation without pins and after giving a reference, and the comparison construction on three or more marks. Enumerate the actual permitted combinations for small sizes independently of the claimed implication. Try to separate an outlet bearing a native value from two entries bearing a relation. Inspect the empty-relation convention. A graph with an extra target row can disprove the proposed wiring. A defect in one wiring need not refute the impossibility or general existence argument.

## What exactly would count as a use?

Give two separately presented pairs of old bits. Let d be 0 when the two entries of a pair agree and 1 when they differ. Their division into pairs, and the ability to address them again, are supplied. Prepare a record, isolate it from the old operation and only then supply an independent directive. This directive says which **one** of the two old comparisons to use. An independently variable contact t enables or masks a change. The action is right if t and the selected d are both high. It is left otherwise. Inspect the actual route to two sites with independently set contents and the incoming letters that select it, including when both sites return the same final value. Each preparation can be used once. Use matched repetitions for the other selections.

Supply and check the selecting, reading and acting machinery first. Preload the full range of relevant record values. Keep the selector independent of the old entries. Reading a second address on the basis of the bit just obtained consumes a second access. The reader is allowed to compute. Its local transitions, including applying t, are **separate grants**. Permit no other setting, silence, variable readiness, time signal or accessible log to inform it of an old value.

Hold the [interpreter](../experiments/one-machine/evidence/host.py) fixed. Supply the following different producers or readers. Record complete accessible local configurations at the cut. Every state or pending message which can vary with history and affect the later use must be accounted for. A history-dependent state left elsewhere without a permitted path is not part of what the reader can get.

* **One bit.** Two drivers per pair. Driver i receives the first input and then the second. It sends idle unless the first equals i. Otherwise it sends the second value. The join accepts the active value from driver 0 or the inverse from driver 1. Save exactly that bit for each pair. These directed transitions, a place for idle, a join, an inverter, fan-out, timing and storage are supplied. Their stable values should satisfy the static pair construction. The transitions themselves have more than two places. No claim that a static constraint performed the procedure.
* **Originals.** Retain the separate entries. Read two bits for the selected pair and compare after selection. All ordinary acts can coincide with those in the first case.
* **A relation.** Give an extra freely variable reference bit r for each pair before storage. Deliver r and the bit r XOR x XOR y on separate wires. Supply the directed three-input rule explicitly. Allow the same later reader as for the originals. At fixed x,y each of the two forms for the comparison should be attainable. At either single outlet both bits remain possible for either result. At the joint outlets the result is fixed. The new arrangement can agree with the originals even in every ordinary reading of those outlets if r happens always to equal x. Allow r to vary independently.
* **A hidden read in an address.** Save the first bit, the second, and the inverse of the second. Use the first to select which of the latter two to read after selection. The final line should give precisely the same d as the one-bit version. If we measured only that line, even changing its delivered value would miss the different time and cost of the comparison.

The first preparation should be the same at the recipient for 00 and 11 and likewise for 01 and 10. The raw preparations should differ. At a fixed old pair, changing r should change both stored bits and leave the delivered comparison unchanged. Reverse either stored bit alone and the result should reverse. Reverse both and it should be unchanged. Test the corresponding changes at the two raw stores. This last agreement by itself could not locate the origin of the comparison.

### Stronger rivals and changes

Hold the old entries and all other deliveries fixed. Replace one stored answer after the sender has finished, then both. Check the actual read, the valve before and after masking, and the route. Hold all stores fixed and change the final answer at the actuator's inlet in the one-bit and address cases. Test both possible values. Look for a surviving difference, including after masking. Check each independent pair, both settings of t, all four site contents, all input pairs and all relative references on ordinary trials. Smaller explicit sets suffice for the separate outlet changes if coverage is named.

A value carried in a changed disposition to act can do the work. Merely obtaining the exact direction cannot establish where a comparison took place or whether a message crossed a wire. For a claim about this particular machine, inspect the actual operations on the path, delivery and read before the final route. Verify the absence of a fresh path to a sealed producer. The clock of the examiner, choice of wires and any pinning of inputs are provisions. Causal direction is claimed only for the named edits in this acyclic use.

If the ordinary reports disagree, check the supplied actuator, addresses, transport and preparations before drawing a conclusion. A legal one-bit access independent of all other old information that worked on the raw storage with all inputs independently variable would contradict the lower bound. A successful candidate with an address chosen by another old bit would change the premise. If the final histories coincide, preserve that failure to distinguish the constructions on those observations.

### Further limits

This study asks what can be *built* with a stock of parts, including a case that cannot be built within a stated restriction. It grants the particular agencies which put them to work. A working assembly with the desired law supplied in its wiring cannot show how a new class of relations originates or how a receiver discovers the pairing. No performance measure or objective is involved.

## Tightened before construction after abd5b23

“One bit” in the lower bound means a fetch of **one already fixed binary entry**, with no further old information on any route. Counting only the bit on the line after a calculation would miss what was fetched.

The relative pair has two distinguishable production histories. Build both.

* Compute d = x XOR y, then transmit r and r XOR d.
* Compute u = r XOR x, then transmit r and u XOR y.

Use a separate delivery for the intermediate result in each case. Vary all three source values, trace the actual deliveries and replace the intermediate by a fixed 0 or 1 while leaving the rest unchanged. A reversal alone flips the resulting comparison in both cases. A fixed replacement b should give b as the subsequent comparison in the first and r XOR b XOR y in the second. When r differs from y this separates them. Examine the exact operations before crediting either intermediate. Without intervening there, both arrangements should agree at the stores and all later uses, even under the same changes to stored bits. Use the two old entries in the same order at the inputs of both preparations. Credit a distinct earlier mark only when it occurs.

For the address construction change the second entry and the separately stored inverse independently. With first entry 1 only an edit to the inverse, of those two, should alter the delivered comparison. With first entry 0 the roles should reverse. Replacing the first stored entry alone on a coherent preparation should select the other address. Check the selected path and the gate even where no outward change results. A change below the final delivery must leave the preceding read and its address intact under the declared cuts.
