# When the copies agree

[Subsequent checks on the saved survey](return/README.md) · [What reached the others?](../../reports/four-adas/what-reached-the-others.md)

[One-cell Colab notebook](evidence/Ada-evolving-groups.ipynb) · [Identical text to paste](evidence/Ada-evolving-groups.py) · [Step through one example](../../reports/four-adas/When-the-copies-agree.html)

[Question](../../agenda/four-adas.md) · [Mechanism](../../agenda/four-adas-test.md) · [Exact record](../../agenda/four-adas-record.md) · [Reunion](../../agenda/four-adas-copies.md) · [Fresh comparisons](../../agenda/four-adas-fresh.md) · [Bound](../../papers/when-a-fourth-part-matters.md)

## Run in Colab

Upload the notebook, choose an NVIDIA GPU runtime and run the one cell. Allow the Drive mount. The default 0 hours continues using the selected GPU until you stop it or Colab disconnects. Set SESSION_HOURS to a positive number to target a shorter session. No billing data are available to the cell. Stopping work in a cell may leave a paid runtime allocated. Disconnect it when finished.

Use only one running writer per folder. To continue use the same notebook with the same label and seed. The cell creates a separate folder under MyDrive/Fable-Emergence. It prints the exact path. It installs a matching CuPy package in the runtime if missing. No other files are needed from this project. No automatic sharing is enabled.

- The first checkpoint follows the first completed batch. Further saves target 60 seconds. Change CHECKPOINT_SECONDS between 10 and 3600. CPU checks, device calls and saving can extend the interval. Stop normally to request a final save. If interrupted, a cut-off batch is repeated.
- Give a reader read-only access to the new run folder, or send Ada-live.json for a first reading. The small file includes new and cumulative counts for each configuration, the time of the save, example keys and a trace from the actual interval. Ada-return.json gives the detailed distributions. Each new archive block retains both the interval and the accumulated results.
- Before counting cases the GPU must reproduce 43 CPU references, varied offers, alternate batches and exact-copy controls. The two CPU implementations and the CUDA source can be tested here. Live GPU execution, Drive synchronisation and costs are separate observations. CUDA event time divided by elapsed time is a duty measure. It does not measure the percentage of hardware occupied.
- If the directory contains a gap, a conflicting writer, an incompatible header or a damaged ending, pause and verify the files and Drive sync. Keep every branch. Never add competing totals. Full recovery rereads every archived payload. Normal recovery checks names, ranges, parent links and the two latest payloads. Neither can disprove an invisible rollback of the whole folder. Keep an earlier return for independent comparison.

## What is counted

One case fixes group size, ordinary memory, local differences, base rule and histories. All positions see the same outside contact at each step. The designer gives each site a choice of two predecessors and a bit that can change its next response. Both settings can change during life and be transmitted. The group has no target. We follow four ways of combining two parents' settings with four matched conditions for 64 generations. Only PP and QQ are actual continuations. The other two combinations are interventions.

A case contains six founding histories and 16 lines of 64 descendants. Ordinary memory resets at birth. The private read takes one of two offered values after the final contact. Record the two real lines splitting separately from a reversal in the two experimental crosses. The first is dependence of an act on an earlier history. In the second the two real lines agree. We supply the private read and the form of the possible changes.

The live stream covers 4, 8, 16, 32 and 64 members, 2, 4, 8 and 16 ordinary bits and two rule arrangements. In this order each group description gives member count, ordinary bits and family. The two additional binary settings give at most four times as many mutable conditions per member. The 40 configurations reuse case numbers deliberately. One complete sweep visits 32,768 new keys in every configuration. Compare matched ranges. Never treat the counts as independent samples of all possible systems. Case keys begin at 1024. Higher 32 bits change the history key without creating new base rules beyond the 32-bit rule space.

Where family zero has more members than ordinary settings, the smaller equivalent ring supplies the control for perfectly repeated birth variations. Check agreement in both conditions without birth variation. Record the gains and losses at age 64 under varying births. The local check additionally compares explicit repeated and rotated eight-site rings.

## Local evidence

[Fixed periods](evidence/periods.json) · [Eight-site disruptions](evidence/copies.json) · [Initial comparisons](evidence/discovery.json) · [Reserved cases](evidence/reserved.json) · [Fresh detailed checks](evidence/fresh.json) · [Independent paired calculation](evidence/paired.json) · [Interventions](evidence/interventions.json)

These files are CPU calculations. The GPU notebook runs a separate survey. The independently computed CPU results are used to check the GPU before processing that survey. Local software emulation cannot establish that a particular GPU or Drive session ran.

## Inspect a saved copy without writing to it

