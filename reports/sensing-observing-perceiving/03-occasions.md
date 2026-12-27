# Occasions, reports and their subjects

[Chapter 3 of 8](README.md) · [Previous](02-sensing.md) · [Next](04-together.md) · [Glossary](../../glossary/README.md)

## Did another reading arrive?

Suppose a detector remembers any flash since it was last cleared. At the end it reads dark. If it worked throughout, that one reading settles whether there was a flash in the first half and whether there was one in the second. My asking two questions has created no second reading.

Now I read and clear the detector halfway through as well. It is dark both times. Introduce a flash just before the middle. Its effect can now reach the middle reading and disappear from the last one. We have altered which events can contribute to each reading.

### Five different events

A reading can be called for, taken, delivered, entered, then used. They can occur different numbers of times. The middle step of the twelve-step detector study makes the distinctions concrete.

| Middle step in steady darkness | Sample taken | Message received | Deliveries by the end |
| --- | --- | --- | --- |
| Wait | No | None | 2 |
| Take it and lose it | Yes | None | 2 |
| Deliver a copy | No | Old zero | 3 |
| Take it and deliver it | Yes | Fresh zero | 3 |

The recorder's count distinguishes two from three deliveries. The count cannot tell whether the middle zero was fresh. With a continuing low, its record of changes alone contains no row in any of these cases.

An **occasion** has to be an occasion for a specified operation. What distinguishes one exercise of that operation from another? A clock can provide the answer if it actually governs the exercise. Dividing the examiner's record into equal spans cannot by itself do so.

*Evidence* · [The middle contact, all seven arrangements](../../experiments/occasions/evidence/messages.csv) · [Renewal and repeats](../../experiments/occasions/README.md)

## Which reply came from a saved sample?

All four copies collected zero at step 25 and one at 34. At 28 each comparison received zero. At 37 it received one. Either reply could come from the earlier sample or from an identical fresh replacement.

By step 25 one connection has reached a strength of one. It needs three to move the contact at 49. Vary the source of each reply separately.

| History | Zero at 28 | One at 37 | Strength at 49 | Makes contact |
| --- | --- | --- | --- | --- |
| A | Saved | Saved | 3 | Yes |
| B | Saved | Fresh | 2 | No |
| C | Fresh | Saved | 2 | No |
| D | Fresh | Fresh | 1 | No |

Compare A and B. Whether the saved one supplied the second reply makes a difference to the later movement. Now compare B and C. Could either receiver tell which reply came from a saved sample?

Equal strengths alone would leave the question open. We compared **every stored part** of the two receivers. At 38 their movement connections agreed. At 42 one still held a sample the other had lost. At 43 both took the same fresh zero. From then on their entire states agreed.

Give them any identical continuation. The same rules acting on the same state and the same next input give the same next state. Repeat this reasoning at every step. One history requires the answer “the zero”, the other “the one”. No later operation confined to these states and common inputs can always answer correctly.

> A past use can have an effect that lasts longer than the means of distinguishing which occasion produced it.

The examiner kept both histories. A further record made before the difference disappeared could change what was possible for Ada.

