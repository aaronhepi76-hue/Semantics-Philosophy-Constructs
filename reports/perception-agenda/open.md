# What did an open result conceal?

[Theory](README.md) · [Programme](programme.md) · [The lights](journeys.md)

## When no whole example fits

Start with the [four-pattern record](../../experiments/reading-count/README.md). This is a boundary case. There is a later process making requests and forecasts. We use what reaches it as a way to investigate the earlier organisation. A request belongs to that later activity. It is no part of our definition of sensing or perception.

The constructor supplies the earlier pieces, their division into columns, the access and comparison operations and the new replies. The initial mark is already available. A and B arrive before the forecast of C. R is withheld. The first row occurs five times. Each other row occurs once.

| Earlier pattern | Initial | A | B | C | R |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | 0 | 1 | 0 | 0 |
| 3 | 1 | 0 | 1 | 1 | 1 |
| 4 | 0 | 0 | 0 | 0 | 1 |

**Known difficulty.** On the new piece Initial is 1, A is 1 and B is 0. No earlier row has Initial 1 and B 0. Discarding every row incompatible with these current values leaves nothing from which to read C. Yet the recorded prediction is 0 before C arrives. Wholesale matching alone fails. This is a different recipient from the lights. We are testing the reach of an explanation across constructions.

Consider instead this earlier relation. On patterns 1 and 4, A equals Initial. On those same patterns B equals C. A procedure able to apply this second equality under the first condition can use the new B even without a matching earlier piece. This explains the possible use of a relation. The record of an interruption to this particular comparison already challenges copying B regardless of that route. We need to know what makes the relation eligible and which operation actually used it.

## Predictions for the three recorded changes

I used the old study's own [change plan](../../experiments/reading-count/evidence/Before-changing-the-use.txt) and [saved history](../../experiments/reading-count/evidence/use.json). I checked the selection marks while preparing this agenda. Three of the twenty single changes preserve the chosen request sequence A, B, C and the specified forecasts of R after A and B. The original patterns were themselves selected after exploration. This is a retrospective comparison. The three entries can refute accounts of these cases. They cannot estimate the prevalence of a mechanism.

I fixed the prediction field for C at the third request, before the return. With current A equal to Initial and B equal to 0, I compared three deliberately exclusive accounts of this field. The first simply copies B. The second copies B only if among the old rows with A equal to Initial there is at least one row and every such row has B equal to C. The third additionally requires both 0 and 1 to have occurred as B on those rows. Otherwise the latter two accounts predict no definite value.

| Change to the old table | Copy B | Agreement suffices | Both values required |
| --- | --- | --- | --- |
| Pattern 1, change C in all copies | 0 | Open | Open |
| Pattern 4, change A | 0 | 0 | Open |
| Pattern 4, change B | 0 | Open | Open |

The first and last changes leave a counterexample to the equality. The middle change removes pattern 4 from the qualifying group. Only repeated instances of B and C both equal to 1 remain. This is the dividing case between agreement and requiring a witness to each value. Changing the fourth C, an initially attractive comparison, does not preserve the stated conditions.

## What the entries actually say

All three predictions of C are **open**. Copying B fails on all three. Agreement alone fails on the middle case. Requiring both values survives as a prediction of this one field, but gives an incomplete explanation of the middle result.

| Old pattern changed | Contributions to C before its return | Registration for C |
| --- | --- | --- |
| 1, change C | None | Open |
| 4, change A | One supplies 0 and another 1 | Open |
| 4, change B | None | Open |

In the middle case A equals Initial only on repeated copies of pattern 1. The old relation that required both values therefore drops out. But A is now 1 on both patterns 1 and 4. On those patterns B and Initial each agree with C, once at a low value and repeatedly at a high one. Today A is 1. The current B supplies 0. The current Initial supplies 1. The opposition at the point of combination accounts for the open result. Attributing all three outcomes to an absence of contributions would be false.

**How to check the contrast.** In the history section of [use.json](../../experiments/reading-count/evidence/use.json), take the entries with `same` true. The field `prefix[2][2]` is null in each. In the middle entry, `premises` contains the two records [1,1,0,1,0] and [1,9,0,1,1]. The second fields identify B and Initial and the last fields give the proposals. There are no premises in the other two cases. The empty field `grounds` concerns R, a different use. [The procedure](../../experiments/reading-count/evidence/earlier/replay/candidate.py), functions `relations`, `borrow`, `consider` and `fcast`, specifies the source and the combination rule. The requirement for witnesses to both values here applies to conditional relations in this mode. A plain equality has different conditions.

## Did the earlier relation survive?

In the original table, [comparisons.json](../../experiments/reading-count/evidence/comparisons.json) records [1,1,25,1,0] as the sole C premise after B. The condition numbered 25 is agreement between A and Initial. [Suppressing this use](../../experiments/reading-count/evidence/comparisons.py) takes away the prediction of 0 while C is still requested. The intervention on a different relation leaves it alone.

There is an easy mistake here. After each new value, including B, the procedure discards the catalogue of relations and rebuilds it from the retained facts. The conditional relation can be available earlier and appear again. It is the rebuilt entry that is used. This defeats the stronger claim that the earlier entry itself was carried into this prediction.

