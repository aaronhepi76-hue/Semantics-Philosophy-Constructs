# Can Blood help us test an idea quickly?

30 December 2026 · [Plan and extensions](Plan.md) · [Raw measurements](measured.json) · [Blood 0.0.26](https://github.com/anomalyco/blood/releases/tag/v0.0.26)

**Yes, for repeated checks on an already defined family of cases.** I would keep
the Python checks as an independent reference and use the compiled tools here
when searching many alternatives or looking for a reproducible counterexample.
The project still runs without Blood. None of these times is a goal for Ada.

## Did we save time?

The [light records](../../experiments/what-changed/evidence/records/motion.jsonl.gz)
contain 6,441 inputs. Count pairs of inputs that look the same under a proposed
summary and require different complete answers. The pair scan tests two summaries together. The grouped Blood count takes one pass for each.
With changes of strength and visits kept separately, there are 1,318 such pairs,
in 42 ambiguous groups. Adding the local pairings at a place that distinguishes
the two sets when both vary leaves zero. Deliberately assigning line 2719 the
retained label of line 87 leaves eight. The original file is unchanged.

| Work | Python | Blood |
| --- | ---: | ---: |
| Check all 20,740,020 pairs on prepared inputs | 673.03 ms | 18.07 ms |
| Count by grouping those same inputs | 31.61 ms | 1.79 ms |
| Read the compressed file and count by grouping | 87.87 ms | 8.69 ms |
| Check 16 different selections on a prepared table | 19.70 ms | 3.10 ms |

Medians of 11 runs, on one shared Linux x86-64 host with an AMD EPYC 9V45,
Python 3.12.14 and Blood 0.0.26 with Clang 19.1.7. Each of the first three
rows includes fresh processes. The last gives Python an already running
interpreter and decoded rows. The Blood program starts anew and gets packed
rows. Grouping alone in an already running Python took 4.06 ms on prepared
rows. The compressed comparison includes reading the file, decoding it and
calculating the answers. The Blood path includes two processes and the bytes
passed between them. Its specialised reader builds compact numbers, whereas
the Python reference constructs sets of tuples. They agree on all 19,323
labels. These are comparisons of implementations on these data. They do not
establish an inherent speed ratio for the languages.

**Where a rewrite can lose time.** Preparing data in Python and then using
the Blood pair scan took 98.42 ms, more than doing the whole grouped
calculation directly in Python. The two binaries for the fast archive route
took about 1.30 seconds combined to build once with an existing toolchain.
That cost alone is roughly 17 repetitions of the measured saving. Installation,
writing the translation and checking it cost extra. Once built, rerunning an
unchanged result by itself has little research value.

## Can the same tool test different proposed records?

Yes. [The sweep](lights/sweep.blood) checks all 16 ways of keeping four
optional fields alongside one required field. In this use the required field
is the two sets, each option is an earlier display, and the target is the
complete relation. Only the four selections containing both displays 1 and 2
suffice on the archive. For the other twelve the checker returns a pair of
line numbers. Python independently checked every witness against the original
fields. All group counts matched [the earlier calculation](../../verifier/recovery.py).
Changing every label by a one-to-one substitution preserved the results. The sweep build took 587 ms, about 36 times the saving on one prepared table.

The tool accepts 1 to 65,535 rows via standard input. Each row is six
unsigned 16-bit little-endian numbers in order, one required label, four
optional labels and one exact answer. Equality in a column must mean exactly
the intended equivalence. A constant label can stand for an unused field.
Output gives the subset number (bits 1, 2, 4 and 8), number of groups,
number of conflicting groups and two one-based row numbers, or 0 0 when none
conflict. This is for one exact answer per row. When several answers are
acceptable in a case use [the original checker](../../verifier/README.md).
In that setting even agreement on every pair can miss a conflict.

### Can a wrong program also pass?

Yes. The fourth display is redundant here. Moreover the selected view and
the answer have identical equality labels throughout this archive. Ignoring
the fourth field or copying the answer into the selected column could escape
the original comparisons. Additional controls require every bit of each of
the six input columns to matter separately. A synthetic file reverses the
pairings while the chosen local information stays unchanged. The chosen
place deliberately fails the condition for recovery. The local view stays
the same and the answer changes. These checks of the software use artificial
inputs outside the movement study. They add no new observation by Ada.

## Can it find a short counterexample?

With at most two kinds of mark, let AB give 0 in one history and 1 in
another. Both summaries still leave the comparison convention and the
relation of A to C open. Give BC the same 0 in both histories. Now A and C
agree in the first and differ in the second. The receiver prepared left and
right respectively. Both eventual readings were 0. Checking just the last
reading would miss the distinction.

The [model checker](marks/search_tests.blood) found this two-stage example,
also finding a difference for three kinds. With the first bit kept as well
it exhausted all 13 states and 12 transitions for each bound. Stopping after
one step produced a bounded verdict. Only the second stage can change the
tested conclusion by construction. The order, fixed references, law and
comparison between two histories are supplied. The original machine retains
candidate states. This refutes a proposed replacement for its memory.

In a separate deliberately false claim, two equal signals would imply A and C
agree for every tested bound. Blood reduced a failing bound of four to three
with both signals 0 and reproduced the failure. If zero means difference,
three distinct marks suffice to break the claim. Shrinking alone does not
establish a minimum. With at most two kinds, A and C must both match B or
both be the only other kind. That establishes the boundary for these signals.

In three fresh package copies the first five tests took a median 1.10 seconds.
An unchanged call reused two direct tests and executed three model searches,
taking 425 ms. An edit to one expected answer failed the affected test, with
one unrelated test reused. Restoring the source passed. Forcing all five to
run again with warm compilation took 328 ms. The small trial shows selective
reuse, with no resulting time advantage established. Direct enumeration of
the mark examples alone took 24 ms in a fresh Python process. It does less work
than the five tests. The existing Python tools already support several kinds
of search.

## Repeat

From this directory, Python 3.11 or later can check both original inputs offline.

```sh
python3 -ISB baseline.py
python3 -ISB sweep.py
```

For the optional compiled trial use [Blood](https://blood-lang.org/) 0.0.26
and Clang 16 or newer on supported Linux. The compiler is early pre-alpha.
The package lock pins the official [verify library](https://github.com/anomalyco/blood/tree/v0.0.26/pkg/verify).
The first fetch requires network access unless cached. Thereafter the trial
runs on temporary copies with offline test and build commands.

```sh
(cd marks && blood pkg fetch)
python3 -ISB trial.py --repeat 11
```

To reuse just the sweep, run these commands from this directory. The second
line prepares the earlier example. Substitute a different table in the same
format to test another set of exact summaries.

```sh
(cd lights && blood build lights.sweep.main --release --offline -o sweep)
python3 -ISB sweep.py encode > cases.bin
lights/sweep < cases.bin
```

The full trial checks the printed witness, replay token, deliberately wrong
oracle, label changes, damaged input and all timings before returning JSON.
The pre-alpha output and token format are version specific. The release,
library and Clang binaries are not distributed in this kit.
