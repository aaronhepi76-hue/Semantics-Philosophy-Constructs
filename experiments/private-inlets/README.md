# Three senses that share no mark names

[Worked comparison](../../reports/private-kinds/README.md) · [Seven or eight?](../../reports/private-kinds/limits.md) · [The question](../../agenda/private-kinds.md) · [Predictions and repairs](../../agenda/private-kinds-test.md) · [General construction](../../papers/private-kinds.md) · [Transfer theorem](../../papers/private-futures.md)

Use Python 3.11 or later, standard library only, from the repository root.

```sh
python3 -ISB experiments/private-inlets/evidence/demo.py
python3 -ISB experiments/private-inlets/evidence/demo.py --standalone
python3 -ISB experiments/private-inlets/evidence/demo.py --records dadeae xxtyy uuuvv
python3 -ISB experiments/private-inlets/evidence/demo.py --records dadeae xxtyy vvuuu
python3 -ISB tools/replay.py private-inlets
```

The [demo](evidence/demo.py) first gives a reading at entry 4 and then at 7. The standalone option runs just the arithmetic inputs. The last two examples select positions 2 and 5 in the seven-event case. For other small cases give three local strings, the cap and a one-based word position on the second inlet. For instance add `--cap 8 --word 4` with the strings `tstasta pqqwq vuvvuv`. The comparison treats matching marks on different inlets as unrelated spellings. It can require a large enumeration for sparse records and large caps.

## How to read the evidence

| Procedure | Evidence | Check |
| --- | --- | --- |
| [Direct placement](evidence/minimum.py) | [All small limits](evidence/minimum.json) | For K = 1 through 7 try all true A and B placements and all fitting C patterns. Check correspondence by direct permutations of actual C positions. |
| [Full record with one kind omitted](evidence/bound.py) | [The surviving pairs](evidence/bound.json) | Test forced positions and whether a rival fits everything a third inlet could have seen without the target. Check the shorter C records too. |
| [General comparisons](evidence/checks.py) | [Choices and withdrawals](evidence/checks.json) | [Receiver](evidence/kinds.py) against [independent placements](evidence/oracle.py) on 9,720 designated triples and 855 further comparisons. Each seven-event main record survived 72 independent local renamings. |
| [Continued use](evidence/probes.py) | [Packets and answers](evidence/probes.json) | [A separate recipient](evidence/future.py) of data describing possible future additions agrees with direct placement on 149,128 comparisons with zero, one or two additional inlets. |
| [Symbolic evaluation](evidence/feedback.py) | [Samples and losses](evidence/feedback.json) | Compare every subset of six samples on two paths with deletion after preparation. Compare an altered result with the path through which it can affect the next operation. |
| [Movements](evidence/movement.py) | [Inputs and uses](evidence/movement.json) | Compare 23 movement conditions and two partial records, including changes to received amounts, comparison results, private physical positions and a case of incompatible reports with an unchanged sum. |

The arbitrary-r records cover r = 2 through 10 and 54 selections. Each complete positive case examines all admissible sources. On losing surrounding reports or allowing one more event, an explicit rival suffices to establish loss of necessity. The check can then stop. On A and B alone the possible positions include one of a different kind from the eventual selection. At ten events the last word can go with either of two further entries despite a fixed direction link.

## Access given to each part

* The [source](evidence/exposures.py) holds the true event sequence and sampling positions. A sampled magnitude is encoded using the parity of the last magnitude issued, initially zero. Omission before issue changes which digit is produced next. Loss after issue leaves that digit untouched.
* The [recipient](evidence/recipient.py) reuses the earlier [bounded field transducer and evaluator](../incomplete-inlets/evidence/apparatus.py). It sees the raw contacts at separate inlets. The arithmetic module composes one expression from a digit and the previous received parity. The sequence sent from evaluation and the one reaching the intake are recorded separately. Substitutions are external interventions, separate from lawful exposures.
* The integrator receives local names. One general calculation runs when requested. A private list of positions, a grammatical sign and an amount reach the packet operation separately. The selection rule has only the offered set of possible partners, including the possible absence of a delivered partner. A reference is sent for a single determined partner alone. Several forms of uncertainty all result in no movement.
* After transfer only the packet reaches the [rail](evidence/wider.py). It differs from the [earlier rail](../incomplete-inlets/evidence/rail.py) by widening the totals from 0–9 to 0–24. A file comparison checks this at import. The same [interpreter](../one-machine/evidence/host.py) operates the register, position cells, arithmetic offset and motor. The preceding routines use ordinary Python. Running the integrated calculation checks destinations only. It shares the comparison and has no moving head.
* The printed physical partner and movement reference are one-based. In the internal procedure, order within an inlet starts at zero. In the future-service packet the keys are also zero-based and null denotes the possibility of no delivered partner. An empty set means no source fits. Every later report in this particular service is from a **new** inlet. No earlier inlet is extended.

These are replays of bounded constructions. The recipient is given neither an objective nor a preference for a short history, a unique solution or a successful movement.
