# Check the repository

[**Download the 1 January GPT handover**](trace_agent/releases/2027-01-01/Trace-for-GPT.zip) · [Browser reader, saved examples and the two-list argument](reader_memory/README.md)

This dated handover includes 125 study entries and the Ada project at revision 23. To verify the original snapshot after the index changes, use revision 6d8b2df and the archive check in the guide below.

[**Prepare Trace with linked memory for another GPT agent**](trace_agent/README.md). The standalone ZIP includes both the Node engine and the Python implementation for custom tables.

Use `python3 -ISB tools/read_repeat.py --check` to check the [offline report about repeated contacts and observing moving memory](../reports/using-a-repeat/Read.html). Omit `--check` to rebuild the reading copies from the papers and named sources.

## Memory and an earlier observation

Run `python3 -ISB tools/read_prior_observation.py` with Pandoc 3 to rebuild the [offline account](../reports/memory-as-environment/Read.html) and [text](../reports/memory-as-environment/Read.txt). Add `--check` to compare the copies without writing. This renders the chapters, arguments and cited public records. It never runs a study.

## Trace a claim

[Open the reader](../reports/ada-as-a-whole/Trace.html) or read [the guide to its calculations and checks](ada_trace/README.md). Use `python3 -ISB tools/ada_trace/build.py --check` and `node tools/ada_trace/checks.js`. These commands use the previously recorded evidence. They do not run Ada.

## What can millions of Adas sense in a movie?

Run `python3 -ISB tools/replay.py ada-detail` for the small cases, restart checks and the saved large-array accounting. [Full CPU and GPU instructions](../experiments/ada-detail/README.md) · [Read a checkpoint](../experiments/ada-detail/evidence/read_live.py) · [Offline reader](../reports/detailed-video/One-arrival.html). With NumPy rebuild it with `python3 -B tools/read_detail.py`. With Playwright and Chromium use `python3 -B tools/check_detail.py` for six screen widths.

## Which movements can go together?

Run `python3 -ISB tools/replay.py motion-topology` to check the [marked steps, field and comparisons](../experiments/motion-topology/README.md). Rebuild the [offline reader](../reports/moving-square/Loops.html) with `python3 -ISB tools/read_loops.py`. Run `python3 -B tools/check_loops.py` with Playwright and Chromium for the optional browser checks.

## Where did the red go?

Run `python3 -ISB tools/replay.py earlier-colour` for the [ring study](../experiments/earlier-colour/README.md). Rebuild [the interactive reader](../reports/which-neighbour/Earlier-colours.html) with `python3 -ISB tools/read_colours.py`. The optional `python3 -B tools/check_colours.py` compares the displayed responses at six screen widths using Playwright and Chromium.

## Which place came next?

Run `python3 -ISB tools/replay.py return-order` to reproduce [the two procedures](../experiments/return-order/README.md). Rebuild [the offline reader](../reports/directed-return/A-direction.html) with `python3 -ISB tools/read_returning.py`. The optional `python3 -B tools/check_returning.py` checks the display and selected passages against the fractional calculation using Playwright and Chromium.

## What kept firing?

Run `python3 -ISB tools/replay.py simultaneous-lights` for the [study of movement at neighbouring places](../experiments/simultaneous-lights/README.md). Rebuild the [offline reader](../reports/simultaneous-lights/Lights.html) with `python3 -ISB tools/read_lights.py`. With Playwright and Chromium run `python3 -B tools/check_lights.py` to compare the displays against a separate reconstruction at five widths.

## Can a changing ring use a direction?

Run `python3 -ISB tools/replay.py movement-field` for [the original field and independent reconstruction](../experiments/movement-field/README.md). Use `python3 -ISB tools/read_steps.py` to produce the [reader](../reports/movement-field/Steps.html) and text. `python3 -B tools/check_steps.py` uses Playwright and Chromium to check the displays on four widths.

## Does a signal still matter after the waits?

Run `python3 -ISB tools/replay.py wait-placement` for [the five checks](../experiments/wait-placement/README.md). Rebuild the [timing reader](../reports/return-after-time/Waits.html) with `python3 -ISB tools/read_waits.py`. To check its controls against a fresh physical replay, run `python3 -B tools/check_waits.py` with Chromium and Playwright.

## Can all the lights move together?

