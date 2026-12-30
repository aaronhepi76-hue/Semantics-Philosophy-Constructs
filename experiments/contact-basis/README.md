# What could a later reading change?

30 December 2026 · [Research report](../../reports/candidate-basis/README.md) · [Question](../../agenda/candidate-basis.md) · [Plan and pre-run repairs](../../agenda/candidate-basis-test.md) · [All studies](../README.md) · [Checksums](SHA256SUMS)

## One worked case

Four positions receive signals 0,1,0,1. Each signal occurs on one item with covered value 0 and another with value 1. We give the recipient that law and a way to tell the arrivals apart. Before any covering is removed, it connects 1 with 3 and 2 with 4. The first covered value turns out to be 0. A 0 pulse is now blocked at 3. A 1 pulse gets through. Both still get through at 4. With signals 0,1,1,0 the outcomes at 3 and 4 exchange.

The [record](evidence/arrivals.json) under `edits` lists which earlier places entered the count at 3, including 3 itself. The entries `"1"` and `"01"` in this record mean that only 1 can pass or that either kind can pass. Indices in this guide and the worked record start at one. Internal Python array offsets start at zero.

| Change before revealing the first value | Uses the written connections at 3 | Computes again from signals at 3 |
| --- | --- | --- |
| Ordinary 0101 | 1 only | 1 only |
| Replace just the connections by those from 0110 | Either | 1 only |
| Restore | 1 only | 1 only |
| Replace just the saved signals by 0110 | No signals remain in this recipient | Either |
| Restore signals | No signals remain | 1 only |

Both [receivers](evidence/device.py) construct the pattern on arrival. One erases the signals at closure. The other keeps them and ignores its stored pattern at use. The examiner changes the same register in each. Neither recipient can tell which order the objects actually came from. A supplied overflow test can block every place on contradictory assertions. It is a separate use of counts from all blocks.

## A second way to make the connection

The [gate assembly](evidence/circuit.py) uses only fixed applications of one two-input Boolean operation, retained bits, constants, wiring and separately supplied inlets in its receiver steps. Here the later pin is always at 1. Arrival four clears the first signal while writing the last comparison. After the pin, further pulses use the written enable bits. The procedure cannot consult a stored history of all signals.

In [the record](evidence/circuit.json) `links` gives the comparison of 1 with 2, 3 and 4 in that order. Here each two-bit `passes` string lists pass flags for pulse 0 and pulse 1. Thus 01 passes only 1. For pin 0, replacing delivery 010 by 000 changes the third place from 01 to 11 and leaves the others unchanged. The substitution 000 could never arise from balanced arrivals. Replacing 010 by another ordinary pattern, 001, also changes the fourth. Restoration restores the response. Across six records, two pins at 1, four places and two pulse kinds the 96 ordinary results matched the possible orders. There were 36 one-line changes with the predicted effect.

