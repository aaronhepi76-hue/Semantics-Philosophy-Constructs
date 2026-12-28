# Fable Inquiry | Revised scaffolding

Computational Semantics and Fable Inquiry, 26 December 2026

## 01   What did Ada contribute?

*The revised scaffolding*

If I give Ada two marks, have I also given her the connection between them? That depends on what else I gave her.

Suppose a light appears twice. If I give Ada both appearances already filed under one continuing light, I have supplied that grouping. If they arrive separately, I still need to find out what, if anything, joined them. It could be a rule I supplied, a relation she formed earlier, or a connection I alone saw when I read the log.

An earlier objection was that the first experiment had assumed a machine that could already record observations, actions and consequences. I would keep that objection. Even a record that looks simple can contain the answer to the question we meant to ask.

### What I would change

I would keep the nine questions in the original scaffolding. I would remove the requirement to settle them in order. If a later act depends on an earlier distinction, we should be able to say which distinction, when it was needed and what would have been impossible without it.

For instance, Ada might distinguish two uses of a flash without having worked out how to track a moving object. She might also track an object perfectly by applying a rule I supplied. Either finding would matter. They would answer different questions.

> **Where I would go next**
>
> Can an earlier activity lead Ada to separate two requirements that she has so far treated together? Can we see her use that distinction before she receives a reply that reveals why it matters?

I would start with the two lamps on page 6. We know what the earlier workers received, exactly where one was restricted and what the other prepared before the reply. We can therefore vary the earlier activity while giving the two new readers identical equipment.

Reading order   |   Pages 2 to 4 examine sensing and perception. Pages 5 to 7 trace the work. Page 8 gives the nine questions. Pages 9 and 10 set out the proposal and its limits.

*Sources and scope*<br>
Author’s revisionTF.md, Part X. Original report, sections 1, 3 and 5.

## 02   What would count as perceiving?

*Sensing, observation and perception*

Take a light that appears first in one place and then in another. Three questions arise even if the same process answers all three.

| Question | What to look for in the record |
| --- | --- |
| Sensing | Which changes could affect Ada through this contact? A detector can respond to a range of light. Above its limit, two brightnesses may produce the same reading. |
| Observation | What does Ada take to be the case here, on the strength of what arrived? For example, she treats this place as lit now. We need to show what the report concerns and how she takes it up. |
| Perception | Which occurrences does she take to belong together, and to what? She may treat the two appearances as successive positions of one light. We can ask what changes if that grouping changes. |

Reception can be passive even when a mechanism transforms the signal. An observation can be active entirely within Ada. She need never announce a decision. She could retain a judgement for later comparison.

### What must the arrangement allow?

It must let through the differences a later activity needs, keep apart occurrences that must remain distinct and preserve enough of their relationship for them to be brought together. If an earlier result changes a later exposure, we also need to trace what returned, where and when.

> **A limit on the claim**
>
> Those are conditions on the work to be done. They leave open which part compares, who supplies the grouping and whether Ada can revise it. Feedback that adjusts a detector can occur without Ada recognising a difficulty.

*Sources and scope*<br>
Earlier study What Ada needs to perceive. Dossiers 01 and 02. These are working distinctions.

## 03   When does another sense help?

*What a reading can settle*

Fix the question, the possible histories, the recipient and the moment by which the distinction matters. Then compare what actually reaches that recipient.

If two histories give Ada the same evidence by then and require different answers, a fixed rule using that evidence alone must treat them alike. Even a guess that sometimes succeeds cannot guarantee the right answer in both.

Conversely, if every history with a given record requires the same answer, we can assign that answer to that record. This proves that a rule exists on those records. Ada may lack the rule, the time to apply it or any reason to do so.

> **One sense, two senses or many**
>
> An extra contact adds a distinction for this question if it separates previously indistinguishable histories that require different answers. For certainty, every conflicting pair must be separated. A duplicate sent by another route can help when the first route fails.

