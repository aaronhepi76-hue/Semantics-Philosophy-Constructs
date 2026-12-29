# Check a claim about a receiver

[Offline reader](Read.html) · [Plain text](Read.txt) · [What has to stay together?](Pairings.md) · [What the tests changed](Findings.md) · [Plan and limits](Plan.md) · [38 statements](claims.json) · [Code](kernel.py) · [Tests](test_verifier.py)

Use this when the record is right but a sentence about it might be wrong. Pick a receiver, a point in its activity and one statement that every case would have to satisfy. The programme either shows an objection, reports missing evidence for receipt, or says the statement holds on these rows.

## Start here

In the directory containing `verifier`, use Python 3.11 or later. All ordinary checks use only the standard library, offline. No installation or modification of the earlier machines is required.

```sh
python3 -ISB verifier/check.py motor-bind
python3 -ISB verifier/check.py register-bind
python3 -ISB verifier/check.py one-age
python3 -ISB verifier/check.py --list
python3 -ISB verifier/check.py
python3 -ISB verifier/test_verifier.py
```

The motor consumed no message during setup. The register beside it consumed a binding. The first command should therefore return a counterexample and status 1. The second should report receipt and status 0. The third gives a conflict requiring three histories.

The last two commands run the survey and then the tests. The survey includes deliberately false statements. Expected answers occur in the tests. They never select the evidence used by the checker.

## Use it on the next claim

**Start with a sentence.** For instance, “In these four histories the digit and sent reference tell us which history occurred.” Run this against the existing four cases.

```sh
python3 -ISB verifier/check.py --on four --claim '{"op":"possible","from":["digit","sent"],"want":"history"}'
```

It returns `two_returns` and `selection`. Each shows digit 2 and sent reference 7. Now allow the earlier calculation as well.

```sh
python3 -ISB verifier/check.py four-histories --minimal
python3 -ISB verifier/check.py four-mismatch --minimal
```

For identification on this list all three fields are needed. For detecting a change on the last transmission, the sent reference alone suffices on these same cases. The offer of three readable fields is the investigator's. No installed recipient is credited with them.

**Keep an editable case.** The export contains exactly the record and the claim. `--on` uses the named study's freshly translated evidence. The second column of `--list` gives the study name. Inspect the export for available fields.

```sh
python3 -ISB verifier/check.py --export one-age > trial.json
python3 -ISB verifier/check.py --file trial.json
python3 -ISB verifier/check.py --file verifier/examples/smaller.json --minimal
python3 -ISB verifier/check.py --file verifier/examples/unrecorded.json
```

Use an unused name for the exported file. Once a file has been exported it is user-supplied evidence. Editing away an awkward case can change the result. The tool cannot establish the completeness or truth of a supplied file.

**Make a new record.** Start from [three jointly incompatible cases](examples/three.json), [two supplied readings](examples/smaller.json) or [a missing arrival record](examples/unrecorded.json). This is a minimal example.

```json
{
  "record": {
    "recipient": "register",
    "cut": "before release",
    "scope": "two constructed cases",
    "rows": [
      {"id":"A","source":"first example","view":{"mark":1},"answers":{"entry":[4]}},
      {"id":"B","source":"second example","view":{"mark":1},"answers":{"entry":[7]}}
    ]
  },
  "claim":{"op":"possible","from":["mark"],"want":"entry"}
}
```

One mark cannot distinguish 4 from 7. Give the second case a different mark and this particular conflict disappears. That change says nothing about whether the register ever made the proposed comparison.

## Precisely what is checked

| Claim | Test | What a failure gives |
| --- | --- | --- |
| `{"op":"received","ports":["P","Y"]}` | In **each** covered row at least one message was consumed at each named inlet. | The actual list and which named inlets are absent. No requirement about order, count or payload value. |
| `{"op":"quiet"}` | The recipient consumed no input in the covered interval. | An actual arrival. A recipient can still change or emit while quiet in this sense. |
| `{"op":"matches","field":"entry","want":"physical"}` | The named value belongs to the row's acceptable answer set. | A specific disagreement. |
| `{"op":"possible","from":["mark"],"want":"entry"}` | One fixed table of the chosen fields could give an acceptable answer on every row. | A set of rows with identical fields and no common answer. |
| `{"op":"separate","by":["display"],"left":"signs","right":"visits"}` | Freely combining the two columns within each named group adds no pair. | A missing pair and two original rows from the group supplying its two sides. |

Each row has a distinct string `id`, a `source` naming the evidence, a `view` of the stated recipient and `answers` supplied by the investigator. Use the same view and answer fields throughout. Either object can be empty for a purely factual arrival claim. An answer field holds a nonempty list of distinct acceptable values. For an exact answer that is itself a list, use a list containing that list, such as `[[0,1]]`. Only named fields of the view enter possible-answer and separation tests. A row's optional `context` is examiner material. No row identifier, source, answer, context or later record is automatically available as input.

An optional `arrivals` is the **complete** list of consumed messages over the stated interval, written as inlet and value pairs. `[["Y",0]]` records a zero. `[]` asserts confirmed absence. Omit the field if coverage is missing. A known counterexample defeats a universal receipt claim even with other rows missing. Without one, missing coverage leaves the claim undetermined. Partial logs must be marked missing or restricted to a covered interval.

Use UTF-8 JSON. Values may be strings, integers, booleans, lists and objects. Zero, false and the string “0” are distinct. List order matters, object key order does not. Use explicit labels for observed absence. The checker rejects nulls in rows, fractional numbers, duplicate JSON keys, duplicate row identifiers, empty data, unavailable fields, inconsistent columns and malformed claims. A contradictory earlier study can be represented by an explicit answer such as `"contradiction"`. An empty list of acceptable answers is outside this format.

