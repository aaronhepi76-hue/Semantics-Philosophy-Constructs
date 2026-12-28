# Computational Semantics and Fable Inquiry

[**Resume the inquiry**](memory/README.md) · [Clarifications](memory/clarifications.md) · [What changed](memory/changes.md) · [Find prior work](memory/studies.md) · [Working instructions](AGENTS.md)

**What does Ada have to be able to distinguish before she can observe that something has changed?**

[Theory supplement](reports/whose-past/README.md) · [Research report](reports/sensing-observing-perceiving/README.md) · [Second edition PDF](reports/sensing-observing-perceiving.pdf) · [Find an experiment](experiments/README.md) · [Glossary](glossary/README.md)

Something at the top of a circle gives a strength of 2. In one history the same thing previously gave 1, 2 and 2. In another it gave 3, 2 and 2. Relative to its own earlier average, the new 2 is an increase in one case and a decrease in the other.

The question is how the earlier readings came to count as readings of **the thing now there**. In the [circle study](papers/what-got-stronger/README.md), an earlier observation of position affected which past entered a later comparison. Following an individual could supply the subject of a new observation. Which part of that history was indispensable?

**Now suppose the new strength is 4.** Either average is lower. The increase follows even if we cannot say which earlier history belongs to the thing now at the top. [Does Ada have to know which one it was?](reports/whose-past/README.md) asks where identification matters, and [what could refute our account](reports/whose-past/criticism.md) of how a recipient makes the comparison.

## Continue from the latest studies

[**Which opening supplied the reading?**](reports/late-reading/README.md) · [Try the two histories](reports/late-reading/Try-the-timing.html) · [Pinker and the engineering of perception](reports/late-reading/pinker.md) · [Predictions and replay](experiments/late-reading/README.md)

[**What can an illusion tell us?**](reports/illusions/README.md) · [Try the comparisons](reports/illusions/Try-the-cases.html) · [Predictions, controls and replay](experiments/illusion/README.md)

[What can perception pass on?](experiments/moving-lights/README.md) → [Two visits](experiments/second-use/README.md) → [A later sample](experiments/connected/README.md) → [The contact survey and Colab notebook](experiments/contact-survey/README.md)

[Try the interactive cases](reports/examples/README.md) · [Find an old title or a reused result](sources/path-guide.md) · [Read the papers in order](papers/README.md)

## Start with a question

| I want to know | Start here |
| --- | --- |
| What are sensing, observing and perceiving? | [Three questions about one event](reports/sensing-observing-perceiving/01-roles.md) |
| Do two observations use one connection formed earlier? | [A counterexample](reports/whose-past/criticism.md#what-if-both-answers-change-together) and [a proposed test](agenda/whose-past.md) |
| What did the earlier studies actually record? | [Worked cases](reports/whose-past/records.md), [psychology and neuroscience](reports/whose-past/human-evidence.md) and the [source collection](sources/observation-archive/README.md) |
| Can Ada find out about an external expression by evaluating her own? | [Three arrangements with the same two replies](reports/whose-past/symbolic.md) |
| What difference does a second sense make? | [Sensitivity and the conditions for combining evidence](reports/sensing-observing-perceiving/02-sensing.md) |
| Can what Ada once used affect what she senses before the next question? | [The sampling experiment](experiments/sampling/README.md), [the later habit study](experiments/habit/README.md) and [what changes in the theory](reports/sensing-observing-perceiving/07-semantics.md#what-changes-when-a-habit-affects-sensing) |
| Was there another observation? What was it of? | [Occasions, reports and their subjects](reports/sensing-observing-perceiving/03-occasions.md) |
| What does it mean to belong together? | [Grouping](reports/sensing-observing-perceiving/04-together.md) and [following an individual](reports/sensing-observing-perceiving/05-individuals.md) |
| Where did earlier workers already learn or reason? | [Examples and their limits](reports/sensing-observing-perceiving/06-learning.md) |
| Which claims survive examination? | [Nine proposed requirements](reports/nine-preconditions.md) and [the three versions of the semantics](reports/semantics-audit.md) |
| What is missing for a prototype? | [First construction](reports/sensing-observing-perceiving/08-prototype.md) and [proposed tests](agenda/README.md) |

## Find the work

- [**Reports**](reports/README.md) bring studies together, record corrections and specify open questions.
- [**Papers**](papers/README.md) develop particular arguments, including *What got stronger?* and *What must survive a change of question?*
- [**Experiments**](experiments/README.md) hold collections of plans, procedures, checks and recorded cases. A calculation of possible histories is labelled separately from a test of a recipient.
- [**Glossary**](glossary/README.md) gives the working meanings. [Formal terms](glossary/formal.md) explain the tests and notation.
- [**Sources**](sources/README.md) identify earlier project editions, the relevant texts on the computational theory of mind and the limits of the review.
- [**Agenda**](agenda/README.md) gives the next enquiries and a [record for one episode](agenda/episode.md).
- [**Tools**](tools/README.md) check the evidence and rebuild the reading copy. [Adding a study](CONTRIBUTING.md) explains the conventions.

## What remains open

Can Ada withdraw a particular use of an accurate reading while retaining the reading itself? In [one timing study](reports/late-reading/README.md) a real interval of five ticks survived even when neither delivery took five ticks. [The next proposal](agenda/README.md) returns to the earlier shutter question with a connection made by the recipient. It asks what survives after a new contact rules out a common duration.

A separate question remains. When two answers change together, did Ada use one earlier connection twice? She could have kept the displays and calculated each answer separately. The [proposed return trip](agenda/whose-past.md#why-a-return-trip-helps) asks what would contradict these accounts. The [shutter calculation](experiments/receipt-logic/README.md) and the [proposal about withdrawing one use of a reading](agenda/receipt.md) belong to a later enquiry.

## Check a result

With Python 3.11 or later, run the following from the repository root. The checks work offline on the saved edition and temporary copies.

```sh
python3 -ISB tools/memory.py check
python3 -ISB tools/replay.py
```

Each investigation distinguishes what the designer supplied, what the recipient prepared and used before the relevant outcome, and what a later interpreter inferred. There is no objective to maximise. We use evidence to try to refute conjectures. Agreement with a prediction gives the conjecture no justification.

*Research edition · 28 December 2026 · LLM-assisted. [Original paper and path changes](papers/what-got-stronger/README.md#where-the-first-edition-went) · [Separate Computational-Semantics reference project](https://github.com/aaronhepi76-hue/Computational-Semantics/tree/1fe1c1452b334591dbfba8f62c6268b98324b0fc)*