Run `python3 -ISB tools/replay.py joint-releases` for [the six original checks and two follow-ups](../experiments/joint-releases/README.md). With Chromium and Playwright, `python3 -B tools/check_together.py` compares every setting of the [two-row reader](../reports/visible-catalogues/Together.html) with the independent physical record.

## What changes between step 14 and step 22?

Use `python3 -ISB tools/replay.py reading-a-use` for [the nine checks](../experiments/reading-a-use/README.md). Rebuild [the four-site reader](../reports/reading-a-use/Follow.html) with `python3 -ISB tools/walk_signal.py`.

## What if an earlier delivery had been missed?

Run `python3 -ISB tools/replay.py receipt-history` for [the five checks](../experiments/receipt-history/README.md). Rebuild [the offline comparisons](../reports/receipt-history/Read.html) and plain text with `python3 -B tools/read_receipt_history.py`, Pandoc and lxml.

## How does one member affect another?

Run `python3 -ISB tools/draw_adas.py` to rebuild [the three diagrams](../reports/ada-parts/README.md) and the interactive comparison of all eight members.

## Which part of Ada changes?

Run `python3 -ISB tools/inside_one_ada.py` to rebuild [the illustrated replay](../reports/returning-use/Inside-one-Ada.html). The script follows all 35 initial contacts through three rounds and checks the six conditional responses at B against the existing ordinary record.

## Does one original delivery still matter?

Run `python3 -ISB tools/replay.py returning-use` for [fifteen replays](../experiments/returning-use/README.md). Run `python3 -B tools/read_returning_use.py` with Pandoc and lxml for the [interactive reader](../reports/returning-use/Read.html) and text. Compare both original recipients, three mechanisms and two indicators of joint receipt.

## Does an earlier signal still matter to both activities?

Run `python3 -ISB tools/replay.py two-uses` to reproduce [twelve comparisons](../experiments/two-uses/README.md). Run `python3 -B tools/read_two_receipts.py` with Pandoc and lxml for the [interactive reader](../reports/two-receipts/Read.html) and text. The delay control uses the proved count rule and checks the trial at 37.

## What can waiting change?

Run `python3 -ISB tools/replay.py gaps` for the [nine interval comparisons](../experiments/gaps/README.md). Run `python3 -B tools/read_gaps.py` with Pandoc and lxml to rebuild the [offline reader](../reports/gaps/Read.html) and text. The examples compute responses in the field and check the saved records.

## Memory of contacts

Use `python3 -ISB tools/replay.py memory-of-contacts` for the [eight comparisons](../experiments/memory-of-contacts/README.md). With Pandoc and lxml, run `python3 -B tools/read_contact_memory.py` to regenerate [the interactive report](../reports/memory-of-contacts/Read.html) and text. The examples use the same field as the trials.

## When one missing change protects a later use

Run `python3 -ISB tools/replay.py automatic-suppression` for the [eleven comparisons](../experiments/automatic-suppression/README.md). Rebuild the [offline report](../reports/automatic-suppression/Read.html) and [text](../reports/automatic-suppression/Read.txt) using `python3 -B tools/read_suppression.py` with Pandoc and lxml. This recalculates both controls from the field and compares them with the saved measurements. No web services are needed.

## Follow a change in dependence

Run `python3 -ISB tools/replay.py sharing-and-loss` for the [recorded comparisons](../experiments/sharing-and-loss/README.md). To rebuild the [interactive report](../reports/coexisting-uses/Read.html) and [plain text](../reports/coexisting-uses/Read.txt) use `python3 -B tools/read_uses.py` with lxml and Pandoc. It recomputes both displays from the field, checks the recovery times and packages the text, plans, proof, programs and records into the reader.

[Home](../README.md) · [Experiment index](../experiments/README.md) · [Contributing](../CONTRIBUTING.md)

Use Python 3.11 or later with assertions enabled. The two checks use the standard library and work offline. Run them from the repository root.

```sh
python3 -ISB tools/check.py
python3 -ISB tools/replay.py
```

[check.py](check.py) checks study inventories, the mapping of the first edition, ordinary relative Markdown links including referenced headings, and the format of the historical source register. It does not visit external sites. [replay.py](replay.py) repeats the studies in temporary directories. It compares saved results with the procedures' output or runs the verifiers bundled with the study. It prints a line on completion of each collection. The original directory remains untouched.

Use `python3 -ISB tools/replay.py representation` for the [five questions](../experiments/representation/README.md). This includes two implementations of the fixed sequence and the checks on which conditions let a difference return.

