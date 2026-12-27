# What would we have to add to Computational Semantics?

*Comparison of three texts and the evidence required by a first construction · 27 December 2026*

[Report, chapter 7](sensing-observing-perceiving/07-semantics.md) · [Source identities](../sources/README.md#computational-semantics) · [Next work](../agenda/README.md)

I would keep the distinction between an account of what would establish a claim and a process by which a thinker could come to do the work. A theorem may establish the first while a design still owes us the second. This document proposes research questions and clarifications. It edits none of the three texts.

**CS** means the working manuscript *Computational Semantics*. Line numbers below count blank lines. **First Fable** means the author's revisionTF text in its [archived form](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics_first_text.md). **Repository Fable** is the [later public revision](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics.md). Links to that project all use the same revision. Its public status within that project gives it no priority over the separate working manuscript for the present enquiry.

## Observation and scope

**CS II, lines 168 to 193.** The location where one can make a setting is part of the design. The direction of an effect must then be shown. There must be feasible comparisons in both directions. At least one forward change has an effect, and the reverse comparisons required by the claim must have none. A change in the reporting relation can alter the reading with the source fixed. A particular setting of a third input can reveal a dependence. Filtering cases after reading their common outcome can produce a spurious one.

Three details prevent loose use of the criterion.

1. Changing an equation by adding an incompatible condition can leave no possible case. An empty comparison does no work.
2. If a current read affects a later state, distinguish the two times. Showing no effect on the present source does not rule out later feedback.
3. State what counts as a change in reporting. An intervention that sets a report to a constant for a direction test might itself qualify under one reading. Check whether the formalism treats it as a reporting change before using a separate test.

[First Fable, lines 131 to 142](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics_first_text.md#L131-L142) uses the organisation's wider set of edits for the reporting clause. [Repository Fable, lines 135 to 150](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics.md#L135-L150) and [amendment 2.06](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/spec/05_revision/batch_2/03_amendments.md#L154-L167) place it in the particular contract. Here a contract is the list of admitted changes paired with their circumstances. The revised clause speaks of changing the relation. The working text speaks of the capacity to change the reading. Distinguish changing a rule somewhere from changing an attainable reading here.

**Implementation to check.** The existing checker reads [contract pairs](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/src/fable_harness/kernel/roles.py#L3062-L3089) for [direction](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/src/fable_harness/kernel/roles.py#L3426-L3440). In the [observation loop](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/src/fable_harness/kernel/roles.py#L3674-L3695) it ranges over reporting edits and boundaries of the organisation and compares possible values. I see no separate membership check there. This is source inspection. It establishes no incorrect verdict on any particular input. Upstream restrictions, the representation of permitted changes and which text this implementation targets have to be checked.

**Discriminating test.** Keep the same admissible direction evidence. If the representation allows it, admit a tagged reporting change in one contract and keep it solely outside a narrower contract. First rule out any other qualifying change in the narrower contract. Check which comparison a verdict actually uses in each. Also include a change of reporting relation that cannot change values on this restricted boundary. Record a missing comparison separately from a demonstrated failure. No Ada finding in this review depends on this proposed test passing.

## What a reading settles

**CS VII, 743 to 807.** Compare [First Fable](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics_first_text.md#L419-L425) and [Repository Fable](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics.md#L447-L453). An attainable record settles a feature where all admitted histories compatible with that record agree. The feature can be a relation between two variables, even if neither variable is individually determined. Reworking an existing record can make a consequence available to an operation that lacked it. No extra outside observation follows.

**Add to a study record.** Give the content, the means of access, when a first effect occurs, what remains available jointly, and the claim still left open. Include opportunities that were missed or could not be recognised. The [occasion cases](../experiments/occasions/README.md) and [late-evidence cases](../experiments/late-evidence/README.md) distinguish renewal, fresh arrival, later delivery and another use. A record of one can be mistaken for another.

## What it is about

**CS IV, 289 to 291 and 325 to 381.** The history relating a report to its subject matters. An examiner can pair two lists after the fact. Establishing the relation for a recipient can instead require tracing selection or construction directed at that subject. Look for a difference made by the pairing itself when separate effects of the two lists are preserved. Distinguish what the device was set up to register, what can now affect it and what it is now taken to report. These can diverge through malfunction or a change of use.

**Open.** A lamp and a contact can both affect the same report. A passive switch can reproduce the clerk's local responses. Having supplied a reporting relation, we may still owe an account of what makes it a primitive judgement for this recipient and what fixes its subject. Demanding justification here would make a first observation depend on a later intellectual ability. Equating every passive effect with a judgement would decide the question by vocabulary. The [four-claim study](../experiments/subjects/README.md) gives tests of dependence. It supplies no universal test of primitive judgement.

## Individuals and simulation

[First Fable](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics_first_text.md#L212-L222) and [Repository Fable](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics.md#L228-L238) describe a thinker with continuing individuals and an organisation capable of working out consequences involving them. Which actual systems have these organisations remains open. The [challenge to the explanatory claim](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics.md#L733-L738) is explicit. **CS IV, 293 to 303 and 383 to 393, and XV, 1527** allows work on relations among readings without identification of enduring objects. Separate the jobs for which a persistent subject is required from a universal claim about thinking.

**CS derivation 10, 1648 to 1682.** Under a fixed cover the opening views are compatible both with stopping in the hidden place and with going on. The model can answer a conditional question once a stop is specified. It has no basis in those views alone for asserting the hidden stop. Its history of construction and use is stipulated. Compare the [earlier bridge study](../sources/README.md#bridge-and-roles), in which direction was visible before a different gap, and the [circle study](../experiments/what-changed/README.md), in which one assignment entered a later comparison. Do not transfer a result between these different covers.

Changing which thing a stop affects can alter the account (CS 1682). Changing all names and addresses together can preserve it. For the related distinction between redirecting a displacement and uniformly recoding the changes see [the first version](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics_first_text.md#L757-L769) and [the public revision](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics.md#L833-L847). To study an individual, distinguish renaming, moving, interrupting access, exchanging sources and changing only the proposed continuation.

**Proposed qualification.** Where explanation of this dependence needs continuing subjects, specify the distinction that has to be maintained and the substitutions under which it survives. Where consequences can be calculated directly, show which changes the calculation covers. Neither a computation of alternatives nor a simulation of motion entails a developmental history in a simulated physical world. [Human evidence and limits](../sources/README.md#human-evidence)

## Access, construction and survival

**CS VIII to X, 898 to 957, 1009 to 1078 and 1092 to 1123.** A receiving operation can be examined by varying the opening separately from the content. A newly prepared test may be present while an identical test made by someone else is the one actually consulted. This is the force of the two-card example at line 1111. The question concerns the path of this contribution, even when the final descriptions agree.

**CS XIII and XVI, 1396 to 1422, 1709 to 1734 and 1870 to 1902.** The conditions for retaining answers depend on circumstances of return. With unrestricted encoding, fixed exact questions and no further help, different lists of later answers require separately distinguishable retained states. Restricted questions and several admissible replies require a different comparison. [Proof and qualifications](../papers/what-must-survive.md)

**Proposal.** In addition to adequacy for answering, specify the challenges a use must survive. In the [shutter calculation](../experiments/receipt-logic/README.md) two first replies leave the same four current alternatives. They demand opposite conclusions after a common second reply. Adequacy for storing the current alternatives therefore fails as a condition for retaining that future ability. This is an application of the earlier principle, with a concrete missing distinction.

## A difficulty, a conjecture and a reason to change

**CS 395 to 403, 959 to 999, 1011 to 1019 and 1209 to 1239.** An unexpected reading may affect a practice. For criticism, identify what is challenged, the alleged defect, its grounds and how they bear. Then ask whether the issue was entertained, whether it holds, and what in the response it changed. A successful change may be accidental. A genuine objection may leave practice unchanged. Compare [the first text](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics_first_text.md#L478-L490) and [the revision](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics.md#L516-L542).

[Repository Fable, line 35](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/claude_fable_semantics.md#L31-L38) and its [construction audit](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/audit/15_construction_side/00_summary.md#L42-L60) raise a problem about questions still being formed. **CS 252 to 269, 1080 to 1092 and 1125 to 1155** already allows partial commitments and consideration of how a question can emerge from what someone is doing. Ambiguity can matter to one undertaking and leave another undisturbed. That older audit cannot be transferred in full to CS. The missing example is a process that actually brings this threatened reliance under examination.

## The separate constructor

The [project ledger](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/spec/04_decision_brief.md#L1996-L2038) records a later build with procedures for making accounts, two critics, retained alternatives, six procedures for recombining material and a search for a case that would distinguish accounts. It supersedes an earlier description of what had yet to be built.

In the [reported main run](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/spec/06_constructor_bridge/00_index.md#L378-L429), 18 of 104 proposals met the stated retention condition. They described one mechanism. None of the retained proposals came from the six recombination procedures. Earlier examples contained closely related material. The authors identify no route in this build by which a refutation affected the content of the next proposal or test. The [later check of recorded reads](https://github.com/aaronhepi76-hue/Computational-Semantics/blob/1fe1c1452b334591dbfba8f62c6268b98324b0fc/semantics/spec/06_constructor_bridge/00_index.md#L431-L463) covers what was declared. It cannot by itself show that every actual influence was declared.

These are reported results from a different apparatus. I did not run that project in this review. A construction for checking claims is valuable even when the question, alternatives and test are supplied. The report is entitled to no stronger claim about Ada on the basis of that construction.

## What I would ask of a constructive addition

1. Give a case in which a registration counts for this recipient as concerning one event. Show what a locally matching switch leaves unexplained.
2. Show how an occasion or an individual can become available for further observation when neither the identity nor the answer arrives as an input.
3. Show which earlier preparation first made a comparison deployable. Preserve its use, block it, restore it, and repeat the comparison under altered appearances.
4. Trace how a challenge to the assignment of a sound reading leaves another use intact. Show why this objection changes the next test.
5. Show what made the reliance matter to the continuing learner. Check a matched case in which it does not matter.

These are open requests for evidence, with progressively stronger conclusions. One unsuccessful construction cannot decide that such a process is impossible. One working construction cannot decide that it is necessary for every thinker.