### Three records with the same number of possibilities

A lamp is observed three times. The middle message is lost. Each remaining message gives total light and a detector reading. Was the lamp on at the end?

| First | Last | Lamp off | Lamp on | Settled? |
| --- | --- | --- | --- | --- |
| (4, 0) | (8, 1) | 12 | 0 | Off |
| (4, 0) | (20, 1) | 0 | 12 | On |
| (8, 1) | (7, 0) | 8 | 4 | Open |

Twelve histories fit each record. A reader given only the number twelve loses precisely what it needs. These counts describe possibilities. They assign no probabilities.

The same test works for formal expressions. If the visible letters remain fixed and two endings give different traces, the trace can matter. If both give the same trace, the ending remains open on that evidence.

*Sources and scope*<br>
Study 5, T14b. My recount of 44,096 histories with the middle loss specified. See dossier 02 and evidence/check_records.py.

## 04   When did the tracker know?

*The newer study in Drive*

A moving light passes behind a cover at place 2. Another remains at 5. Is the moving light going to emerge at 3?

The newer study connects three operations. One reads pairs of signals. The next combines readings about the same places. The last carries positions forward. The designer supplied the overlap between contacts, the cover information and the rules for continuing or revising a path.

| B08 | What reaches the tracker | What the tracker does |
| --- | --- | --- |
| First | 0 and 5, then 1 and 5 | Fits a movement of one place per step and a stationary light. |
| Under cover | Only 5 is visible. Place 2 is marked covered. | Carries a position at 2. Its ordinary forecast for the next step is 3 and 5 in both runs. |
| Next | One run shows 3 and 5. The other shows only 5. | In the second run it registers a mismatch and records a stop at 2. |

The tracker uses the earlier positions. It assigns a stop only after seeing the mismatch. Before that, both runs give it identical evidence. No reader with just that history could be certain which final report it would get.

### There is also a question about the cover

On the last step the list of covered places is empty. If that means the cover lifted, a light stopped at 2 should show at 2. If the cover remains, the list needs to say so or the convention needs to say how long it lasts.

> **What survives this reservation**
>
> In B09, loss of both readings at place 3 leaves two paths in play. Forcing an early decision can destroy the moving path. The claim that the stopped path fits every visible reading needs a separate check.

*Sources and scope*<br>
Drive Study 7, B08 and B09. See the numbered source locations and contact replay in dossier 02. The result file reproduced exactly.

## 05   The same for what purpose?

*From an individual to a role*

Two readings can do the same job on one occasion and need to be kept apart on the next. The intended use determines which differences matter.

### A weighing example

An assistant has to report which of two things is heavier. Under the allowed scale rules, a reading of 1000 can share a message with 980. It can also share one with 1020. But 980 and 1020 cannot share a message. A later reading of 1260 would require opposite verdicts.

Five messages still suffice for the original verdict. Six are needed if the assistant must later reproduce either convention on request. Demanding six at the outset gives the assistant an extra job.

### A language example

All eight tables in the words study accept “she she walks”. Rename every word consistently and the error survives. A test of a role must also vary which word fills it and whether the resulting arrangement is allowed.

The same tables accept “you run” and reject “you runs”. So they make a useful distinction about the verb while missing a different one about the repeated subject. I would record both findings.

### A question about attention

Once Ada relies on a report, its failure might affect something she is already doing. The order in which she looks again might equally follow a rule about which job has waited longest.

> **How to separate these readings**
>
> Keep the tasks, their timing and their priority fixed. Change which unfinished activity actually draws on the disputed report. Does the next inspection follow that dependence? Giving Ada an explicit warning would supply part of what we want to trace.

*Sources and scope*<br>
Roles-experiments, bridge, lines 7 to 23. Two small examples. Fable-Attention. Dossiers 03 to 05. The attention comparison is proposed.

## 06   What was ready before the reply?

*The two lamps*

