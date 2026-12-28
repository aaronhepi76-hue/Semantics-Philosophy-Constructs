# What has to stay connected?

Computational Semantics and Fable Inquiry · 28 December 2026

Start with the [report](What-has-to-stay-connected.pdf) or its [text](Report.md). Pages 1 and 5 to 7 give the shortest route to the result. Page 13 proposes a construction and page 14 marks the limit of the present inquiry.

**What does a process preparing material for later use have to keep?** That depends in part on what can still reach it and on when it must act. Two groupings equivalent in every present comparison can require different responses to the very same further observation. Conversely a guaranteed opportunity to observe can carry information the process need never store. This qualifies any proposal to settle the contents of perception from its immediate output alone.

## Read one example

A piece gives two possible readings, one in each of two settings. We call the piece `01` if it gives 0 in the first setting and 1 in the second. Hold `01` for the first reading and `10` for the second. Now hold `00` throughout. Both histories give 0 followed by 0. In both, the procedure selects the calibrated string `aaB` and issues the same further expressions. In the first history the string represents neither held piece.

In [series 24](records/24-totals.json), rows 0 and 6 of [the outside histories](records/24-conditions.jsonl.gz) have different origins. Their [complete formed records](records/24-formed.jsonl.gz) agree. [The outcomes](records/24-after.jsonl.gz) include an examiner-only comparison with the earlier piece. Rows are counted from zero. See [the plan](plans/26-four.txt) and [the independent check](checks/L1/review.txt).

To read those rows and the delayed sample on page 6 without executing the experiments, from this directory run

```sh
python3 -ISB read_example.py
```

On page 6 each pair of digits now lists **two missing values**, one per occasion. The difference between three and four permitted pairs is invisible to all 256 immediate equality comparisons. Give both the same later reading of 1 about the earlier occasion. The three-pair case forces disagreement, the four-pair case still leaves it open. This uses [the grouping saved beforehand](records/27-saved.jsonl.gz), [the staged actions](records/27-acts.jsonl.gz) and [the returns](records/27-uses.jsonl.gz). The outside sample and its attachment are given. We test the possible branches separately. See [the plan](plans/30-one-more.txt), [the argument](checks/O1/argument.md) and [a separate search for a smaller representation](checks/O2/NOTE.md).

Page 7 follows a retained sample in one running construction. Compare [cases 8 and 48](records/28-cases.json) for the effect of different calibration histories. Cases 2 and 10 show a wrongly attached reading with exactly the same effect as a genuine one. See the [proposed comparison](plans/31-sample.txt), [a correction to the examiner](plans/32-columns.txt) and [the independent reading of these cases](checks/Q3/review.md). The five attainable groupings here are a narrower family than the fifteen on page 6.

## Finding the evidence

| Need | Read |
| --- | --- |
| What changed and where each number comes from | [Guide to the evidence](Evidence.md) |
| Why the conclusions hold, and where they fail | [Proofs and counterexamples](Proofs.md) |
| What to give an automatic process and what to leave to a later inquiry | [Construction notes](Construction.md) |
| What was proposed before a run, including later corrections | [Scope](plans/00-scope.txt), [33 dated plans](plans/) and [six superseded procedures](history/) |
| Raw material, reconstructions and objections | [115 new record files](records/), [audit files](checks/) and [verification notes](Verification.md) |
| The input study, unchanged | [What Ada can build](earlier/What-Ada-can-build/What-Ada-can-build.txt) and its [104 records](earlier/What-Ada-can-build/records/) |

All series numbers refer to the new study unless qualified as earlier. There are separate constructions here. A later one may use recorded results of another. Continuing the same investigation does not establish a single continuing Ada.

## Reading terms

* A **contact** is an opportunity for an attempted string to give a reply under the stated conditions. A **delivery** is an actual arrival. A missing delivery differs from a received zero.
* A **setting** or **frame** supplies the marks to the left and right of a piece. In `a __ B` the gap takes the piece. An empty side adds no marks. Actions on the whole string are always nonempty in the contact tests.
* An **occasion** distinguishes this delivery or use from another. An **attachment** says which occurrence the result enters or concerns. This may be retained directly or recovered elsewhere.
* A **grouping** specifies which cases the recipient can still treat alike for a use. A **state count** here counts distinguishable possibilities. A record, a wire or renewed contact can contribute. It is neither a memory target for Ada nor a count of neurons.
* A **row** in the timing example is one piece's two replies. In the delayed test, a row of a table of possible pairs instead fixes the earlier missing value and lists the later values still allowed with it.
* `?` means the particular procedure has left a result open. Check the study to see if rival histories actually force that uncertainty. `!` in series 26 and 27 marks inconsistency with the assumed conditions. A compatible wrong reading can pass the consistency test.

## Repeating the study

Use Python 3.11 or later with assertions enabled. The recorded runs used Python 3.12.14 on Linux. The research programs need only the standard library, ordinary temporary storage and the unmodified archive. They run offline. Unpack the entire folder first.

```sh
python3 -ISB replay.py --full
```

This verifies the inventory, replays 25 programs for the 115 new records, runs 32 audit commands, and replays the 104 earlier records with their additional initial check. The shorter `python3 -ISB replay.py --records-only` checks the new records without the audit programs or the earlier replay. Add `-v` to see the individual outputs. An unequal record stops the check. Keep the difference for investigation. No record-generation switch is needed.

The report can be rebuilt separately with ReportLab and Noto Sans, Serif and Sans Mono in the Debian Noto folder. Pass `--fonts` to point to another TrueType directory. Choose a new destination so the archived edition stays intact.

```sh
python3 build_report.py --output ../reading-copy.pdf
```

## Earlier work

The manuscript consulted is *Computational Semantics*, working text, SHA-256 `35e5b024c9f99ad1d675db4934a6dc50ed59a9c5e1326bbce398c18d05fcb8ac`. The references to its lines and parts concern that edition. It is identified here without reproducing it. The input study inventory has SHA-256 `24b80a2cd9c9ed4d5c57c8ec0064a120ac73c6e82b273f08bd28651d6139c021`.

The preceding public syntheses are [Sensing, observing and perceiving](https://github.com/aaronhepi76-hue/Semantics-Philosophy-Constructs/tree/0bd5337d6aaa17fc69668454c15893275986f512/reports/sensing-observing-perceiving) and [Whose past?](https://github.com/aaronhepi76-hue/Semantics-Philosophy-Constructs/tree/0bd5337d6aaa17fc69668454c15893275986f512/reports/whose-past). Neither has to be downloaded for replay.
