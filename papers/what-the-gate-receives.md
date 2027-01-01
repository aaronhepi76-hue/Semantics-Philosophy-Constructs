# What has to reach the gate?

1 January 2027 · [Plain account](../reports/which-activity/README.md) · [The question before the proof](../agenda/which-activity.md)

A common signal may have different consequences at gates prepared in different ways. This makes it hazardous to read what a signal carried straight from what happened next. Here are three paper comparisons. The routes, apertures, pulses, rules of operation and demands are our provisions.

## 1. A test for a common instruction

Fix the time a part must commit, its information up to then, the set of commands, and the operation of everything downstream. A command may be a whole permitted sequence fixed at that time. For each admissible history including downstream conditions, list the commands which produce the demanded effect. If an unknown later condition can vary, include every allowed continuation. For a guarantee one command must work across the continuations the part cannot yet distinguish.

**For finite sets and an unrestricted choice of rule, an exact rule exists if and only if the successful command sets of all histories indistinguishable at the sender share at least one member.** Necessity follows because the sender must give the same command. For sufficiency select a common member for each attainable record. This extends the [one-answer case](reading-a-surviving-effect.md). It is silent about which physical part, if any, implements the choice. A procedure able to make additional observations has to specify a common strategy, including which observation to make first.

Two consequences matter here.

- Different required **effects** need not rule out a common command. A single pulse can release a brake at whichever gate is armed. This gives no reason to credit the sender with identifying that gate.
- Looking only at pairs may miss a failure. Give three alternative lines to a single release. In each history one line is broken. Only one line may be pulsed. Any two histories have a working line in common. If any of the three failures can occur with the same input at the sender, no line works in all of them.

For separately wired stops which always obey, one command names the set to stop. Then finding opposite required effects on the very same input is decisive.

### The old two-activity question

