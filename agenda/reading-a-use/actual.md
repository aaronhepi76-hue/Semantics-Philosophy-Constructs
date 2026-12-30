# Can losing one real delivery change the later response on every allowed history?

30 December 2026 · New hand conjecture after the [missing causal link](shorter.md). Before any trial. Use the same field, intermediate rule and supplied preparation as in [the earlier transmission](third-site.md).

Suppose there are at least three recipients A, J and K besides S and C. The number m of recipients can be larger. Give J **zero remaining uses** at the cut. J need not have been idle. Any number of earlier successes is allowed. No bound on the counts or earlier successes of the other recipients is needed. No new state, inspection of the current connections, clock of the field or conditional instruction is added.

The proposed fixed contacts have three consequences.

1. J gives one later pulse precisely when A had no remaining use. This holds regardless of whether A alone would activate or suppress S.
2. For every allowed history there is an actual A pulse at one of four specified positions. Withhold its delivery just at S. J now gives the opposite later response. This intervention removes no physical group gain at the sender and inserts no pulse. It can depend on the history. The contacts of the device cannot.
3. All gains at the end, including those of the selected diagnostic copies, can be made equal on every pair by the same fixed completion. After ordinary forced resumption every future ordinary pulse agrees with the same history without the insertion.

## The difficulty

In the [earlier construction](shorter.md) the particular response of S affected by a real delivery from A might disappear before influencing J. Use two possible ways of changing J in the same activity. Joint SJ lowers the input at J on S by m. Joint KJ raises it by one. S can have a positive effect on K without any prior bound on K's count. Both routes will have to be examined. Fixed compensation based on what was **supposed** to happen would be insufficient. The missed pulse changes which gains actually occurred.

## A common sequence used several times

Write `x=[r_A>0]` and `P=[y>0]` with `y=T_S−(m+1)Q_SA`. P within a particular sequence means its sign at entry. V is every site except S and A. A label alone means forced high. `J?K` forces J and makes K intermediate. Every unspecified contact is low. Use the following four parts.

| Part | Contacts before the S response | Actual A pulse | S response if delivered normally |
| --- | --- | ---: | ---: |
| I | `V, ?A` | 1−x | (1−x)P |
| II | `S, ?A` | x | xP |
| III | `S, V?A` | x | (1−x)(1−P) |
| IV | `V, V?A` | 1−x | x(1−P) |

Use one of three ways to give the indicated S opportunity, as prescribed below.

* **Alone** gives `?S`. No pair can gain.
* **Together** gives `J?S`. A response contributes one SJ increase. In the uses below a joint response before the last part either raises an already positive y or occurs when the remaining test will tie for either sign.
* **Through K** gives `?S, J?K`. K copies the preceding S response. In fact the first V increases its input on S from `r_K−1/m` by one. No other group in or between these sequences decreases it. On this contact the previous pulse set is either S alone or empty. J and K gain together exactly when S pulsed.

