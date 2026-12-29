# What happened in the checks?

29 December 2026 · [Overview](README.md) · [Procedure and records](../../experiments/count-together/README.md) · [Predictions](../../agenda/count-together.md)

## One change in the past

In the [operand record](../../experiments/count-together/evidence/operands.json) see three → incoming → 035 and 025. Numbers such as 035 list occupied sites. Both cases start at 034 with strengths 1, 2, 3. Both end at 014. Every occupied place after the opening shows 2. At each step the procedure receives the two triples of adjacent sums. In the middle the first triple stays (2, 2, 2). The second changes from (4, 0, 2) to (4, 2, 0).

The earlier record at 0 has total 3 over two readings and has visited only 0. At 5 it has total 5 over two readings and has visited 4 and 5. Both records are identical across cases. Each has the same right to reach 0 considered alone. The remote record has total 4 in either case.

| Intervention | Through 035 | Through 025 |
| --- | --- | --- |
| Ordinary comparison at 0 | Uses 5, below, new | Uses 0, above, again |
| Exchange just the two local totals | Uses 5, above, new | Uses 0, below, again |
| Exchange the entire remote record instead | Uses 0, above, again | Uses 5, below, new |
| Permit reuse of an old site on this last call only | Both reports | Both reports |
| Restore exclusion and original state | Uses 5, below, new | Uses 0, above, again |
| After the ordinary comparison, present 245 | At 5, below, again | At 5, above, new |

For 025 to 014 the old candidates are 0 or 5 at 0, 0 or 2 at 1, and 5 alone at 4. In destination order the procedure tests (0, 0, 5), then accepts (0, 2, 5), then rejects (5, 0, 5) and (5, 2, 5). The calls on the accepted combination therefore precede both proposals to use 5 at 0. The downstream use of 0 and the exclusion of extra answers have different explanations. The more permissive version still performs the accepted calculation.

The program records the old site from the assignment being applied and the actual count, total and visits passed to the comparison and the update. The old site number itself is absent from the comparison's argument. One unobserved copy repeats each of these selected steps and checks the same returned results and complete state. No observation of the program supplies a future answer to the receiver.

The two totals were exchanged on copies. Each exchanged state also occurs under the ordinary opening amounts 3, 2, 1. Across all nine combinations of opening amounts at 0 and 4, varying 4 alone changes the total read at final 0 through 035. Varying 0 alone does it through 025. The current comparison can register equality when its two possible origins would have the same effect on strength. The visit reports can still differ.

The further use on 245 takes the updated record at 0 as its operand at 5, with total 7 or 5 over three. The earlier report of a decrease or increase is never needed as an input. The [two operations](../../experiments/what-changed/evidence/circle.py) use the same earlier record separately. These are new executions of the old procedure, not historical observations of what it did in a previous session.

## What was wrong with the first controls?

**The moved record had two differences.** A record of having visited only 3 is impossible at 2. Moving a whole reachable record from the other history also changes its set of visits. A longer test fixes this. Start at 025 with strengths 1, 2, 3, then 034, then 035 or 025, finally 014. All strengths after the opening are 2. Before the last display, the entire states agree except for the position of one record. Both remote records have visited 2 and 3, both total 6 over three readings. The two local totals are 5 at 0 and 7 at 5. Moving only the remote position exchanges two ordinarily reached states and reverses the result. Restoration recovers it. Starting at 024 would let the same sums be separated in several ways. Circle declines that display.

**Reuse throughout changes the past.** Allowing the same earlier light to supply several new ones on the last call gives two old records in four applications at 0. Allowing it throughout also permits the path from 0 to 5 to 0. Its total is 3, with visits to 0 and 5. This third record adds no sign or visit report at that final site. The numbers of applications are now 16 and 8, respectively, across the two cases. Simply counting the different answers would hide that change in activity.

