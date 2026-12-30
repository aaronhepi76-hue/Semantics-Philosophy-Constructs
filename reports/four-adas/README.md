# When the copies agree

[Subsequent study · What reached the others?](what-reached-the-others.md) · [Step through the receipt](One-pulse.html)

30 December 2026 · [Interactive example](When-the-copies-agree.html) · [One-cell Colab study and checks](../../experiments/four-adas/README.md) · [Proposed comparisons](../../agenda/four-adas-test.md) · [Previous result for two](../two-adas/README.md)

**Can six Adas be in the same internal state without anything going wrong?** Yes. Consider eight Adas in a ring. Each has one of four possible states. Each hears her neighbour. Every outside contact is the same high signal.

At step 2 the two halves read `1 3 3 3 | 1 3 3 3`. The six Adas in state 3 have exactly the same rule. Two of those six have a neighbour in state 1. They hear low. The other four hear high. At step 3 the result is `2 0 3 3 | 2 0 3 3`. Six identical states have led to two different responses. No increase of memory was required.

Now compare members one and five. They begin alike, follow identical rules and receive signals from corresponding neighbours. The same applies to each of the other three corresponding pairs. If this holds now, it holds after the next contact. Repeat the argument. No outside history shared by them all can separate those copies while these conditions hold. Each half gives exactly the activity of a four-member ring, however sophisticated the local rules become. That makes a useful control. It also makes the eight-member arrangement a poor way of testing what extra members could contribute in those circumstances.

## A difference can outlast the disagreement between copies

Start a second eight-member ring exactly as above. Change **one bit at one site for one update**. The fifth member follows the ordinary rule for that update instead of the exceptional rule it shares with the first member. Restore the original rules immediately. Count from one here. The programs count sites from zero.

| Completed updates | Untouched ring | Changed once | What the first member takes in the two rings |
|---|---|---|---|
| 0 | 3333 3333 | 3333 3333 | Right, right |
| 1 | 2333 2333 | 2333 3333 | Right, right |
| 5 | 2330 2330 | 2330 1003 | Right, right |
| 6 | 0330 0330 | 1330 1330 | Left, left |
| 7 | 3030 3030 | 1030 1030 | Right, left |
| 9 | 3333 3333 | 1003 1003 | Right, left |

At step 6 both halves in the changed ring have become identical again. They will remain so. They now agree on a different condition from the untouched ring. The first member takes the left offer in both state 0 and state 1. On the next update she hears low in both rings. Her rule takes state 0 to 3 and state 1 to 1. **She can act differently one step after the two halves have become permanently alike again.** Her current action at six concealed a difference that the next common input could use.

At step 9 the changed ring has reached the condition the untouched ring occupied at step 4. They are on the same nine-step cycle, five steps apart. The difference in the first member's activity therefore recurs. The separation in time is relative to the untouched ring. No member has to measure it.

[Table 50323](../../experiments/four-adas/evidence/copies.json) supplies the example. In state order 0, 1, 2, 3 the next states for low and high from the predecessor are (3,0), (1,2), (0,1), (0,3). The exceptional rule changes only the final 3 to 2. A state of 0 or 1 sends low and takes left. A state of 2 or 3 sends high and takes right. The table can be followed entirely by hand.

## How often in this finite family?

The [comparison fixed before enumeration](../../agenda/four-adas-copies.md) includes every one of the 65,536 base tables of this form. Use the same starting condition throughout and inspect the first member at every possible cut. The second intervention leaves the fifth member's rule changed for good. The last five rows refer to cases of permanent reunion between the two halves within the disturbed ring.

| Case | One update | Lasting rule change |
|---|---:|---:|
| First member always acts as in the reference | 47,142 | 47,942 |
| Acts differ only finitely many times | 2,180 | 2,678 |
| Acts differ repeatedly without end | 16,214 | 14,916 |
| Halves eventually agree permanently | 28,362 | 12,988 |
| Some act differs strictly after reunion | 2,652 | 1,130 |
| Differences recur after reunion | 1,820 | 474 |
| First difference strictly after reunion | 92 | 88 |
| First difference strictly after reunion and recurring | 2 | 0 |

