# Can Ada use an unlabelled comparison?

[Question](../../agenda/a-result-of-its-own.md) · [Prior comparisons](../../agenda/unlabelled-test.md) · [Deductions](../../papers/which-mark-means-same.md) · [What happened](../../reports/unlabelled/README.md)

## Try it

Use the Python standard library. Keep the relative location of [the preceding interpreter](../one-machine/evidence/host.py). From this directory run

```sh
python3 -ISB evidence/demo.py one
python3 -ISB evidence/demo.py zero
python3 -ISB evidence/demo.py three --hold
python3 -ISB evidence/demo.py path
python3 -ISB evidence/demo.py even --select ends
python3 -ISB evidence/demo.py open --select fresh
```

Compare the first two tables. The raw returns are the same. The sets of compared pairs are the same. Their order differs. The first reader has a different disposition **before** it receives the final directive. The display normalizes BA to AB. The comparison is symmetric.

The third example delays the actual letter to the first recipient. Use `--select second` or `--select fresh` to vary who acts while the first waits. Use `--other` to reverse the law on every comparison, keeping fixed the recurring marks and the three separately specified raw returns. This requires reversing the three independent relations in the environment. See [demo.py](evidence/demo.py).

## What can be checked

The [construction](evidence/arrangement.py) builds one local program per partition of the recurring sites and convention, a controller, the recipients and external devices. In particular `install` does not take the hidden law or the actual marks. Only the instrument has that information. The [examiner](evidence/run.py) schedules the parts, delivers interruptions and changes and records what happened. The comparison of two marks concerns their **values**, not numerical identity of the places. Neither arrival times nor the number of steps are inputs to the recipients. Only the explicit ports carry messages.

| Check and record | Comparison | Result in the stated range |
| --- | --- | --- |
| [Records](evidence/records.py) · [Data](evidence/records.json) | Actual assignments versus joining equality classes and testing differences, including inconsistent words | 61,541 words across 1,270 diagram cases. The two calculations agreed. |
| [Alterations](evidence/damage.py) · [Data](evidence/damage.json) | Fewest edge deletions versus closest opposite records, then common damaged receipts | 160 diagrams, 168,802 receipts and 2,955 budget checks. No discrepancy. |
| [Recipient](evidence/readers.py) · [Data](evidence/readers.json) | Active programs against independently listed named arrangements on the examined prefixes | 2,112 ordinary runs, followed by separate controls on order, candidate contributions, transfer and substitution. |

These counts describe coverage. They are not independent measurements or estimates of reliability.

### Exact records

For two and three possible kinds take every simple diagram on one to four sites. Also take all subdiagrams of a binary five-cycle, a four-kind complete diagram on five sites and a three-kind square with two additional lines from A to two further sites. The same underlying shape can recur. Count each subset once per family and each return word once per subset. The prefix examination does not require testing every ordering of commuting exact restrictions.

Across the 37,477 feasible records the examiner considered 373,139 possible next pairs including repeats. In 75,977 both the correspondence and the new physical relation were open. In 21,124 of these exactly one answer could settle the correspondence. In 54,853 neither could. There was no such case in which either answer would do. When the correspondence was open but the next relation was forced, both possible signals would settle it in all 15,472 instances.

On all eight two-kind triangle words the first relation equals the difference of the second and third bits. If its own bit is absent the relation still follows. Remove one of the supporting bits instead and the first relation is open. Withdrawing a closing observation reopens the convention unless another copy of that contact still constrains it in the one-versus-two closure comparison. That calculation is a fresh outside examination. The apparatus which eliminated a local possibility does not reactivate it.

The later `withdrawal` check covers all 1,752,959 triples of a graph, a valid word and a retained subset on three, four and five binary sites. It determines the revised convention and AC reports from the old reports and the retained graph, then compares with actual assignment enumeration on the retained returns. The three-kind counterexample uses one fixed original order and the same withdrawal in both cases. These are checks on the information, separate from the activity below.

### Damaged contacts

The three binary triangles with separate edges require three deletions to permit a colouring, compared with one for the three triangles sharing their base. They differ in whether one arbitrary alteration always leaves a readable convention. Even where the convention is fixed, the relation on a missing edge need not be. With three kinds on the five-site complete diagram, read `-111111000` in order AB AC AD AE BC BD BE CD CE DE. Only agreement signal 0 survives. Both relations on the missing AB fit. This part concerns a mathematical possibility, with no claim that the actual apparatus repairs damage.

### Activity

The ordinary runs vary the triangle, a three-edge path and the first two edges, with two or three marks allowed. For each feasible word and convention they use **one** representative marking, all eight combinations of independent old and fresh relations, and each of four directives on matched preparations. The contents of the two final sites rotate through four cases. They are fully crossed in the separate transfer checks.

* In 96 contrasts at fixed raw bits, exchanging 001 for 110 on the recurring triangle reverses the old or fresh direction. Holding the physical relations fixed across the two conventions instead reverses their raw bits and preserves the corresponding direction.
* The eight order cases include complemented words. The first comparison kept the independent relations fixed. In the additional `fixed_signals` checks the entire stream at the signal inlet is matched across orders for a given selection. In the two-kind case with 0011 the deciding contact comes third in one order and fourth in the other. With three kinds the closing relation in the six-contact case is genuinely open beforehand in both orders.
* See `contributions` for the full local transitions on suppressing one decisive contribution and preserving an additional one. One change reopens only the convention, another reopens only the relation of the endpoints. Only the last candidate omits the bit in its outgoing message. At earlier candidates the examiner restores the forwarded bit in the next queue after the altered delivery and before its use. See `readers` for 768 triplets of ordinary, locally changed and interrupted deliveries. In each triplet one recipient's copy is the target. The returned letter is held and reoffered by the examiner.
* See `changes` for substitution, a repeated pair and a contradiction. An exposure ends at the independent detector's output. No further use of that last output is being attributed to the machine.

From the repository root, `python3 -ISB tools/replay.py -v unlabelled` repeats all three records in a temporary directory and compares their bytes with the archived copies. Use [SHA256SUMS](SHA256SUMS) to check the local evidence files.