**A switch can imitate the original contrast.** Take the total from 5 when the other light is at 3 and from 0 when it is at 2. This rule survives the first exchanges. Keep the entire 034 then 025 prefix fixed. Finish at 014, 013 or 012. The actual predecessor at 0 is 0, 5 and 5, respectively. For 013 the arrival at 3 needs 2. The arrival at 1 consequently takes 0. For 012 only the arrival at 0 can take 5. The sums covering 0 stay fixed throughout the three finishes. These cases defeat that particular switch. They deliberately vary the endpoint, so they are outside the fixed-endpoint bound. A switch responsive to the whole situation and a later reconstruction are still possible implementations for the same outputs.

## A contribution that can no longer be identified

The letters in this table abbreviate displays given to the investigator only. Return (R) adds 02, 15, 25. Exchange (E) adds 03, 14, 25. Start once at 25. Each R preserves the two opening histories at those sites and each E exchanges them. See [the two journeys](argument.md) and the [actual operands](../../experiments/count-together/evidence/operands.json) under two → equal_whole_states.

Give **every** occupied place strength 2. Stop just before the last 25.

| Blocks | Opening reaching final 2 by the permitted motions | State at 1 | State at 4 |
| --- | --- | --- | --- |
| R, E, E | 2 | 9 readings, total 18, all six places | 9 readings, total 18, all six places |
| E, E, E | 5 | 9 readings, total 18, all six places | 9 readings, total 18, all six places |

These are the only two records in the one surviving arrangement. The stopping flag is false in both. The recipient's settings agree. On the final display 1 supplies 2 in both cases. Every common continuation must agree, by induction on the steps. The reports the investigator saved earlier are outside this state.

A further check after reviewing the result made the boundary explicit. The paths into the last 2 are 2 → 2 → 1 → 2 → 3 → 4 → 5 → 0 → 1 → 2 and 5 → 0 → 1 → 2 → 3 → 4 → 5 → 0 → 1 → 2. At the other place, 4 on the penultimate display, the receiver reports a first visit in the first history and a return in the second. See previous_report. A recipient retaining that report could separate these two cases. Circle adds 4 to the visited places in either case. Just after that update its own records agree. At the last application there is no choice between opening identities.

Now lower just the opening amount at 2 to 1. The two pre-final totals at 1 are **17 and 18**. At 4 they are 18 and 17. The final comparison at 2 becomes above in the first and stays equal in the second. The original equal amounts followed different routes to an identical state. The result does not show that the recipient has a recoverable record of which opening provided the original 2.

The experiment checked all 62 ordered choices of one through five blocks with opening 1 and 3. A device copying a sign or remembering only whether an odd number of exchanges occurred can match their final direction at 2. But in a single R, change the penultimate amounts from 2, 2 to 3, 1. In a single E change them to 1, 3. Both previous comparison and visit reports stay fixed in their respective cases. Both final comparisons change to equality. Each direction still has the same number of exchanges as before. The mixed middle displays 02 then 14 and 03 then 15 each leave no complete assignment.

## How hard did we try to break the bound?

The [six-place sweep](../../experiments/count-together/evidence/fields.json) tries all three-display placements with two or three occupied places, distinct opening amounts in increasing site order (1 and 3, or 1, 2 and 3), then 2 throughout. The examiner keeps histories with uniquely separated fields and legal movements. Pair two different middle displays with the same first view and identical endpoints. Count each occupied target once for each unordered pair. The possible **opening sites** are recovered from the actual earlier totals entering the final calculation and compared with independent complete movements.

| Lights | Legal histories | Pairs | Targets | Same origins | Changed with overlap | Disjoint, at least one set multiple | Different single origins |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 843 | 462 | 924 | 774 | 150 | 0 | 0 |
| 3 | 2,514 | 1,794 | 5,382 | 2,664 | 1,998 | 132 | 588 |

The last column counts targets, not histories. The 588 switches occur in 276 pairs. With two lights one changed view can still narrow the possibilities. For example from 12 to 12, through 12 the final 1 can inherit either opening. Through 03 it must inherit 1. A conflict and a failure to separate the field are outside this table. The counts describe the stated tests only.

