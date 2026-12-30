# Can the destination take part in its own preparation?

30 December 2026 · A new argument before testing the following sequence. [Earlier version with a separate relay](actual.md) · [Different tests of an actual contribution](shorter.md)

The earlier construction gave a third recipient K a role in transmitting the pulse from S to J. Allow J two earlier opportunities to respond on the way to the fixed later read. This permits **any m≥2**, including four sites in total. It still requires r_J=0. There can have been arbitrarily many previous uses at J.

## An alternative fixed sequence

Use a=r_A−1/m, x=[a>0], P=[y>0] with `y=T_S−(m+1)Q_SA`. V is everyone except A and S. Pulses from the previous step reach a site. A question mark in a contact specifies intermediate intensity only. A pair written together receives forced high intensities at both sites.

1. Give `S, J?A` exactly m times. Each response at A adds AJ and makes a larger by one, so all m responses equal x. These increases do not change y.
2. Give the following four parts. The two separate opportunities at J follow S. The other two give J high at the same contact as the S test.

| Part | Contacts | Earlier A bit | Intact S bit |
| --- | --- | ---: | ---: |
| I | `V, ?A, ?S, C?J` | 1−x | (1−x)P |
| II | `S, ?A, J?S` | x | xP |
| III | `S, V?A, ?S, C?J` | x | (1−x)(1−P) |
| IV | `V, V?A, J?S` | 1−x | x(1−P) |

3. Give `(SJ)^2, (JC)^(2m−4)` to subtract four at J on S. Then `S, S?J, JC, S, C?J, S, S?J`. It is the first of **these three** J opportunities that has to show the delayed effect.
4. Repeat `AS, (AC)^(m−1), V, J?A` exactly m times, then give `SJ, S, S?J`.
5. Complete the fixed gains described below and resume ordinary restoration.

## Why this could work

At the two earlier copies in I and III, J receives S or nothing. Its single-S input at I is `mx+1−1/m`. By III there have been two positive V contributions and the possible joint SJ in II. A gain there costs m, but in all considered cases it requires x=1. Thus the input at III on S is at least `2−1/m`. Both times J copies S, giving JC if the copy is active. This is an actual intermediate response of J **before** the separate later test.

Let u and v count variable joint increases of SJ in II and IV, and JC in I and III, respectively. The four V groups add four to J's input, subtracted in step 3. At the first later J opportunity, on S alone, the numerator is

`mx + v − mu − 1/m.`

Ordinarily u=x and v=1−x. The intact J response is 1−x. The same four selected omissions used in the [other construction](actual.md) give these predictions.

| x | P | Omit actual A at S in | Changed u,v | Changed input |
| ---: | ---: | --- | --- | ---: |
| 0 | 1 | I | 0,0 | −1/m |
| 0 | 0 | IV | 1,1 | 1−m−1/m |
| 1 | 1 | II | 0,0 | m−1/m |
| 1 | 0 | III | 1,1 | 1−1/m |

No absent pulse has to be supplied. The old S and J activity can differ while the **immediately previous pulse set** is the same singleton S.

The first delayed J opportunity increases u on a response. The resulting u,v are either x,0 or 1+x,1. JC makes only the former case active at both following tests, supplying the missing increases. Now u=1+x and v=1 in either copy. The input at J on S is 2−m−1/m. As seen in the [earlier experiment](actual.md), exact equality of strengths at this step can precede equality of the pulse set.

## Restoring A and J

At entry to step 4 A's input has become `a+mx+1`. Each AS with m−1 copies of AC lowers it by one. The following V forces its sign-reversed test at J?A. On x=0 A fires, restoring that one unit each time. On x=1 the tested input before sign reversal is always positive, ending at a+1. Thus all m tests give 1−x, and the total variable AJ gain from steps 1 and 4 is m. The m V groups and m(1−x) AJ gains raise J's input. After the further SJ it stands at

`2 − m + m(1−x) − 1/m.`

It is strictly positive exactly when x=0. The final J response gives the complementary SJ increase. In total the groups contributing change are

| Group | Multiplicity |
| --- | ---: |
| V | m+3 |
| AV | 1 |
| AJ | m |
| AS | m |
| AC | m(m−1) |
| SJ | 5 |
| JC | 2m−2 |

If names coincide as at m=2 with V=JC, add both multiplicities. The [same completion rule](transfer.md#removing-all-later-effects-on-ordinary-pulses) makes all subsequent ordinary responses independent of inserting the sequence, even on the four selected omissions.

For m=2 there are 38 contacts before completion. In order SA, SJ, SC, AJ, AC, JC the predicted gains are `(2,5,0,5/2,5/2,15/2)`. Force `AJC, (AS)^6, (SJ)^3, (SC)^8, (AJ)^5, (AC)^5` to bring them all to eight. The whole sequence then takes 66 contacts. These numbers should be checked directly.

## What could still defeat it?

Check these contacts for m=2 through 5 on the four common schedules in the preceding study, and all m=2 histories of one to three cycles with receipt and opportunity subsets in fixed order and r_J=0. Record the J opportunities separately. An erroneous copy at the earlier J opportunity, a missed sign in one of the four cases, disagreement between a changed pulse and the corresponding change to the joint gain, a discrepancy in the intermediate restoration or unequal gains defeats that part. Check each actual A omission, suppress S locally at the earlier J response, alter the corresponding gain alone and compare after resumption. Include a failure outside the zero-count condition.

Both the timing of the later opportunity and a recipient at its last-use boundary are supplied. Earlier J opportunities distinguish this claim from a guarantee where a fresh part receives the result for the first time. No adaptive choice of which inputs to present is allowed. Choosing which intervention to try on a copy remains the investigator's job.

## Further controls after review of 40936f5

Block A locally at S at **all four marked positions**, leaving the actual sender pulses and gains intact. Two of these deliveries were already absent. The first two S reads become silent. III and IV activate precisely on P=0. Thus u=v=1−P. The input at the fixed later J contact becomes `mx+(1−m)(1−P)−1/m`. It is positive exactly for x=1. The repair has the same counts as on the named altered history. This is a fixed rule for a set of positions, whereas the effective single deletion can depend on the history. It supplies no false pulse.

The opening AJ gains already depend on x. Remove just one such gain with the pulses undisturbed. At m=2 with a single A receipt and no opportunities the intact and III-omission inputs should go from −1/2 and 1/2 to −3/2 and −1/2. J at the earlier copy should still respond to the added S pulse. Thus A's direct contact and the influence through S both matter to the switch. Test this apart from the other changes.

A separate control tries blocking the variable S pulse at each earlier **intermediate** J opportunity. At x=P=1 S fires at II with J high. Neither copy at I or III has an S input. A lost SJ gain in II can still change the later result. On the corresponding IV route it is the addition of such a gain that matters. Isolate the actual changed increase from any claim that J always received a pulse of S at intermediate intensity.
