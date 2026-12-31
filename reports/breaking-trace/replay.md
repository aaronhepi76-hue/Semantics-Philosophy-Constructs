# How to inspect the findings

31 December 2026 · [Results and limits](README.md) · [Questions before the comparisons](../../agenda/what-would-break-trace.md) · [Open Trace](../ada-as-a-whole/Trace.html)

The target was the released project at `75d2e597115ce1d4e2cf34c75c1d22c482956f3c`. The report keeps the [identities of its files and cases](checks/frozen.json). No failed example is a change to the installed program. The questions and external checks are separate from Trace.

## In a browser

Save and open `reports/ada-as-a-whole/Trace.html` in a full browser. Choose **Open** at the top. Select a JSON file from [the questions folder](questions). These are instructions for recalculating a question. They contain no accepted verdict. The second column below matters. The ordinary Question, Gaps, Plan and Keep examine different permissions even when the table is identical.

| Files | Section | What to compare |
| --- | --- | --- |
| [arrival-1](questions/arrival-1.json), [arrival-2](questions/arrival-2.json) | Gaps | Keep copies of one source together. Count how many different answers the common step would have to give. |
| [camera-1](questions/camera-1.json), [camera-2](questions/camera-2.json) | Gaps | Same contrast with a listed range. |
| [repair-four](questions/repair-four.json), [repair-six](questions/repair-six.json) | Keep | Freely chosen grouping, actual end of the route and survival of that end on restoration. |
| [schedule-ordinary](questions/schedule-ordinary.json), [schedule-expires](questions/schedule-expires.json) | Plan | Try the omitted records. B expires if passed over in the second file. |
| [cut-2](questions/cut-2.json), [cut-3](questions/cut-3.json), [cuts-together](questions/cuts-together.json) | Keep | One boundary at a time and then two in succession. Choose First two as the earlier input. |
| [eight-complete](questions/eight-complete.json), [eight-released](questions/eight-released.json) | Keep | Follow the changes starting with the old assignment. Only the first requirement changes. |
| [contact-mixed](questions/contact-mixed.json), [unused](questions/contact-unused.json), [protected](questions/contact-protected.json), [two readings](questions/contact-two.json) | Keep | Keep all fourteen rows. Check available fields and the number of inspections. |
| [both-one](questions/both-one.json), [two](questions/both-two.json), [ordinary](questions/both-ordinary.json), [protected](questions/both-protected.json), [four](questions/both-four.json), [five](questions/both-five.json) | Keep | Either use can be requested after sending. Compare the first move and the capacity required. |
| [three-triples](questions/three-triples.json) | Question | Minimal sufficient selections of the nine fields. |

In the fourteen-row files a label ending in a denotes a quiet row and b a pulse row. Labels are for the investigator. Neither the label nor the old message column is a free late input to Keep. In the two-use files the ordinary Question may show further fields that have no such role in Keep.

## Reproduce the checks

Use a fresh public copy with Python 3.11 or later and Node.js 18 or later. These checks ran with Python 3.12.14 and Node.js 24.22.3. There are no third-party packages for the replay. From the top of the project run

```sh
python3 -ISB reports/breaking-trace/checks/verify.py
```

Or give [verify.py](checks/verify.py) the path to a clean extracted `Fable` folder from the original release as one argument. It checks the program files, registered claims, source records and 15 case identities. A later study index can change the edition number. The question contents and files listed for comparison must still agree. Use a clean copy with an empty review journal. Keep any ongoing reviews in their own project.

- [requests.js](checks/requests.js) calls the released functions and opens all 24 saved questions. [Recorded answers](checks/results.json) include the 203 ways to report six conditions. Each key gives the identities of reported values for X = 0, 1, 2 in order, quiet then pulse at each value. For instance `001234` combines the two zero cases. `3-2` means capacity three during a change to two. `no` means failure even with early cases separated. `no-start-3` means the old assignment fails but another division into three works.
- [crosscheck.py](checks/crosscheck.py) uses no Trace implementation. It compares the reported groups with explicit row conflicts, partitions, numbered message assignments and transformations of two states. [Independent results](checks/crosscheck.json) include both routes to one labelled end. The general arguments about arbitrary sizes are proofs on paper.
- [old_record.py](checks/old_record.py) compares [the earlier deliveries](one-answer.md) under the two rules by reading the saved CSV and JSON. [Counts](checks/old-record.json)
- [sources.py](checks/sources.py) builds the catalogue in four temporary copies. It leaves every program unchanged. For the altered wait record the exchange is of `A` and `B` inside `/comparisons/0/sides/1/received` in [placement.json](../../experiments/wait-placement/evidence/placement.json). The two wording changes affect only the high-high row in [acting-together.md](../../papers/acting-together.md). [Observed notices](checks/source-results.json) distinguish the live Trace scan from project status. The temporary copies disappear after inspection.

The pre-existing integration is described in the [memory guide](../../memory/guide.md#trace). Its purpose is to retain a failed **registered** comparison and the named claims that use it. Project memory can separately notice a changed source file. Neither operation supplies all the missing comparisons. No new registration, exception or repair was added for these findings.
