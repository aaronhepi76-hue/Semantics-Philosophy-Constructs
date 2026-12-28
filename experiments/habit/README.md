# Which earlier reading mattered?

[All studies](../README.md) · [Earlier sampling study](../sampling/README.md) · [First plan](evidence/Before.md) · [Checks](../../tools/README.md)

A contact picks up a one. Later, the comparison worker gets a one from that contact. Did it get the saved reading or a new one? Would the worker have reached its next conclusion without using that entry? The two questions can require different evidence.

## Four histories with the same forecast

Start with [four.csv](evidence/four.csv), lines 11, 29, 47 and 65, counting the heading. In this six-contact arrangement the addresses 0 to 5 are G, L, R, C, D and E. At step 34 E captures one. At 39 either that sample supplies the reply or a fresh one replaces it. Both leave one in the E entry of the sixth job, labelled `13/5` because eight initial rows were supplied and positions count from zero.

The next question concerns D. The worker reads G, L, C and E, gets four zeroes and forecasts zero. It never reads R. By the end of step 61 the whole ordinary worker and contact bank have the same state in all four histories. A separate instrument retains whether E took a new sample at 39.

| Source at 39 | Unread R on the seventh panel | Forecast | Entries whose individual removal changes that forecast |
| --- | --- | --- | --- |
| Saved | 0 | 0 | One |
| Saved | 1 | 0 | Six |
| Fresh | 0 | 0 | One |
| Fresh | 1 | 0 | Six |

**How the extra enquiry works.** Before any later report, an [added procedure](evidence/dependence.py) tries withdrawing each of 29 acquired entries separately from the seventh comparison. It leaves the earlier history intact. Using only the replies already obtained, [the first example](evidence/dependence.json) leaves 23 forecasts at zero. Removing `13/5` leaves the answer open. Five trials require an unread reply.

When a supplied report about the same question says one, the [extension](evidence/return_to_panel.py) can consult the capture indication and ask for one further reading if a unique place settles the set of dependencies either way. Here it asks R. See [returns.csv](evidence/returns.csv), lines 294 and 297. R resolves the five unfinished comparisons **if the panel has stayed fixed**. A changed R can yield the opposite account. A missing reply leaves both sets possible. Neither a disagreement nor a dependence identifies a mistaken entry. The designer supplied the questions, the late report, permission to replay, and the rule for reopening a case.

[Withdrawal plan](evidence/Before-dependence.md) · [All comparisons](evidence/dependence.csv) · [Return plan](evidence/Before-return.md) · [Four histories and controls](evidence/paired.py)

## A generalisation that failed

For a question about G, the ordinary requests L, R, D give 0, 0, 1 and the forecast is zero. On [line 2 of pair.csv](evidence/pair.csv), changing only the sixth E entry from zero to one makes the added procedure request E after disagreement. Restoring the entry removes that request. In the other history, line 18, it asks E in all three cases.

[The failed prediction](evidence/Before-pair.md) led to a [further check](evidence/chain.py). Compare [chain.csv](evidence/chain.csv), lines 2 and 74. Moving a duplicate from 14 to 15 changes which one supplies the reply at 15. L then moves at 23, captures zero and supplies it at 25 in place of a saved one. Blocking the movement or removing just that zero reverses the later request in this case. On these panels the extra request occurs when the reply at 25 was zero **or** the sixth E entry was one.

## Where the distinctions came from

The [earlier study](../sampling/README.md) showed how a change in the use of a sample could affect a movement even after two histories became indistinguishable inside the receiver. The [reconstruction](evidence/reconstruct.py) and [state comparison](evidence/states.py) here are unchanged copies from that study. These extensions use different arrangements. No earlier worker is presumed to have acquired the extensions.