One lamp normally lights for XZX. The other lights for ZXN. In the sequence XZXN, the two middle presses do work for both lamps.

    First lamp       X Z X
    Second lamp        Z X N
    All presses      X Z X N

Can a flash of the first lamp stand in for just the shared X, leaving Z to be checked separately? Or can it stand in for both Z and X? The original worker could replace both together or neither. A later designer knew this omission and gave a new worker the means to examine parts.

The earlier records included XZNN with the first lamp forced on at press three. The second lamp lit. Both remaining rules allow this. The new worker requested XNNN with the same intervention.

| Rule | What is required here? | Forecast for lamp 2 |
| --- | --- | --- |
| 7 | The flash can replace X after XZ. There is no Z in XNNN. | Dark |
| 10 | After an initial X, the flash can replace ZX. The final N is present. | Lit |

In both records the request and forecasts precede the reply. When the second lamp stayed dark, the worker kept rule 7. When it lit, the worker kept rule 10.

I checked all 81 four-press sequences. Six separate the rules when the first lamp is forced on at press three. XNNN is one of them. We need not tell a new reader which sequence to ask for.

> **Whose contribution?**
>
> The designer widened the possibilities and provided a reason to seek a difference. The worker prepared this particular comparison. The descriptions of what the flash stands in for are our reading of the operations.

*Sources and scope*<br>
Fable-Explaining, README, lines 29 to 37. Fable-Guards, README, lines 3 to 34 and the two original-two-return records, entries 1 to 6.

## 07   Was the connection new to Ada?

*Construction, explanation and ownership*

Finding a connection in a record for the first time gives us a date for our discovery. To date Ada’s contribution we need her earlier work.

### Was it already available?

In Fable-Pieces, the same expression was computed inside rejected attempts numbered 695 and 2495 in two searches. A supplied rule later allowed a part of a working instrument to be used separately. Withholding that part changed the subsequent request. The expression, the right to reuse it and the occasion for using it have different histories.

### Did the connection do any work?

In 44 paired records from Fable-Explaining, the same alternatives survived at every round. In 18 pairs the workers requested different tests. Agreement at the end leaves the route to it open. We need to follow the operation into the particular act attributed to it.

### Does it explain anything?

Under Part V of the author’s semantics, specify the question and the changes that count. Check the relevant parts together, the whole arrangement and the answer. The answer must depend on something that can genuinely vary and cannot already have been handed in as a premise. A table can encode these dependencies. Matching past replies alone is insufficient.

A further distinction matters. An account we can defend on paper might have played no part in Ada’s work. A mistaken account might have directed her next investigation. Its adequacy and her use of it require separate evidence.

> **What I would reserve for origin**
>
> Identify a connection Ada constructed beyond the form she received, show that she could not already deploy its equivalent for the relevant use, and trace an actual attempt to address a problem with it. Who first recognised the problem is a further question.

*Sources and scope*<br>
revisionTF.md, Part V, lines 287 to 333 and Part X, lines 494 to 520. Fable-Pieces, README, lines 39 to 47. Dossiers 01, 05 and 06.

## 08   Nine questions for one episode

*Using the scaffolding*

The numbers follow the subjects in the original report. Start with the claim you want to make about Ada. Ask which earlier distinctions that claim requires.

| Original subject | What would I need to establish? |
| --- | --- |
| 1   Sensing | What can affect this recipient? Which differences survive its range, timing and losses? |
| 2   Observation | What does it take to be the case on this occasion? What makes this a judgement about that occurrence? |
| 3   Perception | What is treated as belonging together? What would change if those occurrences were grouped differently? |
| 4   Individuals | What persists when contact is lost? What separates following a path from identifying a particular thing? |
| 5   Roles and symbols | Which substitutions preserve a use? Can the same item enter a different relation? Who supplied the places it can occupy? |
| 6   Simulation | What did it work out about an unrealised change while the outcome was still unknown? What used that result? |
| 7   Conjecture | What did Ada put forward as possibly the case? Could she examine it as a proposal? A list produced for us leaves this open. |
| 8   Explanation | Which dependencies answer the question under the admitted changes? Who assembled them, and who applied the test? |
| 9   Criticism and inquiry | What difficulty did Ada register in her own activity? What earlier commitment did she examine? How did the objection alter her response? |

