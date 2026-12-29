# Optional local comparison records

**Historical guidance only.** Never use these earlier record procedures with subagents. The current audit rule prohibits recording a subagent trace. See the [current procedure](../../../../workflow/AUDIT.md).


Paper is enough. Before a new check keep the two versions, purpose, forecast, assumptions, consequences predicted elsewhere and any prior exposure together. Set them aside. Record one row per actual reader with the exact request and material seen, prior exposure, response and reason. Preserve blanks, mismatches and dissent. Compare reasons as well as choices. Never fill missing rows yourself.

## Preparing sheets

[readings.py](../scripts/readings.py) is an optional offline tool for two versions of a short text. It requires Python 3.10 or newer and the standard library. It creates files only when you run it. It sends nothing. Use a private, trusted working folder and a single coordinator. Use a separate folder for each comparison.

Run the following from the skill directory. Copy [example.json](../scripts/example.json) to your own plan first, or use the example for practice. Supply the exact piece, a unique span, its replacement (empty for a cut), the claim, prediction and prior exposure. For connected edits use the whole piece as the span and the second version as the replacement. The script checks occurrence and file consistency. It cannot judge fairness.

    python3 -ISB scripts/readings.py prepare scripts/example.json trial 3

For an unprompted reading add `--single` to that command. Each reader then gets just one version. Otherwise a reader sees both. Order or version is mixed across slots with at most one extra of either. In the private key, an order value of true puts the changed version first. Use plain slot IDs with no hints. Reserve separate readers across related sheets.

Preserve the printed key digest outside the run before dispatch. Share **only** the relevant sheet from `trial/sheets` together with neutral instructions. Never send the folder, plan or key. The generated sheets have no assignment names or origin labels. They cannot conceal clues left in the work or enforce separation. A reader may recognise a version. Keep a copy of the actual materials delivered, including accompanying instructions.

## Recording what came back

Here R001 is the sheet slot. Use an anonymous, distinct handle for the real reader instance. Do not create additional readers by giving the same instance several names. Supply the actual UTF-8 reply. Save the sheet the reader returned or a copy of the exact sheet sent as a separate file. To compare that copy with the assigned sheet, pass it with `--copy`.

    python3 -ISB scripts/readings.py receive trial R001 instance-a withheld answer.txt --copy received.txt
    python3 -ISB scripts/readings.py report trial

* `withheld` means the sender withheld the key, identity of the original and preferred interpretation. It is a report about procedure. If relevant exposure occurred, use `known`. Where in doubt use `uncertain`.
* A matching copy checks only those bytes. A differing or absent copy is flagged. Preserve mismatches outside the tool as well. Do not map a reader's A or B to a version on the strength of an assignment alone. Inspect what reached them, including other instructions. An unanswered slot stays pending.
* One receipt preserves the verbatim reply, reported exposure, status of the optional copy and digests of the assigned sheet, reply and key. The script refuses a second receipt for that slot or reuse of an identical instance handle in the run. Keep corrections and follow-ups separately. Preserve printed digests independently and compare them when reopening a run. Local files alone do not establish chronology, authenticity, independence or use.
* The report is an inventory. Read every reply. A practice disagreement can expose a fault in the practice key. It cannot remove other readers' reports. If the predicted choice occurred for a different reason, record the missed reason. A lack of noticed damage cannot show that no dependency exists.

To check the helper with synthetic records in a temporary folder run `python3 -ISB scripts/test_readings.py`. These checks involve no real respondents.
