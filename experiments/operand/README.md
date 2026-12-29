# A result for another part to use

[Report](../../reports/operand/README.md) · [Proposed checks](../../agenda/act-on-the-result-test.md) · [Proof about copies](../../papers/what-a-pair-can-carry.md) · [Test for finite sets of parts](../../papers/making-a-relation-available.md)

## Try it

Run from this directory with Python 3.11 or later, standard library only. Keep the [same interpreter](../one-machine/evidence/host.py) at its relative path.

```sh
python3 -ISB evidence/demo.py
python3 -ISB evidence/demo.py --between 0
python3 -ISB evidence/demo.py --between 0 --gate 0
python3 -ISB evidence/demo.py --old 0010 --refs 10 --pair 2 --sites 00
python3 -ISB evidence/demo.py --old 0010 --refs 10 --pair 2 --sites 00 --last 0
```

The first run shows identical stores in the last two rows. In the next two runs the replacement at the intermediate contact produces different stores. Only the second run shows a different route. In the last two runs the final site readings agree even when the detector goes the other way. The display is a reading of actual local steps. [Demonstration source](evidence/demo.py)

## What ran

The first connected check used one setting on all five complete programs to inspect the wiring. The separate preloaded check followed that initial check and preceded the systematic connected runs. The [archived replay](evidence/exercise.py) starts with the preloaded controls.

| Program and record | Scope | Result |
| --- | --- | --- |
| [Copies](evidence/copies.py) · [Record](evidence/copies.json) | Every relation up to four total binary entries, followed by combining four-entry slices into three five-entry shapes | 72,189 total relations closed under majority, counting each division into old and record entries separately. Every binary answer table agreed with the copy criterion. |
| [Idle states](evidence/idle.py) · [Record](evidence/idle.json) | One hidden bit elimination, one three-state place, two three-state places | No union of three boxes gave exactly the four difference triples. Each single deletion among six links in the two-place construction admitted two wrong fillings. |
| [Forms and operations](evidence/vectors.py) · [Record](evidence/vectors.json) | Three letters, the even four-place condition, direct implication checks with three and four marks, six cases of an empty target | The unpinned three-letter example forced two extra pairs. With the specified pin it forced none. The two-place reports can work even where a single named bit is impossible. |
| [Directed checks](evidence/exercise.py) · [Record](evidence/exercise.json) | Five arrangements with a common final gate | 1,856 runs on preloaded records, 2,816 ordinary preparations and selected uses, 3,072 storage controls, 1,024 pairs of intermediate replacements and 512 final delivery pairs with intact comparisons. |

The counts are for different kinds of examinations. No independence between them is assumed. The finite claims beyond these ranges rest on the proofs.

### What the static checks test

[Copies](evidence/copies.py) tests triples of different allowed rows. Repetition already preserves a row. For five entries it combines two exhaustive lists of total four-entry slices. Every mixed triple has two entries from one slice and must land in it. Both directions are checked. A reader may be any binary function of the old inputs which is constant wherever a form is shared. This direct test is compared with the test of copied columns. Cases with the same collisions and same copies can share an examination of the truth tables. Of 887 total majority-closed relations on two old and two record bits, eight copied both. For each of two possible selections, none of 171 one-entry projections and four decoding rules could return the required difference in all cases.

[Idle](evidence/idle.py) also checks the possibility of sharing a whole record for two agreeing pairs and keeping it separate from the records for unequal pairs. Choose four witnesses including the common form. Invert columns to set that form to zeros and omit repeated and constant columns. Each remaining column then has one of three patterns on the other two rows. There are five sets of patterns separating both of them from the common form. Restoring duplicates and constants preserves the pair conditions. The same applies with the roles of agreement and difference exchanged. Even the strongest pair conditions on those rows force an ambiguous reading in all 810 cases with a three-state witness. Ten four-state controls permit exact reading.

[Vectors](evidence/vectors.py) brackets the three-letter example by explicit preserved substitutions from below and necessary equations from above. Both bounds agree. It checks all 65,536 candidate fillings of the vector construction for a four-row output graph. It also counts fillings of the implication construction by combining independent inner counts after fixing their shared values. The comparison of comparison results then allows exactly 45 of 81 rows with three marks and 160 of 256 rows with four.

### What the directed checks test

[Channels](evidence/channels.py) supplies local tables, ports and wires. [Apparatus](evidence/apparatus.py) supplies outside contacts in the order x, y, then r when applicable, for one pair at a time. Fixed priority applies throughout. Any fan-out takes explicit steps. The old network is disconnected from the full stores before selecting a pair. At that cut the only variable old information in the complete accessible states is the stated record. The independently set site contents are part of the downstream device. Its local table is fixed within a matched comparison. The reference and original preparations with two entries per pair have identical later programs and wires.

* `ordinary` crosses the 16 old inputs with all appropriate reference values, both selections, both gate settings and all four sets of site contents. It checks preparations across selections. When both references equal their respective first old bits, the originals and either relative scheme agree in their stores and all later steps.
* `stored` reverses every subset of the selected pair's entries with site contents 01. For one-bit storage it varies every subset of **both** independent answers. The examiner writes via a reserved inlet unavailable on the internal wires.
* `intermediate` sets the bit arriving at the second operation in either relative arrangement to 0 or 1. It crosses old pairs, both references, the affected pair, the later selection and both gate settings, with sites 01. The answer delivered to the gate changes between the arrangements exactly when the affected pair is used and its reference differs from its old second bit. An enabled gate is additionally necessary for a different direction.
* `last_delivery` replaces the earlier line at the gate on the one-bit and address arrangements. For each it compares the unchanged preceding steps with the matched intact case. The earlier read is different across the arrangements. Their reactions to the incoming replacement are identical.
* An archived event row lists part, control before, incoming letter, control after, outgoing letter and intended destination. For inbox replacements, `edits` gives the event count after delivery, destination, inlet, old value and replacement. A fixed-value replacement can coincide with the original. Each late directive consumes one preparation.

From the repository root use `python3 -ISB tools/replay.py -v operand` to repeat all four records in isolation and compare to [the stored evidence](SHA256SUMS).
