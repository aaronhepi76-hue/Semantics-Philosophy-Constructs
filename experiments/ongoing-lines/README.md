# Which differences can another reading still use?

[First example and interpretation](../../reports/continuing-source/README.md) · [Question](../../agenda/the-source-continues.md) · [Plan and corrections](../../agenda/the-source-continues-test.md) · [Exact distinctions](../../papers/what-another-reading-needs.md) · [Compact construction](../../papers/a-table-instead-of-the-list.md)

All commands below run from the repository root with Python 3.11 or later, without external libraries. Letters denote reversals, a letter followed by 0 or 1 a received reading. Readings may have been sampled earlier.

```sh
python3 -ISB experiments/ongoing-lines/evidence/demo.py
python3 -ISB experiments/ongoing-lines/evidence/demo.py --then "P P X1 X0 X1"
python3 -ISB experiments/ongoing-lines/evidence/demo.py --allowance 0 --record "W0 P W1" --then "W0"
python3 -ISB experiments/ongoing-lines/evidence/demo.py --allowance 0 --record "W0 P W1" --then "W0" --truthful
python3 -ISB tools/replay.py ongoing-lines
```

In the first comparison read the X rows before P operates. Both assignments cost the same in both histories. After P and X1 the first X remains open, the second is directed to P. The second command instead compares two histories where both sources become forced, then tries another change at X. The last two demonstrations differ only in whether the apparatus must register an impossible record. In the latter case W's source remains P even on a record that could not occur. This lies outside that apparatus's guarantee.

## What actually continues

[table.py](evidence/table.py) supplies a frozen state. From the evidence directory a caller can use the following in Python with that directory on its import path.

```python
from table import begin
a = begin(d=0, alarms=True)
a = a.take(("read", "W", 0))
a = a.take(("move", "P"))
a = a.take(("read", "W", 1))
assert a.answer("W") == ("fixed", "P")
```

Each step returns a new table. It has no pointer to the previous table, a physical bench or a raw history. Its input is one completed operation or delivery. [contacts.py](evidence/contacts.py) is the examiner's short notation. Names in the underlying API can be any nonempty string. The examiner can keep old copies. The recipient is only given its present table and one new event.

The service choices are constant. The other stored fields are the signed K, the sites that must be occupied, the counts at the other known controls and one row per line. Each row has its last bit and the possible connections with their reserves. A None destination stands for any previously unencountered control. Distinct lines still require distinct sites. A None bit and reserve indicate the omission on a permanent link under truthful service. A None K indicates conflict. States are deterministically ordered. An impossible record leading to no alarm in truthful service is allowed. Any omission that changed an answer on a lawful record would be a failure.

[matching.py](evidence/matching.py) is the working procedure for a changed bit. On a square table it calculates the least weight for every possible forced entry. This uses a temporary assignment, exchanges around cycles and comparisons with K. The continuing record contains no chosen assignment. The other new checks below are outside the receiver.

## Six replay outputs

| Where to look | What was checked |
| --- | --- |
| [oracle.py](evidence/oracle.py) · [counts](evidence/oracle.json) | Reconstruct all shortages from positions of operations and changes. Cross-check by counting from scratch at every earlier prefix with explicit distinct extra sites. All words of length 0–5 on six contacts, allowances 0, 1 and 2. Out of 9,331 records each, 2,824, 824 and 152 respectively were impossible. |
| [verify_matching.py](evidence/verify_matching.py) · [totals](evidence/verify_matching.json) | For 328,178 small weighted tables check every constrained result against permutations. Include holes, negative entries and ties. Reorder the same table 576 ways. Four choices of temporary assignment gave the same restored results. |
| [compare.py](evidence/compare.py) · [by length](evidence/compare.json) | Compare the entire live table to independent reconstruction at each prefix. Re-expand its fields into exact assignments and remaining allowance and compare every line's answer. A length 3 record followed by any 2 contacts is included. Every continuation here starts from decoding a new copy of the four fields held before the next event. Alarm duty covers impossible records too. |
| [links.py](evidence/links.py) · [what changed](evidence/links.json) | The equal joint assignments and residuals, the omission under truthful service, four one-entry interventions with restoration, and later use of the earlier six-versus-five placements. Separate a conflict from an outcome that differs on two lawful records. |
| [probes.py](evidence/probes.py) and [distinguish.py](evidence/distinguish.py) · [counts and witnesses](evidence/distinguish.json) | For each allowance, one representative per distinct alarm description reached in at most four events over X0 X1 Y0 Y1 P Q. Test every unordered pair sharing the allowance and registered line set, including empty and singleton line sets. The examiner constructs further contacts, checks feasibility by full reconstruction and checks the continuing recipients. Also check eight selected pairs in both orders. |
| [bursts.py](evidence/bursts.py) · [growth and large example](evidence/bursts.json) | Use the physical emitter from [new-switch](../new-switch/README.md). Check independent changes in delivery order under identical controls and samples. The last case with 40 lines uses the working table alone, with the size of the represented family inferred separately. |

The examiner can use the histories in each of these checks. The source identities of [the prior emitter](../new-switch/evidence/switches.py) and its [required input](../new-switch/evidence/connections.py) are pinned in bursts.py. Its sampled worlds establish reachability in those families. Other records can be tested by the prefix inequalities. They do not thereby report actual hidden samples. Check the [earlier queue calculation](../new-switch/evidence/delay.py) for an independent comparison of the law under zero and one hidden reversal.

## Correction to the examiner

Version cb4eeb5 allowed m distinct fresh sites in the examiner for m lines. That suffices to display one assignment but can fail when a particular fresh option must have an alternative. With only X0 versus X1, d=0, it missed P X1, which forces P versus open. The live table and independent reconstruction already gave the different answers. The corrected witness generator keeps one spare alternative. It includes the test at allowances 0–11 with the prescribed earlier changes. This correction changes no two-line counts. Of 10,613 pairs in the wider comparison, 10,573 were separated with both histories remaining possible. Only 40 required an alarm.

Version a2206c7 used native JSON string escaping for the examiner's detached record. Outside the study alphabet a literal pair of surrogate code units could change into one different character. The helper now represents names by integer sequences and checks this case under both duties. This affected neither the live update nor the reported finite counts.

## Limits

The deliberately exhaustive examiner can take much more space than the continuing table. The finite success and failure counts concern particular alphabets and lengths. Theorems about continuing records use the order, stable distinct sites, arbitrary sample delay and additive hidden allowance of the specified law. Multiple reports of one event at a shared site or a bound on queue delay would change the problem.
