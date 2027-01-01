# What the earlier machines actually did

1 January 2027 · [Question](../../agenda/using-a-repeat.md) · [The argument](../../papers/acting-on-a-repeat.md)

These are different constructions. All records below predate this inquiry and were inspected in the local edition 6db32fc. The selections are retrospective. No experiment was run.

## 1. A second zero can change what is counted

The [occasion apparatus](../../experiments/occasions/evidence/study.py) can sample and clear a detector. It can separately deliver the answer, deliver an earlier answer or deliver nothing. The apparatus supplies the opportunities. Only a delivery advances the [recorder](../../experiments/occasions/evidence/original/sense.py).

In [messages.csv](../../experiments/occasions/evidence/messages.csv), rows 9–15 counting the header, the first reading is zero. A flash comes after the middle opportunity. The last reading is one.

| Middle opportunity | What the recorder received over the whole passage | Old low count used at the rise |
| --- | --- | --- |
| A sample taken and lost | 0, 1 | 1 |
| A further sample delivered | 0, 0, 1 | 2 |
| A copy delivered without a new sample | 0, 0, 1 | 2 |

The count at the second zero increases although no change row is written then. The rise uses it. Neither this count nor these input values determine whether a new source sample was taken. The column called `mark_after_8` concerns the detector. The count `age_after_8` belongs to the recorder.

Each [level](../../experiments/occasions/evidence/original/sense.py) (sense.py, lines 109–132) starts at zero with age zero. The first zero already agrees with the level. The age could separate a never-used recorder from one with a delivered zero. The level comparison alone cannot. The routine increments the age on either zero. This does not show that it classifies one as first and the other as a repeat. See the [original plan](../../experiments/occasions/evidence/Before-the-checks.txt) and [prior analysis](../a-missing-occasion/delivery.md).

## 2. The same zero can do different work because it arrives elsewhere

Read the [four-inlet circuit](../../experiments/contact-basis/evidence/circuit.py) (circuit.py, lines 44–50) with the sequence 0011. Initially the four bits are 0000. The first zero agrees with the initial first bit. The first inlet selects storing that zero, leaving 0000. The next zero also meets 0000. This time the second inlet selects storing the agreement between positions 1 and 2. The resulting comparison survives. In [circuit.json](../../experiments/contact-basis/evidence/circuit.json), `records.0011.links` is 100.

The intermediate steps are deductions from the wiring. The record gives the final links. The inlet activated on each step was supplied by the apparatus. These four bits alone did not distinguish receiving a first zero from the beginning. A rule with the same old bits and a genuinely identical contact could not do both jobs.

A [slot](../../experiments/private-inlets/evidence/wider.py) (wider.py, lines 18–37) consumes a store instruction and can return to ready with exactly its old value and no outgoing message. The [host](../../experiments/one-machine/evidence/host.py) (host.py, lines 92–114) consumes the message from the inbox. This is an example read from a table. It does not establish a comparison in the slot. The slot is initially set to zero and then populated during installation. Do not infer that a particular published journey started by storing zero.

## 3. A current comparison can vanish from the comparing part

The first series of [What got stronger?](../../experiments/what-changed/README.md) used two sides. The [original plan](../../experiments/what-changed/evidence/plans/01-the-clicks.txt) separates place from individual. Here the subject is **the right side**. Zero means quiet in this construction. There is a distinct empty setting. A preceding positive indication can survive quiet.

Take [use.json](../../experiments/what-changed/evidence/records/use.json), `short.examples.A`. The right side gave 2 at step 25, 2 at 27 and 2 at 35. Before 35 the retained indications were 1 on the left and 2 on the right. Both versions also held a recording of the original input. The examiner made changes on copies after the earlier activity. The right side of the incoming pair at 35 was always 2.

| Earlier indications | Earlier recording | Receiver using saved indications | Receiver reconstructing them |
| --- | --- | --- | --- |
| Kept | Kept | Level | Level |
| Cleared | Kept | First | Level |
| Kept | Cleared | Level | First |
| Cleared | Cleared | First | First |

Restoration gives Level on the right throughout. See `saved.cross` and `replay.cross`, fields `now` and `restored`, or the [compact transcription](../../experiments/what-changed/evidence/Readings.txt). Clearing affected **both sides**. Isolation of the right argument follows from the [operation at each side](../../experiments/what-changed/evidence/listener.py) (listener.py, lines 92–119). The [examiner](../../experiments/what-changed/evidence/use.py) (use.py, lines 43–78) preserved the length of the recording by replacing its contents with quiet pairs when clearing it.