- In `possible`, `from` can be empty to try a single constant. `shared_views` counts distinct views occurring more than once. If every view is unique any assignment with a nonempty answer set can pass. `constant_possible` records whether all cases already have a common answer.
- The checker intersects *all* acceptable sets in each group. The decision is exact. It tries conflicts in increasing size with a budget of 50,000 subsets after merging duplicate sets within each group. If that search ends early, a real conflict is returned with `smallest` false. No claim of minimum size is then made.
- `--minimal` tries all necessary fixed subsets of up to ten offered fields. It returns every sufficient subset for which no proper subset suffices. `[]` means none works. `[[]]` means a constant suffices. This concerns the fixed fields offered. There may be other encodings or procedures that inspect fields conditionally.
- `--marks` applies when there is exactly one acceptable answer per row of a `possible` check. An informed recorder could retain a supplementary mark before information is lost. The tool gives the least number of distinct values required in the worst case, a widest group, an assignment for that group and the number of rows reconstructed. The count assumes an unrestricted shared lookup. Try `python3 -ISB verifier/check.py two-lists --marks`. [Proof and limitations](Pairings.md#why-four-different-marks-are-enough-and-sometimes-necessary)
- In `separate`, an empty `by` pools all rows. Duplicate occurrences of the same pair in a group count once. A pair absent from the file might occur in an unexamined world. Physical impossibility needs a separate account of coverage.

Add `--json` for full results by name or use `--file -` to read standard input. A single claim exits 0 if it holds on the rows, 1 on a counterexample and 2 on missing coverage without a counterexample, invalid data or an input error. Inspect `finding` or the error message to distinguish them. The default survey completes with 0 even with counterexamples. Use `--strict` to apply the single-claim status rules to it. The programme prints results and never runs commands from a claim.

## Where the records come from

[The translations](records.py) select cases from the [twelve named inputs](sources.json) relative to the directory containing this folder. Their SHA-256 values identify this edition. Each check reads the files it uses afresh. A missing or changed file stops the relevant check. The source list and translations must themselves be reviewed. A matching digest cannot establish the meaning or completeness of the record.

| Study names for `--on` | Source and limit |
| --- | --- |
| `motor`, `register`, `releases` | Two [observed installations](evidence/installation.json) and the later movements. Both assembly packets are fixed. The setup observer is external. |
| `transfers`, `definite`, `four` | 22 seven-position records and the five-position hold `less_context`, then just definite references, or just four stipulated histories. “Held” denotes absence of a reference in these packets. |
| `sender`, `receiver`, `ends` | Three earlier two-position interventions. The examiner knows which departure goes with which arrival. |
| `differing`, `initial` | [Reconstruction](read_batches.py) of all thirteen orders of the three reports for each of two requested answers. The study's own association of a consumed name with a completed file is used. |
| `messages`, `jobs` | The 56 compressed sampling cases and 32 timing cases. No timing label is added to a binary input. |
| `intervals` | Four records with a fixed earlier strip, both ages in the range 5 through 7 and later U fixed outside the view. |
| `last`, `lights` | The last input alone or the complete four-display motion file. Each row is an allowed joint report. |
| `relations` | One row per entire four-display input. The `joint` target is the complete set of reports treated as one exact answer. `lower` and `upper` keep local pairings at the two final places. `selected` keeps those at the first place where visits vary when both properties vary. |

Two commands check the extraction by other means. The [installation observer](capture_rail.py) uses a fresh CPython process and runs the two fixed study modules after checking their bytes. The tests compare its output to the saved file exactly. The [walk reconstruction](reference_motion.py) builds journeys and reports independently, then compares every group with the motion file.

```sh
python3 -ISB verifier/capture_rail.py
python3 -ISB verifier/reference_motion.py
```

The tests also try all 2,401 four-case assignments of nonempty acceptable sets from three answers, all 511 nonempty pair tables on three values per side, changes to either side of the rail comparison, damaged inputs and new examples. These tests concern the tool. The study replays have their own commands in the research edition.

The [two-list comparison](Two-lists.md) asks whether *any* rule could reconstruct the complete reports. Use `python3 -ISB verifier/recovery.py` to repeat the sixteen frame comparisons, check the proposed local association and compare with [independent counts from walks](walk_relations.py). See the [working example](Pairings.md) and the [saved result](evidence/recovery.json).

## Optional comparison with the original formal verifier

The [F1 adapter](f1.py) checks the special case of separating two lists within one input. It uses identity edits, a fixed boundary and a map forgetting the row number. One original component relates row to signs and the other relates row to visits. The proposed separate components each retain only a common group key and their own list. Combining under that key must still give a pair that shares a row in the original.

We ran the original implementation from [Computational-Semantics at 1fe1c14](https://github.com/aaronhepi76-hue/Computational-Semantics/tree/1fe1c1452b334591dbfba8f62c6268b98324b0fc). With that trusted source and its dependencies available, repeat with the following command.

```sh
python3 -IB verifier/f1.py /path/to/Computational-Semantics/src
```

The comparison here used Python 3.12.14, z3-solver 5.5.0.0, pydantic 2.13.4 and jsonschema 4.26.0. It exercised this path only. An original environment with other versions may return a different valid missing pair. Check membership and the decision before comparing files byte for byte. The external source and packages are separate. The default [test suite](test_verifier.py) checks the [saved decisions and witnesses](evidence/f1.json) against the tables and displays without running that external code.

## When to put it aside

Use the tool to challenge a precise reading of a finite record. It cannot read an essay, establish the truth of a supplied identification, turn an examiner's field into a participant's capacity, certify causation, infer understanding, or decide which theory is worth pursuing. Keep a missing comparison visible. If the claim depends on an unrecorded process, find a direct record of it or a discriminating intervention.