With first readings 0, second readings 0 and 1 in either order and exactly one discrepancy, both settings must agree. If the returns are **already delivered to their own gates**, either setting can control a single common instruction. Stop on local 1 when that setting is Same. Stop on local 0 when it is Different. This survives both reversals in [the earlier proposal](../reports/using-a-repeat/README.md#7-what-we-still-supplied).

Give four activities the second readings 0,1,1,1. Settings Same, Same, Different, Different require stop 2. Settings Same, Different, Same, Different require stop 3. A common trigger that sees only totals and acts on unchanged local readings cannot work. A gate already affected by its own setting **can**. Five activities allow repetitions of both readings and both settings. Use 0,0,1,1,1 with Different at 4,5 or at 3,5. The discrepancy moves from 3 to 4.

These corrections concern what could be claimed from success. A local gate still owes its success to the delivery of the right reading or to a relation that substitutes for that delivery.

## 2. One way the delivery could actually arise

A separate wheel is driven at each start. A record of its old second reading travels to a free memory whose place is unannounced. A mark at the wheel made by the actual earlier comparison sets a gate. Each memory gives a load pulse when it receives a sealed piece. Later it will release its bit through whichever connection was installed for it. The bits are unavailable when connections are made.

Allow arbitrary settings, any number of mismatches, and one arrival per start with no loss or duplication. All starts have distinct times. So do all loads. A separate contact identifies the starting wheel and another identifies the loading memory. Neither identifies the other end. Waiting wheels can signal at two ages a and b on a reliable common time scale, with 0 < a < b. Each trip has one of these durations. All wheel-to-memory connections are possible. No already-used wheel may claim another memory.

At a load, give an unmatched wheel of age b first access to the connection. If none responds, use age a. At most one wheel can have either particular age. Having claimed a memory, the wheel disables its other claims.

Suppose all earlier locks are correct. If a waiting wheel of age b exists, this is its last chance. Its load must be here and there is only one load now. Otherwise the actual source must be the unique waiting wheel of age a. The argument begins with no earlier locks and repeats for each load. Every connection is formed correctly. When the bit is released, its wheel's prepared gate can interrupt on a discrepancy without any central reconstruction of the earlier setting.

For a = 5 and b = 7, take the following two histories. The numbers in the last column refer to wheels numbered by start order.

| Starts | Loads in memory order | Wheels connected in that order |
| --- | --- | --- |
| 0, 1, 2, 3 | 5, 6, 7, 8 | 1, 2, 3, 4 |
| 0, 1, 2, 3 | 6, 7, 8, 9 | 2, 1, 4, 3 |

Each bank taken alone has the same internal spacings. At time 7 wheel 1 has already been used in the first history and is still waiting in the second. With every setting Same, release 0,0,1,0 in memory order. Wheels 3 and 4 respectively must stop. If an older wheel were allowed to claim a second time without losing the earlier lock, the third release would instead reach wheels 1 and 2 respectively. The common time relation and prior suppression of claims do work. Neither bank's order alone suffices.

### Limits on that construction

Allow any three positive durations a < b < c. Use starts at 0, b − a, c − a. Load at b, c, b + c − a. These can be interleaved with starts. The order of wheels supplying the loads can be 1,3,2 with durations b,a,c or 2,1,3 with durations a,c,b. All the visible times and even the counts of each transit duration agree. Let all settings be Same and only the first memory release 1. Different wheels must stop. No rule on just those contacts can guarantee the right connections across all such histories. This does not exclude a different spacing law or a further signal.

For a separate tolerance calculation allow durations in windows of radius δ around 5 and 7. Within each bank require separation of at least one time unit. Give a waiting wheel contacts that remain active throughout the two windows. This changes the exact-age switches. If δ < 1/2, each window contains at most one candidate in either direction. A waiting wheel in its later window must take the present load, since there cannot be another in that window. At δ = 1/2, starts 0,1 and loads 5.5,7.5 admit either correspondence. This is a sharp threshold under the stated spacing.

A part sensing only the order of the old exact-age pulses and loads would have a weaker resource. With starts 0,1 and a positive ε less than half a unit, compare loads at 5 + ε, 6 + ε with loads at 6 − ε, 7 − ε. Both sequences put a load between pulses 5 and 6 and another between 6 and 7. At radius ε the first assignment must be in order and the second reversed. The ability to register actual membership in a window matters.

These assumptions differ from [the earlier shutter](../reports/late-reading/README.md), which could prevent a reading from travelling. The need to fill every last opportunity would then be gone. In [the anonymous reports](../reports/which-arrival/README.md) limits on counts instead settled one address while leaving others open. Neither study tested this delay rule.

A later calculation over all the start and load times could yield the same ordinary effects. Installing a different attainable set of locks after loading and before release would redirect the proposed machine. A rival consulting a separate record of times and ignoring the locks would keep its answer. This comparison has not been run.

## 3. When the receiver gets another contact

Two drives L and R each operated once. Each prepared a different pump through a temporary clutch. Either assignment is possible. Both pumps already deliver to distinct tanks. Call the drive that prepared a selected pump j, using 0 for L and 1 for R. Let s mean the setting actually made there and y its old second reading. The first reading was 0. Allow every combination and both equal and unequal settings across drives.

At a drive let a gate send a veto d when the actual setting clashes with the returned y. In bits, d = s ⊕ y, where ⊕ is 1 exactly when the inputs differ. A pump's brake can obey its veto directly. Its veto alone does not reveal the setting. With d = 1 it could have been Same on 1 or Different on 0.

Add another use. A load at either pump independently selects it for service before disconnection. A tug through its clutch tilts a balance towards the drive that prepared it, giving j. A service part can meet the tilt, the veto before any movement and y at that drive. It can form s as d ⊕ y. Then all three contacts end. A coupling subsequently offered to a gate has either shaft size and either thread direction. All four possibilities remain open. The gate must admit it just when the size agrees with j and the thread agrees with s. The physical associations to size and thread are supplied.

**No second source at the gate.** If one instruction is its only historical input, the gate needs four possible instructions. Any two different pairs (j,s) left alike can be met with the same future coupling that fits just one. Four suffice by sending the pair. If there are exactly four, the instruction distinguishes the pair up to a change of names.

**One additional contact at the gate.** Now let the gate sense one feature of the prepared seat. It receives either j or s and can tell which it received. Both options remain possible after every history, and **every** coupling remains possible with **either** option. The writer has to commit before learning which. Two instructions suffice. Moreover every exact scheme using only two must give the following division, up to exchanging the names of the instructions.

| Earlier drive | Earlier setting | Instruction |
| --- | --- | --- |
| L | Same | 0 |
| L | Different | 1 |
| R | Same | 1 |
| R | Different | 0 |

With the drive available locally, the two settings on a given drive need different instructions. With the setting available locally, the two drives with that setting need different instructions. The two-by-two table has to alternate. Even if there were extra history, no cell could use both instructions because a neighbouring cell needs a disjoint one.

The gate checks the visible feature of the coupling against the seat and checks that the two coupling bits combine by ⊕ to the received instruction. Thus an instruction which singles out **neither** historical fact permits exact use of both. For example, send 0 and offer an L, Same coupling. A seat showing L admits it. A seat showing R rejects it. If a blank contact can follow every history and admit every candidate for inspection, four instructions become necessary again.

The independence requirement matters. Suppose a mismatch always causes one mismatching feature to be exposed. Let matching couplings expose either. Then comparing the visible feature suffices with a constant instruction. Both kinds of inspection occur and so do all candidates, but particular combinations have been ruled out in advance.

Keep equal settings among the allowed cases. If only opposite settings occur, j ⊕ s just equals the setting at L for either pump. With both drives on Same and y = 1 at both, exchange the clutches while selecting the same pump. The vetoes and readings agree and the required instruction reverses. Changing only the actual setting at the selected drive keeps the correct fresh comparison of the readings fixed but reverses the required instruction too.

The continuity of each clutch, the reverse contact, the later gate's access and the independent future demand are assumptions. To distinguish this arrangement from direct preparation, substitute a reachable instruction after disconnection and keep the seat and candidate fixed. With a matching candidate the proposed gate now rejects it. A gate connected directly to both features could ignore the substitution. Crossing only the reverse sensing connection could leave every brake correct while spoiling service. These too are predictions on paper.

**Which act?** The drive identifies the act here only because it operated once. If the same drive acted twice with the same setting, every size and thread check might still work while the order of the acts was completely lost. To make the difference matter, let two equal completed acts supply different pumps and require service at the pump supplied by the first act. Neither a pump already labelled first nor visible start order should settle it in advance. [Receiving a copy](a-copy-or-a-repeat.md) and [using one act twice](after-shared-use.md) must be separated from completing two acts. This is a reason to keep the identity of an activity, the value of a comparison and the occasion on which it took place separate.
