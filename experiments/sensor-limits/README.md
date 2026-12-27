# What can the two contacts distinguish?

*Reconstruction* · [All studies](../README.md) · [Report, chapter 2](../../reports/sensing-observing-perceiving/02-sensing.md)

A lamp adds two units to the ambient light. One contact receives the total and another receives the background. The reader compares them under changes to polarity, scale, offset, sensitivity and timing.

**Supplied.** I specified finite versions of two earlier written accounts after reading their conclusions. A unit added on the first channel is one particular interpretation of the drift.

**Recorded.** The check groups records by identical evidence. Across the four stated conditions the magnitude of the difference takes 0 or 1 when the lamp is off and 2, 3 or 4 when on. The same threshold works in all 144 two-time histories.

**What follows.** This is an existence argument for a fixed reader under those conditions. It gives no evidence that Ada discovered a rule or that the original procedures were identical. With two extra units possible at the first contact, even a pair of readings can be ambiguous.

## Examine a case

[Assumptions](evidence/Plan.md) · [Finite calculation](evidence/check.py) · [Tables by question](evidence/Results.json)

Read the lamp, regimes, brightness and movement sections separately. The counts measure the cases left distinguishable. More cases in a column is no goal for the recipient. See also the [audit of the nine proposals](../../reports/nine-preconditions.md).

## Repeat this check

From the repository root with Python 3.11 or later, use the following command.

```sh
python3 -ISB tools/replay.py sensor-limits
```

[All study files](evidence/) · [Checksums](SHA256SUMS) · [How replay works](../../tools/README.md)