There are exactly two tables in the last row, 50323 and 53624. Both restore agreement at six and first change the act at seven. Of the 1,820 recurring cases under the temporary disturbance, 1,428 occupy the original cycle at a different position. The remaining 392 reach a different cycle. A change to the rule that persists longer can produce *fewer* cases with recurring effects. These are exact counts for the specified tables and histories. They have no general frequency interpretation.

We checked recurrence using full conditions after the intervention. One match can be misleading. Under a lasting change, 17,778 tables have halves that agree on some steps of the repeating part and disagree on others. Closing a cycle at the first return to the initial state can also repeat a one-time intervention by mistake. [Computation](../../experiments/four-adas/evidence/copies.py) · [Independent calculation](../../experiments/four-adas/evidence/reunion.cpp) · [Joint recurrence check](../../experiments/four-adas/evidence/paircheck.cpp)

## If the structure can change

In the evolving construction a member starts each life with ordinary memory in one specified state. Two additional settings can change. One selects the first or second predecessor. The other alters how the member responds to a high pulse. They can change automatically during a life, be copied at birth and vary at birth. We supply those possibilities, the local updating rules, a common sequence of outside marks, a common step, a boundary between lives and a rule for reading one member's state in private. We have given a four-state member up to sixteen local conditions once the two settings can change. Counts of states matter in comparisons.

Take two founding groups P and Q, each member identical to its counterpart in the other group. Within each group the designer made small local differences. In family 0 one row of the rule depends on position. In family 1 only the first member has a different row. Give one the contacts 10 and the other 01 at the same point in an otherwise identical history. Their descendants all receive exactly the same outside marks in any generation. Even the variations supplied at birth are shared between the two histories. If the descendants eventually act differently, that difference cannot come from a variation that labelled one history. Some difference must have been transmitted from the founders.

We gave every group a continuation regardless of its actions. The variation studies transmission and change without a supplied fitness criterion. There is no competition, discovery of a purpose or claim of adaptation.

### What exactly is passed on?

Every new group begins with fresh ordinary states. The pattern of connections and the pattern of local rule changes come from the previous generation. We also made two experimental offspring, exchanging those two contributions at the first birth. PP has both from P. PQ takes P's connections and Q's local rules. QP reverses the sources and QQ continues Q. Each line thereafter transmits its own settings. All four lines are followed under each of four conditions, with both changes disabled after founding, with only lifetime changes, with only birth variation and with both enabled.

There are two quite different ways of obtaining an interesting result.

1. If PP and QQ act differently, some distinction between ancestral histories is still in use in those actual lines.
2. If the acts in PP, PQ, QP, QQ order are 0110 or 1001, changing either contribution alone reverses the act while changing both restores it. Here PP and QQ **agree**. The investigator exposed a dependence on the combination. We cannot describe this as successful discrimination between the two unaltered lines.

Consider four members with 256 ordinary states, family 0, with both settings fixed after the first crossing. At generation 1 in case 66 the acts are 0110. Every group starts with one altered connection and one altered rule. The first member's two settings agree in all four. Moving just the rule change or just the connection change can reverse her act. In one group the two changes occupy the same member. The four groups have different counts of joint settings. In case 94 at the same generation even those joint counts agree and the acts are 1001, but the first member herself inherits different settings. Under the different common marks of generation 4, the fixed arrangements give 0101 and 1111 respectively. These two examples cannot be combined into one stronger finding.

