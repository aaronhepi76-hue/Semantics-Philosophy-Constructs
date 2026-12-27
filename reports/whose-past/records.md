# What we can attribute to each recipient

[Account of the roles](README.md) · [Argument](conditions.md) · [What would refute the account?](criticism.md) · [Archive and original records](../../sources/observation-archive/README.md)

The workers in these studies differ. We read their records and checked the comparisons below. This supplement adds an interpretation and a [short table extracted from the clerk records](day-17.csv). It reports no new runs of the workers.

## A contact that left a trace

[Before an observation](../../sources/observation-archive/papers/Before-an-observation.pdf), p. 5, and [What did Ada observe?](../../sources/observation-archive/papers/What-did-Ada-observe.pdf), p. 2, describe a quiet contact as leaving no written entry. [When did the flash get through?](../../sources/observation-archive/papers/When-did-the-flash-get-through.pdf), p. 9, corrects that statement.

A connection weight stayed the same and no pulse went out. A separate count rose from five to six. The count was exchanged in 32 matched comparisons. The next two openings, priorities, transmission signals and weights stayed the same under that exchange.

The first statement about the whole record was too strong. One part registered a visit. A specific later use of that record was tested and showed no change. This leaves other possible uses untested. Nothing here requires the worker to have observed that it had been visited.

[Desk record](../../sources/observation-archive/records/signals/prior/desk.json) · [Account of the comparisons](../../sources/observation-archive/records/signals/README.md.txt), line 65

## What arrived together?

A flag wakes a recipient once per burst. A queue delivers an item for every post. The [recorded bursts](../../sources/observation-archive/records/signals/notices.json) include these two histories.

| Presented by the experimenter | Flag list | Delivery list |
| --- | --- | --- |
| One post followed by two | 1, 1 | 1, 1, 1 |
| Two posts followed by one | 1, 1 | 1, 1, 1 |

Both lists survive. Taken separately, they lose which wake coincided with the pair. A shared record of the order might preserve that relation. The experimenter counted the entries. Neither recipient was asked to count. [Conditions of the comparison](../../sources/observation-archive/records/signals/BURSTS.md.txt)

### When the first notice comes from the copy

Two cells start equal. Writing a different value to either copies it into the other. Each side sends a notice either before it tries to copy or when that attempt returns. The two notices carry the same value. Can their order reveal which cell was changed first?

| Left sends | Right sends | Left was edited | Right was edited |
| --- | --- | --- | --- |
| Before | Before | Left then right | Right then left |
| On return | On return | Right then left | Left then right |
| Before | On return | Left then right | Left then right |
| On return | Before | Right then left | Right then left |

We checked [the calls](../../sources/observation-archive/records/order/evidence/direction/calls.jsonl) at lines 1 and 7, 145 and 151, 49 and 55, 97 and 103, respectively. These are the zero writes with ordinary wiring, basic messages and no rollback. The design gave the order reader two earlier known edits and a matching rule. Its recorded receipts went to the correct side in the first two rows and to neither side in the last two. Another recipient simply used the first path. The distinction between the two methods appears when both sides report on return.

This is a formal case of two bounded inputs carrying a relation through timing. Distance, a simulated space and an external clock play no part in the argument. What the receiver was given about the earlier edits matters. [Original account and controls](../../sources/observation-archive/records/order/DIRECTION.md.txt)

### When two symbolic contacts help

The [two-exposures study](../../experiments/two-exposures/evidence/Study.md) gives one channel the two visible letters of an expression in order. Another receives a translated reply from a selected letter. Which letter is selected depends on a hidden ending. The recipe for requesting the reply, the two possible translations and the stability conditions were supplied.

For the original expression, if just one letter changes, whether the reply changes tells the examiner which letter was used. The [recorded calculation](../../experiments/two-exposures/evidence/records/views.csv) leaves a single ending in 32 of the 64 cases with both contacts across both exposures. It leaves none uniquely determined with either contact alone. The same number of contacts using a separate copy with its own fixed ending settles none of the original endings.

For replies u then v, replace the visible sequence aa then ba by aa then bb. The examiner loses the identification. The three tested recipient versions still make the same response. The inference available to us and the difference those workers used come apart.

## What did the low reading concern?

[What did Ada observe?](../../sources/observation-archive/papers/What-did-Ada-observe.pdf), pp. 6–10, distinguishes several constructions.

In the first, access to a wire unaffected by the tested motor settings can change a copy of *off* into a withheld copy. Cutting the connection brings back *off*. Preserving only signals that Ada can vary by acting would have lost a relevant condition of observation.

In a later construction the designer supplied a way to retain a wire that excluded previously possible motor settings. The worker built tables before being told which handles the later job would concern. At the time of copying, all 76 voltages agreed across three runs. The earlier experience of the display differed.

| Earlier relation | Which setting had accompanied the two low readings? | Later copy |
| --- | --- | --- |
| Display follows the setting | Low | Off |
| Display can be obscured | Low or high | Withheld |
| Display can reverse | High | On |

