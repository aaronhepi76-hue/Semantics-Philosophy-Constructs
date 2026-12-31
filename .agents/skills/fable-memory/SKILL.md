---
name: fable-memory
description: Resume Computational Semantics and Fable Inquiry, remember a clarification, check whether a comparison already exists, save an interruption, and identify what a changed result affects. Use at the start, at a change of direction and at handover.
---

# Fable memory

Use the repository root. The [short handover](../../../memory/README.md) names the current line. The [maintenance guide](../../../memory/guide.md) gives tested commands and examples. This skill reads and updates files during work. It has no independent memory, background watcher or permission to publish.

## Recover the question

1. Read the relevant private verbatim entry before the interpretation when available. Resolve any conflict in favour of the latest explicit clarification in its scope. Preserve the earlier statement and reason. Keep quotations and the private cross-reference outside the repository.
2. Check the checkout, uncommitted changes, current branch and known remote head. If access permits, check for intervening work. Identify the revision actually seen. If offline, describe the state as local. A missing notebook or network link limits attribution, not independent work on the materials at hand.
3. Run `python3 -ISB tools/memory.py status`. Read [clarifications](../../../memory/clarifications.md), [changes](../../../memory/changes.md) and the active evidence. A proposed study is a recommendation. A waiting study needs its named input. A deferred study has its own return condition. A superseded task has a replacement. Tell the researcher which direction changed and why before relying on it.
4. Answer plainly. State what we were examining, what made it matter, where we stopped and the next discriminating act. Use the shortest example that distinguishes the accounts. A correction can change the interpretation without changing any observations.

## Before repeating work

Run `python3 -ISB tools/memory.py find "older wording or a distinctive case"`. Try the operation, the object and a concrete witness separately. Check [prior studies](../../../memory/studies.md), [earlier titles](../../../sources/path-guide.md), [editions](../../../sources/editions.csv) and [archive records](../../../sources/observation-archive/inventory.csv). Read the cited plan and the actual record. Record the closest comparison and its limit.

Compare who received what, when, the allowed histories, the supplied operations, the intervention, the contribution actually used and the consequence. Map both ways before calling two tests equivalent. Reuse an existing result or label the next work as a deliberate replay, independent reconstruction, extension or reinterpretation. Show the smallest difference. A search miss establishes only what was searched.

## Check for circular explanations

Before a new investigation and again when interpreting it, use the [circularity check](../../../agenda/episode.md#could-the-setup-already-settle-the-claim). State the exact distinction or operation to be explained. Look for it in earlier examples, the way events are separated or paired, supplied rules and the examiner's definition of success. Ask what could still come out differently if all those provisions were kept.

If a provision already settles the claim, flag it. State the narrower consequence worth deriving or checking. To investigate the origin of the distinction, specify a comparison that leaves it to be made. Keep an explicit simpler starting case when it helps explain a later use. See the [timing correction](../../../memory/changes.md#pairing-scope).

For a claim about receipt, possible answers or keeping two lists separately, consider the [offline verifier](../../../verifier/README.md). Name the part, time and alternatives first. Run `python3 -ISB verifier/check.py --list` for existing contrasts. If there is a match, inspect the case and the source. Check that the facts being compared were obtained separately. A finite match alone cannot establish what a recipient did. Leave claims about causes, criticism or understanding to a suitable argument or investigation.

## When Trace reports a disagreement

Check the [open reviews](../../../memory/trace/README.md) on resumption. Project status reruns the registered checks. For each warning follow the named paths, examine the original evidence and record what survives. Distinguish an unavailable check from a contradiction. A related study may use only another result. Never mark a warning resolved solely because the latest run passes. Use the [review procedure](../../../memory/guide.md#trace) after checking the interpretation. Leave questions entered for exploration and private notes out of the public register.

## On an interruption or correction

Save the exact unfinished step **before** switching. Brief interruptions can be noted privately immediately and recorded in sanitised form during the same task. Use `pause` and `resume` to retain nested work. Before resuming, check for changed premises, later input and explicit cancellation. Use `redirect` with a recorded replacement when a task is superseded. Never revive an obsolete step from an old plan. If two windows left competing heads, retain both and resolve them explicitly.

For a changed clarification or result run `python3 -ISB tools/memory.py impact ID`. Inspect the listed sources and all affected uses, including waiting plans. Record the old claim, new premise, reason, surviving result, changed interpretation, unresolved rival and next test. Keep investigator proposals separate from project clarifications. A calculated conflict can follow from supplied rules. To attribute criticism identify whose conjecture or reliance came into question and how.

## Leave a usable handover

Follow [contribution rules](../../../CONTRIBUTING.md). Update the private verbatim account first, then the interpretation and private cross-reference. Keep publication separate. Update only public paraphrases, references and outcomes here. Record the exact return step and any awaited input. Run `python3 -ISB tools/memory.py check` and the relevant replays. Report supersessions, what actually ran, any unsearched sources and any missing premise. Use `tell` only for changes already communicated. Never assert that another window saw a local note.
