# How to check the study

[Guide](README.md) · [Evidence](Evidence.md) · [Proofs](Proofs.md)

Run `python3 -ISB replay.py --full` from this directory. The research replay is offline and uses Python's standard library. The report build is optional and separate. The saved examples and the proof of the counts can be read directly in [the report](Report.md).

## What is checked

* [SHA256SUMS](SHA256SUMS) covers the files of the study except itself, including the earlier inventory. Each of 33 [plans](plans/) has a matching digest. Selected audits provide additional lists of exactly what they read. A checksum detects changes relative to a list. It does not establish when someone first had an idea.
* The 25 entry points named in [replay.py](replay.py) reconstruct all 115 new files in [records](records/). Ordinary JSON is compared as bytes. For compressed JSON lines, the decompressed bytes are compared. The recorder prints a count and the first sixteen hexadecimal digits of a digest of that content. A row count is not a count of independent experiments.
* Thirty-two audit commands include alternative computations, changed-input checks and an arithmetic check by the coordinator. Some use a known target. Some repeat a checker on deliberately altered copies to verify that it rejects a relevant difference. The O2 checker writes two certificates. The replay regenerates these only in temporary storage and compares them with the originals. Do not treat every command as an independent replication.
* The optional full replay verifies the 205-file inventory of the [earlier study](earlier/What-Ada-can-build/SHA256SUMS), reconstructs all 104 earlier records and runs its separate initial check. Earlier inputs remain in their original directory structure. This includes records from which later cases were selected. A series number alone is ambiguous across studies.
* [Read one example](read_example.py) reads only the records for 24, 27 and 28 and prints the comparisons on report pages 1, 6 and 7. It imports no study procedure.

The final summary should include the following lines, interspersed with individual operations.

```text
Reproduced all 115 new records. Expanded JSON contents matched.
All 32 review commands passed.
All 104 earlier records and their separate initial check passed.
33 plans and reviewer input lists match.
```

## Who did which work

One coordinator defined the comparisons, wrote the main constructions, checked returned arguments and calculations and integrated the conclusions. Forty-three research assignments are represented in [checks](checks/). Four additional readings concerned clarity and scope of drafts. The assignments ran in batches with at most three helpers at once. An agent could return for a different assignment. These figures count neither independent people nor simultaneous workers.

| Review | What to inspect |
| --- | --- |
| A1–A3, B1–B3 | Initial reconstructions, the all-contact argument, a second receiver and scope |
| C1–C3, D1–D2 | Raw rank failure, hidden values, correction of the cap, extension to more values and actual use |
| E1–E2, F1–F3, G3 | Conflict and growth, grouping, stopping conditions, loss of freshness and its repair |
| F2, G1–G2, H1–H3 | Partial records, joint requirements, the deletion argument, boundary and attribution tests |
| I1–I3, J1–J3 | Bounded and unbounded deletion, loss of a selection, continued use and the route that operated |
| K1–K3, L1–L2 | Remainders, continued access, one or more senses, four candidates and timing |
| M1–M3 | Connection to the manuscript, reconstruction of paired uses and full transition census |
| O1–O3, P1 | Independent general proof, exhaustive minimum records, source limitations and delayed branches |
| Q1–Q3 | Hand counts, independent reconstruction of series 28 and the wrong-origin example |

Review notes record their own assumptions and whether any calculation ran. An unrun proposal in one note stays a proposal in that note. The [evidence guide](Evidence.md) identifies subsequent work where a proposed comparison was taken up. Local file references in selected review notes and lists, plus the location in the O2 script's opening comment, were adapted to this archive. The coordinator added the Q1 recount and the seven pre-correction digests in Q3. The earlier study is unchanged.

## Corrections and negative results

| Original condition | What went wrong | Check now |
| --- | --- | --- |
| [Initial receiver](history/receiver_v1.py) and [examiner](history/outside_v1.py) | A smaller promised bound failed to restrict the last assignments. | [Plan 04](plans/04-correction.txt) and record 03. The earlier ranges did not exercise this fault. |
| [First remainder control](history/remaining_v1.py) | The supposed insertion `bbAA` contained no removable pair. | [Plan 21](plans/21-insertion.txt) used `bbBA`. |
| [Earlier route](history/route_v1.py) | A field with ancestry was passed even though the reader ignored it. | [Plan 23](plans/23-no-link.txt) restricted arguments. The recorded effects were unchanged. |
| [Earlier census](history/across_v1.py) | The last calibration chosen was in the reverse order. A check stopped the run before the census. | [Plan 28](plans/28-order.txt) checks the two presentations separately. |
| [Earlier sample examiner](history/sample_v1.py) | Settings 5 and 3 give the required missing values only in the standard assignment. The first wrong forced answer was at row 112. | [Plan 32](plans/32-columns.txt) locates both columns on each calibration. The seven records created before the failure stayed identical. [Q2](checks/Q2/evidence.txt) checks all nine completed records. |

The history directory preserves source, including failed checks. Some old imports expect to be placed alongside the main modules. Do not run these files as the current study. During development one verification rehearsal completed its two sets of records and all then-current audits, then detected the new plan in its final inventory pass. This is why a release check uses a fixed, separately unpacked copy.

## Scope of reproduction

The source shows what the mechanism receives and when it consults the instrument. In some series the program writes a batch after performing both a preparation and its test. A file name alone cannot demonstrate prior formation. The examiner may retain an entire history that the receiver cannot access through its inputs. This is a distinction of program roles. No physical segregation or sealed apparatus is claimed.

The PDF uses 15 pages with 15 bookmarks. [Report.md](Report.md) supplies its content and [build_report.py](build_report.py) supplies only layout. The typeset edition used ReportLab 4.4.9 with Noto TrueType fonts. The check of the matching text ignores layout whitespace and Markdown delimiters. It is independent of the experimental replay.
