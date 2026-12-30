# What reached the others?

30 December 2026 · [Earlier question](README.md) · [Procedures and records](../../experiments/four-adas/return/README.md) · [Predictions](../../agenda/four-adas-return.md) · [Second comparison](../../agenda/four-adas-substitution.md)

Suppose I change one pulse reaching a member of a group. She subsequently does something different. Has anything changed for the other members?

In one history, no. All seven continued exactly as before. In a second history the change reached member three on the next step and left a difference in what the group would pass on. In both histories the first member reversed her act. Watching only whether her act reversed would have missed the difference.

## What was supplied

Take eight members. Each has an ordinary store with four possible values. She emits zero for 0 or 1, one for 2 or 3. She also has two settings. One determines whether she receives from the previous member or the one before that. The other changes how she responds. These settings can change during life. Both pass to the next generation. Ordinary stores reset. The designer gave every member the same outside mark at each simultaneous step, a rule table and a way to act on her final store. A life lasts 64 steps.

The two founding histories P and Q differ in the order of two marks, 10 or 01. After that, all outside marks and imposed changes at birth match between the two histories within each arrangement. A split means that the first member's final act differs between these two continuations. I compare her actual acts, without asking her to identify an ancestor. A split does not establish a general ability to identify the order.

The investigator also made two additional lines by exchanging which founding history supplied which setting. They are separate comparisons. They do not send messages into the original two lines.

## Where the large return changed the question

I checked the archive through checkpoint 35. Its 213,975,040 cases include all the cases in checkpoint 29. The difference between the two saves gives 47,185,920 new cases. This interval is convenient because each of its 40 configurations has exactly 1,179,648 cases. Keys recur across configurations. Each comparison within a row uses the same keys on both sides. The four-state rows cover 4,195,328 through 5,374,975 inclusive. The sixteen-state rows start and end 32,768 keys earlier. Treat the rows as descriptions of those configurations, with no assumption of statistical independence.

For these six comparisons one group repeats a smaller ring exactly. The other has the same size but permits different changes at birth at corresponding positions in its copies. Both also change during life. The columns count the cases where **only one arrangement** gave a split at generation 64.

| Members | Ordinary states each | Only exact copies | Only site-dependent changes |
|---:|---:|---:|---:|
| 8 | 4 | 6,869 | 112,599 |
| 16 | 4 | 6,528 | 214,207 |
| 32 | 4 | 6,477 | 248,010 |
| 64 | 4 | 6,467 | 263,614 |
| 32 | 16 | 289,586 | 289,594 |
| 64 | 16 | 290,525 | 289,496 |

The last two lines matter. In the 32-member comparison the totals differ by only eight. Yet the arrangements disagree on which histories produce different acts in 579,180 cases. In the 64-member comparison even the direction changes relative to the four-state comparison. No universal preference for breaking repetition follows. The larger store also changes the size of the repeating unit, the rules visited and the number of independent positions in the control. No effect of memory alone has been isolated.

I checked another 47,185,920 cases from checkpoint 35 through 41, bringing the total to 261,160,960. In the next 1,179,648 keys for the 32-member, sixteen-state group, only exact copies split in 290,367 and only site-dependent groups split in 289,765. The small difference between totals went the other way. The large disagreement on individual cases remained. [Next interval](../../experiments/four-adas/return/survey-next.json)

This check included all archive links, interval totals and 16 saved example labels. I separately recomputed the first 32,768 cases in each of two configurations on the CPU. All 620 counts for each agreed. No claim is made to have recomputed every GPU case. [Aggregate return](../../experiments/four-adas/return/survey.json)

## What can be kept and what can be used

If only changes at birth occur after the founders, the same flip applies to corresponding settings in both histories. Equal bits stay equal. Unequal bits stay unequal. The positions where the two maps differ are preserved exactly. The arrangements can still differ in whether the first member acts differently. In this condition a split in just one arrangement cannot be explained by the other having lost the difference between the inherited maps.

When updates during life are allowed, two histories can lose every difference in the settings that will be passed on. Once that happens, reset makes the next lives identical under our matched continuation. This does not force the acts at the end of the life just completed to agree.

The GPU comparison also varies how many changes occur. To separate this, I used the first 32,768 keys again on the CPU. Keep both groups at eight. Repeat the changes from the first four positions at the other four. In the second arrangement move that second set of changes one position forward, wrapping around within its half. Do this every generation. The number and kinds of changes are now identical, including which changes occur together. The resulting settings can still differ.

| Changes after founding | Neither splits | Only repeated | Only moved | Both split |
|---|---:|---:|---:|---:|
| At birth alone | 20,931 | 3,966 | 4,343 | 3,528 |
| At birth and during life | 30,033 | 173 | 2,428 | 134 |

Of the 2,428, the repeated group's two original lines had already lost every transmissible difference by the end of generation 16 in **979**. In the reverse direction, the moved group had lost every such difference in **3** of the 173. In case 3628 this happened by generation 3. Exact repetition can preserve a distinction the other arrangement loses.

The stricter survey check asks whether the two extra lines have joined that agreement too. It counts 671 and 2 respectively on this panel. The original pair can coincide while an extra line remains different. That is why the two counts differ. I kept the stricter rule for the prediction already on record. [Counts](../../experiments/four-adas/return/panel.json) · [Original pairs](../../experiments/four-adas/return/boundary.json)

## The prediction that failed

Among the 671, in 478 the first member in the moved group already started generation 64 differently. In 193 she started with the same ordinary store and the same two settings in both histories. How many of her 64 received pulses had to be different in these actual lives?