A separate counterexample corrects an overstatement from the [first proposal](../../agenda/candidate-basis-test.md#changes-before-the-run). Depending on its destination, a single toggle can make both sinks equal to the input. Reuse cannot be inferred from observing two dependent results alone.

## Which information was required?

The [external check](evidence/arrivals.py) tries each permutation of distinct departures under each of two naming conventions. It then conceals any subset of the true values to calculate permitted results. Only an examiner has these orders. All incompatible assertions are tested separately by taking the missing combinations of pins. The data are counts of cases, with no sampling probabilities.

| Per recipient | Four places | Eight places |
| --- | ---: | ---: |
| Distinct signal records | 6 | 70 |
| Orders with convention, including repeats of the same visible signals | 48 | 80,640 |
| Compatible partial assignments across records | 294 | 277,830 |
| Incompatible assertions across records | 192 | 181,440 |
| Tests of individual local pulses | 3,888 | 7,348,320 |
| Different actual closure states, stored grouping | 3 | 35 |
| Different actual closure states, recomputation | 6 | 70 |

All patterns are presented in increasing order of address. For one specified signal record per size and device, every one-pin extension of every partial assignment was also checked for convergence of the full stored state, giving 216 and 34,992 transitions respectively. This is not exhaustive enumeration of all orders for all signal words. By inspection, each assertion writes its one new entry and recomputes from the accumulated pins, with no dependence on their order.

With four places no further reading requires only one state. One possible reading requires three. With eight places either zero or one requires only one. Two require 35. Every pair of distinct divisions, 3 pairs at four places and 595 at eight, has a common compatible continuation exposing the difference. Both recipients were built for *all* partial assignments, so they can have more states than necessary for a restricted job. [Proof for arbitrary counts](../../papers/a-grouping-made-before-use.md)

The predicted loss under a changed rule occurred. On signals 0101, a changing convention gave actual values 0101 in order 1234. Reusing sources in order 1313 gave actual values 0000. The unchanged recipient suppresses the actual 0 at 3 after receiving 0 at 1. It can therefore misapply a locally correct calculation when its provisions fail. Its reaction does not amount to discovering that failure.

## Checking the memory and path arguments

For each nonempty subset of the eight binary triples the [examiner](evidence/necessity.py) computed the minimal exclusions, then independently filtered the full triples by all admitted pins. For each limit and job it compared 32,385 pairs of preparations and checked 255 × 64 possible directed networks. The exact criterion for when a difference must survive and the path criterion matched the direct calculations throughout. See [the record](evidence/necessity.json) and [the proofs](../../papers/which-parts-have-to-communicate.md).

| At most this many later pins | States required for either job | Sufficient networks among 16,320 compatible cases | Sufficient networks among 16,320 conflict cases |
| --- | ---: | ---: | ---: |
| 0 | 27 | 16,320 | 16,320 |
| 1 | 165 | 7,942 | 6,722 |
| 2 | 255 | 6,210 | 4,810 |
| 3 | 255 | 6,210 | 4,810 |

The last two columns count preparation and network combinations. A single network can occur in many such combinations. The direct test identifies two histories that look identical from all reachable inputs yet demand different contents. The comparison uses settled results and gives the recipient no signal that all the inputs are in.

[Working network](evidence/delivery.py) · [Delayed deliveries and controls](evidence/delivery.json). Each site receives the restrictions at installation and hears subsequent pins only locally or by directed delivery. The directed cycle passed 20,655 runs, all 255 preparations and all 27 partial assignments under three schedules. At even parity with 1=0 and 3=1, site 2 still admitted both values after the first relay step. Delivery of the second pin left only 1. With the path absent it stayed open. With the path restored on a fresh run it settled at 1. For equality of 1 and 2 with 3 free, an isolated third place worked on all 51 compatible runs and missed the conflict in all six incompatible runs. Adding a route from 2 to 3 brought the conflict to 3 as well. These executions do not exhaust delivery schedules.


## Application to the earlier light records

[Separate proposal](../../agenda/basis-lights.md) · [Examiner](evidence/lights.py) · [All 16 permissions](evidence/lights.json). The [earlier independent walks](../../verifier/reference_motion.py) reproduced the recorded possibilities and observations for all 6,441 lines from 7,269 walks of the pair. The [archive](../what-changed/evidence/records/motion.jsonl.gz) is unchanged. Tags include place and count. With four separate sets to maintain and no permitted further pin, 230 states suffice. With permission to pin the visit at just one specified place the number is 280. With permission to pin the comparison at even one place, or to pin either visit, it is 308. The calculation compares 47,278 pairs of distinct sets of reports for each permission. It retains the initial displays in the comparison and requires a **common** feasible continuation.

Numbers 6100 and 3953 are the predicted journeys. A disclosure of above at the lower place forces returning at the higher place in 6100 and new there in 3953. The reflected examples are 1132 and 3026. Each fixed visit permission reproduces precisely the earlier corresponding partition into property sets plus one fixed association. The 16 groups still unresolved under each are a repeat of [an earlier result](../../verifier/Pairings.md). The former recipient was never given these pin contacts.

## Repeat

From the repository root, Python 3.11 or newer, standard library only, with assertions enabled.

```sh
python3 -ISB tools/replay.py contact-basis
```

The five scripts `necessity.py`, `delivery.py`, `circuit.py`, `arrivals.py` and `lights.py` each print the corresponding JSON. The replay stages the two earlier inputs for `lights.py` and compares each output byte for byte. All other steps use this directory alone.

### Optional second grouping implementation

[Blood comparison](evidence/views.py) · [Record](evidence/views.json) · [Build instructions](../../tools/blood/README.md). The ordinary replay requires no Blood compiler. To repeat this additional check, build the existing sweep and run the following from the repository root.

```sh
python3 -ISB experiments/contact-basis/evidence/views.py tools/blood/lights/sweep
```

The program uses the same predicted path sets and the same directly calculated targets. It sends the packed views to the existing compiled [sweep](../../tools/blood/lights/sweep.blood) as 26 batches with 74,226 rows in all. The two remote fields can vary. The remaining two optional fields are constant. The 416 mask results therefore include repetitions. All group counts, counts of conflicting groups and first discrepant row numbers matched the Python calculation. All 168 returned pairs were checked against their rows. This checks the grouping step only. No timing conclusion about these new cases was drawn.
