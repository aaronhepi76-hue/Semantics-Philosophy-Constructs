# Can one delivery have an effect without spoiling subsequent uses?

[Question](../../agenda/reading-a-use/question.md) · [Comparisons](../../agenda/reading-a-use/comparisons.md) · [New omission condition](../../agenda/reading-a-use/actual.md) · [Four-site prediction](../../agenda/reading-a-use/small-actual.md) · [Argument](../../papers/preserving-a-later-use.md) · [Reader](../../reports/reading-a-use/Follow.html)

## Replay

Run from the repository root with Python 3.11 or later and assertions enabled.

```sh
python3 -ISB tools/replay.py reading-a-use
python3 -ISB tools/walk_signal.py
```

The first command runs nine programs on disposable copies and compares each output byte for byte with the corresponding JSON. The second rebuilds the [illustrated steps](../../reports/reading-a-use/Follow.html) from the labelled four-site cases. No GPU, account, browser or third-party Python package is needed for either command. To inspect the outputs individually run `python3 -ISB name.py` in this evidence folder. Keep the individual JSON beside their scripts for the cross-checks.

The [ordinary field](evidence/field.py) and [contacts and local interventions](evidence/bench.py) are unchanged from [the recorder comparison](../receipt-history/README.md). [Preparation and fixed completion](evidence/schedule.py) and [the different contact lists](evidence/routes.py) are separate from the supplied histories. Sites called S,A,J,K,C in the explanation use the earlier letters S,A,B,D,C in that implementation. The independent calculations use S,A,J and C, with K in the five-site case. The contact lists have at most one intermediate site per step. Changing the preceding mask at that site in a diagnostic copy cannot change the other sites' fixed responses. The original coactivity gain at the sender is never recomputed.

## What to check

1. [Exact preservation and large margins](evidence/limits.py) · [Record](evidence/limits.json). The matched cases vary the count holding opportunity schedules fixed at m=2,3,4. The fixed-horizon overlap cases cover 2 to 12 cycles at each size. The first large example has 496 cycles. A single missed delivery to S changes SJ. The first comparison covers 81 possible next contacts after pulse agreement, and 512 three-contact continuations from a specified subset. [The extension](../../agenda/reading-a-use/longer.md) was added after that record. The first possible difference is on contact 64 by the row bound. The additional replay supplies an actual difference at that point.
2. [Four response positions](evidence/general.py) · [Record](evidence/general.json). There are 427 history and plan combinations including repeats. These include all 64 three-site tables with 0 to 3 integer increases per pair at each selection of destination and 126 larger near-tie cases. The program checks 854 single deletions and 6,832 supplied local series including the ordinary one. Every history has an effective deletion. There are 43 changes that leave a valid record for the same answer. Controls change the completion, the start of the comparison, the threshold and the choice of destination. The sign argument for four prescribed positions is general. Enumerating small adverse patterns alone would not establish it.
3. [A recipient and a later use](evidence/later.py) · [Record](evidence/later.json). Test copying the four positions, integrating them at one J opportunity, the shorter sequence, the bounded extension and the three-read answer altered by an earlier omission. All 4,368 two-recipient histories of one to three cycles with receipt subsets and opportunity subsets in fixed order are included. With J in range, 2,174 histories allow an actual A omission to change the delayed response in the compact construction. The other 1,666 require a change beyond actual omissions for the tested signal. The remaining 528 histories are outside the compact range. The q extension checks q=1,2,3 and m=2,3,4. Changing only the first half can leave a residual SJ difference. Full substitution supplies a different request from omission.
4. [One real delivery, separate relay](evidence/consequence.py) · [Record](evidence/consequence.json). The later response is tested at m=3,4,5 with the four sign combinations, extra uses and controlled movement of gains. For m=3 the 2,608 eligible histories from one or two cycles use 375 distinct starting states when counted separately by length. Independent [fraction calculation](evidence/independent.py) · [Record](evidence/independent.json). The common panel comprises twelve specific histories. [Compare the two](evidence/agreement.py) · [Record](evidence/agreement.json).
5. [Using the destination twice](evidence/destination.py) · [Record](evidence/destination.json). Allow J itself to mediate part of the change, permitting m≥2. The [independent four-site program](evidence/tiny.py) · [Record](evidence/tiny.json) walks every eligible history separately. It includes earlier uses at J, all actual omissions, a direct contribution control and later activity without the 66 contacts. The [row comparison](evidence/all_steps.py) · [Record](evidence/all_steps.json) checks all 528 displayed states, inputs and gains along with the histories making up each case. Both calculations give 2,412 eligible histories from the 4,368 possible ones.

## What failed during checking?

In the separate-relay computation the first comparison expected full equality at the final repair. The strengths agreed there. The pulse sets could still differ until the next forced step. For example, at m=3 with only A receiving and no opportunities, the last J response differs on the copies. The final checks require equality of the strengths there, record the differing pulses and require the full state to agree after pulse replacement.

A second check used a routine assuming S must respond at the start of the next complete cycle. This assumption fails on the two **incomplete** controls. Removing the last J repair gives input zero at S. Omitting the full completion of an empty history gives −45. The tests therefore present the unchanged outside contacts literally and record every reply. J or K still responds on the subsequent opportunity in each damaged case, unlike the original. The ordinary send had already changed. The intact construction has no such discrepancy.

## Interpretation

Only the contacts and the ordinary operations occur in a field. An examiner labels the positions, constructs copies, alters a chosen input or gain and checks the later responses. Feedback at each site is automatic. No site has access to these labels, a target answer, performance feedback or the records of a competing copy. All-history claims depend on the [derivations](../../papers/preserving-a-later-use.md).
