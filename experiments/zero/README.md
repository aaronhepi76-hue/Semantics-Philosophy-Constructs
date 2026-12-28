# Which zero mattered?

[All studies](../README.md) · [Opening comparison](evidence/Question-before-the-check.txt) · [Recovery plan](evidence/Recovering-questions.txt) · [Reply plan](evidence/Before-comparing-replies.txt)

In case 640 two requests on the third piece both return zero. The worker forecast one on each. Which zero first changed its forecast about the hidden setting?

- The designer gave the worker a way to request and file replies, a rule for forecasts and one pending request at a time. The examiner has access to completed histories and unused possible replies.
- The worker asked for its readings successively. Compare [the six orders](evidence/replies.json) still possible after recovering the set of questions. In four the first change is at R, in two at Q. All six agree at every ordinary end of a piece.
- [The reconstruction](evidence/reconstruction.json) belongs to the investigator. Having the completed table and even the set of questions need not identify the earlier use. Neither the alternative orders nor the investigator's diagnosis were provided to the worker.

The [other intervention](evidence/checks.json) removes the grounds of a forecast once, leaving the request in place. [Alternative histories](evidence/history.json) change which setting was withheld. Distinguish these changes before comparing this result with [the later contact study](../reading-count/README.md).

## Two ways to check

Run `python3 -ISB tools/replay.py zero` from the repository root. It imports the four original analyses on a [selection of five exact inputs](evidence/selected/SHA256SUMS) from *Ada-small-replay*. The [new entry point](evidence/selected_inputs.py) checks the selected bytes. The archive field in each saved record identifies the original source.

A holder of the complete original archive can instead place it as `Ada-small-replay.zip` beside [verify.py](evidence/verify.py) in a separate copy and run `python3 -ISB verify.py`. This also checks the identity of the entire archive and original HTML. Both routes reproduced the same four records. The original archive is outside this edition.
