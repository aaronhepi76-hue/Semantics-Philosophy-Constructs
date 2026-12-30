# Which sites changed together?

30 December 2026 · [Main report](../../reports/sensing-reorganised/README.md) · [What generalises](../../reports/sensing-reorganised/bounds.md) · [First question](../../agenda/sensing-reorganised/question.md) · [Outside evidence](../../reports/sensing-reorganised/literature.md)

**Try this example.** In the eight-site preparation, make sites 1 and 2 pulse. The field produces 3 and 4 when all sites next get the same intermediate contact. Clear the pulses. Give only 3 a strong contact and again make every input intermediate. Now 1 and 2 pulse. Remove only the earlier connection change made by 3 and 4. The same later sequence gives 1, 2 and 4. Restore the change and 4 stays quiet again. In [the deletion record](evidence/limits.json) see omissions → eight → 12 → later → 3. A later signal at 1 instead leaves the visible response unchanged under that same deletion.

## Replay

Use Python 3.11 or later, standard library only. From the repository root, with checks enabled, run

```sh
python3 -ISB tools/replay.py sensing-reorganised
```

Or use the programs below from this directory. Each prints the corresponding saved JSON without modifying the records.

```sh
python3 -ISB evidence/run.py
python3 -ISB evidence/reference.py
python3 -ISB evidence/limits.py
python3 -ISB evidence/order.py
```

The GPU comparison is [separate](../../reports/sensing-reorganised/gpu.md) and has no role in this replay.

## What was fixed when

| Stage | Scope |
| --- | --- |
| [First question](../../agenda/sensing-reorganised/question.md) and [role distinctions](../../agenda/sensing-reorganised/roles.md) | A difference in access can occur without representing agreement. Which further effects would discriminate between explanations? |
| [First derivation](../../agenda/sensing-reorganised/proposal.md) and [proposed attempts to break it](../../agenda/sensing-reorganised/test.md) | Six sites, exact frequencies, paired histories, masks and rivals. |
| [Repair](../../agenda/sensing-reorganised/repair.md), [continued uniform input](../../agenda/sensing-reorganised/continuation.md) and [last decisions](../../agenda/sensing-reorganised/decisions.md) | Added before trials, through 9c115fc. Dense exposure, a rival with altered increments, interventions, grouping by pairs and return after identical activity. |
| [Principal record](evidence/run.json) and [fractional check](evidence/reference.json) | At 400e277. Predictions for earlier results were known at design. No fitting or selection by these outputs. |
| [Limit on interpretation](../../agenda/sensing-reorganised/limit.md) and [follow-up record](evidence/limits.json) | New predictions after the first results. The additional four-site extrapolation failed at c753afc. Its correction at 8d6cc46 is a post-result repair. |

## Which parts did the work?

- [field.py](evidence/field.py) contains the receiver. One bit per current pulse and a symmetric table of connection loads are all that changes. The main law uses no groups, truth labels, reward, report, step number or stage. Rivals are chosen by the examiner, outside the field. Integer units of 1/60 and 1/420 implement the exact increments for six and eight sites.
- [world.py](evidence/world.py) constructs the outside histories, checks single and joint frequencies on each partition and checks the individual increments for the first partition at each sign. It sends only the three possible local intensities at each step. [trials.py](evidence/trials.py) checks predictions, disjoint masks, exchanges and residual effects. [returning.py](evidence/returning.py) follows unselected contacts, interruptions, equal totals and transfers of four connections. [run.py](evidence/run.py) combines them.
- [reference.py](evidence/reference.py) independently implements the stated rule using exact fractions, including the full division in the threshold test. It uses the contiguous divisions, the first two singleton cues for the 32-step comparisons, a selected pair contrast and one active-row rival. A three-triple implementation check also uses 4,096 exposures per sign. It shares the mathematical proposal, with no imports from the other calculation.
- [limits.py](evidence/limits.py) tests altered histories and whether a freshly formed change is necessary for a particular response. It reuses the original receiver. No second independent implementation of these additional checks is claimed.

- [order.py](evidence/order.py) checks the [moving calculation](../../reports/sensing-reorganised/order.md) supplied after review. It compares direct following and two mathematical ways to recover the assignment. The [record](evidence/order.json) counts paths, not trained or moving machines.

## Reading the records

Digits are one-based site numbers. A string like 234 indicates three simultaneously active positions. A dash means no pulses. The sign 1 indicates positive exposure, 0 neutral and −1 reversed. D is the sum of influences before the final positive division. The upper and lower input levels force the pulse. At intermediate intensity, positive D gives a pulse and a tie is silent.

| Examiner checks | Six sites | Eight sites |
| --- | ---: | ---: |
| Divisions into equal halves | 10 | 35 |
| Preparations including the three signs | 30 | 105 |
| Fresh subset followed by eligible intermediate contacts | 122,880 | 26,880 |
| Singletons followed by 32 uniform steps | 180 | 840 |
| Ordered exchanges of loads at step 2 and restorations | 120 | 840 |
| Ordered interruption checks | 1,200 | 3,360 |

At six sites all 64 fresh subsets were crossed with all 64 intermediate masks for every preparation. At eight sites all 256 fresh subsets were followed by uniform input. These are overlapping deterministic comparisons. They are not independent samples. Of the positive cases at **previously silent positions**, the simpler claim “any peer is enough” failed in 540 of 1,920 at six and 13,720 of 35,840 at eight when arbitrary subsets were allowed. There were no such failures in the restricted comparisons with at most one input per group. These counts describe the chosen coverage, with no objective for the site.

The six-site staged test used all 36 assignments of first, middle and last place within the two groups, four initial bit patterns and all preparations. In 720 reversed cases the middle contact went to the other side yet the final pattern agreed with the original. Those masks are an examiner provision. The uniform comparison removes that particular help.

The eight-site pairing test checked 420 first pairs in their respective groups and 1,680 later probes. It exchanged and restored the four affected connections in 6,720 ordered comparisons including the particular probe. Complementary first pairs produce the *same* cleared state and are checked separately. Removing the second change altered the visible answer in 840 of the 1,680. This withdrawal can also change row totals.

The proofs, the field's actual use, the independent calculation and the interpretation answer different questions. The calculations do not establish the creation of a subject of judgement or a biological implementation.