*Evidence* · [State comparisons](../../experiments/sampling/evidence/states.json) · [What was compared](../../experiments/sampling/README.md#which-reply-came-from-the-earlier-sample)

## What can still affect Ada once the distinction is lost?

There is an objection to the previous example. B and C both stayed still. How do we know the earlier use can still make a practical difference?

Change just one signal at a different contact. At 42 give all four copies zero instead of one. Now the reading at 43 changes which forecasts have support. The supplied rule adds one to the strength of the connection in every copy at 44.

| Replies from saved samples | Strength at 49 | Collects the passing one |
| --- | --- | --- |
| Both (A) | 4 | Yes |
| Zero alone (B) | 3 | Yes |
| One alone (C) | 3 | Yes |
| Neither (D) | 2 | No |

Again, B and C are identical after 43. Both now collect the passing one. Compare either with D. Within these four histories it matters whether **any** earlier sample supplied a reply. Which one supplied it in B and C is already beyond recovery.

### When could the difference still reach the comparison?

Return to the original arrangement. At 43 a fresh zero arrives just when the one collected at 37 is due to expire. Vary the two conditions separately.

| Sample lasts | At 43 | B receives | C receives |
| --- | --- | --- | --- |
| Six steps | Nothing new | Nothing | Nothing |
| Six steps | Fresh zero | Zero | Zero |
| Seven steps | Nothing new | One from 37 | Nothing |
| Seven steps | Fresh zero | Zero | Zero |

One more step of storage can make the difference available, provided another sample does not replace it first. Even in that case, receiving one is different from identifying when it was collected. The examiner supplied the dates in the table.

*Evidence* · [Two further tests](../../experiments/sampling/README.md#when-does-the-effect-produce-an-action) · [The four histories under each change](../../experiments/sampling/evidence/followup.csv)

## When does silence tell us anything?

There are two separate questions. Did an event occur while a working path could have registered it? Did an indication of the opportunity reach the recipient even when the event did not?

A lamp can flash while two shutters are closed. Suppose every flash lasts at least two ticks, lies wholly within the interval examined and is detected whenever either shutter is open. Allow an isolated two-tick flash anywhere it fits. With no light detected, a hidden flash remains possible exactly when there are two consecutive ticks of joint closure. Two accurate dark records can rule out a flash when neither suffices by itself.

### A failed delivery

A different study compared two contacts on one wire. One reports high or low. The other pulses on a high only after recovering sufficiently from an earlier high. Here are their readings at ticks 2, 6, 10 and 14.

| Local history | Level | Pulse |
| --- | --- | --- |
| No initial start | 0001 | 0001 |
| Start and failed write | 1001 | 1000 |
| Start and dark write | 1001 | 1001 |
| Start and bright write | 1101 | 1000 |

Together, 1001 and 1000 distinguish the failed write within these alternatives. Separately each admits another cause. With the first look one tick later, the residual voltage has time to fall. Both contacts together then fail to make this distinction. Admitting a delayed dark write can also defeat the earlier inference.

The examiner combined the records. Crediting that deduction to either receiver would be an error.

*Evidence* · [Wire study, timing and failure conditions](../../sources/README.md#readings-and-their-use) · [Shared closure](../../sources/README.md#early-sensing)

## Which time did the late report concern?

A shutter admits light when open. The lamp can be on or off. We take two readings. Later two contacts report the shutter positions together. They cover the two earlier occasions once each. We do not know which contact reports which time.

Both readings were dark. One shutter report says open and one says closed. The lamp must have been off at least once. Which time?

Suppose the contact on the left reported open in this encounter and the preceding encounter. The other reported closed both times. The assignment of contacts to times was stable.

| Light in the preceding encounter | What follows for the present two dark readings |
| --- | --- |
| Flash first, then dark | Left concerns the first time. The lamp was off then. |
| Dark both times | At least one off. Either time could be the one. |
| Dark, then flash | Left concerns the second time. The lamp was off then. |

The earlier flash tells us when the shutter had to be open. Each inference depends on the precise arrangement. Reports of the shutter positions **now** would settle no such matter about the earlier darkness.

### What reached a receiver?

Across 113 distinct delivery sequences, one recorder's state just before delivery together with the incoming pair preserved all distinctions needed for the examiner's sets of possible lamp states. Its live state just afterwards merged cases with different sets. Including the last written row restored the distinction.

A distinction can be used up in making a record. Access to that record for a later purpose needs its own demonstration.

*Evidence* · [Examples 1, 3 and 17](../../experiments/late-evidence/evidence/readings.csv) · [The 113 sequences](../../experiments/late-evidence/README.md)

## What was the zero an observation of?

One earlier Ada worker receives rows of readings. Each row concerns a new piece. Of nine settings one is withheld. She may ask for up to six of the others. For the third piece the question concerns setting 7. The worker has received a one from P and asked about R. She expects a one at R. Its entry is still blank.

We took copies at that moment. The examiner knew the actual values were 1 at P and 0 at both R and Q. The worker lacked that overview.

| What reached the worker | Entered at R | Forecast for 7 |
| --- | --- | --- |
| R's zero | 0 | Comparisons disagree |
| A copy of Q's zero | 0 | Comparisons disagree |
| A copy of P's one | 1 | 1 |
| Nothing | Blank | 1 |

P's one is true of P. The worker enters it against R and uses it in forecasting 7. It is false of R. The true value at 7 is zero. In the final row, the same forecast survives without this extra support.

We then held the incoming zero fixed and varied which request was waiting. Either way the comparisons disagreed. Suppressing only R's earlier agreement with 7 restored the forecast of one only when R had been waiting. Suppressing Q's did the converse.

> Where the reading originated, which matter it was entered against, and what further question it affected are three different facts.

Here we can locate the use of a report as a reply. Whether that address should track a socket or the lamp normally connected to it needs evidence about the history of that connection.

*Evidence* · [Replies](../../experiments/subjects/evidence/reply.json) · [Selective changes to the earlier agreements](../../experiments/subjects/evidence/use.json)

## Does a wrong forecast explain what came next?

On that same piece R gave zero. The worker then had conflicting forecasts for 7. She could still expect one at Q. When Q gave zero too, this second forecast failed. On piece seven, while forecasting R, she asked for P first.

Would that request have been different without the failed forecast? We can test this on copies of the worker.

| Change made by the examiner | First request on piece seven |
| --- | --- |
| None | P |
| Remove the grounds for the wrong forecast at Q on piece three | P |
| Withhold the actual reply at Q on that piece | Q |
| Interrupt one later conditional comparison | Q |

The forecast and the reply have different effects. The later request depended on what could be made of received values. This test gives us no reason to say the worker had to recognise her own failed forecast to ask differently.

A further reconstruction recovered six possible orders of distinct withheld questions with the same deliveries and the same completed states. In two the main forecast was still definite just before Q. In four it was already open. An examiner who saved the original questions can identify which zero mattered. This worker cleared that part of its record.

The distinction is important for learning. Being able to reuse a reading, to recover its former use, and to challenge the grounds of that use require different histories. A demand for the third would make the first observation depend on an achievement it may later help make possible.

*Evidence* · [The zero in case 640](../../sources/README.md#readings-and-their-use) · [Earlier tables and the later requests](../../experiments/subjects/README.md)

## Where does primitive judgement begin?

One switch takes a first input. According to that setting, it passes the next input through or reverses it.

| First input | Later 0 gives | Later 1 gives |
| --- | --- | --- |
| 0 | 0 | 1 |
| 1 | 1 | 0 |

A clerk who has prepared how to interpret the next message can give exactly these answers. Swapping the preparations can exchange their effects in both constructions. A copy of the same signals can also drive the switch while the subject of the clerk's enquiry varies quite independently.

This paper counterexample defeats a proposed shortcut. Tests on that last operation alone cannot tell a report about the subject from a response with no such connection. Adding more examples from the same table cannot help.

### What would strengthen the attribution?

Identify the candidate subject independently. Change what happens there, change a plausible substitute, and sometimes change the reporting path alone. Keep the interpretation fixed through the changes. Follow what the recipient prepares or registers, where a wrong application is possible, and how the connection came to serve this use.

That is a programme for securing evidence. It is too strong as a demand that every observer must itself be able to carry out those tests. The investigator can challenge an attribution of a first observation even if the observer has never considered an alternative.

We have better ways to locate a report and its subject in a working system. A general condition sufficient for primitive meaning in every possible construction remains unsettled.

*Argument* · [Switch, clerk and symbolic control](../../sources/README.md#readings-and-their-use) · [What the formal test establishes](../../glossary/formal.md)
