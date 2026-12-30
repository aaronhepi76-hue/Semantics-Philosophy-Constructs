# Which earlier arrival did the report concern?

30 December 2026 · [Question](../../agenda/without-an-address.md) · [Predictions](../../agenda/without-an-address-test.md) · [Challenge without measured time](../../agenda/without-an-address-order.md)

A report carries no place number. In these trials a settled address means the one earlier occurrence compatible with the accessible record and the supplied conditions. We check actual contributions to a later operation separately.

## Start with the inputs and the reads

Three arrivals A, B and C occur at ticks 0, 2 and 3. Each may report once after 4 through 7 ticks. Receipt times 6, 8 and 9 leave lists AB, BC, BC. On the last receipt, A alone is possible for the first. Both orders of B and C survive. Move the middle receipt to 7 and the first stays open.

[The transfer record](evidence/connections.json) starts here. A dash means inactive. The entries under `possible_origin_orders` come from the examiner. The entries under `installed_after_each_receipt` come from the receiver. Some invalid prefixes appear deliberately. A conflict suppresses all subsequent use. It cannot undo a previous operation.

The [local front end](evidence/stream.py) receives ticks, earlier contacts and anonymous bits. It measures ages. Compare the [timing device](evidence/delay.py) with the [device using earlier signals and counts](evidence/counted.py). A separate bank stores an arbitrary additional bit for each arrival. At a common activation every installed connection compares its report bit with the stored bit it reaches. `operands` and `old_bits` give the places and values actually fetched. `equal` is indexed by report and shows 1 for equality, 0 for inequality and a dash for no comparison.

[The interventions](evidence/connections.py) include `waiting_and_release`. Look for `raw_B_held_C`. At entry B, C and D meet the age test for receipt 3. Earlier reports require A and B. C is retained and the installed place is blank until receipt 5. Altering the pending destination to D before receipts 4 and 5 changes the later read to D. Changing the installed copy back to C restores C while the earlier alteration remains. In `extra_F` an independent use of F survives a block of C.

Under `installed_and_operands`, changing a selected bit changes its comparison. With equal bits, changing the connection can leave every visible comparison unchanged. A fresh calculation from the visible record agrees during ordinary use and ignores a change confined to the installed connection. Under `scope_changes` the third report can actually come from D if C reports one tick too late for the assumed range, or if E reports twice. The device receives identical contacts and still uses C. The alternative schedules fit the relaxed physical laws.

## Which checks belong to the examiner?

| Calculation | Independent comparison | What was checked |
| --- | --- | --- |
| [Timing and possible futures](../../papers/which-arrival-can-still-have-reported.md) | [Enumeration](evidence/timing_checks.py) · [Results](evidence/timing_checks.json) | All 280,592 records of advancing nonempty intervals on one through six places, including empty sequences and up to one excess report. Three extra empty-list checks. |
| [The paired count](../../papers/an-address-from-the-other-reports.md) | [Hidden arrangements](evidence/worlds.py) · [Clock trials](evidence/paired.py) · [Results](evidence/paired.json) | All 70 early signal strings and all 7⁴ canonical records. Also all timings obtained by permitting either tick for a lone report, for 459,270 inputs including the canonical ones. |
| [Required memory](../../papers/what-an-anonymous-report-can-change.md) | [Pairs of preparations](evidence/preparations.py) · [Results](evidence/preparations.json) | All 595 pairs of divisions across nine budgets and four jobs. A separate two-zero comparison at any adjacent pair. |
| Wider disjoint groups | [Bounded flows](evidence/pools.py) · [Direct checks](evidence/flow_checks.py) · [Results](evidence/flow_checks.json) | 200,902 comparisons across families, including three kinds, wider groups, missing reports and impossible records. Counts include overlaps between test families. |
| [Without measured time](../../papers/a-place-without-a-clock.md) | [Sender assignments](evidence/order_checks.py) · [Results](evidence/order_checks.json) | 207,210 ordered inputs with limits, including 21,147 unit-limit cases. All 4,964 reduced continuations on 133 feasible unit-limit inputs with a zero through three places. |
| What survived across inlets? | [Interventions](evidence/order_use.py) · [Results](evidence/order_use.json) | Ninety orders of two fixed words, three earlier changes, the joint change, actual uses and all initial permutations under the stated continuations for two through six kinds. |

The three timings 6,8,9 are examples in local units. The general interval enumeration instead supplies eligible lists. It checks 37,302 feasible nonempty prefixes, including intersections over their continuations. The last report is settled on entry in 17,706, can settle later in 3,692 and can never settle using further contacts of that form in 15,904. This classification belongs to the examiner. The operational timing device only retains candidates and releases connections. The physical future check uses 198 dated prefixes on two small early schedules.

In the paired case there are 1,575,000 complete hidden histories including the decisions to omit reports. They produce 119,990 feasible canonical records. Another 48,080 records conflict. The counting receiver agrees with the hidden histories on separate origins and separate values. On 45,136 feasible records it settles a value while leaving every receipt individually open. Counts are of records in this construction and have no frequency interpretation outside it. The additional examples for one through twelve copies per bit attain the predicted first possible settlement where one exists. The two extremes are examples of continued ambiguity. The proofs, rather than sampling more repetitions, cover all sizes.

