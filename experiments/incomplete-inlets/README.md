# Three incomplete records and one movement

[Read the argument](../../reports/incomplete-inlets/README.md) · [Original question](../../agenda/no-shared-sequence.md) · [Test plan](../../agenda/no-shared-sequence-test.md) · [Bounds](../../papers/without-a-complete-inlet.md) · [Omissions](../../papers/an-inlet-can-omit-a-report.md)

From the repository root, Python 3.11 or later, standard library only.

```sh
python3 -ISB experiments/incomplete-inlets/evidence/demo.py
python3 -ISB experiments/incomplete-inlets/evidence/demo.py --case second --change write
python3 -ISB experiments/incomplete-inlets/evidence/demo.py --case copy
python3 -ISB experiments/incomplete-inlets/evidence/demo.py --case open --equal
python3 -ISB tools/replay.py incomplete-inlets
```

The [demo](evidence/demo.py) prints the three local records, the link formed, what was handed over and both uses. The ordinary second selection gives 27 then 20. Change the stored second entry between uses for 27 then 19. In the copy case the true occurrence changes but the transmitted data do not. With equal positions and an open link the value suffices for a different activity.

## What communicates with what?

1. Only the [examiner](evidence/exposure.py) receives the true sequence of events and the list of which inlets sampled each. The apparatus gets one inlet name and one raw contact at a time. No end signal, monotone global sequence number or other sense's private value enters the comparison.
2. The [sensors and transfer](evidence/apparatus.py) are ordinary routines. A 32-cell strip with levels 0 through 7, one of five words or an expression with two digits and one operator arrives. Only the broad mark enters the [common procedure](evidence/inlets.py). A silent input supplies no mark. The three correspondences and all procedures are designed.
3. A state of that procedure gives the number of reports already accounted for on every inlet. A possible event advances any nonempty group with equal next marks. The least distances to and from each step test whether **some** path through it fits the cap. Every feasible step contributes, including steps on paths longer than the shortest one. The procedure recomputes after delivery. The number of states can grow as the product of the list lengths increased by one each. This is a bounded example, with no claim of economy for large instances.
4. The [link](evidence/selection.py) names a physical entry by its rank among reports of kind a. In a b a these ranks are 1 and 2. The [placement comparison](evidence/compare.json) instead gives positions 1 and 3 in the entire A list. An entry may be missing among delivered reports. The link can be pending, absent, open, fixed or in conflict. The upstream apparatus distinguishes these cases. The movement accepts just a reference or no reference, together with all stored positions, the sign and the sum. See the plain data packet in [the record](evidence/acts.json).
5. The [rail](evidence/rail.py) installs a register, one cell per entry, an offset operation and a motor in the earlier [interpreter](../one-machine/evidence/host.py), checked by its file digest. The rail can reach positions 0 through 31. The example allows up to eight entries, with two in the main study. It moves a step at a time. The investigator supplies the two release signals. The comparison with one integrated routine covers ordinary destinations. It shares the transducers and comparison, has no detached transfer or moving rail, and is no independent check of the common logic.

## What ran

| Record | What is checked | Result |
| --- | --- | --- |
| [Placements](evidence/compare.json) · [program](evidence/compare.py) | [Direct placements](evidence/positions.py) on every allowed source word versus the counter procedure | All 80,875 triples with bounds in the plan, and 40 further size and bound cases agreed, including conflict and absence. |
| [Arrivals](evidence/arrivals.json) · [program](evidence/arrivals.py) | All 1,680 interleavings of each of two inputs | A fixed reference survived every remaining delivery. One case allowed earlier determination in 560 orders. |
| [Actions](evidence/acts.json) · [program](evidence/acts.py) | Ten ordinary inputs including a broken grant, private syntax replacements, thirteen conditions after transfer, conflict, equal values | The reference determined which cell was read at each release. An extra occurrence of the last arithmetic reading from one event broke the correspondence without changing the readings. |
| [First write](evidence/early.json) · [follow-up](evidence/early.py) | A [register](evidence/first.py) and the original front end on 5,040 complete delivery orders plus 17 specific cases including controls | Identical ordinary transfers. Changing the incoming reference at eight affected only the version keeping it. Changing the later calculation at nine affected only the other. [Plan](../../agenda/keeping-the-first-connection.md) |
| [Omissions](evidence/survive.json) · [program](evidence/survive.py) | All r from 2 to 8 without losses, and 2 to 5 with one or two allowed losses on C | 1,858 choices of omitted positions including no omissions, giving 191 distinct triples across these families. Without redundancy each of 238 individual deletions lost uniqueness. |
| [Shared mark](evidence/survive.json) | 16 selections at 49 events with at most one omission | 544 choices, 336 distinct records. At 50 a separate event is possible for every undeleted selection. |
| [Indispensable inlets](evidence/blocks.json) · [program](evidence/blocks.py) | Spaced family, then the larger family in the proof | 2,044 subsets for the first. For the second, 245,730 possible blocks after enforcing counts through m = 3, of which 258 passed the fixed records and none passed all. Full and omission witnesses checked through m = 5, K = 41. |

The 35 selections with r from 2 to 8 also reach an actual motor in [the action record](evidence/acts.json). For those, the examiner supplies the positions, addition and a sum of seven independently. Only the reference comes from the general mark calculation. The three-sense demonstrations use the actual private inputs. The large families check the bounded mathematical constructions without running a motor. The proof covers untested sizes.

The bound is an allowance on events, independent of the number of deliveries. The activity takes place once requisite private inputs have arrived. These particular instructions have three words, and these totals use three arithmetic readings. The procedure for links has no promise that either will be completed. Changing a reading on one list may require a different history. Changing a reference **after transfer** holds the original inputs fixed.