Consider losing just one proposed value at the point of combination. With no proposals the result stays open. With a sole 0 and a sole 1, losing the 1 leaves 0. This is a deduction about the combination rule. A related intervention was actually recorded for **R at a later step**, in `uses.late` and `uses.suppress_late_pieces`. Suppressing the group contributing ones leaves zero. That was a different occasion and field.

The examiner can see the premises. The procedure uses them to form a prediction. The next action need not use the prediction or an explicit description of the conflict. The record of an earlier opposition and the ability to reconstruct an opposition later are different achievements.

## Two properties, two lights and two visits

In `moving.json` under `endpoints.examples.near.observed`, before the last display one arrangement has total 5 at place 1 with 0 previously visited and total 7 at 2 with 3 previously visited. The other has total 7 at 1 without 0 and total 5 at 2 without 3. Counts are three. The new positions force 1 to 0 and 2 to 3. The new strengths are both 2. The first arrangement gives above and below with two returns. The second reverses the signs with two first visits. The update never combines the first arrangement's place 1 with the second's place 2. That would give two increases and only one return.

The same earlier groups occur in `access.json` at `changed.near.earlier`. Reversing the opening strengths changes the coupling of direction and return in `changed.near_other`. The source iterates over the groups. Within an extension, the strength and visit operations read the same predecessor. This is a reading of the saved groups and procedure, not a log of every internal operation. Replacing stored effects in one implementation and views in another is no substitute for changing the two independently in a single recipient.

The [second-use study](../../experiments/second-use/README.md) raises a different question. Could the relation between two visits by one light survive without an ongoing cross-light comparison? In [the matched record](../../experiments/second-use/evidence/records/matched.json), the two lights begin the final approach at 0 and 2. Occupied places then change to 0 and 1, then 0 and 5. The movements force the light from 2 to 1 and then 0. Its companion goes from 0 to 0 to 5.

In all four saved complete paths, the companion has already visited all six places. The record for the focal light lacks just 1 or just 0 in the first case. In the second it lacks both or neither. Thus the visits to 1 then 0 give one first and one return in either order in the first case. They are both first or both returns in the second. The earlier possibilities for **this light alone**, followed along that forced route with its first flag kept with each alternative, suffice for these two uses.

[The actual operation](../../experiments/second-use/evidence/matched.py) uses the conjunction of the two lights' returns on each occasion. The companion is always a return here, so the result agrees with the focal flag. The earlier [search amendment](../../experiments/second-use/evidence/plans/06-after-equal-count-search.txt) acknowledges selection of the cases. These results cannot establish a general need to carry the relation between lights. They do expose a cost of separating two visits of one light when their relation is needed.

## What the earlier receiver actually did

In [the independent record](../../experiments/continuity/evidence/qualities.json), take `examples`, then *crossed | different earlier*. In [the paired record](../../experiments/continuity/evidence/common.json) use the first entry under each of the three examples, with the combining policy. The earlier high values were at address 0 for the first quality and 3 for the second. The two later addresses, 1 and 2, receive twos. The registration in the archive is a decrease relative to an earlier mean. It differs from the fixed high threshold of the new paper problem.

The first stream ends 0, starts 1, ends 3, starts 2. The second ends 3, starts 1, ends 0, starts 2. The order within each stream stays fixed. The ways of interleaving their entries vary.

| Stored illustration | First quality decreased at | Second quality decreased at | Both decreased at |
| --- | --- | --- | --- |
| Independent, crossed | 1 | 1 | 1 |
| Paired, low to higher | 2 | 1 | Neither |
| Paired, low to lower | 1 | 2 | Neither |
| Paired, merged | 2 | 2 | 2 |

In the independent record the earlier high at 0 for one quality and the earlier high at 3 for the other each enter a decrease at 1. In *low to higher* the first quality's change at 0 waits. Both changes at 3 are completed first. The opening at 1 takes their contribution. Only later is the ending at 0 complete, followed by the opening at 2. In *merged* the opening at 1 completes before either ending. Both earlier amounts are available when 2 opens. Thus an apparent conjunction can draw on qualities originally at different addresses even when the local pairs have been kept together.

These are readings of particular saved examples. The first two rows alone do not isolate a change of procedure, because their interleavings differ. The [independent updates](../../experiments/continuity/evidence/together.py) read only their own streams for the final separate signs. Their joint response reads the current signs and never enters those updates. This explains why the independent final signs survive interleaving at fixed within-stream orders. Intermediate indications may change. The three paired rows show the difference within one procedure.

**What was assumed.** [The paired procedure](../../experiments/continuity/evidence/paired.py) checks for an empty slot for the arriving quality and for agreement about activity on completing a pair. It cannot verify that every delivery arrived or that two entries concerned the same outside occasion. The [examiner](../../experiments/continuity/evidence/common.py) generates complete orders and checks cleared slots.

For instance, outside that guarantee let the original first values be 3 2 2 and the delivered second values 3 2, with the first occasion's second reading lost. Alternate the surviving deliveries, starting with the first channel. Both completed pairs cross occasions. The last 2 waits. The two checks can pass throughout. This is a deduction about receiving those signals, not a recorded lost-delivery trial. An unmatched entry can wait, an assertion can fail, or an incorrect pairing can pass. The older code offers no independent procedure for detecting all three.
