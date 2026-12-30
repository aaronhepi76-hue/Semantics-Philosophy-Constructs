# Can Ada use the same possibility twice?

30 December 2026 · A proposed rule of construction · [Research reports](README.md)

**A relationship can be definite while the things it relates are still unsettled.** How could that make a difference to a machine?

## Which light supplied which observation?

Two lights move. Both now have strength 2. One is at place 4. Its strength can be above or below its own earlier average. It can be returning to this place or visiting for the first time. Here are all the possibilities at 4 in two [saved records](../experiments/what-changed/evidence/records/motion.jsonl.gz).

| Record | If above its earlier average | If below its earlier average |
| --- | --- | --- |
| 87 | Returning | First visit |
| 2719 | First visit | Returning |

The separate possibilities are identical. The relationship is reversed. A device required to respond **exactly when above and returning are possible together** must respond on 87 and stay silent on 2719. We proposed this use afterwards.

On 87, before the last movement, just one arrangement remains. One light has been at 4, 3 and 4, with strengths 1, 2 and 2. The other has stayed at 5, with strengths 3, 2 and 2. Either could now arrive at 4.

* Continue the first light to 4. The new 2 exceeds its average of 5/3. It has been here before.
* Continue the second to 4. The new 2 falls below its average of 7/3. This is its first visit.

Taking the strength history of the first and the movements of the second gives “above and new”. Both facts came from the same past. The mistake is letting **which light arrived** change between the two uses.

We supplied the motion law, the comparisons and the procedure for continuing a light. As the displays arrived the [receiver](../experiments/what-changed/evidence/circle.py) formed the permitted assignments. For each assignment the [two observations](../experiments/what-changed/evidence/course.py) used the history of the same assigned light. Both assignments remained possible.

## What did one place buy us?

The [verifier](../verifier/Pairings.md) examined the finished reports. We kept both sets of complete patterns, one for changes of strength and one for visits. When both varied, we also kept **all allowed pairings at one selected place**. There, each change identified a whole change pattern and each visit a whole visit pattern within the respective sets. Each local pairing therefore identified a whole pairing.

This reconstructs the complete final report on all 6,441 inputs. The recorder could still see the pairings when it made the selection. Ada did not select this place. Other records also suffice, including the two sets plus the first two displays. Recovering a report leaves open what further readings would require.

## What can another machine do with the same principle?

Allow at most two kinds of mark. A comparison gives 0 for agreement and 1 for difference, or the reverse. The convention is fixed. Comparing A with B gives 0. Comparing B with C also gives 0.

* If 0 means agreement, A and C both match B.
* If 0 means difference, A and C are both of the only other kind.

Either way, A and C agree. The convention remains open. In [this construction](../experiments/unlabelled/evidence/arrangement.py) each candidate already embodied a fixed grouping and a fixed convention. Each comparison could eliminate candidates. The [receiver](unlabelled/README.md) used the surviving possibilities to prepare a later movement. When that use was selected, it directed a sense to the left. With three kinds, the same two zeros left the relation open. See [the record](../experiments/unlabelled/evidence/readers.json) under `earlier_endpoint_uses`.

Two separate conditions matter. Let the convention change and A can match B while C differs from B, with both signals still 0. Or keep 0 meaning agreement and replace B between comparisons. A can match the earlier B and C the different later B. These are deductions about changing the provisions. The apparatus was given stable references and a common convention.

## What belongs in a candidate basis?

The basic ability I would try is **using one entry in several operations**. The rule for constructing with it is to let the entry vary between alternatives while keeping it fixed across its uses within each alternative. In the lights, the entry specifies which earlier light continues here. In the marks, each grouping and convention is built into a separate candidate. The two machines have no demonstrated common part that reads such an entry twice.

To construct the exact combinations for any finite number of observations, take each admitted case in turn, apply all the operations to it and collect their results together. Every combination produced has a case that permits it. Every permitted combination appears when its case is reached. Collecting the results separately and freely combining them can give each observation a different case. A machine can also keep separate records that refer back to the same case and combine them later. Both methods assume the cases are available. Neither requires deciding which case actually occurred.

Even every pair can be insufficient. Imagine three switches. In one arrangement an even number must be on, in another an odd number. Every setting of any two occurs in both arrangements, since the third can complete either requirement. Yet the arrangements have no complete setting in common.

These are [known means of constructing relations](../papers/making-a-relation-available.md). The examples give us a reason to include the rule in a proposed general basis. They leave its implementation open. For instance, with two kinds and a stable convention, a device could simply compare the two signals. Equal signals mean A and C agree. Different signals mean they differ. This gives the same endpoint result without keeping a list of alternatives.

**How does the machine come to apply one assignment twice?** The lights illustrate forming specific connections under a supplied law. The marks illustrate using a supplied common reference. With two overlapping departures and two receipts, what could establish or exclude a connection before anyone has paired the ends?

## Check the evidence

At the repository root, run `python3 -ISB tools/replay.py -v what-changed unlabelled` and `python3 -ISB verifier/recovery.py`. The latter checks the reconstruction against independent walks. The response proposed for place 4 and the two changes to the mark assumptions are arguments on paper. No new experiment was run.
