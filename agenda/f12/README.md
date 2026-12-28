# Which differences must survive a correction?

[Research agenda](../README.md) · [Common problem](problem.txt) · [Twelve briefs](roles.json) · [Instructions for the other Codex window](AGENTS.md)

**F12-1, revision 1 · Proposed experiment · 28 December 2026**

An old zero came through a port. Perhaps the source gave zero freely. Perhaps something held the port at zero irrespective of the source. A later notice can change which source we take that port to have been connected to. The actual wiring stays fixed.

Suppose two records give the same reports today, even if we try each permitted correction. If a new zero arrives freely and the attribution is corrected again, must the records still agree? If they can disagree, what did we need to keep?

## The comparison

The designer supplies the candidate histories, named sources and ports, the limits of the notices, the meaning of a hold, the permitted events and the rule for reporting a clash. The examiner varies the past, the later events and the set of sources under examination. Ada automatically updates a record and applies the supplied rule. The examiner asks the questions. There is no reward, preferred interpretation or speed objective for Ada.

Construct the record from the opening rows **before** seeing a continuation. Then remove access to the opening rows, except for information actually retained in the record. For every event compare the resulting reports with direct calculation on the original rows. Distinguish the old reading, a correction of its attribution and a new delivery. Specify which contents a later comparison actually consults.

Use the [three-port case](problem.txt) first. One letter identifies the earlier free **source**. Find its port in that row. As a check on the convention, under wiring YZX an earlier free X means port 3 was free. Pair each proposed failure with a restoration in which only the discarded connection is restored.

| Claim to challenge | What would count against it |
| --- | --- |
| All reports available before further free contact suffice. | Two opening records agree on every such report and diverge at a later prefix. |
| A proposed record is sufficient. | Two equal records require different reports after a common legal continuation, or an update diverges from the direct calculation. |
| Every retained distinction is necessary. | Two different records agree for every continuation. Give the argument covering every length. |
| A proposed bound on fresh ports is exact. | One pair requires more ports, or a tighter general bound works for every pair. A shorter separation of a claimed witness only defeats that witness. |
| The change depends on a particular association. | The change survives removing just that association. If removal also affects another route, the test is inconclusive. Check restoration. |

A bound for a test chosen separately for each pair need not give a single fixed test for every pair. A finite table can refute a general claim. Agreement on a finite table leaves the general argument open. A necessary distinction for these reports might admit several implementations.

## Who does what

All twelve first passes start together in **one** receiving Codex session. Each row below describes three independent assignments. No row waits for another. The original orchestrator keeps the research decisions and checks the returns. The receiving window operates the workers.

| | Construct or challenge the record | Explore the limits | Check the cases |
| --- | --- | --- | --- |
| A | A1 Build directly from rows | A2 Force a late difference | A3 Hand trace the three-port example |
| B | B1 Derive a record from possible clashes | B2 Bound all separations | B3 Exhaust the two-port cases |
| C | C1 Defend keeping the whole history | C2 Limit further contact | C3 Vary all six free-source choices |
| D | D1 Break a proposed update | D2 Test the order of the quantifiers | D3 Remove and restore a distinction |

The [full briefs](roles.json) specify the evidence for each job. The [operating instructions](AGENTS.md) cover preparation, permission, the 20-minute schedule, cross-checks and stopping. The time limit concerns our investigation alone.

## What is already known

The [earlier study](../../reports/whose-past/README.md) motivates the distinction between agreeing now and agreeing under further use. The designers already worked examples and candidate arguments when preparing this problem. The worker exercise is an independent reconstruction and criticism. The example is selected. Withhold prior answers from the workers and disclose any prior exposure.

This plan reports no twelve-worker result. Even an exact solution would leave open how Ada acquired the possibilities, formed a problem or criticised her own rule. Write down separately what was given, what the proposed mechanism would compute, what actually ran before the outcome and what a later interpreter inferred.

## Check the setup tools

The [local check](gate.py) uses Python 3.11 or later. Its launch permission check uses OpenSSL 3. The [settings example](settings.toml) is inert. The [public key](approval.pub) only verifies permission. The [file list](SHA256SUMS) covers the complete kit apart from the list itself.

For maintainers, `python3 -ISB agenda/f12/test_gate.py` runs [offline checks](test_gate.py) in temporary directories with a disposable test key. It starts no workers and issues no real permission. No checkout or successful check gives permission to run F12-1.