The [four-position calculation](third-site.md#first-keep-the-entire-transmitted-pattern) of the intact responses still applies. V occurs without A three times and with A once. These four groups increase J's input on S by four. A's input on S increases by one. End **every** sequence by forcing `AS, (AC)^(m−1), (SC)^m`. This subtracts one at A, makes no net change to y and leaves J and K alone. The next sequence can therefore test the original x again. Neither y nor the count at K is read by the supplied procedure.

## Make the two changes count at J

Use these rows from left to right. The entries select which S opportunity to give after the two contacts of each part above.

| Stage | Repeats | I | II | III | IV |
| --- | ---: | --- | --- | --- | --- |
| Earlier | m | Alone | Through K | Alone | Through K |
| Decisive | 1 | Through K | Together | Through K | Together |
| After the J responses, first | m | Through K | Alone | Through K | Alone |
| After the J responses, last | 1 | Together | Alone | Together | Alone |

Count only the variable joint increases on SJ and KJ, writing them as u and v. The first m sequences supply mx on KJ and leave y as at entry. The decisive sequence ordinarily contributes x on SJ and 1−x on KJ. This makes `v−mu=1−x`. To see the role of each real transmission compare the following predictions just after this sequence. The asserted gains include the earlier m sequences. P is the sign in the decisive sequence.

| x | P | Withhold A only at S in | Effect on S | Intact (u,v) | Altered (u,v) | Altered v−mu |
| ---: | ---: | --- | --- | --- | --- | ---: |
| 0 | 1 | I | Pulse lost | (0,1) | (0,0) | 0 |
| 0 | 0 | IV | Pulse appears | (0,1) | (1,1) | 1−m |
| 1 | 1 | II | Pulse lost | (1,m) | (0,m) | m |
| 1 | 0 | III | Pulse appears | (1,m) | (1,m+1) | 1 |

At I and II the omitted A signal was the only sender. At III and IV it was the part of a full neighbourhood that suppressed S. The extra S pulse at III is followed by its transmission to K. At IV it occurs alongside J. Neither changes which original A pulses occurred. The next forced cues remove the respective pulse differences. In particular the S response in IV can still occur after the added response in III.

## One delayed response and a return to common gains

The four V contributions per sequence have accumulated `N=4(m+1)` at J. Force `(SJ)^N, (JC)^((m−1)N)`, subtracting N. These fixed pairs will be counted separately in the completion. Now give

`S, S?J, JC, S, K?J, S, S?J.`

The **first** J test receives `v−mu−1/m` at an ordinary intermediate contact. Consequently it fires on 1−x in the intact case and on x in each named changed case. Its preceding pulses always consist of S alone. No earlier signal persists in that pulse set.

The same J response also supplies a joint SJ increase if it occurs. After it, the variable totals are one of

* `(u,v)=(x,mx)` with difference 0,
* `(u,v)=(1+x,1+mx)` with difference 1−m.

This follows row by row, including both intact possibilities. The forced JC adds one to the input at J. When the difference was zero, the next J response adds KJ, then the last one adds SJ. When the difference was 1−m, both are silent because 2−m−1/m<0. So after these three J responses **both copies** have u=1+x and v=1+mx. The other pairs have also gained the same totals. In the absence of these later J contacts, a reversed response need not repair the altered gains.

Use the last two rows of the stage table. They add m(1−x) on KJ and 1−x on SJ respectively. In the last row a joint increase in part III might take y across zero, but in that case x=0 and S receives every neighbour at IV. Thus the final counts of these variable pair gains are two on SJ and m+1 on KJ. All remaining groups have prescribed total multiplicities. As in the [original completion](transfer.md#removing-all-later-effects-on-ordinary-pulses), repeat each counted group of size h≥2 another h−2 times, then raise the smaller integer pair gains to the common maximum by forced pairs. No actual response is used in making this list. The subsequent first restoration step is forced.

## Limits and ways to defeat the claim

* If J already has a use left, its input shifts by one. Try r_J=1 with x=1 on the very same contacts. Its first J response should then be present despite x=1. A supplied constant count could be compensated, but this does not give a single word valid for unknown r_J.
* Check all four actual positions, including cases in which a delivered pulse has no downstream effect and cases where removing only a joint increase is decisive. Keep all actual, intact and altered gains. Withhold S just at K on the active through-K route. Also remove or restore only the changed pair increment with the live pulses left untouched. This test concerns the active, decisive S pulse on the route through K, including the pulse added by the earlier omission. A copied pulse at a different time need not be individually decisive. During the added route on an altered history there is no corresponding intact S pulse to withhold.
* Compare the entire state at the common forced restart, distinguishing identical numerical strengths between intact and selected altered copies from identical later responses between an insertion and its omission. Shorten the repair and omit the uniform completion on separate copies. Check that the essential contacts really are doing something. Any one legal history where a named omission misses the delayed switch or changes an allegedly preserved use would defeat the guarantee.
* Two recipients leave no separate K in this construction. A missing ingredient here has not been proved necessary. The rule for one fixed contact compares an input to zero. The designer supplied the timing, cues, and a recipient with a specified count. The investigator identifies the routes, the four cases and which delivery to withhold. J actually responds to the state before its opportunity. It does not ask what A knew, or what might have happened on a different trial.

## Prior comparisons and checks

The protected destination in [sharing and loss](../../experiments/sharing-and-loss/README.md) and the [previous missed increase](../../experiments/automatic-suppression/README.md) tested a different family of picture contacts. In [the repeating study](../../experiments/returning-use/README.md) the response still depended on an earlier pulse in one phase. The present claim concerns one fixed insertion, a prescribed later reading on J, an effect initiated by withholding one **received**, variable pulse of A, and a common final gain even on that altered history.

Exercise the four combinations of x,P for m=3,4,5 on common opportunity schedules with zero at J, including examples where J already responded and where A or K has several remaining uses. Add arbitrary short histories at m=3. The early S response necessarily differs. Compare the common **immediately previous** pulse S alone at the later read and inspect the changed strengths then. Test the count limit, all possible actual removals in the decisive sequence and selective loss of a gain separately. Use the literal field and a second independent reconstruction of the claimed contact series. Retain the exact gains and labelled examples in the record. No study is treated as a measurement of a neuron's behaviour.

### Specific negative comparisons after review at 0f19cbe

At m=3 give A the only receipt in one cycle with no activities. At the ordinary first delayed J test the input is −1/3. Intercept S at K in an **earlier** IV instead of changing the decisive sequence. The predicted input is −4/3 and J is still silent. On a separate intact copy omit the last J repair by keeping S high but giving J low. Retain the planned completion. This removes a single SJ increase. After forced restoration and an empty receipt, the first activity at J should succeed instead of failing. In a different comparison start with one empty cycle and omit the uniform completion. K's input on S has gained 8(m+1) from the V and AV groups and m+1 from KJ, or 36 altogether. K should respond on its next complete opportunity without a new receipt.
