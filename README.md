# Computational Semantics and Fable Inquiry

**What does Ada have to be able to distinguish before she can observe that something has changed?**

[Read the research report](reports/sensing-observing-perceiving/README.md) · [Download the PDF](reports/sensing-observing-perceiving.pdf) · [Find an experiment](experiments/README.md) · [Glossary](glossary/README.md)

Something at the top of a circle gives a strength of 2. In one history the same thing previously gave 1, 2 and 2. In another it gave 3, 2 and 2. Relative to its own earlier average, the new 2 is an increase in one case and a decrease in the other.

The question is how the earlier readings came to count as readings of **the thing now there**. In the [circle study](papers/what-got-stronger/README.md), an earlier observation of position affected which past entered a later comparison. Following an individual could supply the subject of a new observation. How a learner acquires or questions that way of following something remains open.

## Start with a question

| I want to know | Start here |
| --- | --- |
| What are sensing, observing and perceiving? | [Three questions about one event](reports/sensing-observing-perceiving/01-roles.md) |
| What difference does a second sense make? | [Sensitivity and the conditions for combining evidence](reports/sensing-observing-perceiving/02-sensing.md) |
| Can what Ada once used affect what she senses before the next question? | [The new comparison](experiments/sampling/README.md) and [what changes in the theory](reports/sensing-observing-perceiving/07-semantics.md#what-changes-when-a-habit-affects-sensing) |
| Was there another observation? What was it of? | [Occasions, reports and their subjects](reports/sensing-observing-perceiving/03-occasions.md) |
| What does it mean to belong together? | [Grouping](reports/sensing-observing-perceiving/04-together.md) and [following an individual](reports/sensing-observing-perceiving/05-individuals.md) |
| Where did earlier workers already learn or reason? | [Examples and their limits](reports/sensing-observing-perceiving/06-learning.md) |
| Which claims survive examination? | [Nine proposed requirements](reports/nine-preconditions.md) and [the three versions of the semantics](reports/semantics-audit.md) |
| What is missing for a prototype? | [First construction](reports/sensing-observing-perceiving/08-prototype.md) and [proposed tests](agenda/README.md) |

## Find the work

- [**Reports**](reports/README.md) bring studies together, record corrections and specify open questions.
- [**Papers**](papers/README.md) develop particular arguments, including *What got stronger?* and *What must survive a change of question?*
- [**Experiments**](experiments/README.md) hold fourteen collections of plans, procedures, checks and recorded cases. A calculation of possible histories is labelled separately from a test of a recipient.
- [**Glossary**](glossary/README.md) gives the working meanings. [Formal terms](glossary/formal.md) explain the tests and notation.
- [**Sources**](sources/README.md) identify earlier project editions, the relevant texts on the computational theory of mind and the limits of the review.
- [**Agenda**](agenda/README.md) gives the next enquiries and a [record for one episode](agenda/episode.md).
- [**Tools**](tools/README.md) check the evidence and rebuild the reading copy. [Adding a study](CONTRIBUTING.md) explains the conventions.

## What to test next

Can Ada keep a sound reading while giving up **one mistaken use** of it? In a proposed shutter study, one early reply rules out none of the present alternatives. The very same later reply requires opposite conclusions depending on what the early reply was. The [calculation](experiments/receipt-logic/README.md) establishes the difference a recipient would have to preserve. The [learner experiment](agenda/receipt.md) is still a proposal.

## Check a result

With Python 3.11 or later, run the following from the repository root. The checks work offline on the saved edition and temporary copies.

```sh
python3 -ISB tools/check.py
python3 -ISB tools/replay.py
```

Each investigation distinguishes what the designer supplied, what the recipient prepared and used before the relevant outcome, and what a later interpreter inferred. There is no objective to maximise. The records can support, qualify or defeat a claim.

*Research edition · 27 December 2026 · LLM-assisted. [Original paper and path changes](papers/what-got-stronger/README.md#where-the-first-edition-went) · [Separate Computational-Semantics reference project](https://github.com/aaronhepi76-hue/Computational-Semantics/tree/1fe1c1452b334591dbfba8f62c6268b98324b0fc)*
