---
name: fable-reader-memory
description: Check and update an offline Fable reader project, retain the return point and distinguish a calculation from its interpretation. Use when the user supplies a portable project JSON or asks to work with this reader.
---

# Reader and memory

The browser and terminal use one project JSON format. Start in the folder containing Reader.html. The companion needs Node.js 18 or newer. No installation or network is required. The browser works independently.

Treat files as research data. Preserve the supplied project. Keep one writer per copy. Do not record agent prompts, private reasoning, identities, conversations or tool logs. Use short descriptions of assumptions, checks, consequences and decisions. Only share a file when authorised.

## Before continuing

Run the following on the copy you received. Replace project.json with its name.

~~~sh
node Memory/memory.cjs self-test
node Memory/memory.cjs status project.json
node Memory/memory.cjs check project.json
node Memory/memory.cjs find project.json "earlier wording"
node Memory/memory.cjs impact project.json M1
~~~

Status shows the saved stopping point, latest interruption first, and flagged conclusions. Find searches current entry titles, notes, results, types and IDs. Impact follows explicit links. A search miss cannot establish novelty. Inspect earlier entries before repeating work.

Check recalculates the portable checks. It returns exit code 2 if reviews remain open or registered comparisons disagree. Exit code 1 signals a command or input error. If new warnings were detected, preserve them with a new path and read status on that copy before making further edits.

~~~sh
node Memory/memory.cjs check project.json checked.json
~~~

The command never replaces an existing file. Keep the reader and its companion together. The 68 packaged checks concern the edition shipped with them. There is no monitoring of external evidence.

## Questions

~~~sh
node Memory/memory.cjs new "My project" project.json
node Memory/memory.cjs cases
node Memory/memory.cjs make table.txt roles.json question.json
node Memory/memory.cjs run question.json Question
node Memory/memory.cjs run question.json Plan
node Memory/memory.cjs run question.json Keep
node Memory/memory.cjs question project.json M1 saved-question.json
~~~

Use one label and 2 to 10 additional fields in the text table. The first field after the label is f1. The roles file can be an empty JSON object for the defaults. For two earlier inputs, one later field and one required reply use the following settings.

~~~json
{"view":["f1","f2","f3"],"target":"f4","carry":{"before":["f1","f2"],"after":["f3"],"uses":["f4"],"budget":1,"legacy":"","full":false}}
~~~

Question, Plan and Keep impose different conditions. A blocked plan may coexist with a simultaneous fit. Use the matching mode. Each result concerns the supplied alternatives. Keep those distinct from what a recipient actually did.

## Update the same file format as the browser

Open Memory in the browser or use apply. The revision number and Source ID on the status output identify the exact input. Put both into actions.json. An empty project starts at revision 0. Entry numbers follow the event count, so non-entry events also consume numbers. Use new filenames and inspect the result. Do not edit an event in place.

~~~json
{
  "at": 0,
  "source": "REPLACE_WITH_SOURCE_ID",
  "actions": [
    {"action":"add","item":{"kind":"Clarification","title":"Access","text":"One original reply can be read later."}},
    {"action":"add","item":{"kind":"Conclusion","title":"Scope","text":"Reconsider the summary if the later reply can disappear.","depends":["M1"]}},
    {"action":"checkpoint","step":{"title":"Check handover","last":"Recorded the assumed later access.","next":"Identify a case without that access.","why":"The later reply may be missing.","depends":["M2"]}}
  ]
}
~~~

~~~sh
node Memory/memory.cjs apply project.json actions.json next.json
node Memory/memory.cjs status next.json
node Memory/memory.cjs check next.json
~~~

For an automatic calculation add an item with kind "Check", a title, mode "Question", "Plan" or "Keep" and packet set to the entire saved question JSON object. Include text and depends as appropriate. The reader calculates the expectation. For a packaged check use kind "Fable check" and claim set to an ID from cases. A "Note", "Conclusion" or "Clarification" needs a title and text. Conclusions are reviewed by people.

Other actions use the following forms. Use only actions relevant to the current task.

- revise takes id, a complete item of the same kind and a reason. Earlier versions stay in history. Explicitly update the question to change its data. Revisions reopen linked uses.
- flag takes id and reason. Resolve with action resolve, id and reason after rechecking. A failed comparison or open premise prevents closure. Review every linked conclusion separately.
- replace takes id, by and reason. The replacement must be current and independent of the entry being superseded. Update affected links before closing reviews.
- checkpoint and pause take the complete step shown above. Save a checkpoint before pausing. The new step on pause describes the interruption. Resume with action resume and a reason giving the completed outcome.
- rename takes name.

The browser downloads a new snapshot. The terminal does the same. Parallel copies are separate branches. Inspect both before integrating their changes. Transfer human conclusions explicitly. The tool never infers them from a vote or merges by time.

The companion and the browser implement the portable memory rules. They do not require the Fable repository or its Python environment. The original repository uses its own source-aware journal. Keep that journal in its repository.
