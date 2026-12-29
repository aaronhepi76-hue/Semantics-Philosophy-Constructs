# When can the lamps differ while both comparisons stay silent?

28 December 2026 · A check of the recorded cases after the study

[Two histories](README.md) · [Try the readings](Read.html) · [Times](../../experiments/one-path/evidence/starts.csv) · [Results](../../experiments/one-path/evidence/lamp.csv) · [Short calculation](../../tools/read_times.py)

**Four must occur in both new pairs. Five must be absent from the first.** In the supplied construction these two conditions are necessary and sufficient for the two histories in the study, with the ordinary lamp rule.

## Why

Each age is the time from an opening to the arrival of a delayed reading. A report includes an age if it occurs in each of the last three pairs. The original comparison needs five. The extra activity marks every reported age. Its lamp lights when two successive frames contain a mark at the same tick.

The last two earlier pairs in the first history are **6 and 4**, then **5 and 4**. Only four is common. In the second they are **6 and 5**, then **5 and 4**. Only five is common.

1. After the first addition, the first history can mark only four. The second can mark only five. To keep both original comparisons silent, the first addition must omit five. The second history then has no mark.
2. After the second addition, the only old pair still present in either history is **5 and 4**. Both will mark exactly those of four and five that occur in both additions. Five has already been excluded. Both original comparisons stay silent.
3. Only the first lamp can now light. It lights precisely when four occurred in both additions. The second addition can include five because the first already excluded it.

For example, add **6 and 4**, then **5 and 4**. The first stored row contains four. The second stored row is empty. The new rows both contain four. Exchanging the stored rows exchanges the lit lamp. If a row was never received, the operation lacks an input. An empty row is a received input.

## How many cases have these properties?

The fifteen allowed pairs include six containing four. One of those also contains five. That leaves five possible first additions and six possible second additions, giving **30** distinct combinations. Different physical schedules can produce the same pair of ages. These counts describe cases, with no assumed probabilities.

| Ordinary lamp result | All 225 combinations | Of these, both old comparisons silent on both occasions |
| --- | ---: | ---: |
| First alone | 35 | 30 |
| Second alone | 35 | 0 |
| Both | 1 | 0 |
| Neither | 154 | 105 |

Without the silence condition the first lamp lights when four occurs twice and the second when five occurs twice. Each has six times six ways to light. They light together only for two repetitions of the pair **5 and 4**. For silence there are nine admissible first additions without five and fifteen second additions. Of these 135 combinations, 30 light the first alone and the other 105 light neither.

This calculation was made after seeing the data. Run `python3 -ISB tools/read_times.py` from the repository root. It reads event times, checks the two earlier histories, and compares the resulting marks, interventions and lamp states with the records for 324 schedule pairs and the data in the interactive page. It imports no study programs.

The result depends on the particular earlier pairs and the comparison we supplied. An observer receiving only the old answers could never reproduce the two different lamp states from those answers alone with the same starting condition and deterministic rules. A different report of the relevant distinction could suffice. Nothing here singles out a unique way of conveying it.
