# What did the old receiver have to pass on?

[Readable account](../../reports/next-operations/README.md) · [Proofs](../../papers/before-the-next-movement.md) · [Question](../../agenda/next-operations.md) · [Plan, objections and reopened checks](../../agenda/next-operations-test.md)

Run from the repository root with Python 3.11 or later. No external libraries, files, downloads or training are required.

```sh
python3 -ISB experiments/movement-words/evidence/demo.py
python3 -ISB experiments/movement-words/evidence/demo.py bbb
python3 -ISB tools/replay.py movement-words
```

The first demonstration uses labels 0, 1 and 3. In both settings the actual driver is 0. A reading on W moves from just after to just before the ninth operation. All three directions remain possible in one setting, only 0 and 1 in the other. The two movements b then b leave both open. A following a gives open and 3. A third b would leave both open. Try any finite string of these two commands as the argument to [demo.py](evidence/demo.py).

## Recipient and boundary

[The donor](evidence/source.py) checks the source identities of three files from [new-switch](../new-switch/README.md) before use. The donor receives serial contacts, with no transmission of the true controller or sample times. It has the earlier change and reversal rules, no hidden reversals, and distinct stable lines. The recipient is offered the source's reply about all starts **with** the indication of whether any may lie elsewhere.

[recipient.py](evidence/recipient.py) compiles backward tests from the supplied finite operations. At delivery it records the outcome of each test, then the continuing reader only copies entries according to each command and reports fixed, open or conflict. The ordered inventory and the rules are fixed for a comparison. It rejects explicit incompleteness, an invalid form, a changed contract or a test pattern impossible on the declared site inventory. The receiving boundary temporarily intersects the asserted regions and checks whether the resulting set regenerates the pattern. This can reconstruct the original set in the fully distinguishing case. It is discarded before continuing. The check permits any subset of the declared sites, including conflict. It does not check separate restrictions on which subsets can be initial. A false claim that a list is complete can pass unnoticed. Transmission assumes a trusted reporting law. This is a small in-process comparison of data access. It supplies no protection against a part deliberately reaching around its interface.

## Records

* [delivery.py](evidence/delivery.py) → [actual deliveries and copies](evidence/delivery.json). Every nonempty set on one through eight controls, the complete three-position comparison, loss on saving one chosen representative, source cutoff, and whole transmissions on two and three lines. The first change to the final action uses a differing register whose two values correspond to attainable states. The final command also copies that register to a second entry. The later address alone does not identify the earlier path.
* [forward.py](evidence/forward.py) → [partitions, counts and controls](evidence/forward.json). A separate procedure advances every subset, groups it by its reply and then separates groups according to the replies after each further step. It works to stability on the whole site set before restricting to legal starts. Compared the implementation's updates at every state and classes by depth for 288 single movements and 66,282 ordered movement pairs through four sites. The 65,536 four-site pairs include 1,872 distinguishing all seven nonempty subsets of the first three starts by two steps. The numbers requiring 9, 10, 11 and 12 continuing states were 240, 1,224, 336 and 72 respectively. Also checked all 256 ordered pairs of relations on two sites, every one of 512 relations paired with identity on three sites, the joint and cyclic reports and the later split of starts formerly indistinguishable.
* [digits.py](evidence/digits.py) → [constructive witnesses](evidence/digits.json). 711 constructions with varying numbers of command names and extra positions. For 14,556 specified words every other start ended together apart from the named start, allowing the trivial one-start case. Tried every shorter word on each construction. The reader also handled the constructed examples through eight starts. The extra-position binary construction was checked for continuing states on three through twelve starts.

[Additional checks after version 131b65e](../../agenda/next-operations-test.md#after-the-initial-run-at-131b65e) corrected a claim about invalid transfers. The original version accepted properly shaped impossible patterns. Of 256 patterns in the three-site example the revised intake accepted exactly the eight possible ones, counting conflict. It also checks the original continuing reader after the donor changes. See **followup** and **three → split** in [delivery.json](evidence/delivery.json). The two split patterns test wiring and cannot be reached by a legal transfer.

A test that found two different replies from identical transfer registers under the same commands would defeat the sufficiency claim. An early full distinction would conflict with the length bound. An erroneous delivery or extra input would instead threaten the claim about the implementation. The tests found none of these in the indicated ranges. They share a site numbering convention. The arguments beyond the finite ranges are in the paper. The operations, their meanings and the output rule were all supplied.