* **A persistent observer on reset bodies.** A [new instrument](evidence/body.py) reports whether each of two replies at L was freshly collected, whether support for possible forecasts changed after each, and whether support changed after a third reply. The [observer](evidence/observer.py) retains possible ways of combining two pairs of indications and one remaining bit. The designer supplies this restriction. After [24 encounters](evidence/experience.csv), two movement rules remain. The two rows numbered 25 for each wiring are alternative continuations. Marks `10010` leave both rules. Marks `10011` distinguish them. [The examiner's check](evidence/audit.json) enumerates the complete tables. On 32 settings with the first freshness mark missing, the added observer can settle that mark in eight cases and the effect of making that reply fresh in all 32. Compare [cases](evidence/cases.csv) and the [unrestricted alternative](evidence/verify.py).
* **Which mark to ask for.** In [exchange.csv](evidence/exchange.csv), lines 24–25, both see `?1?00` and no movement. Asked whether a final change in support would have produced movement, one requests the first sealed mark, the other the second. Withholding the requested record or giving only its neighbour leaves the answer open. [Plan](evidence/Before-exchange.md) · [Change the question](evidence/questions.csv) · [Alternative histories](evidence/details.json)
* **When the assumed wiring changes.** An undisclosed reversal gives [two false definite answers](evidence/fault.csv). A [further procedure](evidence/Before-revision.md) permits one switch and [reconsiders the intervening occasion](evidence/revision.csv). After a contradiction, [lines 134–135](evidence/reopen.csv) show a [supplied choice](evidence/Before-asking-again.md) between a calibration from that period and the sealed receipt. Which is requested depends on the question. The deductions do not establish that the observer invented a conjecture or criticised its own method.
* **When a connection changed.** Immediate changes and changes held until no comparison is active give [matching ordinary behaviour](evidence/timing.csv) on the 128 short histories. [Clearing a strength](evidence/windows.csv) while preserving pending changes separates them. A [second schedule](evidence/New-archive.md) includes [five-contact cases](evidence/pause.csv) and a different six-contact arrangement. At step 34 a comparison can still be active without issuing a request. [Lines 18–20](evidence/closure.csv) show why waiting for no comparison can miss a sample. Waiting only until there is no request still permits it. [Timing plan](evidence/Before-timing.md) · [Revised test](evidence/Before-closure.md)
* **Which differences were missed.** After E captures one, four intervening offers `1111`, `0011` and `1110` can leave the [same receiver state](evidence/current.csv) yet give three answers to the pair of questions “Does the last mark agree?” and “Was agreement unbroken?” An [added monitor](evidence/Before-memory.md) can distinguish them. For four offers with blanks allowed, [five distinct conditions suffice and are necessary](evidence/bounds.csv) for both questions when the original mark becomes available only at the end, three when it is available throughout. A [missed occasion](evidence/missed.csv) differs from an observed blank. [Replacements](evidence/replacement.csv) · [Recency](evidence/ages.csv) · [All answers](evidence/answers.csv)
* **Why an unchanged answer can matter later.** In the [sixth comparison](evidence/relevance.csv), display `0001` leaves the forecast open for either E value. The retained entry can still differ. In [next_use.csv](evidence/next_use.csv), line 514, changing that entry changes the later request sequence from `013` to `0135` and the final forecast from open to zero. [Plan and follow-up](evidence/Before-use.md) · [Controls with blanks](evidence/blanks.csv)

## Repeat the local checks

From the repository root with Python 3.11 or later and assertions enabled, run

```sh
python3 -ISB tools/replay.py habit
```

This compares 26 CSV tables and three JSON outputs with the saved files. It includes the [body controls](evidence/body.csv) and [verification](evidence/verify.py). It tests consequences of these procedures and cannot establish that one recipient acquired the means given to another.

Four saved comparisons require separate historical archives. With the exact archives available, run the following commands from this study's evidence directory. The checks using the original receivers execute identified source files.

| Command | Saved output |
| --- | --- |
| `python3 -ISB trials.py /path/to/What-did-Ada-keep.zip` | [Original short histories](evidence/original.json) |
| `python3 -ISB crosscheck.py /path/to/Before-the-next-question.zip` | [Recorded schedules](evidence/archive.json) |
| `python3 -ISB original_use.py /path/to/Before-the-next-question.zip` | [Later uses](evidence/original_use.json) |
| `python3 -ISB original_return.py /path/to/Before-the-next-question.zip` | [Withdrawals and restorations](evidence/original_return.json) |

The [sampling loader](../sampling/evidence/original.py) identifies the first archive. The [schedule check](evidence/crosscheck.py) identifies the second. Both archives are excluded from this edition.
