# What has to stay together?

29 December 2026 · Computational Semantics and Fable Inquiry

[Use the verifier](README.md) · [Question and proposed refutations](Two-lists.md) · [First checks](Findings.md) · [Why two earlier displays suffice](Why-two-displays.md)

**The most useful thing the verifier did was to make me specify what I meant by keeping “two separate lists”.** Two perfectly accurate descriptions of the same possibilities can lose different information. Here we can say which difference matters, how much has to survive, and where a recorder could find it.

## Two records we can follow

Two lights move on a circle with six positions numbered 0 to 5. At each step either can remain still or move one place. They can exchange places. They cannot occupy one place together.

The dimmer light starts at level 1, the brighter at 3. Both then give 2 on three successive displays. At the end we can register two things about each light.

1. Is its last 2 above or below its **own** earlier average? A light that started at 1 is above. A light that started at 3 is below.
2. Has **that light** been to this place before?

In two records the lights finish at places 4 and 5. Either light could finish at 4. Either both are returning or both are new. Those possibilities are exactly the same in the two records. Yet the following answers are opposite.

| What is possible at the end? | Record 87 | Record 2719 |
| --- | --- | --- |
| The light at 4 is above its earlier average | Yes | Yes |
| Both lights are new to their final places | Yes | Yes |
| Both of these **together** | No | Yes |

Here is why. The pairs of occupied places through the two records are

| Line | First | Second | Third | Fourth |
| --- | --- | --- | --- | --- |
| 87 | 4 and 5 | 3 and 5 | 4 and 5 | 4 and 5 |
| 2719 | 1 and 4 | 0 and 4 | 4 and 5 | 4 and 5 |

On line 87 the dim starter goes 4, 3, 4. The bright starter stays at 5. If the dim one finishes at 4 it is **returning**. Only an exchange at the end gives two first visits, putting the bright one at 4.

On line 2719 the dim starter goes 1, 0, 5. The bright starter stays at 4. If the dim one finishes at 4 it is **new there**. In this case the final exchange gives two first visits with the dim one at 4.

The last step is the only one that permits two assignments in either record. Both records even have the same number of possible answers. A device given the separate possibilities and that number would still have to give the same answer twice.

## Why the earlier result still stands

The [earlier study](../reports/perception-agenda/journeys.md) made **one set per place**. An entry at place 4 said, for example, “above and returning”. It kept that connection. The new comparison makes **one set per property**. It keeps every possible arrangement of above and below across the two places, and every possible arrangement of returning and new across the two places. It drops the connections *between* those sets.

The first arrangement distinguishes 87 from 2719. The second cannot. Both came from the same complete reports. Each already benefits from all the constraints the original process used to form those reports.

I applied both tests to the same 6,441 distinct four-display inputs. A group consists of all inputs leaving the same proposed record. A conflict means that two of those inputs require different complete answers.

| Kept by the proposed reader | Groups | Groups with a conflict |
| --- | ---: | ---: |
| Local pairs, one set for each place | 308 | 0 |
| All comparisons and all visits separately | 236 | 42 |
| Also whether all combinations work | 248 | 42 |
| Also how many combinations really occur, in place of that flag | 278 | 30 |
| Both separate sets and the first two displays | 3,393 | 0 |

With two separate property sets, even the simpler question “could I freely combine these?” is left open in 12 of the 236 groups. A flag answering that question is weaker than a record of which pairs occurred.

Our earlier [example with exchanged opening strengths](../experiments/moving-lights/evidence/What-reaches-an-explainer.txt) already warned that properties could lose their association. Here the dimmer light always starts at the lower numbered place. The contribution of this check is the exact comparison of the two separations throughout the fixed archive and a way to preserve what one of them loses.

## Why four different marks are enough and sometimes necessary

All four records below allow exactly the same separate sets. At place 4 the comparison can go either way. At place 5 it is the opposite. Both lights can be returning or both can be new. The table shows the permitted **combinations**.

| Line | Above at 4, both returning | Above at 4, both new | Below at 4, both returning | Below at 4, both new |
| --- | --- | --- | --- | --- |
| 87 | Yes | No | No | Yes |
| 2719 | No | Yes | Yes | No |
| 1 | Yes | No | Yes | Yes |
| 3019 | Yes | Yes | Yes | No |

There are four distinct answers to recover. With only three different extra marks at least two records would get the same one. That reader would sometimes have exactly the same evidence for two different required answers.

Across the 236 groups, 194 require one answer each, 24 require two, 6 require three and 12 require four. No group requires five. A recorder that can still see the relationship could number the different answers **within each group**. A reader with the two sets and the same table can reuse those numbers in every other group. Four different marks, or two binary distinctions, suffice. They are added to the two sets. The table is a further provision.

