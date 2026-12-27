# Which past did Ada use?

*Proposed critical comparison · 27 December 2026 · No recipient has been run*

[Agenda](README.md) · [Question](../reports/whose-past/README.md) · [Criticism of the first proposal](../reports/whose-past/criticism.md) · [Routes](whose-past-routes.csv) · [Consequences for the examiner](whose-past-cases.csv)

Did Ada form one connection to an earlier individual before anyone asked her about it? Did two later activities use that very connection? What would conflict with that account?

We know the earlier [circle results](../experiments/what-changed/evidence/Readings.txt) and the [moving handles example](../sources/observation-archive/papers/What-did-Ada-observe.pdf), p. 15. This is a follow-up conceived after reading them. We propose no test of Ada's ability to criticise her own method here.

## What the designer would supply

Four places form a ring. A light can stay where it is or move one edge at each step. Two lights persist. They cannot share a place at a look. They may exchange places between looks. Nothing else enters.

~~~text
0 ─── 1
│     │
3 ─── 2
~~~

The first display gives the occupied places, one strength at each and a colour at each. Intermediate displays give only the occupied places. The closing display gives the occupied places and their current strengths. It gives no colours. Each display arrives as one occasion. There is no order of two entries that could carry the identity of a light.

The designer supplies the ring, timing, units, simultaneous positions, permitted movements and persistence. A first construction may be given the movement rule. This would let us study how it is used. Record any further grant, including a procedure for forming or choosing continuations. Keep names of routes, which light the examiner followed and all the tables on this page out of the recipient's inputs. Give no reward for a particular continuation or for making a report.

## Work out the three journeys

Start with lights at 0 and 1. They end at 2 and 3. Begin with a strength of 1 and red at 0, a strength of 3 and blue at 1. Both finish at strength 2.

| Middle places | Route from 0 | Route from 1 | If asked about the light now at 2 |
| --- | --- | --- | --- |
| A. 0 and 2 | 0 → 0 → 3 | 1 → 2 → 2 | Fell, formerly blue |
| B. 0 and 3 | 0 → 3 → 2 | 1 → 0 → 3 | Rose, formerly red |
| C. 0 and 1 | 0 → 0 → 3 | 1 → 1 → 2 | Fell, formerly blue |
| C. 0 and 1 | 0 → 1 → 2 | 1 → 0 → 3 | Rose, formerly red |

In A, the only opening light that can go to 2 is the one at 1. At the next step the light at 0 cannot go to 2, so it goes to 3. In B, the opening light at 1 cannot go directly to 3. It occupies 0 in the middle. In C, either the opening lights stayed put or they exchanged places unseen. Forbidding an exchange would remove the second C row by stipulation.

C gives one visible sequence and two incompatible histories. A recipient can still take one continuation. Its doing so and the continuation being correct are separate claims. Under the stated conditions, exactly one light increased in both C histories.

### Prevent a constant answer from passing for a comparison

With one 1 and one 3 at the start and a pair of 2s at the end, the answer to *Did either increase?* is always yes. Include two 1s and two 3s as well. In those cases the count of increases is two and zero respectively. Exchange and equalise the old colours independently of the strengths. Include a final pair of 4s. Then both lights increase whatever the route.

The [case table](whose-past-cases.csv) lists **96 display sequences**, each considered for two possible current targets. There are three middle displays, four opening strength pairs, four opening colour pairs and two final strengths common to both lights. Thus there are 192 rows. An entry of *undetermined* means the admitted histories disagree. It prescribes no response. Of the 192 rows, 16 leave the increase undecided and 32 leave the colour undecided. For example, with the same initial colour at both places the colour question has one answer even in C. The table is an examiner’s calculation. Its rows provide no empirical test of any recipient.

To check a row, start with the [permitted routes](whose-past-routes.csv). Keep every route with that middle display. Look up the opening value and colour for the requested place on each route. Record a result only where the surviving routes agree. For the count, compare both values within each complete route before comparing across routes.

## Why a return trip helps