For a shorter inspection use the directory names from the study index. This example repeats two studies and shows their own check messages.

```sh
python3 -ISB tools/replay.py -v occasions receipt-logic
```

An unequal record or failed assertion stops the run. First check the study folder, the Python version and the original record. Preserve the divergence. A new outcome can require a correction to the study. Merely regenerating the stored result would lose evidence of the difference.

**Scope.** Some verifiers use a second procedure. Others check the output of a supplied program byte for byte. A repeat of the same rules is no independent experimental replication. See each study's guide for what was supplied. For two-exposures and contact-survey, the runner enables imports of the study's own neighbouring modules on its temporary copy. Study commands are listed explicitly in the replay file.

[Optional Blood trial](blood/README.md) · A checked counterexample, timings and a reusable comparison of 16 possible records. No additional tools are needed for the ordinary Python checks.

[Check a claim about a receiver](../verifier/README.md) · [Scope and trials](../verifier/Plan.md)

Use `python3 -ISB verifier/check.py --list` to find a claim, then `python3 -ISB verifier/check.py motor-bind` to see one counterexample. A single counterexample exits 1. Run `python3 -ISB verifier/test_verifier.py` for the controls and the two independent reconstructions. [Guide to the results](../verifier/Findings.md)

For the [verifier reading copy](../verifier/Read.html) and [text](../verifier/Read.txt), use `python3 -ISB tools/read_checks.py` with Pandoc 3. Use `python3 -ISB verifier/recovery.py` to compare the two reconstructions of the earlier motion possibilities.

## Try the apparatus and check the synthesis

[Enter new readings or tables](../machine/README.md). The command `python3 -ISB machine/test_ada.py` checks the file interface, demonstrations and their agreement with earlier saved results. The command `python3 -ISB tools/reading_routes.py` compares [four saved histories](../papers/which-part-could-have-seen.md) and the two-position controls. Neither replaces a replay of the experiments.

The [current reading copy](../reports/what-can-ada-perceive/Read.html) and [plain text](../reports/what-can-ada-perceive/Read.txt) come from [the synthesis](../reports/what-can-ada-perceive/README.md). Rebuild both with `python3 -ISB tools/read_perception.py` and Pandoc 3 on the path. Each numbered reference points to a file location in this edition. Check links in the source using `tools/check.py` and inspect the resulting documents.

## Rebuild the timing comparison

For the [late-reading study](../experiments/late-reading/README.md) use `python3 -ISB tools/replay.py -v late-reading` and `python3 -ISB tools/late_example.py`. The latter [checks the data](late_example.py) embedded in the interactive example. Its optional `--write` updates that data. [The report builder](make_late_reading.py) uses ReportLab and the installed Noto TrueType fonts. Run `python3 tools/make_late_reading.py` and inspect the nine pages when changing the report.

For [the two lamps](../reports/passage/cases.md), use `python3 -ISB tools/read_times.py`. The [short calculation](read_times.py) checks the old comparisons, marks, interventions and [interactive data](../reports/passage/Read.html) directly from the contact times.

For [a comparison across two reports](../experiments/shared-example/README.md) use `python3 -ISB tools/replay.py -v shared-example`. This includes both constructions, the independent enumeration, the additional distinction between forced and optional mergers.

## Check the handover

[Memory commands](../memory/guide.md) · [Current work](../memory/README.md) · [Reader and checker](memory.py) · [Tests](test_memory.py)

Run both timing studies with `python3 -ISB tools/replay.py -v after-use one-path`. The [later recipient](../experiments/one-path/README.md) includes the single continuation, fixed copies, later use of a saved mark and independent recalculations of the public results.

The [continuing-use study](../experiments/after-use/README.md) runs with `python3 -ISB tools/replay.py -v after-use`. It includes initial deposits, the later comparisons, edits and controls, the counts, the matched histories and a separate reading of the saved data.

For the [creative review](../experiments/creative-audit/README.md) run `python3 -ISB tools/replay.py -v creative-audit`. It stages the 36 earlier data files used by the new calculations. The [earlier edition](../.agents/skills/hard-to-vary/README.md) contained an optional [comparison record](../.agents/skills/hard-to-vary/references/records.md). Test that helper with `python3 -ISB .agents/skills/hard-to-vary/scripts/test_readings.py`. Neither command contacts readers.

Use `python3 -ISB tools/memory.py check` to check the handover as well as the evidence. Use `python3 -ISB tools/test_memory.py` to exercise recovery, competing heads, source changes and search on temporary copies. Both are offline.

