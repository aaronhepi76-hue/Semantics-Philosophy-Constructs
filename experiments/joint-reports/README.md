# Can every pair agree while the whole differs?

*Counting argument* · [All studies](../README.md) · [Report, chapter 4](../../reports/sensing-observing-perceiving/04-together.md)

Each report gives exact counts of a pair of qualities. The figures have no shared names or order. Is the full collection of figures determined?

**Supplied.** The calculation allows copies, two values of each of three qualities, known size, and all combinations. A separate check changes which matches are supplied.

**Recorded.** The 330 displays of four figures produce 329 combinations of pair reports. Compare 000, 011, 101, 110 with 001, 010, 100, 111. Each pair of positions shows every two-bit combination once on each side.

**What follows.** The missing joint occurrence can matter even when every pair count is exact. The bound concerns complete descriptions with multiplicities. It says nothing about the identity of two interchangeable copies.

## Examine a case

[Counting plan](evidence/Before-counting.txt) · [Counts](evidence/results.json) · [Second calculation](evidence/crosscheck.py) · [Matching plan](evidence/Before-matching.txt) · [Matching cases](evidence/matching.json)

The [general proof](../../papers/what-must-survive.md#when-pair-counts-fail) gives the first possible ambiguity for any fixed family of exact count reports. A common position or a constraint on which figures are possible can change the answer.

## Repeat this check

From the repository root with Python 3.11 or later, use the following command.

```sh
python3 -ISB tools/replay.py joint-reports
```

[All study files](evidence/) · [Checksums](SHA256SUMS) · [How replay works](../../tools/README.md)