**What follows from the operation.** Compare the first two rows in the saved version. The earlier raw record and the preparation that separates the signals are identical. The [comparison](../../experiments/what-changed/evidence/prior/turning.py) (turning.py, lines 12–15) reads the old indication before replacing it. The arriving pair is 2, 2. Both sides therefore finish with 2, 2 in the two copies. Both append the same input to the same recording. The receiving part's entire retained state now agrees, although the responses just issued differ. This equality after the step is a deduction from the code. The saved table reports the responses.

What reached the investigator here was a different response. No further user of that response inside this recipient is demonstrated. In particular, a historically earlier 2 existed in the cleared case as well. “First” follows the absence of a usable reference in that route. Treating it as a report that no earlier click occurred would make it false in that case.

There is also an ordinary pair with no edits. In [the compressed table](../../experiments/what-changed/evidence/records/probes.jsonl.gz), the first line gives three quiet pairs and the second ends with a right 1. In both, take the second probe, a quiet left with a right 1. The responses are First and Level. The [probe order](../../experiments/what-changed/evidence/use.py) (use.py, lines 81–125) and [generation of earlier readings](../../experiments/what-changed/evidence/apparatus.py) (apparatus.py, lines 82–85) matter. The two earlier recordings differ in this ordinary pair, so it cannot establish equality of the whole retained state.

## 4. An internal recipient can use the result

In [A second use](../../experiments/second-use/README.md) a later mechanism admits certain pairs of a place and a signal. One check follows a moving continuation and can refuse another visit to a place on it. A different check tests whether this **pair** has already been admitted anywhere in the common record. The [operation](../../experiments/second-use/evidence/uses.py) (uses.py, lines 178–232) tests membership before inserting the pair. A duplicate can mark a plate. Both the tests and their order are supplied. See the [plan](../../experiments/second-use/evidence/plans/01-before.txt).

In [three.json](../../experiments/second-use/evidence/records/three.json), `examples.++.normal.log`, places are numbered from 0.

| Step | Admitted pairs | Previously admitted pairs among them | Plate |
| --- | --- | --- | --- |
| 1 | (1,r) and (4,s) | Neither | `......` |
| 2 | (2,s) and (5,s) | Neither | `......` |
| 3 | (0,s) and (3,s) | Neither | `......` |
| 4 | (1,r) and (4,s) | Both | `.r..s.` |

Compare the second part of `added_state` at steps 3 and 4. The six pairs in the common set are identical. In the corresponding `no_delivery` row, step 4 still reports both duplicates and the plate remains blank. In the first entry of `edits`, replacing r with s at place 1 on step 1 changes the ultimate plate from `.r..s.` to `....s.`. The second edit gives the same loss and restoration by altering the arrival at step 4 instead. Restoring r restores the original plate. The [procedure](../../experiments/second-use/evidence/late.py) (late.py, lines 39–112) puts that change after the earlier producer and before this recipient.

Here the earlier registration of a particular pair matters, the current pair matters and the transfer to a further operation matters. The common record need acquire no new member. The moving histories and plate are other parts of this machine. Their states can change. There is no basis for saying that nothing changed anywhere, that the plate remembers every occasion, or that both visits belonged to a single individual.

This is **recognition of any earlier admission**. Treating it as a comparison only with the immediately preceding admission would miss the two intervening steps. There is a stronger rival. Remember the last admitted signal **at each place**. Two moving histories each admit that place at most once under the gate, so on those admissions the last local signal suffices. We know which operation was installed by reading it. The ordinary gated behaviour alone would leave this rival intact.

The earlier archive already provides a separating example. In the same file, inspect `examples.++.no_gate.log`. At place 4, steps 1, 2, 3 and 6 admit s, r, r and s. Step 3 prints r there. Step 6 reports (4,s) as repeated and replaces r with s. The last admitted signal there was r. A rule comparing only with that r would leave the plate unchanged. This is a different continuation with the admission restriction removed. The inference concerns the common comparison on that stream. It does not attribute additional visits to the restricted case.

Treating the plate and click studies as one demonstration would give each machine an operation established only in the other.
