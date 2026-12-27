# What did Ada keep?

[Research report](../../reports/sensing-observing-perceiving/README.md) · [What changes in the theory](../../reports/sensing-observing-perceiving/07-semantics.md#what-changes-when-a-habit-affects-sensing) · [Study index](../README.md)

*27 December 2026 · Independent rerun, separate reconstruction of the duplicate experiment and further tests of the theory.*

**Can the use of a reading affect what Ada will sense before she has a new question?** In a modified receiver it can. **Can she then tell which earlier occasion supplied that reading?** In the second comparison below, every means of doing so inside the receiver has disappeared.

## Start with the four histories

Read [the steps](evidence/steps.csv) for the short arrangement. At 25 all four copies collect zero. At 34 all collect one. At each later request a pulse of exactly the same value can replace the earlier sample. If that pulse passes one step sooner, another contact is in use and the earlier sample supplies the reply. All four comparison workers receive zero at 28 and one at 37.

| History in the report | Row label | Source of zero | Source of one | Strength at 49 | New signal collected at 49 | Reply at 52 |
| --- | --- | --- | --- | --- | --- | --- |
| A | saved-saved | 25 | 34 | 3 | 1 | 1 |
| B | saved-fresh | 25 | 37 | 2 | None | None |
| C | fresh-saved | 28 | 34 | 2 | None | None |
| D | fresh-fresh | 28 | 37 | 1 | None | None |

The numbers in the two source columns are **the examiner's dates**. In the original design, a sample carries a trace of active connections. The comparison worker gets a value. It receives no date of collection.

### Reading the file

Each history starts at step 0. The nine positions are numbered 0 through 8. Names G, L, R, C and D refer to the first five positions in that order. L is the contact at issue. A dot in the display means no signal. Zero is a signal. A dash marks no event of that kind. A forecast marked open means that neither single value was settled.

In each job one position is covered. Ada can ask for others and compare what she receives with earlier rows and with agreements between columns. The two digits under **support** say whether zero and one respectively still have grounds. The forecast concerns the covered position. No answer key is supplied. **L_input** is the total effect of earlier movements tending to close L at that instant. An ordinary request has priority. **L_remaining** counts how many steps the sample can still serve, including this one. **sampled_at** identifies the source of a reply even if a later event has the same value.

## What changed the movement?

**Supplied.** Eight initial rows, nine available addresses, the ordinary comparison procedure, its priority for the lowest eligible address, the displays, the questions, the six-step lifetime and the rule for replacing a sample. The designer also provided a way for a change in support to strengthen the connections active when the sample was taken. Earlier movements can contribute to a later movement at specified delays. With no request, a contribution of at least three closes a contact. No future question or signal value enters that decision.

**Formed in the run.** At 34, movements of R five steps earlier and D four steps earlier help both copies reach L. The timing of the second identical pulse differs between A and B. At 37 both comparisons receive one. At 38 the support changes from both values to one. In A the trace of collection at 34 includes the connection from D to L across four steps. In B the fresh replacement has a different trace. That connection grows from two to three only in A. The seventh question covers R, removing an earlier trigger. At 49 only the contribution from D at 45 remains. The new job begins at 51.

**Tests on copies.** In 192 combinations the examiner varied which parts were exchanged, the previous readings, the direction of the exchange and the signal at 49. Swapping that one strength exchanged the movement. Swapping every other strength retained the original difference. Exchanging the comparison worker or the temporary samples also retained it. In the version where only connections active at the request could change, the two histories had the same later movement pattern.

**Interpretation.** Use of the sample can sustain a previously possible action when one of its triggers disappears. This is an acquired habit in a limited sense. The result does not show that Ada knew a future question was coming, considered the sample worth saving, judged the forecast correct or devised the means of storage.

## Which reply came from the earlier sample?

Compare **B and C**. There was one saved reply and one fresh reply in each. In B the saved reply was zero. In C it was one. Repeating the later movement test alone would tell us little. We compared all the retained fields.

| Immediately after | What distinguishes the two copies |
| --- | --- |
| 28 | The zero used has a different remaining lifetime and a different trace of collection. |
| 29 | The earlier change has affected different movement connections. |
| 38 | The movement connections now agree. Temporary records still differ. |
| 42 | B still holds the fresh one from 37. C has lost the one from 34. |
| 43 | Both receive the same new zero. No stored difference remains. |

[Every pair checked](evidence/states.json) gave the same point of agreement. The test used each of four earlier value pairs and both of the original arrangements. In each, the state after 48 still distinguished these mixed histories from A. The check compares the comparison worker, stored readings, their lifetimes and paths, connection strengths, earlier movement effects and pending changes. It compares values directly, including dictionary order in the original receiver. It excludes the examiner's external record. See the [plan](evidence/Before-origin.md), [new calculation](evidence/states.py) and [original receiver check](evidence/original.py).

After step 43 a common input to these equal states gives the same next state. The argument repeats at every later step. A procedure with access only to those states and common inputs cannot always say whether the earlier sample supplied the first reply or the second. A separate earlier record, a different future message, or an enquiry before the loss could alter that conclusion.

This gives us two distinct comparisons. A against B isolates an influence that survives. B against C isolates information about the occasion that is lost. We cannot infer from the first result that Ada observed which occasion made the difference.

## When does the effect produce an action?

B and C both stayed still in the first test. Can we see an action still depending on an earlier use after the receiver has lost the means of distinguishing which use it was?

In the short arrangement, change the signal at G at 42 from one to zero in all four histories. Leave the lifetime, the timing and the movement rule alone. In this setting the zero from L at 43 leaves only zero supported at 44. At 44 the connection from D to L gains one in every history. Again, the four comparisons, replies and movements match within this setting through 48. B and C agree in every stored field after 43.

| Signal at G at 42 | Strengths at 49 in A, B, C, D | Who closes L at 49 and collects the new one? |
| --- | --- | --- |
| One | 3, 2, 2, 1 | A |
| Zero | 4, 3, 3, 2 | A, B and C |

In the second row B and C each used one earlier sample. Compare B with D, then C with D. Either earlier use suffices here for an action. Once B and C have the same state, neither can settle which of the two it was from that state and a common continuation. The examiner can separate these cases. This is no evidence that the learner has a concept of how many samples it used.

### Did the difference expire or get replaced?

At 42 in the original arrangement, B still carries a one from 37. C last took one at 34. The fresh zero at 43 coincides with the expiry of the sample from 37. Withhold the zero. Then change the six-step lifetime to seven steps for every contact from the outset. Check both versions with and without the fresh zero.

| Lifetime | Signal at L at 43 | B receives | C receives | Same whole state after 43? |
| --- | --- | --- | --- | --- |
| Six steps | Absent | No reading | No reading | Yes |
| Six steps | Zero | Zero | Zero | Yes |
| Seven steps | Absent | One from 37 | No reading | No |
| Seven steps | Zero | Zero | Zero | Yes |

At six steps the distinction disappears even without a replacement. At seven steps the replacement can erase it before the comparison gets it. With the longer lifetime and no replacement the comparison itself now differs. On these particular continuations even that difference leaves both final forecasts open. The examiner's ability to identify the source from a restricted pair of histories should again be distinguished from Ada making that attribution.

The [plan and exploratory result](evidence/Before-followup.md) distinguish what was already seen from what was tested subsequently. [The new checks](evidence/followup.py) repeat five conditions on four histories for each of four value pairs. [All 80 rows](evidence/followup.csv) give the values and sources of the two replies, the signal at G, the lifetime, the reading at 43, the strength at 43 and 44, and the later movement and use. The B and C equality columns refer to the pair under that condition. The original receiver also passed the comparisons at all 4,480 steps. These records include repeated controls.

## What could have gone differently?

- [Contact and retention](evidence/controls.csv) records the paired interventions on A and B. Cancelling the future job leaves the movement intact. With no signal it collects nothing. With zero it collects zero. Making both contacts close gives both the new sample. Erasing it immediately or delaying its use until 55 removes the advantage. A fresh zero at 52 can replace a stored one. These further checks are on the reconstruction.
- [Changes of timing and setting](evidence/results.json) include 350 comparisons with **both** early samples replaced in one copy. In 236 cases the earlier comparisons or movements already differed. Among the 114 that matched through completion of job seven, the later forecasts differed in 73 and agreed in 41. In the longer setting of the main study one replacement still allowed both receivers to move. The shorter setting was selected after seeing that result.
- [Address order](evidence/orders.csv) tests all 120 orders of the five roles in the first five places, with earlier zero then one and a new one. The original study tested 126 **order-preserving** placements in nine places and both new values. Here we change the order while keeping each role's signal times fixed. In the table **matched** means the ordinary questions, comparisons, movements, support and replies agreed between the two copies through step 48. **as_planned** requires L to supply the replies from steps 25 and 34 in A and 25 and 37 in B. Only five orders met both conditions. Two gave a difference at 49. The others can alter which contacts are requested at which times. The result depends on the arrangement. These counts are not estimates of a probability.

## What else did the rerun show?

These are **different constructions**. The [selected comparisons](evidence/other.json) are calculated by [reading the regenerated records](evidence/other.py). The full [file comparison](evidence/archive-check.json) identifies the original results.

| Construction | What the record permits us to conclude |
| --- | --- |
| What was attempted | Even when a request found nothing, its place in the order of earlier movements could affect later retention. Of 255 short histories, 204 left unequal lifetimes. In two of them opposite sides still served at age four. |
| How long a sample lasts | Earlier support changes can alter the lifetime of a new mark. Both copies received zero and one. The lifetimes in one were 11 and 4 steps, in the other 6 and 11. Left was asked at 9 and right at 10. The replies still available gave opposite forecasts. |
| Whether a contribution was necessary | Remove one of three inputs on copies of 16 episodes. In 16 of 48 comparisons support had changed and omission changed the result. In 12 support had changed but the final result survived omission. In 20 neither changed. |
| Two readings at one place | In the overlap study the supplied rule allowed two traces to coexist. A clash could leave the reply blank. Failure to read a value need not show that its effect is gone. |
| Movement with no sample | An empty left movement could help the next right movement. Restoring the movement effect restored the right sample. Inserting a bit alone did not. In 86 of 200 timing comparisons removing the left movement stopped the right one. In 27 it continued and in 87 neither condition produced it. |
| A later use | The designer connected the surviving sample to a separate comparison. In one order of requests the comparison sought it in 1,792 cases and its availability changed an outward act or result in 1,536. A reading can be consulted without changing the outcome being counted. |

The original study also includes unsuccessful arrangements. For instance, a required early sample expired before consultation when supplied with a lifetime of four steps. Its later repair and the failure are both in the original **carrier** records. The [source guide](../../sources/README.md) separates the original study from the new construction.

## What was repeated independently?

[Plan before replay](evidence/Before.md) · [Archive comparison](evidence/archive-check.json) · [Independent comparison](evidence/comparison.json) · [Public results](evidence/results.json)

1. The supplied full verifier passed. In a second directory with no starting results I regenerated 48 compressed trial files, nine summaries, the text examples and the offline reader. All matched the supplied bytes. The total of 47,608 lines includes controls, repeated episodes and arithmetic checks. The original PDF was a presentation of results and was excluded from regeneration.
2. I wrote [a second implementation](evidence/reconstruct.py) using partial rows, the time of each last movement and a separately generated display schedule. It imports no original study procedure and reads no saved answer. The earlier report and selected traces were known. The first comparison found a difference in the order of listing pairs of reasons. I matched the original listing order, leaving eligibility and movements unchanged. I also restricted the request path to a nonempty reply after inspecting the original implementation. This left all the main comparisons unchanged.
3. For 288 main histories, [the comparison](evidence/compare.py) checked all fields of 16,128 step records, including 11,520 comparisons and 5,184 recorded paths, along with the contributions at 49 and the final forecast. The [boundary checks](evidence/boundaries.py) and [exchanges](evidence/exchanges.py) reproduced six other tables, totalling 1,770 rows. For these tables the comparison ignores row order and retains duplicate rows.
4. The new comparisons of complete state, later action, sample lifetime and address order were also performed directly on the original receiver. The order check compared 13,440 steps. Both implementations share the assumptions of the study. Earlier passive, timing and panel experiments were rerun from their supplied procedures. The separate implementation covers the duplicate study.

## Repeat the checks

From the root of this repository, using Python 3.11 or later with assertions enabled, run

```sh
python3 -ISB tools/replay.py sampling
```

This regenerates the public results, the four CSV tables and the full-state comparison in a temporary copy. The [table maker](evidence/audit.py) uses only this folder. Each recorded digest in the results identifies a calculation. The comparisons with the original used direct comparisons of the records.

The optional historical checks require the previously supplied archive. Its SHA-256 is `32871c93e5d3b16ca1cdf4a6711d15a297a9334a843bef9ce48ba8286b205695`. This is the separate study with 18 plans. An earlier page with the same title in *When does a reading count?* describes another study. The public reconstruction contains no copy of the outside archive.

From this study's evidence folder, with the original ZIP and its extracted directory beside each other, replace the paths to run

```sh
python3 -ISB repeat_archive.py /path/to/What-did-Ada-keep.zip
python3 -ISB compare.py /path/to/What-did-Ada-keep/records/source.jsonl.gz
python3 -ISB original.py /path/to/What-did-Ada-keep.zip
python3 -ISB other.py /path/to/What-did-Ada-keep/records
```

[repeat_archive.py](evidence/repeat_archive.py) checks the exact archive and executes the original programs in temporary directories. [compare.py](evidence/compare.py) reads the seven tables for comparison. [original.py](evidence/original.py) checks the five identified receiver files, runs the new tests on that receiver and checks agreement. The supplied archive was repeated under CPython 3.12.14. The [source register](../../sources/editions.csv) identifies the earlier texts. The original local plans document the sequence of enquiries, including changes after earlier results.
