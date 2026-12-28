# What survived the enquiry?

*Fifteen studies · 27 December 2026 · Public edition 28 December 2026* · [All studies](../README.md) · [Guide to the records](evidence/How-to-check.txt)

When can getting an answer prevent a reader from noticing a conflict? Three contacts finish their reports. The reader has asked for all three. What changes if they reach it in different batches?

## One set of reports, three outcomes

On a strip marked **0 1 1**, the positions are called P, M and Y. The apparatus compares P with M first. They differ, so it stops. A contact records which steps used its position. The investigator delays the pulse from P by one step. The completed reports are now P = 010, M = 100 and Y = 000.

The designer gave the reader the possible orders and a rule for stopping when all remaining cases give the same answer. In this version the list excludes a delay. The reader makes its request before the reports arrive. Its task is to identify the pair that differed.

| Reports offered, in order | What the reader used | Result | Record index |
| --- | --- | --- | --- |
| Y, then M, then P | Y alone | PM, correct | 12 |
| P, then M, then Y | P and M | PY, wrong | 7 |
| All three at once | All three | No listed case fits | 0 |

Read the [plan](evidence/Before-settling.txt), [procedure](evidence/settling.py) and [record](evidence/settling.json). In the record open `experiments[30].cases[1].ways` and use the zero-based indices above. Compare `offered`, `used` and `end.pending`. The complete offer belongs to the investigator. The reader can finish with reports still pending.

The investigator can expose the missing possibility of delay. The reader's contradiction alone cannot say which assumption failed. The [follow-up plan](evidence/Before-the-question.txt) and [calculations](evidence/completion.json) also change the question that determines when the reader stops.

## Did the two readings belong to one trial?

In the [last comparison](evidence/Before-one-or-two.txt), the initial reports are all 100. Use [together.json](evidence/together.json), under `tests`. With 001 on the strip and the first unordered pair held fixed, check whether P and M were active at step two. On one trial two quiet reports leave only PY as the earlier pair. On separate trials that conclusion survives if the same member leads both times. If the leader can change, PM is possible too.

Compare entries 7 and 10. Both allow a change of leader between trials. Only entry 7 takes the two readings together. In entry 10 the reader makes no request. The possibilities under `by_response` are the investigator's calculation. The [later count check](evidence/check_count.py) shows why three distinguishable responses suffice and are necessary for the two uses it specifies.

## Scope and sources

These studies include different clerks, comparison procedures and readers. A connection in one does not give another access to it. The [guide](evidence/How-to-check.txt) locates all fifteen plans and records. The [timing study](../comparison-order/README.md) is the same comparison as record 9 here. Its plan, procedure and result are identical in both locations.

* [Earlier files](evidence/earlier/selected.py) lists the original paths and SHA-256 digests of the three files from *Ada small replay* and the sensor from *Did another reading arrive?* The verifier and the two procedures that used archives now check the selected files directly. The [earlier enquiry](evidence/earlier/past.json) retains its original digest check.
* The [filing inventory](evidence/earlier/filing/source.json) identifies the modules and four source rows used here. The verifier checks both the compressed file and the individual rows.
* The [attempts plan](evidence/Before-either-reply.txt) and [symbols plan](evidence/Before-the-symbols.txt) omit personal references. Their procedures and saved records use the public plan digests. The experimental values are unchanged. The guide now points to local evidence.

## Repeat the checks

From the repository root, with Python 3.11 or later and assertions enabled, run

```sh
python3 -ISB tools/replay.py -v enquiry-history
```

For a standalone copy, run these commands from [evidence](evidence/).

```sh
python3 -ISB verify.py --replay
python3 -ISB check_count.py
```

The first command checks the sources and selected consequences, then compares regenerated output with each saved record byte for byte. For the shorter check omit `--replay`. The second command reads the saved possibilities for PM and PY. These checks require only the standard library. [Study checksums](SHA256SUMS)