The [extra grouping check](evidence/views.py) uses the 1,743 feasible canonical records for signals 01001101. It asks about the possible bits at G. Under mask 7, even after grouping by the timing, the timed list of all settled bits and places, every final separate origin set and the total count of zeros, 105 of 757 groups still disagree on the answer. Mask 8 includes all bits in order. [All sixteen results](evidence/views.json). The optional [Blood sweep](../../tools/blood/lights/sweep.blood) independently reproduced the group and witness calculations on these same labelled rows. It receives the examiner's answers, so it cannot check their physical derivation.

## Interleaved contacts

The [working recipient](evidence/interleaved.py) takes one letter or bit at a time. At most one zero is in scope. Any single earlier occurrence may report once. Each kind can supply a limited number of ones. In the central cases this limit is one. The marks can recur. They never arrive on the report inlet. No tick is supplied.

* In [the ordering record](evidence/order_use.json) look under `earlier_update`. The four columns keep the normal exclusions or restore A alone, B alone or both at the second one. A later read of C survives restoring A alone. Restoring B leaves the altered receiver open. Its state can then disagree with the unchanged physical possibilities. An empty read is shown as an empty string. The earlier available-place record can also be exchanged between two naturally reached states. The final use moves with it.
* The [independent examination](evidence/order_checks.py) takes every pattern of equal signals through four arrivals, interleaved with up to one extra report and at most one zero. For a kind occurring d times it tries every allowance 0 through d. Prefix visits include repetitions. On the smaller unit family, only the earliest new arrival of each **existing** kind needs to be allowed in a future. Only one one can use that kind, and the zero is already past. Move a later contribution to that first new place, or leave extra arrivals silent in the reverse direction. For the larger family, the 42,019 checks of constructed continuations do not by themselves rule out other successful continuations.
* `Subject.future()` reads the state for a separate examiner check. The apparatus never uses this forecast to install a place. The clock-free comparison reads the installed earlier place and tests its bit against literal zero. It has no need to recover a separate report bit. A second zero is outside this job. This restriction is separate from a contradictory input within the job.

## What reached the older device?

The first test in [connections.py](evidence/connections.py) uses an examiner's replay of the old device. It combines the recorded places with times and bits from the original contacts. It leaves the physical transfer open. This is distinct from the bank reads in the same study, which use the actual installed locations and stored bits.

In a [separately proposed follow-up](../../agenda/without-an-address-transfer.md), the [new relay](evidence/transfer.py) reads the installed place and retained bit at the first activation with a unique address. It sends this pair to the same continuing addressed receiver once. The two devices here receive identical copies of the early signals, in the same local order. The connection supplies this correspondence. No unresolved value or placement goes to the second device.

[Direct transfer outcomes](evidence/transfer.json). Altering the second retained bit when two reports settle together changes its delivery even though the opposite of the first would have supplied an ordinary answer. Altering an earlier bit after delivery changes what a fresh reconstruction would assert while the continuing recipient retains the earlier pin. Clearing the copy log affects only the original replay. The checks include 9,208 post-receipt stages on the 1,743 feasible canonical inputs for 01001101. On 1,078 complete input records at least one earlier place still permits an extra bit at the older device. This concerns the interface given, including the absence of unresolved content.

The follow-up also compares UX11YZ and U1XYZ1 before the common continuation 0XY11. At this earlier point the two natural states differ in availability only at B. A single exchange transfers the use of C under all 64 settings of the six stored bits, each delivered with its arrival. This further control permits an individually located first one.

The [retrospective check of the calls](evidence/readout.py) compares all 49 observed call lists with a second calculation that fills in the opposite value at the partner of every individually located report. [Results](evidence/readout.json). A value mask of 1 permits zero, 2 permits one and 3 permits either. The 1,014 count measures extra possibilities after projecting onto these calls alone, at a common comparison point with no arrival timing information beyond the calls. It differs from the 1,078 count for the specific recipient. This is a calculation on the records. No extra deduction was installed in the old device.

The same check preserves an additional one-bit example in which every one remains ambiguous. The common continuation 0YZ11 leaves D versus CD after the two prefixes shown in the record. A change to the stored availability of C alone exchanges a D read with no read under all 128 local bit patterns.

## Replay

From the project root with Python 3.11 or newer and assertions enabled run

```sh
python3 -ISB tools/replay.py anonymous-reports
```

The replay includes the original [addressed receiver](../contact-basis/evidence/device.py) at its saved identity. All other Python dependencies are inside this study or the standard library. Each script in the replay prints its matching JSON. To repeat the optional grouping cross-check with an existing [Blood installation](../../tools/blood/README.md), supply the compiled sweep path to `python3 -ISB experiments/anonymous-reports/evidence/views.py`. The ordinary replay needs no Blood installation.

[Study checksums](SHA256SUMS) · [Earlier addressed study](../contact-basis/README.md) · [Project home](../../README.md)
