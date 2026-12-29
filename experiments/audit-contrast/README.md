# Could the simpler rule work?

[Conclusion](../../reports/audit-potential/README.md) · [Worked checks](../../reports/audit-potential/results.md) · [Plan](../../agenda/audit-trial.md) · [Checksums](SHA256SUMS)

Four original fictions for the comparison. Read [Ties](evidence/studies/ties.md), [Poems](evidence/studies/poems.md), [Tiles](evidence/studies/tiles.md) and [Boat](evidence/studies/boat.md). The [addition](evidence/addition.md) was tried only in a study copy. The [edition builder](evidence/editions.py) compares frozen copies of the [entry](evidence/original/entry.txt) and [checks](evidence/original/checks.txt) with the trial text. It activates neither version.

Run `python3 -ISB tools/replay.py audit-contrast` at the repository root with Python 3.11 or later. It uses disposable copies. To inspect the arithmetic alone run `python3 -ISB verify.py` in the evidence directory and compare to [verify.json](evidence/verify.json). The [checks](evidence/verify.py) read the study tables, enumerate finite cases and compute predictions under stated assumptions. They cannot reproduce an independent review or establish how a reader reasoned. No reviewer records are included.