For an additional one-step check, the examiner considered all 4,096 fields. There are 2,702 uniquely separable fields including silence. Of the 63 nonempty sets of occupied sites, only 024 and 135 have no separable representative. The test prefers uniform 2 where possible and then takes the first separable positive levels in numerical order. This gives 847 ordered pairs of equal-sized sets, of which 601 permit a complete assignment. The old receiver exercised 3,822 comparisons and as many updates on those feasible pairs. Distinct individual links summed over pairs number 2,790. Across all 847 cases, the arguments, joint reports and stored effects agreed with direct movement enumeration. This check is by representative position sets, not every possible amplitude sequence.

## Which rivals survived?

The [mathematical comparison](../../experiments/count-together/evidence/links.json) puts all occupied strengths at 2 and keeps only uniquely separable fields. It counts ordered pairs of earlier and later sets. The right columns count feasible pairs retaining at least one link that no complete legal assignment could use.

| Places | Feasible | Infeasible | Use every local link | Remove sole options once | Repeat to exhaustion |
| --- | --- | --- | --- | --- | --- |
| 6 | 420 | 246 | 294 | 36 | 0 |
| 8 | 4,884 | 6,284 | 4,152 | 1,528 | 40 |
| 10 | 50,410 | 123,340 | 46,490 | 22,500 | 930 |

No elimination lost a legal link. Both sides were inspected simultaneously in each round. For 0123 to 1234, the first round settles 0 to 1 and 3 to 4 but still permits 2 to 2. The next round removes it. The [eight-place case](reservation.md) defeats any number of these rounds. Changing the old 2 alone to strength 1 exposes an extra increase at the new 1 under repeated deletion. Finding any complete assignment and checking cycles gave exactly the enumerated links in every row. A [later independent calculation](../../experiments/count-together/evidence/checked.txt) counted destinations for each subset and reproduced the exclusion counts.

Identical possible partners at one site need not mean identical activity. On two successive 014 displays the old 4 can only go to 4. The old procedure actually compares it twice, once per way of assigning 0 and 1, with one distinct answer there. On two successive 12 displays it returns opposite signs together, excluding the two spurious combinations of identical signs. The proof about single sites does not guarantee those joint results.

[Separate finite checks](../../experiments/count-together/evidence/rings.json) covered the constructions on even rings from 6 to 40 places. For two altered displays they examined 2,224 permitted gap patterns up to rotation over 99 choices of size and population. For one altered display they tried 171 placements of the moving light. At the greatest separation the nearest endpoint of either changed sum was 18 places from the target. A small independent search for disjoint complete maps also tested the sparse argument and the common empty pair. See [the proofs](limits.md) for the unbounded claims.

## Interpretation and scope

The results distinguish the proposed operation from target-only calculation, unrestricted reuse, a particular switch, copying the earlier sign and several ways of resolving conflicts. The six-place individual answers leave the repeated sole-option explanation intact as a rival implementation. The procedure we actually read instead tries complete assignments. We have no evidence of discovery of the movement rule or access to an enduring name. Nothing in the proof requires the true outside lights to obey that rule.

The full manuscript of Computational Semantics reviewed locally matches [the registered digest](../../sources/README.md#computational-semantics). The [earlier programme](../perception-agenda/programme.md), [contact and loss study](../a-missing-occasion/README.md), [two applications](../one-selection/README.md) and [sound and movement procedures](../../experiments/what-changed/README.md) supply the context. Existing material was searched locally. The report makes no priority claim about the wider literature.

The first argument and plan were recorded at 16a5a96, the revised controls and exclusion proof at 227e8e6, and the finite qualification at 3bf66bc. The original ten-place obstruction was superseded by the smaller eight-place deduction before running. These local revisions record the order of the work. They provide no independent timestamp or evidence that the supplied assumptions are true.