The argument generalises. **For one exact required answer in each case, group cases by the record the reader will have. Count the different required answers within each group. The largest count is exactly the number of values a supplementary signal must be able to take** if an unrestricted recorder can see the record and the required answer simultaneously. One value means no additional distinction. The proof is the preceding counting and numbering argument. It applies to any finite table. It does not require senses of a particular kind or number.

Three limits matter. A recorder that has already lost the relationship has no way of numbering it from the two sets alone. The bound omits the work of determining which mark to give and the size of the shared table. And if several answers would do in the same case, a common answer may serve several cases. The count above is for exact recovery. The [three ages example](Findings.md#could-these-readings-settle-the-matter) illustrates the more general compatibility test.

## What could the recorder actually keep?

Giving the recorder the answer to be preserved settles a storage question. Can we say something more about the content it could use?

Suppose both kinds of list vary. There are two possible comparison lists. They disagree at **both places**. In this archive there are at most two possible visit lists. They disagree at **some place**.

Take the first place in numerical order where those visit lists differ. Keep which comparisons can go with which visits **at that place alone**. This works for a specific reason.

- The comparison there distinguishes the complete comparison lists.
- The visit there distinguishes the complete visit lists.
- Each local pairing therefore singles out just one complete pairing. Reading all the permitted local pairings gives all the permitted complete ones.

The two sets themselves tell the reader which place was used. If either set has only one member, every combination with that member must be possible. In that case the two sets already suffice.

This is a general sufficient condition. If a place separates every alternative on each side, the local relationship at that place recovers the full relationship given both sets. There may be no such place in another construction.

**I tried to break this rule.** Always keeping the local pairing at the lower numbered site left 16 groups unresolved. Always keeping it at the higher site also left 16 unresolved. Choosing a site where the visits differ recovered the complete report on every input. The rule used the lower site in 300 inputs and the higher in 120. In the remaining 6,021 one side already had a single member.

This is a sufficient rule. It does not ask whether every association it keeps is essential. In 58 of the 420 cases where both sets vary, a reader with the full archive could already recover the answer from the two sets alone. These 58 cases form 27 groups. The other 362 cases form the 42 groups where the two sets alone fail.

The recorder numbered those local sets within each group. Four marks sufficed again. Forcing records 3019 and 1 to share a mark caused a conflict. Restoring the original numbering removed it. The recorder had access to local associations before they disappeared. We did not ask it to invent them.

## What if we kept more of the earlier readings?

The two separate sets plus displays one and two sufficed. Of the sixteen fixed selections of complete displays, every successful selection included these two. [The movement argument](Why-two-displays.md) explains why. The third can already have affected the two sets. Its separate record becomes unnecessary for this particular reconstruction. Identical final positions on their own tell us much less.

## What follows for the theory?

It is easy to say that perception keeps different properties together. Here we can be more precise about a possible contribution. For a specified later operation, two records can differ only in **which differences can occur together**. That distinction can survive in a local association. An assertion about which particular light is really there is unnecessary for this use.

The designer supplied the movement law, sensitivities, comparisons, visit rule and conditions for retaining alternatives. The existing machine formed possible reports as the displays arrived. The proposed recorder, the different ways of dropping information and the demand to reconstruct the complete answer are our later comparisons. We have not found Ada performing this reconstruction, choosing its importance, or criticising its own method.

This also sets a limit on the inference. Failure of one recombination rule alone does not settle what the remaining information can support. The decisive objection is the pair of records that are **identical for that reader** and require different answers. No amount of reasoning from those identical records alone can recover a guaranteed answer. A later independent contact could still distinguish the histories.

## Repeat the checks

The ordinary checks use only Python's standard library. A named claim returns status 1 when the case against it is found.

```sh
python3 -ISB verifier/check.py by-place
python3 -ISB verifier/check.py two-lists --marks
python3 -ISB verifier/check.py with-count --marks
python3 -ISB verifier/check.py which-place
python3 -ISB verifier/recovery.py
python3 -ISB verifier/test_verifier.py
```

[Read the comparison](recovery.py) · [Rebuild it without the archive](walk_relations.py) · [Results](evidence/recovery.json) · [Actual rows](../experiments/what-changed/evidence/records/motion.jsonl.gz)

Line numbers start at 1 in the decompressed file. The test uses `observations`. Two paths were checked. The first translated the original reports, removing order and repetition. The second generated all possible walks without reading the archive. Both gave the same counts for the sixteen frame comparisons, count and flag supplements and the simpler question of whether free combination works. The local recording rule was checked against all original joint reports. These comparisons concern the same data-generating assumptions and cannot by themselves justify those assumptions.
