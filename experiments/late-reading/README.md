# Which opening supplied the reading?

28 December 2026 · Two finite constructions and controls

[All studies](../README.md) · [Study report](../../reports/late-reading/README.md) · [Interactive comparison](../../reports/late-reading/Try-the-timing.html) · [Pinker and perception](../../reports/late-reading/pinker.md) · [Agenda](../../agenda/README.md)

## Start with the prediction

When the second property finally arrives, combine it with the first property registered at one earlier opening. A wrong attachment means the two used properties came from different openings. Either both or neither can also enter the comparison. They are recorded separately. The identity of a device, the properties of an item and the occurrence that released a reading are three different matters.

Use [the first prediction](../../agenda/before-the-late-reading.md) for assumptions, prior work, rival accounts and counts. Read [outside.csv](evidence/records/outside.csv), [signals.csv](evidence/records/signals.csv) and [prepared.csv](evidence/records/prepared.csv) by episode. In the third file select the round named **same**. In the fourth column, E is the first record, L the second, EL both, and a dash neither. In the next column eq(0,1) means compare 0 and 1 for equality. The operands already matter before the examiner evaluates anything.

| Episode | Items | Released by | Travel | Pulse | Used | Pair | Difference from 0697 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0697 | 01 then 10 | E | 6 | 4 | L | 11 | Changed apparatus after delivery |
| 0696 | 01 then 10 | E | 6 | 4 | L | 11 | Same apparatus, changed length |
| 0699 | 01 then 10 | E | 6 | 5 | None | None | Changed length misses both ages |
| 0700 | 01 then 10 | E | 6 | 6 | E | 01 | Same apparatus, original length |
| 0701 | 01 then 10 | E | 6 | 6 | E | 01 | Exchange for equal length |
| 0378 | 00 then 11 | L | 4 | 4 | L | 11 | Same complete input, correct use |
| 0589 | 01 then 01 | E | 6 | 4 | L | 01 | Wrong record, identical word |

All seven have a two-tick gap. In 0697 and 0378 the first input is `0.1........`, the second is `......1...1` and the outgoing pulse is `......1....`. A dot is silence. A zero is a positive registration of a value. The release interventions differ between those two worlds. They are examiner controls, unavailable to the original recipient.

## Who contributed what?

**Designer.** [The apparatus](evidence/apparatus.py) supplies discrete openings and boundaries, an immediate and a delayed input, a shutter that transmits at one opening only, a path, identical rates of ticking and a single pulse after delivery. Each value advances one position per tick. The path is empty at the change of length. A replacement can have equal length. A retained device can change length. [The recipient](evidence/receiver.py) has two local cells, a number of ticks counting up to ten, a single delayed value and a return counter. Used ages never exceed nine. It has been given the comparison and the four ways to prepare a property pair. It cannot read the episode, clock labels, exterior items, shutter, source, path length, body identity or round name. In the first study the calling procedure collects and retains pairs from the receiver on isolated examples. Its boundaries and the instruction to reuse exactly the observed relation are gifts.

**Constructed before evaluation.** [The first preparation](evidence/stage.py) registers [earlier pairs of measured durations](evidence/records/calibration.csv). Both counters are made by the recipient. Test episodes are run once per outside setting, with separate uses of the common readings under the three retained relations. On receipt, ages stop and a pulse goes out. The recipient uses the time to its return. The disconnected comparison ends at the instant of emission. It does not test a policy for waiting indefinitely. References and the delayed property go to an operation which reads the immediate values and prepares zero, one or two expressions. This operation has no access to timing, calibration or the true source.

**Examiner.** [The examiner](evidence/examiner.py) reads the prepared results, applies the arithmetic prediction, evaluates the expressions and checks the interventions. The investigator identifies a false combination, supplies the alternative histories and says why they matter. No correction, label, question or reward returns to the recipient. This construction has no procedure for discovering why an attachment failed.

## Exact condition and first results

Let the gap be g and the true travel time d. The age of the other opening is d − g for an early source and d + g for a late source. For a measured pulse p let A be the set of first durations previously observed with p. A unique wrong use occurs **if and only if the other age is in A and d is absent**. If both are admitted, two references survive even when both words are identical. If the true pair is present, a wrong single use is impossible under the stated clock and access.

