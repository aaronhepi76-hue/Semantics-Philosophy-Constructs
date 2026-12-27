# How long did this pitch last?

*Recorder and changed contacts* · [All studies](../README.md) · [Report, chapter 5](../../reports/sensing-observing-perceiving/05-individuals.md)

A common recorded row contains several durations. Do those durations belong to one sound?

**Supplied.** Four pitches affect four contacts and selected combinations affect additional contacts. The examiner chooses the arrangements and interprets voltage as pitch.

**Recorded.** In the two arrangements the lower inner pitch lasts one step in each. The extra contact lasts three steps in one and two in the other. Altering that duration changes its entry. Swapping the already written rows leaves the next entry unchanged.

**What follows.** The recorder groups changes on one call. The examiner could mistakenly attribute another contact’s duration to this pitch. Nothing in the shared row alone establishes that attribution.

## Examine a case

[First plan](evidence/Before-the-recorder-check.txt) · [Recorded contacts](evidence/recorder.json) · [Changed durations](evidence/durations.json) · [Guide](evidence/Read-me.txt)

In the near arrangement an extra contact follows neighbouring pitches. In the crossed arrangement the combination changes. Use the lower inner ending as the common occasion. The earlier page numbers in the guide refer to the original study.

## Repeat this check

From the repository root with Python 3.11 or later, use the following command.

```sh
python3 -ISB tools/replay.py durations
```

[All study files](evidence/) · [Checksums](SHA256SUMS) · [How replay works](../../tools/README.md)
