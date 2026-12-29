# Must the contacts happen together?

29 December 2026 · [Start with three switches](../../reports/before-a-row/README.md) · [Proposals before testing](../../agenda/before-a-row.md) · [Results](../../reports/before-a-row/results.md) · [All studies](../README.md)

## Replay

From the repository root use Python 3.11 or later. The programs need only the standard library and local files.

```sh
python3 -ISB tools/replay.py unpaired-pulses
```

The last line should be `Passed  unpaired-pulses`. Seven printed records are compared byte for byte against the saved copies in a temporary directory. The [only earlier program](../continuity/evidence/receiving.py) is copied there too. Its [identity](evidence/inputs.sha256) is checked by [relay.py](evidence/relay.py). Only the numerical contrast is reused. This is a new circuit. The earlier one had no such path through Middle.

| What to look for | Record and method |
| --- | --- |
| A pulse can arrive last despite passing first. Four histories deliver the same signals. | [outside.json](evidence/outside.json) under ordinary_one_pulse_per_wire and matched_histories. [outside.py](evidence/outside.py) tests local conditions on orders of individual events. |
| Change what has reached Middle. Hold the source fixed. Then do the converse. | [compare.json](evidence/compare.json) under substitutions. The two first uses with identical reports are under first_uses. [compare.py](evidence/compare.py) also inspects the actual call to the old contrast, tries the reverse intervention and schedules every small transfer. |
| Reverse both central wires. Hold the end reports and strengths constant. | [sweep.json](evidence/sweep.json) under schedules, upper and lower. The ordinary_or_injected field gives each transfer and two subsequent uses. Compare outer_changes and conflict_first_line. [sweep.py](evidence/sweep.py) also runs the relay on the reports in outside.json. |
| How many reports have to change to force the opposite direction? | [orders.json](evidence/orders.json) under totals_through_five and two_paths_by_radius. [orders.py](evidence/orders.py) compares orders of rises to all orientations and calculates what must change on a fixed layout. |
| Could the same record come from the opposite order if an interior switch can reset? | [resets.json](evidence/resets.json) under small and examples. [resets.py](evidence/resets.py) orders changes and determines which pulses could pass in the intervening gaps. |
| Which reports exclude each other? When did the live source stop affecting use? | [distinguish.json](evidence/distinguish.json) records the post-review tests in [distinguish.py](evidence/distinguish.py). See pair_checks, active_source, all_permission_signals and ordered_records. |
| Check the counts by a different calculation written after seeing them. | [checked.txt](evidence/checked.txt) from [recheck.py](evidence/recheck.py). No other program is imported. |

## Reading the records

In compare and sweep, terminals 0 and 1 are Left and Right. In the line, 2 is Middle. On the six-site circuit the numbers 2 through 5 are A through D. The label LM in the outside calculation is a successful passage from Left through Middle. It arrives at the inlet that opens that particular internal gate. No rise order, outside time, arrangement of pulses or list boundary is passed to the relay. The two end latches are local to one use.

An entry labelled waiting means that neither reference had crossed when the test arrived. The device does not wait for an answer and revise that test. Another sample is needed. Inhibited means both references had crossed. The examiner names both states. Neither implies general awareness of a contradiction.

The [derivations](../../reports/before-a-row/limits.md) cover arbitrary finite layouts within their assumptions. The programs have stated finite ranges. They are not a test of how Ada acquired the local rules or of whether she could reconstruct an earlier event with new access.