| Earlier pairs | Admitted ages | Right alone | Wrong alone | Both | Neither |
| --- | --- | --- | --- | --- | --- |
| Equal | p | 576 | 192 | 0 | 960 |
| Reversed | 10 − p | 576 | 192 | 0 | 960 |
| All nine | 4, 5 or 6 | 1,152 | 0 | 576 | 0 |

[Results](evidence/records/results.json) · [Separate reconstruction](evidence/independent.py) · [Its transcript](evidence/records/independent.txt)

Each round crosses 16 ordered item pairs, three gaps, two origins, three travel times, three pulse times and two body conditions. The three rounds give 5,184 uses. With no pulse return yet all rounds give 1,152 correct singles and 576 open. Under each of the two restrictive pairings, 128 wrong singles occur at gap one, 64 at gap two and zero at gap three. Of the 192 wrong singles, 96 yield the right word, 48 give the pair at the other opening alone and 48 a pair at neither. Of 576 open cases for all nine pairings, 288 yield two identical words. These are balanced alternatives, not estimates of natural frequency.

Switching presentation order has no effect. Each duration occurs three times on either side in every round. Separate totals do not distinguish the rounds. Changing the paired history can reverse a selection. Keeping the path and altering only its length reproduces the exchange to that length. Restoring the original length restores its corresponding use, which can itself be wrong under a different calibration. These are comparisons of copies of episodes. Ada does not undo her own history.

### Which stored values were used?

Changing an external second property at one opening changes the delivery exactly when it was the release. The separate [review calculation](evidence/independent.py) infers that source from the changes in the recorded streams, and the used operand from changes to expressions, before comparing the labels. It imports neither the receiver nor the examiner. It reuses the saved interventions, so is independent of the classification procedure but shares the generated evidence.

The original change of first properties in stage.py acted on a copy passed to composition. The comment there was too broad. We kept the original and recorded a [direct intervention plan](evidence/registration-plan.md) after review. [The additional procedure](evidence/registration.py) edits each original entry. Of 10,368 immediate edits, 3,840 affect expressions on new copies and none affect copies already taken. Exchanging the ages moves the single reference in 2,688 cases when freshly attached. Changing the delayed value affects every nonempty act when freshly attached, 3,264 cases. Old attachments have already copied that value. Restoration and both timing directions are checked in [the follow-up record](evidence/records/registration.json). A timing effect locates a dependence here. It cannot establish that a different implementation uses the same internal arrangement.

### Whole histories as a second calculation

[Additional prediction](evidence/group-prediction.md) · [Grouping procedure](evidence/trace_check.py) · [All groups](evidence/records/traces.json)

Group identical input streams and the outgoing pulse, holding calibration fixed. Count which real origins can occur among the members obeying the relation. These sets agree with every prepared use. Dropping the restriction gives 120 distinct prefixes and 360 completed streams, 72 of them with either possible origin. Each possible origin in each stream has four outside histories. Insisting on a single answer on all of them forces at least 288 mistakes. Requiring exact singles only on the equal-duration histories forces the 192 specified mistakes on their changed counterparts. With unrestricted suspension no positive lower bound on wrong singles follows. A new cue could change the groups.

## Two openings in the earlier examples

[Second plan](../../agenda/before-pairing.md) · [Construction](evidence/two_openings.py) · [Examples](evidence/pairs/starts.csv) · [Matched histories](evidence/pairs/witness.csv) · [Later acts](evidence/pairs/later.csv) · [Independent enumeration](evidence/check_pairs.py) · [Counts](evidence/pairs/results.json)

Now even the earlier examples are ambiguous. The new operation retains ages in common across earlier examples with the same return duration. The range of real journey times is withheld. The same path can change length between trips. The pulse always takes four. This comparison therefore does **not** exclude ignoring pulse time. It tests a separate operation on examples, all within one duration class.

Read rows 2 and 15 in the matched histories, counting the header as row 1. At receipt the two examples have ages {5,4} and {6,5}. The common age is 5. The first history has two journeys of length 5. The second has journeys of lengths 4 and 6. The whole accessible history agrees through the later use, including the pulse and silent ticks. In both the later use is L and the prepared word is eq(1,1). The release interventions show L in the constant history and E in the variable one. Correctness on **this** constant history suffices to force the error in the matched history. Even some constant histories leave more than one possible origin.

