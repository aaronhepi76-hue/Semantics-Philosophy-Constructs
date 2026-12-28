# Which readings have to stay connected?

Computational Semantics and Fable Inquiry · 28 December 2026

Start with [the eight-page reading copy](Why-all-nineteen-readings-mattered.pdf) or [its text](Local-findings.md). Pages 1–3 explain the puzzle. Page 7 tests what actually affected a later act. Page 8 asks which tests we can omit.

## Run the long study

1. Upload **Ada-Colab.ipynb** to [Google Colab](https://colab.research.google.com/). No other file in this package is needed. Select **Runtime → Change runtime type → GPU**. The study uses one CUDA GPU. Check Colab's displayed balance, price and expiry.
2. In the settings cell, keep **Long GPU survey** selected. The defaults are 12 hours for a session and 120 hours from the first saved start, including time disconnected. Four million panels are a further ceiling. They are not a prediction of how many will fit. The survey may stop sooner. Use **Run all**, approve the Drive mount, and let the start-up and device checks finish. A warning during the deliberate damage test concerns a disposable local copy.
3. Leave one writer in **MyDrive/Fable-Ada-GPU/run-2801**. After a disconnect, reconnect with a GPU and the same notebook and seed, then **Run all**. The original seed is 2801. Keep the study folder intact. The notebook checks for a continuous chain of completed batches and resumes the first unfinished panel. An early download of this same notebook can resume with the updated activity display.
4. To stop early, interrupt once, let the checkpoint finish and wait for Drive to sync. Disconnect and delete the runtime in Colab after the last write. Stopping calculation does not release a billed runtime. There is no automatic reconnect.
5. Once the GPU session is closed, the **Verify saved study** mode works on a CPU in Colab. It reads every batch, checks the file chain and recalculates totals. This verifies saved records. Recomputing the simulations is a separate test. Bring back **Ada-return.json**. If a device or comparison check failed, include the corresponding **device-check-…json** or **review-…json** as well. Do not send the entire Drive folder.

**Costs.** 2,000 units divided by 120 hours gives 16.67 units per hour. That is the average allowance if running continuously. Colab sets the actual rate and availability. The optional CURRENT_BALANCE and UNITS_PER_HOUR fields together limit the session to at most 93% of the time implied by your entries. Refresh both at every launch. Zeroes turn off this estimate. The notebook cannot see live billing, expiry or changes in price. Session and study limits are checked at calculation boundaries. The final checks and saves can take longer. Use a shorter limit if your actual expiry comes first.

## What gets saved

The target is every 60 seconds or 256 completed panels, whichever comes first. While a large panel is unfinished, two alternating files can hold partial counts. Each completed batch contains its cases, results, cumulative totals and links to the previous batch. Normal restart checks file names and the newest two payloads. The full check reads every payload. Uncommitted work can be repeated. Mounted storage can lag behind a successful write.

If a later batch is missing, allow time for Drive to synchronise. Do not start another writer. If the summary is damaged, keep it. Verification can produce a separate **Visible-batches.json** from what it can read. Missing final data cannot be ruled out from those files alone. A changed seed or study protocol requires a separate folder.

## GPU capacity

Each launch tries up to 15 combinations of work per batch and counter layout, screens available memory and tests the same amount of work in each timed comparison. It checks results against CPU distributions and repeats one comparison under a different layout. The study uses exact integer counts. The examiner handles large groups of states in parallel while the CPU prepares the next case, checks results and saves completed work.

Watch **saved states/s** over several complete rounds of 80 panels. It includes host work and saving. A resumed partial contributes only newly completed work. The shorter rate printed at start-up measures the GPU calculation alone. The activity counter samples at one random time per three-second interval when available. It reports the time the device was busy. It cannot tell whether every part of the card was used. Devices, driver averaging, other users and missing samples matter. Memory headroom is intentional.

The return file describes the most recent committed batch, up to the instant it was submitted for saving. The final printed activity reading includes the last flush. A session that saved only a partial may leave the earlier session in the return file. Never average cumulative snapshots. Inspect the available data under last_session, including activity, timing_seconds and verified_states_per_second. The seed and study version identify the research protocol. The separate build fingerprint in the device log identifies the revised instrumentation.

**What ran here.** Local CPU tests only. No hosted CUDA result, Drive sync or actual price has been measured. The notebook runs local controls when it cannot see a Colab GPU. This fallback writes no long study.

## What the experiment examines

We supply a simulated device, positions that keep their values, possible addresses for each reading, a way to request a block on a fresh copy and the logical procedures. The first process registers two-control refusals, forms consequences of the readings and prepares two compatible proposals wherever a final 1 is possible under those measured pairs. A later examiner considers every setting and every compatible hidden bit on the designated panels. It checks the two possible values separately. A disagreement inside the promised pair model stops the study.

A second device has an extra group of three that can refuse the same request. Its earlier pair readings are identical. Loss of one possible setting, loss of both proposed settings, and loss of every way to obtain a final 1 are different outcomes. We also examine what happens if individual readings cease to apply.

A round crosses eight families and ten sizes (10–18 controls, 14–20 arrivals). The largest case has 68,719,476,736 examined states, 1,048,576 lists of active readings and 10,485,760 directed withdrawals. These counts have different units. Identifiers are distinct. Relabellings, repeated content, related subsets and deliberately constructed difficulties make frequency claims inappropriate. Candidate wiring and chain length vary together in some families. The study is unsuited to estimating their independent effects.

The CPU follow-ups on pages 5–8 have separate plans and records. They examine one live list, allow new contacts without preliminary pair testing, manipulate the retained group and compare individual with grouped deletions. The Colab program conducts the original comparison on further panels. The optional return reader can apply the later procedure to selected cases afterwards. No procedure was given a goal of optimising its behaviour.

## Reproduce the work

From the extracted directory, use Python 3 with NumPy and PyTorch. The local run used Python 3.12.14, NumPy 2.3.5 and PyTorch 2.8.0+cpu. The Colab notebook uses preinstalled packages. The independent single-list procedure needs only standard Python.

| Command | What it checks |
|---|---|
| `python3 checks/one_list.py` | Single-list calculation, 19 necessary readings and all 1,001 individual withdrawals. |
| `python3 checks/replay.py` | Physical controls, worked contacts, restart, all 640 small panels, selected individual lists, inputs and proposals for 11 larger panels, full large panel 0. |
| `python3 checks/replay.py --all-lists --large` | Every small list individually and all 11 large state distributions. This can take time on a CPU. |
| `python3 checks/check_retention.py` | The failed route, exchange of retained groups, cancellation, grouped reductions and 514 temporary checkpoints. |
| `python3 checks/after_sweep.py --workers 4` | Fresh starts for every pilot list on each device, plus both versions of each of the 11 larger full lists. Select 1–4 workers. |
| `python3 checks/placements.py` | All 499,500 locations of a single forbidden pair with 1,000 controls on. |
| `python3 checks/check_activity.py` | Meter and interruption checks with synthetic activity, including unavailable readings. |
| `python3 checks/read_return.py --demo large` | Local example of reading a summary. Use `--demo small` for the 640-panel comparison. |
| `python3 checks/read_return.py --file Ada-return.json` | Reconstruct selected proposals and the result of the follow-up on your return. No writes to Drive. |

## Guide to the files

- [Original comparison](plan/PLAN.md), [hand deductions](plan/ADDITION.md), amendments [1B](plan/PLAN-1B.md), [1C](plan/PLAN-1C.md), [1D](plan/PLAN-1D.md), [release checks](plan/release-note.md) and [hardware measurements](plan/measurement.md). The original 640-panel pilot used a 64-panel cycle at fixed size. The Colab schedule uses 80. Do not mix their counts.
- Follow-ups in order. [One active list](plan/SINGLE.md), [an attempt after a refusal](plan/AFTER-REFUSAL.md) and [testing groups](plan/GROUPS.md). Earlier results were known at each named step.
- [Local checks and limits](records/README.md). The compressed JSON files contain one record per examined panel. The scripts regenerate the larger state tables from the stored inputs.
- Earlier research. [The question of combinations](theory/Must-Ada-list-every-possibility.pdf), [sources and qualifications](theory/Ada-combinations.md) and [original agenda](theory/Ada-next-session.md). These are earlier documents. Their proposed tests are distinct from the specific implementations here.
- `SHA256SUMS` lists the contents of the release. From the extracted directory run `sha256sum -c SHA256SUMS` where available. The research package contains no private notebook.
