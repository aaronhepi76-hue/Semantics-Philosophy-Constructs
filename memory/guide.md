# Keeping a place in the inquiry

[Where we stopped](README.md) · [Skill](../.agents/skills/fable-memory/SKILL.md) · [Working instructions](../AGENTS.md) · [Contributing](../CONTRIBUTING.md)

A useful handover answers four things. **What were we trying to find out? What had we actually checked? Why were we doing that? What exact operation comes next?** Read the [latest recorded answer](README.md) even when no tools are available. An assistant that can load repository skills can use `$fable-memory`. Any other reader can follow the Markdown.

| What just happened? | What to do |
| --- | --- |
| A Hard to Vary comparison finished | Add only checked differences to [the upgrade notes](hard-to-vary-upgrades.md). Never record a subagent trace or explanations of why something was caught or missed. |
| An interruption ended | Read the saved step and any new qualification. Go back one level with `resume`. |
| An old plan looks familiar | Look it up with `find`. Read the actual result and the grants of both procedures before deciding whether to repeat it. |
| A clarification changed our reading | Use `impact`, record what survives, then `review`. Use `resolve` for each remaining reason to stop. |
| A different comparison replaces this one | Name both in the change record, then `review` and `redirect`. Report the reason and keep the earlier work. |

## Before taking up a line

Start at the repository root with Python 3.11 or later. The commands are local. They do not fetch, publish, change a running study or contact another session.

```sh
git status --short --branch
git log -1 --oneline
python3 -ISB tools/memory.py status
python3 -ISB tools/memory.py find "math and epistemology"
python3 -ISB tools/memory.py find "what did Ada keep"
python3 -ISB tools/memory.py impact logic
python3 -ISB tools/memory.py check
```

When permitted, compare the current remote with the revision actually checked out. A new commit may change the question even if it edits no checkpoint. Inspect the relevant diff. Read the original notebook before the interpretation if available. Keep them separate and private. When absent, start with [the public rules](clarifications.md), say what cannot be verified and carry on with unaffected work.

**Check the nearest prior case.** A second title may be another name for the same plan. Try terms for the operation and for one specific example. The search returns text leads in the current local collection, including archived text and inventories. Its token counts are about matching words. Read the underlying source. It does not search PDF bodies, all code, compressed rows, Drive, other branches or private notebooks. Consult the [source guide](../sources/path-guide.md), and inspect missing sources when relevant and accessible.

Record the closest comparison, exact paths, the mapping of recipient, time, access, possibilities, intervention and outcome, the action actually using a prior result, and the smallest difference. For equal scope reuse the result. A deliberate replay checks the original procedure. An independent reconstruction needs a distinct method. An extension needs a new contrast. A reinterpretation can use unchanged data. If key material is missing, identify it. Both papers with the same title and two presentations of the same evidence appear here.

## What to maintain

| Change | Edit the source | Where to read it |
| --- | --- | --- |
| Scope clarified or proposed | [clarifications.json](clarifications.json) | [Clarifications](clarifications.md) |
| Study or archive lead found | [studies.json](studies.json) | [Prior work](studies.md) |
| Premise, attribution, interpretation or direction changed | [changes.json](changes.json) | [What changed](changes.md) |
| Last step, interrupted work, explicit return, line replaced or notice delivered | Append to [checkpoints](checkpoints/) | [Where we stopped](README.md) |
| Reviewed source identities | [reviewed.json](reviewed.json) records content fingerprints | Run `check` |

Use stable, unique lower-case IDs with hyphens. Cite existing public files by their paths from the root. The first study link for a new experiment should be its guide, followed by a plan or actual record. Use the study directory name as its ID. Keep old entries. Give a genuinely different claim a new ID. **depends** lists what should trigger a review, including a changed condition of interpretation. It does not imply that the experiment historically used everything listed.

A new clarification should include its scope, a plain paraphrase, how it changes practice and a public application. The origin field distinguishes **Project clarification** from **Working interpretation**. A contemporaneous quotation, entry numbers and notes on how the person's thinking evolved belong only in the private cross-reference. Preserve the older reading and the reason for the change. A later assistant cannot reconstruct an unsaved exchange.

## Interrupt, return or retire a task

Try the following in a disposable copy. Save the checkpoint name when reading the work. Do not substitute a later one to get past a warning. The `--at` check catches a stale handover in this copy. Omit `--event` to generate a unique ID. Write public text only. Give `--uses` the IDs of relevant records and `--ref` a public source file outside `memory/`. Repeat `--ref` for additional files.

