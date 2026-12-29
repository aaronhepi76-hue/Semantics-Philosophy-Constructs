# How did a new name reach a switch?

[Short account](../../reports/another-place/README.md) · [What was already known](../../agenda/another-place.md) · [Falsifying conditions and revisions](../../agenda/another-place-test.md) · [Spare positions](../../papers/room-for-another-place.md) · [Derivation for changing switches](../../papers/which-switch-could-have-moved.md)

The first part receives only completed operations and readings labelled by local name. The last part has no activity record to reread. A new phrase arrives after the transfer. Change the relative order of the two streams, the possible causes of a change, or what was transferred.

## Try the comparisons

Python 3.11 or newer, no packages or network. From this directory run the following.

```sh
python3 -ISB evidence/demo.py
python3 -ISB evidence/demo.py --case second --name Luma
python3 -ISB evidence/demo.py --case open --converge
python3 -ISB evidence/demo.py --case open --converge --status-only
python3 -ISB evidence/demo.py --unseen
python3 -ISB evidence/demo.py --unseen --allow 1
python3 -ISB evidence/demo.py --case conflict
```

* The first two cases change when X and Y arrive relative to the same switch operations. The choice of a fresh word has no effect on the calculation. With two steps, expect L and J.
* In the third and fourth every known two-step route leads to D. The first part cannot fix W. It can communicate all its possible starts or merely that W remains open. Expect a visit to D only with the first transfer.
* The fifth has an unrecorded reversal at U, an unseen site. The ordinary receiver still directs the same act as in the first case. Allowing one such event leaves the direction open. The last case requires a hidden reversal at P to generate the specified timing in this bench. Without an allowance the record is inconsistent.

The last two lines of the demonstration describe the investigator's world. No source label, sample time or notification of a hidden reversal is sent to the receiver. The distinction between what changes at a site and what can be reported by a line is central. Delayed reports are ordered within each line. The recipient knows which completed operations it has received before a given report.

## Make a different activity

Use a Python interpreter in the `evidence` folder. Supply the following directly.

```python
from switches import Inlet

early = Inlet(budget=1)
for symbol in "0first.1first.!north.0first.":
    early.letter(symbol)
assert early.receiver.address("first").site == "north"
```

A frame is an exclamation mark for a completed reversal, or the delivered bit 0 or 1, followed by a nonempty local name and a full stop. Names can contain ASCII letters, digits, underscores and hyphens. They belong to distinct vocabularies. Supplying the boundaries and comparing repeated local names are design decisions. The earlier unobserved reversal could have affected a hitherto unnamed site. Only north can account for the second change with just one additional reversal.

* [Switch bench](evidence/switches.py) produces deliveries, holds old samples and reads single symbols. [Connections](evidence/connections.py) has no preloaded sites. It retains reversal counts, latest bits, changes, individual shortages and current simultaneous possibilities. It can publish before any later instruction. `None` as a possible start is a separate fresh site for each line using it. A line with an unchanged reading can always be placed outside the observed list.
* [Later operation](evidence/later.py) accepts a tiny statement of the form `W steps 1 + 1 to Dax`. Positive sums of ones are counted as tokens. The new target has a local name, a supplied relationship to W and no supplied address. The address writer has no access to the early receiver or world. This is a one-way procedure on the given statement. It neither solves arbitrary simultaneous language constraints nor examines the interpretation supplied to it.
* [Demonstration](evidence/demo.py) keeps the actual apparatus separate from the queries made by the investigator. The procedures share a Python interpreter. Distinguishing paths here concerns data dependencies and deliberate interventions in those paths.

## Checks and evidence

From the repository root, run `python3 -ISB tools/replay.py -v another-place`. Each named check can also be run in the evidence directory with `python3 -ISB filename.py`. It prints the corresponding JSON. Keep assertions enabled. [Study checksums](SHA256SUMS)

| Check | Record | Scope |
| --- | --- | --- |
| [One blank part](evidence/blank.py) | [blank.json](evidence/blank.json) | Every pair of nonempty sets of old matches through n = 3. The lower examples at n = 3 and 4, all cross-part point sets through n − 1, compatible tests only. |
| [Finite spare room](evidence/spare.py) | [spare.json](evidence/spare.json) | Two arrows, correction, every specified s for n = 2, 3 and 4. Both n + s and 2n positions, actual movement tables. |
| [Queues](evidence/delay.py) | [delay.json](evidence/delay.json) | Direct enumeration of samples, initial values, placement and optional hidden event, compared with the maximum shortage on each line. |
| [Receiver](evidence/verify.py) | [verify.json](evidence/verify.json) | Every visible record through six events in the two-control, two-line alphabet against those queues. All square patterns of ordinary links through four, plus two-line examples with costs. |
| [Earlier differences](evidence/memory_cases.py) | [memory_cases.json](evidence/memory_cases.json) | Exhaustive at two and three lines. Three selected histories only at six lines. A common continuation for each variable entry. |
| [Activity and interventions](evidence/episodes.py) | [episodes.json](evidence/episodes.json) | Delayed samples and full interleavings, relabelling, relay versus location, hidden reversal, prior link, later term and new address. |

[Follow-up check](evidence/available.py) · [available.json](evidence/available.json) records what was already associated before the first change, a matched test of exhaustiveness, two late selections and a joint difference lost by separate lists. In the two-line lists, lower-case x and y denote independent further sites.

The first two checks concern the separate abstract inventory question. They are not events carried out inside the switch device. The later records keep explicit outside controls and world details for inspection. They are never inputs to the machine. The paper's arguments about unbounded families are deductions. No numerical target is optimized.
