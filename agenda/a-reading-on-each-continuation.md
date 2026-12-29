# Does agreement within every sequence carry over to different continuations?

29 December 2026 · [Private marks](../reports/private-kinds/README.md) · [What survives a use](../papers/continuing-access.md) · [Unknown starting sites](../papers/before-the-next-movement.md)

## Why this now?

A change of convention can leave every comparison between earlier and later reports intact. In the arithmetic part of the last apparatus, a wrong parity followed by an uninterrupted stream of digits would reverse every later parity. Reversing all the marks under consideration preserves equality between them. It need not preserve their amounts or their relation to a report before the reversal.

A construction may later combine readings from two copies of an operation at the **same old state**. This gives a precise meaning to a comparison between two continuations without attributing a question, an intention or an explanation to an automatic component. An investigator replaying the operation is not by itself an internal copy.

**Suppose the pattern of agreements and differences within every possible sequence of reports is unaffected by the initial state of a sensor. Must the agreement or difference between the reports following two different continuations from the same starting state also be unaffected?** If not, what property of the sensor makes the difference?

## What counts

Take a nonempty finite set of states with deterministic operations defined everywhere. All finite sequences of them are permitted. There is a mark at each state. Different states can have the same mark. Every starting state is admitted. After a fixed sequence the machine has a well-defined state and hence a mark. There is no uncertain event alignment within this question. We isolate the operation of one sense, which can itself consist of many parts.

* In the first comparison we include a report of the **initial** mark as well as one after each operation, and compare marks at any two points on the one sequence. Include the empty sequence. The incoming operations are held fixed across initial states. The whole repetition pattern must be independent of the start. We do not require a named mark to be constant across starts.
* In the second comparison take two sequences, which may be empty. Begin them at exactly the same state in each case. Compare the marks reached at the two ends. Then vary that common starting state. The copies share a reporting convention. No independent renaming of the two copies is permitted within this comparison.
* Compare full state access with a coarser mark. Ask which result survives if there is **no** report before the first operation, as in the original arithmetic inlet. A conclusion requiring that extra initial report must say so. When the initial mark is unreported both continuations must be nonempty. There is no report to compare on an empty continuation. Literally running two copies at a specified old state requires some way to start them there. Determining whether the two reports would agree can require much less. For example, the final parity in the arithmetic inlet is the initial bit added to the parity of the digit sum, taking the result modulo two. When comparing two streams from a common start, the initial bit cancels.

## Closest work and what could defeat the question

Earlier work describes later readings that consume earlier access, reports after an unknown start, private renamings and an answer that changes with a further pair of inlets. Here the order and law of the operations are fixed. The issue is whether a variation in the starting state hidden from every comparison **along an individual path** can still matter across paths. It would be a mistake to treat the existence of a summary adequate for single-path answers as establishing that a particular recipient makes comparisons across paths.

We should stop at a deduction if the distinction is already settled. Seek an exact condition or a decisive separation first. A trial of a new mechanism would require a separate claim about actual access and use. A demonstration in which the examiner silently executes the second continuation and hands over the comparison would not do.