```sh
tip=$(python3 -ISB tools/memory.py head)
python3 -ISB tools/memory.py pause counter-check --at "$tip" --event example-pause \
  --title "Read the progress counters" --reason "A question interrupted a comparison" \
  --return-to "Compare histories with identical delivered readings before the new contact." \
  --last "Read the cumulative summary." --next "Compare its interval with the batches." \
  --test "A skipped interval defeats the comparison." --uses access cost \
  --ref experiments/contact-survey/README.md
python3 -ISB tools/memory.py resume --at example-pause --event example-return \
  --reason "Checked the interval and explained which counts are cumulative."
```

`pause` records both the unfinished operation and whether it was active or proposed. `resume` records the intervening outcome and returns only one level. A proposal returns as a proposal. A waiting line stays waiting. A hold on either side blocks the return. `save --at HEAD --last "…" --next "…" --reason "…"` updates the current step and shows the decision without switching. **HEAD here means the handover ID printed by status**, distinct from the Git commit. Use `--help` after a command for its exact arguments.

When an older intention has been superseded, add an entry in [changes.json](changes.json) with a fresh ID, the usual explanation and two more fields, `"kind": "superseded"` and `"route": ["OLD", "REPLACEMENT"]`. Both tasks must exist. The replacement must be proposed and available. Review this change separately as below. This puts OLD on hold, including when OLD was interrupted. Resolve other outstanding changes first. Use `redirect OLD --by REPLACEMENT --change CHANGE --at HEAD --reason "…"`. A paused line's replacement takes its place in the return order. A change of priority alone can be handled by deferring a line and naming its return condition.

A material change should be reported in plain words. Give the earlier direction, what changed, why, what remains usable and the next step. After actually reporting it, `tell ID ... --at HEAD --reason "…"` records the delivery. Unknown or already reported IDs fail. Reporting a change leaves every hold in place. It neither performs a replacement nor records agreement. Keep the wording of historical entries intact and use a fresh ID for a subsequent correction.

## Review the effect of a change

Run `python3 -ISB tools/memory.py impact ID` or give a repository path. Follow the direct and indirect uses through summaries and unfinished plans. Read the named evidence. A new record can defeat an earlier reading while the computation survives. Distinguish a transcription error, changed assumption, changed operation, corrected attribution and different priority.