The [replays](../../experiments/four-adas/evidence/interventions.json) rule out an attractive explanation of case 66. We could still get 0110 from the settings of founders who were isolated throughout their lifetimes. Connected founders were dispensable for this pattern in that comparison. Also, exchanging the ancestors' settings need not mean the same thing as exchanging today's settings. With both changes, at generation 4, the ancestral comparison in case 66 gives 0110. Recombining the actual current starts gives 0100. This is why we report the time of the exchange.

### Where could an earlier difference disappear for good?

Suppose that at the end of generation g both complete inherited patterns agree between histories. Birth erases the ordinary states. The same variations are applied to the same inherited patterns. The marks and the update rules agree. So every corresponding state and act in generation g+1 agrees. The argument applies at every later birth under the same conditions.

**A future split under these conditions refutes a claim of complete earlier merger.** It need not refute a claim that every outgoing signal previously agreed. In case 96, four members, four ordinary settings, family 1, birth variation alone, all four lines had identical outgoing signals through 41 entire generations. A difference first entered a member's received pulses in generation 42. The first member's end-of-life acts in the real lines first differed in generation 43. During that comparison the inherited difference was retained by a particularly simple provision. Applying the same toggles to two different maps preserves their bitwise differences. What was open was whether and when one of those differences would have an effect. [Detailed record](../../experiments/four-adas/evidence/interventions.json)

This argument needs a closed account of what can reach the descendants. A later independent record of the founding histories or a newly supplied difference between lines changes the premises. Nor does agreement of two halves of one ring imply equality of the complete conditions of two histories. This is exactly the distinction made visible at step six.

## A fresh test with the amount of change held fixed

[Initial cases](../../experiments/four-adas/evidence/discovery.json) suggested a comparison worth risking on [fresh ones](../../agenda/four-adas-fresh.md). We used keys 0 through 255 to notice a pattern and reserved 256 through 511 for its test. The eight-member ring started as two exact copies of a four-member ring. In the control every change imposed at birth on the first half was imposed on its counterpart in the second. The repeated eight-member ring reproduced the four-member run exactly. We checked both halves, including their actual incoming pulses and all ordinary states and settings.

In the first alternative the second half received its own site-dependent variations. That can change their number. In the stricter alternative we gave the second half **the very same changes moved one place around that half**. This holds the number and kinds of supplied variations fixed at each birth, even how often both settings change together. The numbers of high settings *after* applying the changes can differ. Every line received the same placement within each comparison.

Of the 256 fresh cases, these are the results for different first-member acts in PP and QQ at generation 64. Both lifetime and birth changes were enabled.

| Which arrangement shows a difference? | Site-dependent changes | Same changes moved one place |
|---|---:|---:|
| Neither | 223 | 232 |
| Repeated arrangement alone | 5 | 3 |
| Altered arrangement alone | 26 | 17 |
| Both | 2 | 4 |
| Of those in the altered arrangement alone, repeated lines had completely merged by generation 16 | 14 | 2 |

The final row is a subset. The repeated controls had merged in 191 of 256 cases by generation 16. The three predictions in the plan survived. The losses are just as relevant as the gains. The comparison identifies something that the placement of the same changes can do. It gives no direction in which an agent ought to change.

[Full calculation](../../experiments/four-adas/evidence/fresh.json) · [Independent calculation](../../experiments/four-adas/evidence/paired.json) · [All 40 settings of the fresh survey](../../experiments/four-adas/evidence/reserved.json)

### What actually reached one Ada in case 309?

1. The first difference in the two schedules arrived in generation 7. With positions numbered one to eight, one connection change in the second half moved from member eight to member five.
2. In the repeated arrangement all four lines had identical transmissible settings by generation 9. From the next birth onward no information available to these descendants could distinguish those four histories.
3. In the rearranged group at generation 64, the first member in each of the two actual lines began in ordinary state 3, listening one place back with the ordinary response rule. Her own start and outside marks were identical. At the fifth contact she received high in one history and low in the other, both from the eighth member.
4. Her final acts were left and right. In separate replays we exchanged the entire sequences delivered to this one member, leaving her own starts and the outside marks fixed. Her acts became right and left. The exchange locates a route by which a difference mattered. It does not single out the fifth contact as necessary on its own.