From the evidence directory, with Python 3.11 or later and NumPy, use a downloaded summary or a static copy of a run folder. The reader loads the known local notebook version identifier, never a program supplied by the run directory. File timestamps can reflect a restart. The interval's own capture time, device, head and end identify what was already saved.

```sh
python3 -B read_return.py /path/to/Ada-live.json --groups
python3 -B read_return.py /path/to/Ada-return.json --previous /path/to/older.json
python3 -B read_return.py /path/to/run-folder --archive --replay all
```

The first command checks the small file, scheduled counts and the exposed first generation. A summary by itself reports the last 32 heads. The second command checks the earlier head is listed and gives the changes since that save. For a longer gap use the third form with --previous. It checks every named block through the saved cutoff, recomputes the totals from the intervals, verifies the selected examples accumulate in order and reruns each of the cumulative first examples in the pinned return from key and seed. Snapshot comparisons alone cannot exclude a hidden branch, confirm mounting success elsewhere or verify every individual GPU computation. If a running folder changes while being copied, pin the return first and retry missing files. Keep later blocks out of the counts.

### How to read the numbers

The three fields of each group are member count, ordinary bits per member, family. Group indices are zero based. In the compact file, fields describes the columns of groups and latest_groups. A case counts once per group. The 16 experimental lines within it are related. In repeats each of the two sets of six counters is in paired_fields order, birth variation alone then birth variation plus lifetime change. Only groups in family 0 with more members than ordinary settings have such comparisons. Here copies means that every corresponding site in every copy receives the same birth variation. The other arrangement uses the full site number. These particular counters describe age 64 and merger by the end of age 16. Cumulative snapshots overlap. Compare their difference, never their sum.

In Ada-return.json each row in block.totals or block.delta has the following contiguous fields.

| Entries, starting at zero | Meaning |
|---|---|
| 0 | Completed comparisons |
| 1 to 8 | Histogram of splits between the two founding histories, bits for isolated, fixed, changing, in that order from the low bit |
| 9 to 15 | Founding counts named by fields.parents |
| 16 to 271 | 4 conditions × 4 ages × 16 private act patterns |
| 272 to 335 | 4 ages × 16 combinations of which conditions split the actual PP and QQ lines |
| 336 to 607 | 4 conditions × 4 ages × 17 counts named by fields.observation |
| 608 to 619 | Birth alone then both, with the six fields.pairs counters each |

The last dimension varies fastest. A split compares PP and QQ. The ancestral reversal patterns 6 and 9 have no such split. Local settings refer to the named generation unless the name also says cross. Inventory and matched counts always concern the founding cross, before its first birth variation. Quiet means no difference anywhere in emitted pulses in that lifetime. A comparison with a quiet first lifetime can still have later differences. See [the word definitions](../../agenda/four-adas-record.md). Examples are the earliest scheduled cases of named kinds, including an unselected first example. They are neither a random sample nor a measure of frequency.

## Reproduce the work

From the repository root, run `python3 -ISB tools/replay.py four-adas`. The standard replay recomputes the fixed enumeration, the disturbance comparison, selected interventions and all 256 fresh comparisons with eight-site controls, then checks notebook identity and table accounting. It uses only the Python standard library. The live survey remains separate. Run the optional checks below in a disposable copy of the evidence folder.

```sh
python3 -B -m unittest test_reference test_return
OMP_NUM_THREADS=4 python3 -B test_cell.py
python3 -B fixture.py | cmp - fixture.json
python3 -B paired.py --verify | cmp - paired.json
OMP_NUM_THREADS=4 python3 -B panel.py discovery --parallel | cmp - discovery.json
OMP_NUM_THREADS=4 python3 -B panel.py reserved --parallel | cmp - reserved.json
g++ -std=c++17 -O2 reunion.cpp -o reunion
./reunion
g++ -std=c++17 -O2 paircheck.cpp -o paircheck
./paircheck
g++ -std=c++17 -O2 check_host.cpp -o check_host
./check_host
python3 -ISB compile_cuda.py compute_75 sm_75 sm_80 sm_89 sm_90
```

The optional checks use NumPy, a C++17 compiler and Linux. The two panel commands use OpenMP with --parallel. Omit it to run the portable build. The cell test substitutes a CPU kernel for the device to exercise the actual collection code with tiny batches. The host check executes the unchanged CUDA source with simulated lane communication, separately from that CPU kernel. The final command uses NVIDIA's NVRTC library, optionally located with NVRTC set to its path. Compilation and emulation cannot certify hardware execution. The first C++ enumeration writes cases.tsv into the current directory and the second program checks that file. The source notebook can be regenerated with `python3 -ISB build.py`.

[Full interpretation](../../reports/four-adas/README.md) · [One-file reader](../../reports/four-adas/Read.html)
