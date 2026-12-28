# Which distinction reached the next operation?

[Source guide](../README.md#bridge-and-roles) · [Bridge review](bridge/Review.txt) · [Shutter protocol](late/Protocol.txt) · [Later study](../../experiments/late-evidence/README.md) · [Checksums](SHA256SUMS)

These two records date from 26 December 2026. In the bridge review, a tracker lost its path. Which operation first made that loss inevitable? In the shutter protocol, an examiner could settle which lamp reading was informative. What did the recipient itself do?

## The bridge and its audit

[What did Ada actually distinguish?](bridge/Review.txt) reconsiders Study 7 in light of Study 8. [Checks](bridge/Checks.txt) gives the conditions for the eight comparisons. [Criteria](bridge/Criteria.txt) examines the proposed tests, grades and gates. The investigator made these checks after reading the studies.

In B09 two readings of place 3 were missing. All the wall readings arrived. The named fault in the local reader (E1) left its reports unchanged. The published comparison instead replaced two possible views with one after the reports had been combined (E2). The tracker (E3) then lost the moving path. Compare the numbers of paths at the five steps in the [saved report](bridge/records/replay.json).

| Condition | Paths retained | Where to look in the report |
| --- | --- | --- |
| Published scene, E1 fault switched on | 1 1 1 2 1 | `KT1_and_KT2_cover → B09 → published → moving_with_actual_E1_fault` |
| Published scene, E2 result replaced | 1 1 1 1 0 | Same entry, `moving_with_E2_substitution` |
| Rising background, missing wall reading, ordinary rule | 1 1 1 2 1 | `changed_wall_cases → rising → missing_wall_ordinary → e3_counts` |
| Same changed scene, stale wall reading | 1 1 1 2 0 | Same group, `missing_wall_stale → e3_counts` |

In the last row the stale reading caused neighbouring readers to disagree. See the final `e1` reports and the empty final `e2_views` in that entry. Restoring the wall reading, the ordinary rule or the original background separately removed the failure. The final zero alone cannot distinguish the two causes.

For the cover and direction tests see section B of Checks and `B08_opposite_directions`. The tracker retained a direction, but the log contains no separate forecast issued before the final input. Sections C to G refer to `KT1_and_KT3_to_KT7`. Look under `further_comparisons` for `raw_pairs`, `two_offsets` and `use_of_agreement`. The full crossing comparison in section D is under `B10_two_objects`. With the stated restrictions, three readings distinguished 807 histories. The tracker returned the exact paths in 578, other paths in 43 and an indexing error in 186.

Section 4 of the review proposes moving from slips to overlapping lamp patterns. The review did not run this comparison. The [later proposal](../../agenda/receipt.md#where-did-the-comparison-come-from) uses a related earlier activity and a different shutter problem.

### Finding the cited editions

The original study numbers identify seven outside archives. Their exact SHA-256 values are in [the replay script](bridge/repeat.py). The archives and manuscript extracts are outside this edition.

| Study | Required filename | Builder or written audit |
| --- | --- | --- |
| 1 | `Fable-Joints-Sensing-Observing-Perceiving.zip` | `study_joints.py` |
| 2 | `Fable-Fixed-Priors-and-Comparison.zip` | `study_interface.py` |
| 3 | `Fable-Preconditions-of-Perceiving.zip` | `study_knockout.py` |
| 4 | `Fable-Formal-Proof-of-Preconditions.zip` | `prove_preconditions.py` |
| 5 | `Fable-Refined-SO-Preconditions.zip` | `prove_refinements.py` |
| 7 | `Fable-Chained-Middle-Bridge-E1-E3.zip` | `build_bridge.py` |
| 8 | `Fable-Audit-and-Acceptance-Criteria.zip` | `Audit-and-acceptance-criteria.md` |

- Checks uses Study 7 builder line numbers by default. Its report is `Chained-middle-bridge-E1-E3.md`. References to `BEFORE.md` and `verify_bridge.py` concern Study 7 unless Study 5 is named. Criteria uses Study 8 line numbers by default.
- The [manuscript guide](../README.md#computational-semantics) identifies `Computational-Semantics.md` and `revisionTF.md`. The latter is the first Fable text called “canonical” in the historical notes. Both ranges in Criteria 6C, 287–329 and 494–520, refer to it.
- Criteria 6B used `Roles-experiments/bridge/README.md`, SHA-256 `70b7316c28237f3e4bc83f7f7358eb56bf0e0ea7c84664bfe29327375ab0777a`. Compare the [weighing argument](../observation-archive/records/weighing/implication/proof.md.txt) on sharing a message.

## The earlier shutter question

[Original brief](late/START-HERE.txt) · [Background](late/Sources.txt) · [Protocol](late/Protocol.txt) · [Record form](late/Record-template.txt) · [26 deliveries](late/deliveries.jsonl)

The question follows [case 640](../../experiments/zero/README.md) and [What did Ada observe?](../observation-archive/papers/What-did-Ada-observe.pdf). Two dark readings precede a delayed pair of shutter reports. The contacts report the two earlier moments reliably, and their assignment stays fixed across encounters. Light requires both an open shutter and a lit lamp.

Compare lines 1–3 of the [examiner's table](late/examiner/possibilities.csv). The present deliveries are identical. The earlier encounter lets the examiner place the open shutter at the first moment in line 1 and the second moment in line 2. In line 3 either assignment survives. The possible lamp histories are `00/01/10`. At least one lamp state was off, but the occasion remains open. If the late reports describe only the shutter now, the earlier inference can fail.

The [examiner](late/examiner/README.txt) enumerated possible histories without running a worker. A later deduction by the examiner cannot show that a recipient revised a previous judgement. The [extension plan](../../experiments/late-evidence/evidence/Before-extending.txt) led to [recorder readings](../../experiments/late-evidence/evidence/readings.csv) for the same deliveries and a [wider comparison](../../experiments/late-evidence/evidence/extension.json) over 512 permitted histories. Read the [extension](../../experiments/late-evidence/README.md) for the limit on what the recorder retained.

## Checking the records

Run these commands from `sources/comparisons` in a copy of this repository. They use only the Python standard library. The [local check](check.py) verifies the listed files, runs the [original examiner](late/examiner/enumerate_cases.py) and compares each delivery, earlier assignment and final lamp set with the extension. It needs no outside study.

```sh
python3 -ISB check.py
```

To check just the original deductions, run `python3 -ISB late/examiner/enumerate_cases.py`. To repeat the *bridge* checks, supply the seven original archives together in a separate directory. Replace the example path below. The reference run used CPython 3.12.14. A floating-point control can differ on other versions.

```sh
python3 -ISB bridge/repeat.py --sources /path/to/studies --check
```

The script checks every required archive before running code from any of them. It runs the six builders and their checkers in temporary copies, makes the controlled changes and compares the entire resulting report byte for byte with the saved JSON. Omit `--check` to print the report. Study 8 contains a written audit alone. The replay reconstructs its tests.

See `KT8` in the report. All twelve rebuilt evidence files matched. The six checkers also accepted frozen results when the builders could no longer run. Study 7's checker accepted a changed projection and rejected a changed surprise list. Repeating a result leaves its interpretation and the origin of the comparison open.

**Editorial record.** The [edition register](../editions.csv) identifies the earlier review before a personal reference was removed. The public brief and source note omit private references and delivery instructions. The public replay takes a source directory, checks all seven inputs in advance and offers an exact comparison with the saved report. This guide, the local check and the checksums are new. The review's two supporting notes, saved replay, protocol, deliveries, record form, examiner and numerical records retain the supplied bytes.
