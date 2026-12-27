# How to read the formal claims

[Working glossary](README.md) · [Source comparison](../reports/semantics-audit.md) · [Proofs](../papers/what-must-survive.md)

## A report of what?

| Formal word | Plain reading |
| --- | --- |
| Variable or port | A place in the description whose possible readings we can specify. Use a time where needed. |
| State | The aspects of a recipient or its surroundings that the description keeps at a given time. |
| History | One permitted course of events including the deliveries, intervening actions and faults relevant to the question. |
| Intervention or edit | A specified change to what produces a value or relation. A reader choosing old records with a certain outcome has made no such change to their causes. |
| Boundary | What is fixed around the comparison, such as lighting or where a contact starts. |
| Scope or contract | Which circumstances and changes the claim covers. The Fable texts use a contract of edits paired with boundaries. |
| Solution | One assignment consistent with the conditions in force. A setting that leaves no solution supplies no example of the effect. |
| Projection | The values one quantity, or a group taken together, can have among those solutions. |
| Masking | A dependence is hidden at one setting. A closed shutter can hide the effect of a lamp. Hold the shutter open on both sides of a comparison. |
| Downstream | A forward effect exists, and every required reverse comparison leaves the proposed source unchanged. Both directions need feasible comparisons. |
| Structural observation | The report lies downstream and an admitted change of reporting can vary the reading while preserving what is reported. Check the exact text and scope. |

**Example.** Let light reach a contact only if the lamp is on and the shutter open. A reporter copies the contact. With the shutter held open, vary the lamp. The report changes. Vary only the report. The lamp is unchanged. Reverse the reporting rule with the lamp fixed. The reading can change. These comparisons illustrate a direction and a reporting change. To make the scoped assertion one must cover all required reverse comparisons.

While that faithful contact reads dark, the lamp may still be on behind a closed shutter. The structural test is compatible with this ambiguity. The history connecting a report to its subject is yet another issue. [Chapter 1](../reports/sensing-observing-perceiving/01-roles.md)

## What can this evidence settle?

| Mark | Meaning |
| --- | --- |
| H | All histories the question allows |
| h, k | Two possible histories in H |
| E(h) | Everything this recipient could combine by the time in question |
| F(h) | The fact we are asking about |
| A(e) | All values of the fact among histories that could give the record e |
| M(h) | What remains available from earlier work |
| q | A later circumstance, question or reply |
| Y(h,q) | The exact response required then |

A **fibre** is just the group of histories giving the same evidence. An **invariant** is something left unchanged by each of the stated transformations. A **counterexample** is a permitted case in which a claim fails. A **witness** is an actual case or construction establishing the specific possibility in question.

- **Exact answer on a reading.** There is at least one compatible history. All compatible histories agree on this fact.
- **Exact answer throughout.** Whenever E(h) and E(k) agree, F(h) and F(k) must agree. This guarantees the existence of an unrestricted rule on attainable records.
- **Partial information.** Some alternatives are excluded, with several still open. Care is needed if none remain. The assumptions and the record then conflict.
- **Adequate retention.** Whenever M(h) and M(k) agree, Y(h,q) and Y(k,q) must agree for any q possible after both. For several acceptable answers, check for one common answer across the entire group.
- **Actual use.** No equality test above establishes it. Follow an influence to the operation, vary it independently, restore it, and check whether another route was carrying the same result.

A *deterministic* rule gives the same response to identical complete input and state. Adding a fresh random event cannot guarantee two incompatible exact answers to the same evidence. If the putative random input is correlated with the hidden fact, count that as possible additional evidence.

## What kind of warrant is offered?

**Deduction** follows from the stated assumptions. **Enumeration** checks a finite list. For it to exhaust a question we must show why that list contains every case of interest. **Replay** repeats a procedure and compares the records. **Reconstruction** checks a separately written version of specified rules. **Intervention on a copy** checks what a difference can affect in a particular construction. **Interpretation** assigns an intellectual role. **Proposal** states what should be tried next.

Empty evidence, a failed comparison and a demonstrated impossibility have different meanings. In every case name the recipient, scope and use. For a full argument see [What must survive a change of question?](../papers/what-must-survive.md).