In the second such case, 388, her initial settings differed. The placement result survives. We cannot repeat the equal-local-start explanation for it.

Now switch to the **site-dependent** changes, which can also change the number of variations. In case 373 the two original lines give left and right. Repeated and rotated schedules both give right and right. Putting the repeated group's final lifetime deliveries into the site-dependent group produces left and left. The reverse substitution gives right and right. Neither exchange reproduces the donor pair's acts. Earlier history also matters in this comparison. [All individual checks](../../experiments/four-adas/evidence/fresh.json)

## Which claim failed to get a witness?

Four fixed four-state members sustained a private pattern of length 140 on constant high. No single fixed store with four conditions can sustain it. We tried to show something stronger. Must all four members participate in a return path in any implementation by four such parts? The [period bound](../../papers/when-a-fourth-part-matters.md) could have excluded every proper partition. None of the periods in either [complete enumeration](../../experiments/four-adas/evidence/periods.json) did. Even 140 factors as 4 times 35. Passing that arithmetic test gives no construction of a smaller rival. The bound also assumes no further clock, storage or inherited variation.

## What belongs to the designer, the recipient and the interpreter?

- **Supplied.** All outside contacts, timing, birth boundaries, wiring alternatives, rules for updating and transmitting the two settings, patterns of variation, possible reads and measurements. The designer also decided which patterns to inspect. The fixed calculation records what a selector would take in private. The evolving replay additionally passes in and changes the offered values.
- **Formed.** The particular states, connections and response settings reached during activity. A change on the last update can first be available to a descendant. In case 66, history P, the last update changes the connections from 0000 to 0001. The ordinary state for the current read was computed with 0000.
- **Used.** A later incoming sequence could change what a member took, even with identical local inheritance. The input exchanges identify this dependence. Such differences can also be lost. No task or reward influenced which groups were continued.
- **Interpreted afterwards.** We call two halves copies, identify return to a cycle, count a reversal, distinguish a transmitted effect from one observed only by the examiner and formulate the proposed explanation. The machine was never required to notice a disagreement, recognise its ancestry or criticise a rule.

The finding relevant to perception is a distinction between three judgements *we* can make. Several members agree now. The members cannot diverge under the allowed future contacts. Different pasts have become incapable of affecting a specified later activity. Each needs its own conditions. A sensory distinction can matter long after the activity by which we first noticed it has disappeared. This adds no independent account of conjecture, explanation or the origins of the rules.

## How to use a larger return

The [Colab cell](../../experiments/four-adas/evidence/Ada-evolving-groups.ipynb) covers both families, up to 64 members, up to 65,536 ordinary states and 64 generations per comparison. It archives all 16 four-act patterns per treatment at ages 1, 4, 16 and 64, together with paired conditions and reproducible examples. Counts are descriptive. The small study used two disjoint sets of 10,240 comparisons each. Each reused the same 256 keys at 40 configurations. They provide no estimate of the frequency of these effects in every possible architecture.

Start by checking which original-line differences appeared in only one of the two arrangements. The live totals tell us how often the site-dependent group alone split at generation 64 after all four repeated lines had merged by 16. For the reverse direction, replay the particular keys. Case 317 shows why. Only the repeated originals split at 64. The other group gave 1001, with its two originals agreeing even though its four lines had not merged. Use the separate intervention for equal numbers of changes before drawing conclusions about placement. The live comparison alone can alter both amount and location. If reporting an apparent return, replay intervening generations. Four sampled ages cannot date the first use. For any new regularity, state what would refute it on as-yet unseen keys before inspecting them.

The original question about what order information has to pass between independently arriving contacts remains open. These rings were given simultaneous updates and an agreed contact boundary. Nothing here derives either of them.