> **Use this record at every question**
>
> Write down what we supplied, what Ada prepared and used by the relevant time, and what a later reader inferred. Name one rival reading and an observation that would separate them. Leave an empty entry open.

*Sources and scope*<br>
The original report and its catalogue used different numbering. This page follows the report’s subjects. Dossier 07 maps the seven gaps to the questions.

## 09   Can earlier use change a grouping?

*Proposed next study   /   1 of 2*

I would compare two earlier activities. The immediate question is whether Ada brings a distinction from one activity into another before anybody shows her the decisive result.

### First, give the same marks two different uses

Each slip has four boxes, marked or blank. Ada sees A and B together, then C and D together. The reply has two boxes of its own. Ada may prepare an entry for either before the reply arrives. Both copies see all sixteen possible slips in the same order.

| Earlier activity | Mark reply 1 if | Mark reply 2 if |
| --- | --- | --- |
| Within each pair | A and B are marked | C and D are marked |
| Across the pairs | A and C are marked | B and D are marked |

Suppose only A and C are marked. In the first activity both reply boxes are blank. In the second, the first reply box is marked. Across all sixteen slips, each reply box gets four marks in either activity. What differs is which marks have consequences together.

Only we see this table. We supply the separate boxes and the two arrivals. Ada receives the slips and replies. She gets no description of the pairings and no instruction to separate parts or to connect slips with lamps.

### Then present the same lamp evidence

Give both copies the old evidence from page 6 and the same available operations. Hold back the revealing reply. Inspect what each has retained, what it now prepares and which earlier work it reads to do so. A run in which nothing is asked is an admissible outcome.

> **Why begin here?**
>
> A new sensor could change the evidence. A new permission could change what Ada can try. Here the contacts, present lamp evidence and permissions stay fixed. Earlier experience varies.

*Sources and scope*<br>
Proposal only. The reply rules are my design. No new Ada experiment has been run. The companion study plan gives the controls and stopping conditions.

## 10   What would change my mind?

*Proposed next study   /   2 of 2*

A difference between the two readers would establish an effect of their histories. To find out what produced that effect we would still have to follow it.

| If we find this | What I would conclude |
| --- | --- |
| Both readers examine every part under the same standing rule. | The common rule suffices to make the distinction available. Inspect whether earlier work changes which distinction is used. |
| The requests differ, but we cannot trace why. | History has affected the request. A remembered cue or a change in order may suffice. The request alone leaves the connection open. |
| An earlier relation is accessed. Withholding just that relation removes the later use. Restoring it restores the use. | That is evidence for reliance on this relation if permissions and other routes are preserved. Check earlier attempts and equivalent forms before crediting new construction. |
| The distinction appears only after the revealing reply. | Its subsequent use can be studied. It cannot explain the earlier request. |

### When I would move on

Once we can tell which earlier connection made a difference, I would change just what depends on it now. If Ada follows the change in dependence, we can examine what might have alerted her to the possible failure of her own activity. Even then we must trace who provided the reason to look.

If the existing arrangement could never separate the requirements, stop there. Identify the restriction. A failure under that restriction tells us little about what a differently equipped Ada could construct.

> **What remains open**
>
> A symbolic task can support this local comparison. It leaves open what experience is necessary to understand a language, reason about space or understand mathematics. Each claim needs its own subject, history and evidence of use.

*Sources and scope*<br>
The full archive includes seven revised dossiers, the original submission, selected source records, the proposed study and checks of the reported numbers.

## Related files

[Proposed next study](Next-study.txt) · [Dossiers and source guide](README.md) · [Source locations and limits](README.md#edition-and-source-limits)