The [quiet visit](changes.md#trace) illustrates the difference. The counter changed. The absence of a pulse remains. Its exchange left specified later uses unchanged. A claim about every possible use would exceed that test.

1. Preserve the earlier evidence. For a changed calculation follow the [edition rules](../CONTRIBUTING.md). Change a study inventory only after inspecting the difference.
2. Add a new change entry. Name the earlier claim, current reading, reason, surviving result, direct dependencies and decisive records. Include every directly changed ID among its dependencies. `status` shows the direct changes and the other claims to inspect. Record the conclusion for those uses.
3. Run `python3 -ISB tools/memory.py review OLD-ID NEW-CHANGE --change NEW-CHANGE --at HEAD --reason "What was checked and what survives"` with all changed IDs, including the new entry. The command records which inputs were reviewed and holds each affected open line. For lines already checked and safe to retain, name those tasks with `--keep TASK ...` and explain why. This preserves any earlier holds. For an unrelated change, do a separate review.
4. For each remaining change use `resolve TASK --change CHANGE --at HEAD --last "…" --next "…" --reason "…"` after inspecting the effect. Resolve one at a time. A replacement requires `redirect` instead. Completed studies can still need a corrected reading. Keep their original records and make the correction explicit in the new change entry.
5. Run `python3 -ISB tools/memory.py build` to regenerate the four reading pages, then `python3 -ISB tools/memory.py check` and `python3 -ISB tools/test_memory.py`. The check verifies study inventories and public links. Repeat the relevant studies. A fingerprint checks identity. It cannot decide the meaning of a change or whether every dependency was recorded.

## Add a new line or reconcile two writers

Most interruptions need just the commands above. For a new research line or a deliberate change of focus, append one JSON file with a new name in [checkpoints](checkpoints/). Use the [opening example](checkpoints/edition-open.json) for a full task and [the return](checkpoints/research-return.json) for an update. Each update changes only the fields listed. Use action `advance`, one parent, an explicit focus and return order, a reason in `note` and a status for each altered line. Keep a proposed direction distinct from authorised work. For newly cited sources use the review procedure above. Never edit past events to make the present look inevitable.

Two heads from a common parent mean two recorded continuations. Keep both. Check the actual branch changes and outstanding work, then append a `merge` event with both parents. Write complete task records for every disagreement, including the surviving step of the other branch. Specify `return_state` for a paused task. Retain the union of outstanding change IDs in its `hold` list. State the reason and remaining uncertainty, reconcile the return order, and keep both results if undecided. Combine the source registers deliberately. Preserve both sets of checkpoint and change fingerprints. Conflicting records under one ID need inspection against the original copies. Recover a missing parent from a known copy. Other independent work can continue.

Inspect every manual event before running `build`. This records its identity when no inputs require review. A later edit to that event will be flagged. When new sources require a review, use `review` first. The records and their checks travel together in Git. Compare them to a known commit if both could have changed. A handover records what the writer said happened. It cannot verify that a message was received or that a study was carried out.

## Private boundary and limits

A private companion can map public IDs to the original verbatim and interpretive entries. Keep it out of this repository, including commit messages, tests, logs, handovers and briefs. When a running survey is shared, inspect a static copy with the [read-only check](../experiments/contact-survey/README.md#check-a-saved-copy-without-writing-to-it). Keep the original out of the working tree. A summary describes a bounded interval. Do not add its cumulative totals to the next summary.

This system needs someone to save the state and a later session to read it. It cannot reconcile an unseen branch, infer a thought that was never recorded, or observe an interruption in another window. Use one coordinator to update shared files, inspect the changes and share only within the authority provided.

## Trace

[Open reviews](trace/README.md) · [Registered claims](trace/claims.json) · [Reader](../reports/ada-as-a-whole/Trace.html) · [Checks](../tools/test_trace_memory.py)

In a project checkout run `python3 -ISB tools/memory.py status`. Python 3 and Node.js 18 or later are required for these checks. Project status, check, impact and the Trace command line automatically recheck the registered claims against the current sources. The saved catalogue is compared too when it differs. A failed comparison goes into `memory/trace/reviews.json`. The [review list](trace/README.md) is generated from that journal. The scope keeps the examiner’s selected fields separate from the recipient’s permitted inputs and the time of use. A change in either, or an unavailable comparison, asks for inspection. It cannot refute the original claim.

**An example.** Two changes of slot 4 at step 23 concern different ages. Asking for age 5 should open lines 3780 and 4450. An older selection rule returned the first change of the slot and opened lines 1727 and 4456. The source selection, the claim that we had repaired it, and the route instructions in the guide would need reconsideration. All four counts of changed replies could still be right. The automatic check calls the same functions as the buttons. The separate browser checks exercise the visible result at several widths. The journal retains the issue after the program is fixed. It does not decide how far the written argument must change.

1. Inspect the failed claim, the comparison and each named use. For other studies follow `python3 -ISB tools/memory.py impact STUDY`. The wider list helps find further uses. Its members have no automatic verdict.
2. Check the actual original record. If an interpretation changes, follow the ordinary review procedure above. Neither the review journal nor a new build authorises acceptance of changed evidence.
3. After the check agrees again, use `python3 -ISB tools/memory.py trace close TR-0001 --reason "Public decision and what survives"` with the actual issue number. A repeat after closure creates a new issue. An open warning makes the project check fail. The task stack and the original text stay intact.
4. The offline reader can give a notice through **Project memory**. Run `python3 -ISB tools/memory.py trace import trace-notice.json`. Only the edition and identifiers travel. The project recomputes the comparison. A notice for another version cannot change the current claims. Inspect the originating copy separately.

**Extending the register.** The public register names a study, a claim, an exact question, the rows and tests, the expected outcome and the claims used. For a case, `id-1` names the first recorded check in that case. Keep these identifiers stable. Downstream conclusions refer to the particular claims they use. Record the expected result independently of the checker before extending coverage. Review the change like an edit to a premise. Rebuild the reader and check the new case and a separating counterexample. Never derive a new expected answer just by accepting the latest output. The journal cannot detect an unregistered conclusion, a mistaken premise shared by all checks or an unrecorded dependence.

**Repair and provenance.** A missing interpreter or unreadable source makes a review incomplete and prevents closure. Each completed scan saves its own findings even if the other copy is damaged. A warning records which copy first exposed it and the fingerprint of that input. Restore the input and rescan. A new issue is written atomically before the list is regenerated. The sequence checks accidental edits to recorded events. Use version control to check deletions and conflicting edits. The `.writing` directory signals a writer. If interrupted, confirm no writer is running before removing an abandoned lock. Avoid personal material in a decision. Pasted tables, saved question notes and individual explorations stay outside the register.