Insert a third example with a two-tick gap. For a trip of 4 or 6 neither age is 5, whatever the source. For a trip of 5 the true age is 5. The receiver then has no common age in the first circumstance and keeps 5 in the second. Identical fresh contacts in both histories still give identical uses. This variation cannot identify an old source retrospectively.

### Which earlier example mattered?

Keep the second example at index 2, with ages {6,5}. Keep the entire later test fixed, gap one and a six-tick trip from the first opening. Vary only the first example. An account using just the last example and the test cannot reproduce this contrast.

| Line in later.csv | First example | Its ages | Retained | Used |
| --- | --- | --- | --- | --- |
| 40 | 0 | 3, 4 | None | Neither |
| 688 | 2 | 5, 6 | 5, 6 | Both |
| 1012 | 3 | 4, 5 | 5 | Second |
| 1660 | 5 | 6, 7 | 6 | First |

Of 324 ordered pairs of earlier examples, 90 of 108 constant pairs isolate the real duration. The other 18 each retain two. Among 216 variable pairs, 60 give a single duration that occurred, 22 give a single duration that did not, six retain two and 128 none. Of the 22, six are within 4 through 6. In 5,832 later uses the examiner records 1,116 right singles, 420 wrong singles, 36 open and 4,260 empty. The breakdown of later counts is a result, distinct from the advance counts for earlier pairs.

A separate check by hand starts from the frequencies of each age from 1 through 9 in the 18 examples. They are 1, 2, 3, 8, 8, 8, 3, 2, 1. For a common age across two examples sum their squares to get 220 shared ages. Twelve whole sets occur once and three occur twice, giving 24 pairs sharing both. Thus 220 − 48 = 172 share just one, and 324 − 172 − 24 = 128 share none. Across three examples, summing cubes gives 1,608 uses, with 36 doubles. A true test age survives in 3 × 6 × 8² = 1,152 triples. Subtract the doubles for 1,116 right singles, leaving 420 wrong singles.

### A shortcut found in review

In the original 5,832 tests, the later items were fixed at 01 and 10. A reader given an association between value and position could assign a 1 to the first and a 0 to the second perfectly. The two matched histories already varied the concealed properties. We retained the restricted test and added a [control plan](evidence/item-plan.md), [all item combinations](evidence/item_cross.py) and [their check](evidence/check_items.py). Every beginning now has a [digest](evidence/pairs/items.csv) covering 288 later uses. In [93,312 uses](evidence/pairs/items.json) the shortcut fails 46,656 times. The attachments are unchanged. The 6,720 wrong singles include 3,360 with exactly the right word. This grid contains the original restricted tests. Do not count them again as independent data.

## Order of work and replay

The local commits below preserve what was written when. The commit order is an audit trail, not an independently witnessed registration. Additional checks are identified separately. The first preparations and later comparisons are separate operations.

| Order | Prediction | Prepared | Compared |
| --- | --- | --- | --- |
| First test | e836a4d | fe08207 and [digests](evidence/records/prepared.sha256) | 615ce6a |
| Whole histories | a5015a3, after preparation | Uses the same records | 615ce6a |
| Original entries | a742bfc, after review | Direct intervention | c017813 |
| Two ambiguous examples | 5363fec | a60d006 and [digests](evidence/pairs/prepared.sha256) | a447d35 |
| Crossing the later items | 67e50c6, after review | 5a8b280 | e635b7a |

From the repository root with Python 3.11 or later, leave assertions enabled.

```sh
python3 -ISB tools/check.py
python3 -ISB tools/replay.py -v late-reading
python3 -ISB tools/late_example.py
```

[Replay](../../tools/replay.py) makes a temporary copy, regenerates every deposited record or checks its bytes, and runs the comparisons. The Python studies need no browser, network or GPU. [Page check](../../tools/late_example.py) also verifies the data in the offline comparison. The [PDF builder](../../tools/make_late_reading.py) uses ReportLab and Noto. [Checksums](SHA256SUMS) cover this guide and the evidence. No previous result was used as an input row. The historical comparisons and their limits are linked in the initial plan.