## Edition notes

- Each study's **SHA256SUMS** covers the introduction and all deposited study files other than the list itself. The [original checksum list](../sources/first-edition.sha256) is independent of these new locations. The checker uses it to verify the three paper files and 68 evidence files at their new addresses. See the [path guide](../papers/what-got-stronger/README.md#where-the-first-edition-went).
- The earlier plan in **inquiry** and first plan in **continuity** omit personal material. The plan digest in each procedure and its record refers to that public version. The recorded experimental values are unchanged. The printer for the selected inquiry examples also omits two trailing spaces. Some technical notes have changed directory references. The older pagination refers to separate written editions.
- **comparison-order** is a selected question from a larger study. **sensor-limits** is an independent reconstruction. **receipt-logic** is a check by the investigator. It includes a follow-up comparison on the same histories. See [sources and scope](../sources/README.md).
- To prepare a new study inventory, add its index entry and replay commands first. Run `python3 -ISB tools/check.py --print-manifest STUDY` with its directory name in place of STUDY. Inspect the output and save it as the study's SHA256SUMS after checking the records. Keep old editions in version history.

The [sampling study](../experiments/sampling/README.md#repeat-the-checks) has two levels of verification. The normal replay independently generates the tables from the stated schedule and rules. Four extra commands compare with the identified outside archive, regenerate all 57 original result files and test the original receiver directly. The outside archive is excluded from the public edition.

## Scope of the extended replay

The [source map](../sources/path-guide.md) lists the public adaptations. Allow several minutes for the enquiry-history, habit and connected collections. The connected replay includes the earlier 104 records. The second-use command checks the saved longer search. To regenerate that search add the separate command in its [guide](../experiments/second-use/README.md).

The standard checks run no Colab jobs and require no cloud account. They repeat the two standard-library checks of the [contact survey](../experiments/contact-survey/README.md). Its complete CPU distributions and restart tests require NumPy and PyTorch. The survey's own [replay list](../experiments/contact-survey/evidence/README.md#reproduce-the-work) states what each command tests. The studies of [two zeros](../experiments/zero/README.md) and [prior use](../experiments/habit/README.md) also document optional checks against original archives.

## Rebuild the reading copy

This optional step uses [make_report.py](make_report.py), ReportLab and Noto Serif and Sans in regular, italic, bold and bold italic. The research checks above do not depend on them. The reading copy was made with ReportLab 4.4.9. The default font folder is the Debian Noto TrueType directory. A different directory may be supplied with `--fonts`.

```sh
python3 tools/make_report.py --output reports/sensing-observing-perceiving.pdf
```

The eight numbered chapter files and [reading notes](../reports/sensing-observing-perceiving/reading-notes.md) supply the body. Each second-level heading starts a new page, ending with the source links. The cover and contents are drawn by the script. The generated links use this repository's main branch for the reader's convenience. For a fixed historical copy, use the associated Git revision or the downloaded repository and its local Markdown links. Inspect the rendered result after any change.

## Reading copy for the candidate basis

Run `python3 -ISB tools/read_basis.py` at the repository root with Pandoc 3 to rebuild the [self-contained example and seven texts](../reports/candidate-basis/Read.html) and the [plain report](../reports/candidate-basis/Read.txt). The [example](basis_example.html) needs no network and computes possible values from the supplied counts. The [study](../experiments/contact-basis/README.md) separately tests actual use of a retained connection.

## Follow two Adas

Rebuild the [interactive reader](../reports/two-adas/Read.html) and [plain text](../reports/two-adas/Read.txt) with `python3 -ISB tools/read_together.py` and Pandoc 3. The controls display saved [contact histories](../experiments/two-adas/evidence/histories.json) and [changes to individual messages](../experiments/two-adas/evidence/delivery.json). The report, arguments and research plans can also be read without scripting. Use `python3 -ISB tools/replay.py two-adas` for the nine record comparisons in the [study](../experiments/two-adas/README.md).

## Follow repeated copies through changes

Run `python3 -ISB tools/replay.py four-adas` to repeat the local cases. See the [study](../experiments/four-adas/README.md) for the one-cell survey, independent C++ checks, optional CPU emulation and read-only checkpoint inspection. Rebuild the [standalone reader](../reports/four-adas/Read.html) and [text](../reports/four-adas/Read.txt) with `python3 -ISB tools/read_copies.py` and Pandoc 3.
