# Can waiting make an earlier difference matter again?

30 December 2026 · [Report](../../reports/gaps/README.md) · [Fixed intervals](../../papers/which-intervals-can-matter.md) · [Chosen test and timing](../../papers/a-chosen-use-after-a-gap.md) · [Checksums](SHA256SUMS)

Run from the repository root with Python 3.11 or later and assertions enabled.

```sh
python3 -ISB tools/replay.py gaps
```

This compares nine records against calculations in a disposable directory. For one example run `python3 -ISB experiments/gaps/evidence/windows.py`. All use the standard library. No network, accelerator, external data or wall clock enters the rule.

## What was already known?

The previous [ordinary field](../memory-of-contacts/README.md) has no change due to elapsed time. The [criterion for arbitrary initial strengths](../../papers/what-one-site-can-reveal.md#theorem-3-what-changes-after-an-absolute-edit) and the [fixed-use theorem on ordinary reachable states](../../papers/protecting-one-use.md) predate this study. The [question](../../agenda/gaps/question.md) at e0bd0ac came first, then the proposed [interval](../../agenda/gaps/intervals.md), [test](../../agenda/gaps/fixed.md), [timing](../../agenda/gaps/spacing.md) and [receipt](../../agenda/gaps/recipient.md) comparisons at 3006226. [Amendments](../../agenda/gaps/limits.md) at e603230 preceded the trials. Evidence at 0c86d5b includes a shorter example found during the calculation. The refined formula for the exact number of instants for a particular real displacement came after these trials. It is an argument on paper.

## What went in?

[Field](evidence/field.py) is unchanged from the preceding study. [Contacts](evidence/contacts.py) supplies low, intermediate and high contacts, retains exact fractional strengths after each specified contraction, and preserves the most recent active set during the gap. It can separately operate a device with unaltered earlier strengths and larger later increases. [Shifts](evidence/shifts.py) constructs common continuations for an examiner. Labels are one-based, so 12 indicates sites 1 and 2, and a blank group contains no sites. The 3 letters L, M and H refer to contact levels in site order. An input of zero at M means silence.

The examiner supplies all histories, time positions, recipients and substitutions. In each trial ordinary decisions and resulting increases come from the inputs and previous state. A search identifying which word will expose a distinction is external. A calculated separation says more about the permitted contacts than about whether the field has a mechanism for finding that word.

## Records and possible failures

| Record | What was compared |
| --- | --- |
| [windows](evidence/windows.json) · [program](evidence/windows.py) | 49 positions, both tie boundaries, two orders, further gaps and a changed arrival at 3. A false interval or a receipt insensitive to the signal could refute the route. The second implementation of the interval effect agrees on pulses and scaled strengths after each step in the paired runs. |
| [uses](evidence/uses.json) · [program](evidence/uses.py) | Two preparations at six fractions, 44 repetitions and the control without optional increases. Interrupt the first increase in repetition 1, 2 or 12 and compare 44 more repetitions in the interrupted and intact cases. Restoration was checked by complete state equality during the interrupted repetition. The identical future after restoration follows by determinism. The first pulse alone fails to identify what was written. |
| [available](evidence/available.json) · [program](evidence/available.py) | 560 directed unit shifts for all proper nonempty cues at 3–6 sites. For 29 strengths of 12, 406 pairs across ten lists yielded 3,376 separating words, 210 requiring the upper endpoint for the threshold comparison. Another 5,616 individual steps on matched examples and 88 separating examples check the extension at 3–5 sites. For repeated 2/3 the first separating number of gaps in the selected family ranges from one through eight. |
| [target](evidence/target.json) · [program](evidence/target.py) | For 3 and 4 sites the 400 comparisons include 12 identical on every ordinary pulse and 14 with variable pulses but an unresponsive report. For 374 more, exactly one of the two chosen prefixes separated the report. 73 forced and 301 conditional successes refer to this particular selection of prefixes. |
| [placement](evidence/placement.json) · [program](evidence/placement.py) | At 3–6 sites force 16 displacements including a specified last pulse set, 10 one-position sign differences using different cue sizes, and four cases where a further site uses a change. The actual terminal tables, signs and products of interval factors are checked. |
| [pulse reference](evidence/pulse_reference.json) · [program](evidence/pulse_reference.py) | Independent three-site construction of all common contact choices up to five ordinary frames with zero, one or two prescribed gaps. 53 preparations give 41 physical states. At depth five nine lists give exactly the predicted partitions, from 12 to 36 classes. Different pulse histories can share a later physical state. The procedure keeps the outputs at each contact. Five need not be enough elsewhere. |
| [receipt reference](evidence/receipt_reference.json) · [program](evidence/receipt_reference.py) | Independent three-site rule for 60 repetitions and 30 further ones after an interruption, including 1/2 ± 2⁻⁶⁴ and direct controls over the previous pulse set. |
| [placement reference](evidence/placement_reference.json) · [program](evidence/placement_reference.py) | Independent displacements at 3–6 sites with total factors through 99/100, checks either side of position boundaries by 10⁻³⁰ and separate tests after contraction. Many coincident frames are allowed. |
| [reconciliation](evidence/reconcile.json) · [program](evidence/reconcile.py) | Replays 18 saved separating words, checks all nine list counts, a choice between two lists, eight shared interruptions, five common positions, three other schedules and four outlet comparisons. These checks cover shared predictions, not every possible duration. |

## One limit of the first search

The first search for an edge which changes the three-site relay allowed only three pair increases before the extra edge. It did not find a required witness. Starting with 12 at 1 and the others zero, a relay from 1 through 2 to 3 needs 13 > 23 > 12. In whole units 23 must reach at least 2 and 13 at least 3. The same counts are needed from 12 at 3/2. The search now allows four pairs before the extra edge. This corrects a search limit. The proof of existence does not impose that bound.

A failure to separate by a finite depth alone would leave an open question. Claims for all allowed ordinary contacts and for exact real timing follow from the arguments linked above. Altering the waiting rule, allowing noisy thresholds, or imposing a minimum spacing between contacts would require a different calculation.