I predicted that there would be a case with just one. There was none. The minimum observed was eight, in cases 14958 and 19147. This is a failed prediction about a specified set. Eight is not a general minimum. [All 671 cases](../../experiments/four-adas/return/distance.json)

## The second question

Even if eight deliveries differ, could changing one by itself change the act?

Across the 193 pairs there were 5,125 positions at which their receipts differed. At each such position I substituted the other history's pulse, once in each direction. I then let the whole group carry on. The results divide up as follows. A pair can occur on more than one row because it has multiple differing deliveries. Example order is by fewest natural differences, then lowest key, then earliest step.

| Acts switched by the one replacement | Positions | Pairs | First example |
|---|---:|---:|---|
| Neither | 2,062 | 193 | 14958 step 4 |
| Exactly one | 2,375 | 193 | 14958 step 5, P |
| Both | 688 | 177 | 14958 step 17 |

At least one act changed at 3,063 positions across all 193 pairs.

I repeated this while forcing all later receipts at member one to follow the unmodified host history. Out of 10,250 directional substitutions, 2,787 changed the act only when the group could respond naturally, 334 only when I fixed those later receipts, 964 under both conditions and 6,165 under neither. The two interventions answer different questions.

At 2,366 positions across 188 pairs, at least one direction changed the act only with a freely responding group. The first was 19147 step 15 in Q. At 327 positions across 104 pairs, at least one direction changed it only under fixed later deliveries. The first was 8258 step 8 in Q. These categories overlap.

For instance, in case 8258, at step 8, the first history originally ended with act 0. The substitution changed it to 1 only when I let the later receipts vary. The other history ended with act 1. The reverse substitution changed it to 0 only when I imposed the old later receipts. A test with fixed inputs can therefore miss an effect and can also produce one absent during ordinary interaction. [Individual interventions](../../experiments/four-adas/return/contacts.json)

## What happened at step 17

Take case 14958. The repeated group lost the transmissible difference by generation 10. In the moved group the two original lines still differ at generation 64. Member one started that life identically in both. Her receipts differed at steps 4, 5, 6, 9, 10, 12, 14 and 17. Both times at step 17 she was receiving from member eight. Her ordinary store was 2 in both histories. Her response setting differed by then.

| History at step 17 | Receipt | Store just after | Final act | Effect elsewhere compared with its own original |
|---|---:|---:|---:|---|
| P original | 0 | 2 | 1 | — |
| P with the other pulse | 1 | 0 | 0 | No other member changed. All inherited settings end as before. |
| Q original | 1 | 1 | 0 | — |
| Q with the other pulse | 0 | 2 | 1 | Only member three receives changed pulses from member one, at steps 18, 19 and 20. |

In the modified Q history, member three received one instead of zero at each of those three steps. Her connection setting and member one's response setting both finished at zero instead of one. No other inherited bit differed from unmodified Q.

The remaining 47 receipts at member one are zero in all four lives. With a zero receipt the rule here swaps 0 and 1, and leaves 2 at 2, for either outside mark. So 2 keeps giving act 1 and the other two values keep giving act 0. The first member does not need to retain a copy of each earlier receipt to produce this particular act. A reversed act does not mean the rest of her internal state has been exchanged. [Trace](../../experiments/four-adas/return/quiet.json)

## Why the same positions can keep emitting one

For the rule in 14958, assume every store is 0, 1 or 2 and no one selects a member storing 2. Then every receipt is zero. On these entries the rule also leaves the connection unchanged. The positions emitting one stay exactly where they are. Even a change in a response setting has no effect on the store under zero input. The same premises hold at the next step. By induction this lasts for **any later sequence of outside marks within the same life**, until a reset or another intervention. In the four lives above the premises hold by the end of step 20.

This guarantee concerns emissions and receipt. It does not fix what will be inherited. As a further check I changed the last outside mark from zero to one in both versions of P. Every pulse emitted and received throughout each life remained the same as before this further change. So did the two final acts. Yet member one's final response setting now differed between the two versions. Under zero receipt the store can ignore the response setting at the same time as another part of the rule changes it.

Which positions could be emitting one under those conditions? No two can be consecutive around the ring, since the next member would have to receive one. Conversely, if none are consecutive, each member has at least one predecessor emitting zero. Select such a predecessor independently at every position. This constructs the required connections. There are 47 such sets in an eight-member ring, including the empty set. This counts possible arrangements under this rule. It says nothing about how many arise from the specified births. [Derivation and check](../../agenda/four-adas-quiet.md)

For instance, set member one to 2, the others to 0 and all response settings to zero. Have member two receive from eight and everyone else from their immediate predecessor. Members three through eight now have exactly the same complete local state. They continue to agree, and member one continues to emit one without anyone receiving it. This last arrangement is a construction, separate from the observed case.

## Consequence for the theory

A past difference can change an act at its recipient, reach another member or survive into the settings passed on. Those are three separate claims. The first does not imply the second or the third in the comparison just made. The result does not establish that every combination of these three properties is possible. An account of perception has to specify whose subsequent activity is affected, through which actual receipt, and what remains available afterwards. A list of distinct internal states cannot supply those facts.

I supplied the rules, common timing, inheritance, variation and test of an act. The groups produced the particular connections, receipts and subsequent changes during their lives. I located the effective contact and described the rule afterwards. Nothing here shows that a group identified an ancestor, formulated an explanation or criticised a conjecture.
