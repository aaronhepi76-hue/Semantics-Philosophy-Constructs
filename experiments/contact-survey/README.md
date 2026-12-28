# Why all nineteen readings mattered

[All studies](../README.md) · [Paper](evidence/Why-all-nineteen-readings-mattered.pdf) · [Text](evidence/Local-findings.md) · [Plans](evidence/plan/PLAN.md) · [Records](evidence/records/README.md) · [Colab notebook](evidence/Ada-Colab.ipynb)

## What is being compared?

An extra restriction can be invisible in **every test of two controls**. Imagine that P, Q and R together prevent a block. Any pair by itself allows the block. If later readings require all three, an operation relying on pair contacts alone can still allow an ending of 1 when the device excludes it.

The designer supplied the devices, possible sources, stable values, access to a reset copy, and operations for recording, combining and applying restrictions. The recipient registers the pair replies and prepares settings before the examiner checks all states. The examiner knows about the extra group. A change detectable in this comparison does not show that the recipient discovered the rule.

- In [panel 73](evidence/records/one-list.json), removing arrival 12 alone leaves the exclusion in place. Removing any one of the other nineteen lets a 1 through. Every connection in the original calculation concerns at most two variables.
- [Two proposals failed](evidence/records/worked-contacts.json). An investigator supplied the third attempt. A [later procedure](evidence/plan/AFTER-REFUSAL.md) reached a working setting from refusals on a reset device. Check [what it kept](evidence/records/after-examples.json). The initial choice, freedom to test other settings and rule that adding controls cannot cancel a refusal matter here.
- Moving a single forbidden pair across [all 499,500 placements](evidence/records/placements.json) changed the grouped procedure's contact count from 21 to 39. The count includes the first attempt. No universal bound on the cost of perceiving follows.

## Reading a running survey

A panel specifies **one arrangement** and an ordered set of readings. A list says which readings are still in force. A panel with 20 readings has 1,048,576 such lists. “Expose an extra restriction” counts a panel once when at least one list permits a final 1 under the pairs and loses that possibility on the second device. Two attempted settings failing is weaker. Repeated, related and deliberately constructed cases cannot estimate prevalence.

Panel numbers start at zero. A message saving panel 78 in progress means 78 earlier panels are complete. A tile is a chunk of that panel. A partial save can be newer than the last complete summary. Activity samples measure busy time. The tuning rate excludes auditing and saving. No measurement is a score for Ada.

The [launch and recovery guide](evidence/README.md) describes single-writer operation. Use a copy of a committed summary with [read_return.py](evidence/checks/read_return.py) to reconstruct selected cases. This does not check the full batch chain. The running instance and its mutable files stay outside this edition.

## Scope and replay

Run `python3 -ISB tools/replay.py contact-survey` from the repository root for the independent single-list and placement checks. The [extra CPU checks](evidence/README.md#reproduce-the-work) use NumPy and PyTorch. The stored pilot uses a fixed seven-control size. The hosted schedule cycles through 80 panels across ten sizes. Keep the two populations separate.

With those dependencies installed, run `python3 check_prefix.py 80 --seed 2801` from this directory. The [schedule check](check_prefix.py) reuses the case generator and pair calculation. It tests each possible way one member of the extra triple could be off, then takes the union. It reads no live files and cannot establish what a particular device has saved.

## Check a saved copy without writing to it

Take one copy of `study-start.json`, `Ada-return.json` and the corresponding `batches/` folder. Preserve subdirectories. The summary names a complete interval. A newer partial or later batch need not belong to that interval. In this study directory, with the CPU dependencies installed, run

```sh
python3 -B verify_snapshot.py /path/to/copy --check-panels
python3 -B evidence/checks/read_return.py --file /path/to/copy/Ada-return.json
```

[verify_snapshot.py](verify_snapshot.py) checks the identity, sequence, integrity, cumulative counts, most recent session and last complete batch against the summary. It never invokes a writer. The optional flag also regenerates each panel and rechecks list and state counts and whether a list exposes the restriction. It does not enumerate every state again. The second command only examines the selected examples. The [tests](test_verify_snapshot.py) use temporary synthetic data.

If a required batch is missing or differs, keep the original files. Check the same interval again after syncing and investigate a persistent difference. Never combine cumulative totals from successive snapshots. Keep a changed seed or study version separate.

## What came before

1. [What does Ada need to keep?](evidence/theory/Ada-next-session.md) · [PDF](evidence/theory/What-does-Ada-need-to-keep.pdf). This plan includes a continuing two-sample comparison that the survey does not carry out.
2. [Must Ada list every possibility?](evidence/theory/Ada-combinations.md) · [PDF](evidence/theory/Must-Ada-list-every-possibility.pdf). The PureOne and Aelyxune examples motivate different comparisons under different access conditions.
3. [What has to stay connected?](../connected/README.md) gives the earlier delayed-sample case. Whether a later sample really refers to the earlier occasion is material to both lines.

In this public edition the two private source links in the companion text, its reading copy and the notebook commentary are replaced by titles. All executable notebook cells are unchanged. The first planning PDF is included here too. The inner inventory identifies this public copy. The deposited results are CPU records.
