# Did another reading arrive?

*Detector and recorder* · [All studies](../README.md) · [Report, chapter 3](../../reports/sensing-observing-perceiving/03-occasions.md)

A detector remembers whether there was a high since it was cleared. A recorder receives readings. What difference does a second read make if the value remains the same?

**Supplied.** The twelve updates fall in three blocks of four. Seven arrangements change what happens at the middle read. F, A and B record whether each block contains any high.

**Recorded.** Across 4,096 input histories per arrangement a missed request, a blocked read, a lost delivery, a copy, a fresh read, erasure and substitution can leave overlapping evidence. The 56 short rows show the eight patterns under all seven arrangements.

**What follows.** A zero is a delivered value. A blank in the sample or delivery field means absence there. A new receipt need not produce a new row, and a new row need not establish an independent exposure.

## Examine a case

[Plan](evidence/Before-the-checks.txt) · [56 representative cases](evidence/messages.csv) · [Renewal](evidence/renewal.json) · [Repeated use](evidence/again.json) · [Guide](evidence/How-to-check.txt)

Compare Fresh and Substitute first with F, A, B all zero and then with only A high. Inspect the difference between the sampled value and the delivered one before interpreting the final state.

## Repeat this check

From the repository root with Python 3.11 or later, use the following command.

```sh
python3 -ISB tools/replay.py occasions
```

[All study files](evidence/) · [Checksums](SHA256SUMS) · [How replay works](../../tools/README.md)