The worker's acquired table gave the otherwise identical input three different uses. A fourth apparatus reversed what the hand did. It reproduced the accessible history of the reversal case while changing the actual source state. The relation to an issued setting can survive a change in the setting's effect on the world.

## Following the wrong handle

On p. 15 of the [same paper](../../sources/observation-archive/papers/What-did-Ada-observe.pdf), two handles pass through one another in one history and turn back in another. The six visible frames agree.

- **Supplied.** A rule for continuing motion at constant velocity and a separate internal entry for each initially separate light.
- **Formed and used.** The tracker declines to locate each handle while their images merge. It continues them through one another when they reappear. Exchanging acquired motor connections reroutes copying. Removing one can stop it.
- **Our reading.** The internal continuity matters to what the recipient does. It agrees with the external continuation in only one of the two histories. The result separates using an individual from following the correct one.

A different clerk can act on how many people remain while the evidence leaves gate and lift buyers indistinguishable. Exchanging unequal counts changed the slot for a receipt. Restoring the count restored the placement. Calling this a registration that someone is waiting is an interpretation of the placement. [Who is still waiting?](../../sources/observation-archive/papers/Who-is-still-waiting.pdf), pp. 1–2 and 6

## Why did the clerk look?

The designer of this shop gave the clerk a filing duty, a stock procedure, two counters and a priority between the original slip and its copy. By earlier sales the clerk had acquired particular connections between readings and later purchases.

On day 17 a clerk both prepares a tray and starts putting one away. Two tables are occupied. It needs a slot in a moving rack for the next slip. Before the answer arrives it has prepared slot A0 for zero and A1 for one. The stock desk also uses the reading to enter a new instruction for the tray.

We compared the recorded events at sales 17.3 and 17.4 in the [four histories and two sets of interventions](../../sources/observation-archive/README.md#the-counter-and-the-tray). Here is what varies.

| Comparison | Filing at the button sale | Tray entry then |
| --- | --- | --- |
| Original, earlier dispute | Short counter, slot A0 or A1 | Release for zero, reserve for one |
| Different earlier days, no dispute that morning | Same counter and placements | Same dependence on the number |
| Interrupt the message to stock alone | Same counter and placements | Blank |
| Interrupt either tray job in the disputed case | Clip the original, use the long counter for the copy | Blank |
| Restore occupied tables in that comparison | Short counter, original placements | Original dependence returns |

In the second shop, a definite tray release and a definite button reservation occupy both tables. The filer has matching inputs on day 17. The stock desk can see differences. This comparison does not require identical whole shops.

**Was a dispute necessary for a look?** The no-dispute case contradicts that conjecture. Both cases still require filing. This comparison alone cannot identify what prompted the original look. **What directed the look?** Work occupying the tables affects which counter is consulted. **Where else did the answer enter?** The message can change the tray entry independently of filing. The original investigator selected these histories retrospectively. [Selection note](../../sources/observation-archive/records/clerk/plans/10-another-reason-to-look.md.txt) · [Summary of 16 recorded rows](day-17.csv)

Two comparisons make the distinction clearer. In [When is a call a question?](../../sources/observation-archive/papers/When-is-a-call-a-question.pdf), pp. 1 and 12, calling one customer first could reveal a useful order without altering where the receipt belonged. The clerk had two placements prepared. In the [sampling reconstruction](../../experiments/sampling/README.md#what-could-have-gone-differently), a movement at step 49 remained when the later job was cancelled. Directing a contact can express a plan or an acquired habit. A useful later consequence does not identify the earlier cause.

## Can an instruction preserve too little?

A balance first showed 300, 500 and 700 when loaded with X, Y and X. The examiner supplies six possible rules for a faulty balance with drift. X goes on the balance again, then once more.

| Fourth reading | Instruction for the fifth | Fifth reading | Consequence under the six rules |
| --- | --- | --- | --- |
| 980 | Weigh X | 1260 | X is heavier |
| 1020 | Weigh X | 1260 | Y is heavier |

Suppose we propose that once the next move is known, the earlier reading can be discarded. Keep only the first three readings, that instruction and the last reading. Both rows are then alike. The opposite conclusions refute the proposal for this particular question. They place no requirement on the form in which the missing difference is kept.

The [calculation](../../sources/observation-archive/records/weighing/decision-check/README.md.txt) names the six rules and a later challenge to the list. The designer chose the rules with this kind of example in mind. This is a deduction about loss of information. It records no learner discovering which readings to retain.

## What we need from the earlier studies now

One need not give a reason for trusting a reading in order to register it or carry a subject forward. The distinction between a lamp and a contact, between a setting and a handle, and between a caller and a reply can matter in ordinary use. For this stage we ask which relation entered a particular comparison. The later study of what might call such a practice into question has a separate place on the [agenda](../../agenda/README.md).