Extend the journey. Show places 0 and 1, then A or B, then 2 and 3, then A or B, then 0 and 1 again. Only the opening and closing displays carry strengths. The last three displays can be identical while the earlier journeys differ.

| Two intervening displays | Opening place of the one now at 0 | Opening place of the one now at 1 |
| --- | --- | --- |
| AA or BB | 0 | 1 |
| AB or BA | 1 | 0 |

Reverse either of the first two outward paths to check the second half. The whole trip returns each light to its own place when the two halves follow the same intermediate display. The lights exchange places when the two displays differ.

This defeats a rule that reads only the last three displays if it is required to give the two different answers. Separate rules that inspect both A or B displays could still produce every answer. No shared connection between the opening and closing lights is logically forced by those answers.

## Two attempts to refute the accounts

Begin with an ordinary AA return and the opening values in the first table. The light now at 0 ends at 2. Do not reveal the particular question during the trip. If the design allows, take copies after the closing display has been processed and before either question is asked. Ask the two questions on separate copies of the same state. Check both final places. The experimenter supplies these questions.

First state three conjectures precisely.

1. **One earlier connection.** Before the questions Ada has formed one connection from each endpoint to an opening place. Both later comparisons use it. At question time they read the opening attributes through that connection. They have no further use for the intermediate displays.
2. **Two late calculations.** Separate procedures read the stored intermediate displays and opening attributes after the question. Each computes its own answer directly. There is no stored assignment shared between them.
3. **Two prepared answers.** Both answers are stored separately before the question. Neither later procedure consults the old attributes or displays.

Each account predicts *rose and red* for the ordinary AA case. Try two substitutions on **different** ordinary copies. Do not change the actual earlier journey.

- Change the stored second intermediate display from A to B wherever the later comparisons would consult it. Leave any already formed connection and earlier attributes untouched.
- Exchange the stored opening strength and colour pairs between 0 and 1 wherever the later comparisons would consult them. Leave the displays, any already formed connection and any prepared answers untouched.

| Conjecture about the recipient | Only second display changed | Only opening attributes exchanged |
| --- | --- | --- |
| One earlier connection with later access to attributes | Rose, red | Fell, blue |
| Two late calculations | Fell, blue | Fell, blue |
| Two prepared answers | Rose, red | Rose, red |

These are predictions about the *recipient's reports*. Changing a stored record cannot change which light actually moved. Reverse the substitutions from an AB case. Restore the altered record. Check the read of the intermediate display separately. Vary opening colours alone and strengths alone. Follow any copies and check which were consulted. A change to the only copy of a raw display may destroy the very structure one intended to hold fixed. If the proposed changes cannot be made independently, record which comparison was unavailable.

**A possible refutation of all three.** If only the second display is changed and the answer is *fell and red*, every row conflicts with it. Check the reading, the timing, whether the substitution reached its intended destinations and whether the two properties travelled by different routes. A contrary report challenges a conjunction of premises. Agreement with any row does not justify that row.

### A fourth account survives the first row's predictions

Two independent procedures could each have calculated an opening place early and each consult its own copy later. They would give exactly the first row's answers. Thus even the two substitutions cannot isolate a single shared connection.

If an ordinary history discloses a candidate common contribution, interrupt its output separately toward colour and toward strength. Vary that contribution upstream of both paths while preserving the raw records. For a common contribution with no effective duplicate, both uses should follow the new pairing with the recipient's own opening attributes. For two independent stored places, changing only one should leave the other use alone. Restore it. Exchange contributions between histories with different opening values to expose transfer of a prepared answer. Test redundant paths together if they can substitute for one another.

If only a joint change is possible, or if the alternative processes coincide on every admitted change, state that limit. Installing a common register just to perform the experiment would supply the common register. A test on that new construction could concern what the register does. It would miss how any earlier recipient came to organise the readings.

## What to record

Use the [episode record](episode.md). Distinguish the displayed readings, the recipient's ordinary activity before any question, the predicted conflicts written before the interventions, what happened on the altered copies and our interpretation afterwards. Record an omission or an unavailable comparison in its own right. Do not count a refusal to answer as proof of a particular judgement.
