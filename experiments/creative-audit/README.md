# What changes when an earlier example can be set aside?

28 December 2026 · Finite comparisons on earlier records

[Study index](../README.md) · [Argument](../../reports/creative-review/README.md) · [Input checksums](evidence/inputs.sha256) · [Study inventory](SHA256SUMS)

## Two histories with the same ordinary answers

An opening's age is the interval between that opening and a later arrival. Two openings give a pair of ages. The [earlier timing study](../late-reading/README.md) used the ages common to all examples for the same pulse duration. An opening on a later trial could be used if its age was common. E is the earlier opening, L the later one. A dash means neither.

The two histories below have just five in common. Every ordinary probe therefore gets the same answer in both histories. Consider an arrival with the openings seven and six ticks old. Set aside the identical first example and ask about the very same arrival again.

| Starting schedules | Ages in first example | Ages in second example | Ordinary answer | With first example set aside |
| --- | --- | --- | --- | --- |
| 1, 2 | 4, 5 | 5, 6 | – | L |
| 1, 10 | 4, 5 | 5, 7 | – | E |

The schedules are in [starts.csv](../late-reading/evidence/pairs/starts.csv). In [later.csv](../late-reading/evidence/pairs/later.csv) compare lines 367 and 511 with 691 and 3427, counting the header as line one. In the last two records the surviving example occurs twice. Intersecting a set with itself leaves its ages unchanged. The [worked calculation](evidence/k1.txt) also includes the earlier probe with ages six and five.

The examiner supplied the new request. The original recipient had no operation for setting aside an example. With additions alone, two identical intersections stay identical under every common continuation.

## Which distinctions have to survive?

Each count concerns complete answers to all allowed probes, including which opening or openings match. Each omission starts from the original record.

| Earlier examples | Ordinary probes | Also omit first | Also omit any one | Also omit any two |
| --- | ---: | ---: | ---: | ---: |
| Two | 23 | 58 | 225 | Outside this comparison |
| Three | 23 | Not counted separately | 303 | 3,375 |

* The [first plan](evidence/before.md) fixes the pulse duration, schedules, probes and proposed witness. [Recomputation from the recorded signals](evidence/reconsider.py) checks all 5,832 ordinary entries. The [result](evidence/k1.txt) shows the intermediate case preserves the second example and the ordinary intersection.
* The [extension plan](evidence/extension-before.md) starts from that result. For each age, keep whether no example excludes it, exactly one excludes it and which one, or at least two exclude it. This record answers every single omission. [Direct recomputation](evidence/exclusions.py) checks both directions on all ordered triples from the 15 possible pairs. The [result](evidence/k2.txt) gives two histories that need a further distinction for two omissions.
* The [continuing-use study](../after-use/README.md) asks a different question. It lets the pairing act before another contact arrives, then checks what the later contact interrupts.

## Further comparisons

These are calculations on the data named in the [input inventory](evidence/inputs.sha256) and on explicitly constructed finite families. The [terms of the later checks](evidence/before-limits.md) identify known counts, assumptions and possible counterexamples.

| Question | Procedure | Principal result |
| --- | --- | --- |
| When do separate answers lose a joint possibility? | [Reception and use](evidence/reception.py) | [Four offers](evidence/reception.txt) give 14 joint profiles and 11 separate profiles when the original bit comes later. With a known bit the counts are seven and six. |
| When is a single wrong attachment forced? | [Timing and source](evidence/timing.py) | [Crossed items](evidence/timing.txt) give 5,760 forced errors under the obligation to make a unique choice whenever all compatible constant-transit histories agree and at least one exists. |
| What if a receipt can name its source? | [Relations and reports](evidence/relations.py) | [On 15 relations](evidence/relations.txt), no receipt, an unnamed receipt and an optional source name require 11, 13 and 15 distinctions. On the five realised relations the counts are four, five and five. |
| Can those counts be obtained another way? | [Alternative derivations](evidence/limits.py) | [Counts by offer, duration and relation](evidence/limits.txt) isolate the effect of a second miss, the duration range and the admissible source readings. |
| Does a final answer suffice to continue? Does the error bound determine a procedure? | [Continuation and alternative source rule](evidence/continuation.py) | [Conditional answers and source counts](evidence/continuation.txt) show four final answers but five states for continued use with a known bit. A further 49,920 histories allow a unique final source without any constant-transit explanation. |

These bounds concern the stated access and duties. The examiner chose them. The calculations cannot establish how a recipient came to adopt a rule.

## Replay

From the repository root use Python 3.11 or later with assertions enabled.

```sh
python3 -ISB tools/replay.py -v creative-audit
```

The runner stages the 36 earlier data files. The [study procedure](evidence/repeat.py) verifies each digest and compares seven fresh outputs with the stored records. It can also be run directly with `python3 -ISB experiments/creative-audit/evidence/repeat.py`. No earlier experiment program is imported or run.

The plans are edited for this edition. The two omission tables retain the original results. The additional outputs were regenerated with descriptive headings for the calculations retained here.
