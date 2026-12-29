# Two ways of beginning to sense

[Report](../../reports/shared-reversals/README.md) · [Proof for previous access](../../papers/when-two-senses-share-a-cause.md) · [Proof for new access](../../papers/when-sampling-begins.md) · [Plan](../../agenda/shared-reversals-test.md)

## Try it

Run from the repository root with Python 3.11 or later. No packages are required.

```sh
python3 -ISB experiments/shared-reversals/evidence/demo.py
python3 -ISB experiments/shared-reversals/evidence/demo.py --free
python3 -ISB experiments/shared-reversals/evidence/demo.py --allowance 1 --earlier "X0 Y1 X1 Y1 P Q" --earlier "X1 Y0 X1 Y1 P Q" --later "Z0 Z1 Z0 P X0 X1 Q Y0 Y1"
python3 -ISB tools/replay.py shared-reversals
```

P, Q and R denote visible reversals at three sites. X and Y are lines in the original part. Z and V are each in another part. In this short notation follow a line with 0 for low and 1 for high. Z takes the role called Y in the small example of [the installation proof](../../papers/when-sampling-begins.md). Its earlier samples are permitted only in the first line of each pair of results.

## Recipient

[receiver.py](evidence/receiver.py) imports the exact [local table](../ongoing-lines/evidence/table.py) and [matching calculation](../ongoing-lines/evidence/matching.py) by checked file identity. Choose the service when forming the record. In the directory containing the evidence files, an ordinary Python session can run this example.

```python
from receiver import start, direction
old = start(0, "install-common").after([("read","A","X",0), ("move","P")])
new = old.install()
for e in [("read","B","Z",0), ("move","P"), ("read","A","X",1),
          ("move","Q"), ("read","B","Z",1)]:
    new = new.take(e)
print(direction(new.possibilities(), ("B","Z")))
```

Expect `('fixed', 'Q')`. Exchange the first two events in the first list and expect `('open',)`.

Choose `disjoint` for globally distinct sources, `free` for independent inversions and sharing, `common` for sharing with common polarity. The latter two admit samples since reset. Use `install-free` or `install-common` when only A has earlier access. Give the other parts their first access by calling `install()` once. They can start sending at different subsequent stages. [installed.py](evidence/installed.py) uses only the past table, visible counts and, with common polarity, flags. Thereafter it retains counts and the greatest requirements per site on later deliveries. The pre-existing table stays fixed. A newly delivering line in A can use the earlier settings. This differs from adding a part.

Separate displays with private part names formed under the same movement sequence can use `combine`. The equal movement word is a grant. The check on counts does not verify order. The replay transfers detached values using JSON with names written as sequences of integers. An early attempt at the counting driver imported the older comparison script first and stopped before generating results. The current evidence directory now takes precedence in the search path.

The small direct procedure enumerates placements with temporary numbered unoperated sites. The alternative [choices.py](evidence/choices.py) supports `free` and `common` only. It takes the current rows from `display.rows()` when no part is already in conflict. It examines common settings and hidden counts at disputed sites. In one such trial, the other constraints are separate minimum-cost assignments in each part. Minima and costs when a line is required to occupy a particular column give all feasible links. The recipient never retains one preferred assignment.

### Why can that second procedure omit trials?

* Given selected lines at one source, the least hidden count is their largest charge. Add one if lines at that maximum require opposite initial bits. Below the maximum a line can always afford its first-bit adjustment. Opponents within one part cannot both use that site. Hence trials need only the indicated levels and disputed initial settings. With no dispute and positive cost in only one part, the part can pay locally.
* A zero-cost unregistered link can always use a private fresh site. A positive-cost one can pay locally too, or share a paid anonymous site in a joint trial. It suffices to keep as many indistinguishable shared copies of a given count and setting as the largest number of eligible users in any one part. Rename occupied copies separately for each part into the first that many copies. Any extra sharing at those same settings fits.
* For m rows in one part keep the union of each row's m cheapest columns, or all of them if fewer. If a row uses a discarded column, one of its m retained choices is free since at most m − 1 other rows can block them. Even with one column fixed for a specified row, every other row can be moved to a retained column at no increase. A single spare column can therefore stand for any one discarded column when testing its forced cost. Replace its price by that actual discarded price.
* This avoids listing combinations of local placements. The common trials can still grow exponentially with the number of disputed settings. The small reference procedures, in particular, are for bounded examples.

## Checks and evidence

| Check | What was compared | Record |
| --- | --- | --- |
| [At transfer](evidence/transfer.py) | Separate parts and a combined display. Exchange and restore exactly one allocation or one link flag. Also vary when new samples can begin. | [Results](evidence/transfer.json) |
| [Physical](evidence/compare.py) | All words of length through five over P,Q,X0,X1,Z0,Z1. With d = 0,1 each of three ordinary services gets 9,331 words. Two installation services each get 25,263 word and cut pairs per d. Ten further records get five services and d = 0,1,2. | [Results](evidence/compare.json) |
| [Counts](evidence/counts.py) | [Actual sampling queues](evidence/families.py) give 16, 9 and 16 descriptions in three separate families. With three lines and two controls the two families of 36 intersect in 16. In 148 one-flag pairs, use both kinds of access for the witness. | [Results](evidence/counts.json) |
| [Separate matching](evidence/scale.py) | 12,800 small comparisons and 7,000 further fixed-seed comparisons on row data. Twelve parts with eight lines each joined through one further reading line. | [Results](evidence/scale.json) |

The [physical examiner](evidence/physical.py) enumerates possible connections, including all patterns among unoperated sites. It chooses real reversals and their positions, switch settings and polarities and considers all possible last sample positions by each delivery. A holding interval can supply repeated samples. It tests each site separately for a given distribution of the hidden reversals because those events can be interleaved between the common visible events without affecting other sites. The examiner uses neither the table update nor the argument about moving hidden reversals across installation.

The number of short physical comparisons is 2 × (3 × 9,331 + 2 × 25,263). The silent-part control rechecks the corresponding ordinary result through a detached transfer. Different words and installation times can lead to the same available state. No count here is an estimate of the likelihood of a perceptual effect.

## Reproduction correction after 0501353

One saved case used a two-unit name that the default JSON reader merged into one character, making it equal to a second control name. That changed the replay of its 15 tests from zero conflicts to two. The live transfer already used integer lists. In the saved cases [compare.py](evidence/compare.py) now writes a name containing a surrogate as an explicit list of code points. Use `decode_case(case)` for the `long` entries of the JSON file. This function decodes names. During generation `extended()` checks the round trip against each original word. The replay checks the full file. Replaying the decoded events gives zero conflicts, eight fixed and 22 open responses on that last word, as in the physical test.

The revised [counting comparison](evidence/counts.json) uses six common continuations for all 56 entries in the union. The word supplied in each continuation depends on which flag is under test and which access service is being tested. Every test starts again at transfer. The six resulting answers distinguish all 56 records at either access. [The larger case](evidence/scale.json) includes the control in which both readings arrive after all movements. [The control on output lists](evidence/transfer.json) compares two sets of link lists before and after the same extension.
