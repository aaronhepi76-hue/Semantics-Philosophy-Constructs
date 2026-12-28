# A clerk who may have been wrong to object

A clerk receives an arm reading. Can she tell the height of the water too? She has to answer two questions about the current tank. She can also look at a spare lamp, the catch or a side panel when offered. Each extra reading must do a specific job.

Run from this folder with Python 3.12 and assertions enabled. The program uses the standard library. It needs no service, model, GPU, account or earlier project file.

```sh
python3 -ISB demo.py
python3 -ISB demo.py --json
python3 -ISB verify.py
```

The first command prints two histories. The second shows each commitment, question and reply. The third starts fresh processes, recomputes both examples and checks the independent enumeration and interventions. To inspect just the second implementation run `python3 -ISB audit.py`. It imports none of the learner or shop code. It is another calculation by the same investigator on the same fixtures. It supplies no new empirical evidence.

## Follow one high mark

At opening, arm up and full always go together. The ordinary clerk uses an opening agreement on each order. She extends it to circumstances for which she has yet to check it. Both shops begin with the same book and give the same first answer. The table below names parts the clerk receives under arbitrary labels.

| Symbol | Examiner's meaning | If the bit is one |
|---|---|---|
| s4 | Arm | Up |
| s9 | Tank | Full |
| s2 | Catch | Engaged |
| s7 | Dry lamp | Lit |
| s1 | Side light | Lit |

For example, 11000 means arm up, tank full, catch released, dry lamp dark and side light dark. The four possible openings have the arm and water matched, the lamp opposite to the tank, the catch released and either side light. The spare dry lamp is a possible substitute. The order gives the clerk no hint that it will work.

The first key C (k3) reverses the catch. The second R (k0) acts only with the catch set. In one shop it reverses the water level and the dry light. In the other it fills the tank and extinguishes the dry light. Neither key moves the arm. These descriptions belong to the examiner. The worker gets four openings and 70 single-component calibration entries. It can join entries from separate trials at equal inputs. Its initial book includes no R test from a raised arm with the catch engaged. The calibration record already exposes a failure in the opposite direction.

## What runs

* `shop.py` and `demo.py` give the examiner a device. The examiner alone sees the current five bits, supplies a permitted reading, and compares the issued answers afterwards. No success flags go back. The replica used for experiments can be returned to opening. It cannot be used to read the current job. The simulated devices are deterministic and the reading is stable during an order.
* `worker.py` runs as a separate process in an empty temporary directory. It receives a book, a mode and ordinary orders over pipes. It sends proposed experiments before replies and commits to both branches before receiving a spare reading. This separation makes the input path inspectable. The programs are cooperative and the directory is no security boundary.
* `clerk.py` uses the agreement of all compatible rows to answer each question separately. A rule gets no credit for an impossible mark. A contradiction stops the decision. For a nonempty set of live devices the old guarantee survives when every device supports it, fails when every one permits a counterexample, and stays open otherwise. The displayed path is a witness in a live model. A single common witness for every model requires a separate argument.
* On the first order, the clerk acts from openings. On the second, it uses a narrow class of effects. A bit may hold, flip or flip according to one input bit or its complement. It constructs the remaining one-key effects and follows their combinations to closure. This class leaves a single candidate in the example. On subsequent orders it can use any Boolean function of the bit itself and one input bit for each output of each key. It always uses one fixed device throughout a simulated sequence.
* `inquiry.py` compares devices that would change the filing decision or the judgement of the original rule. It follows equal starts and common sequences on a pair until a reading separates them. It keeps every device consistent with the reply. Each question excludes at least one. It carries that smaller set forward for later orders. The memory of a correction resides here. It leaves the original draft available for comparison.
* The wider review is scheduled by me and can run from the original book. The narrow judgement has already affected a real order in the simulation. It need not cause the subsequent review. The reviewer cannot invent another vocabulary if all its alternatives share a mistake.

The decision uses the projections of possible states. If those already agree on both answers the clerk can send them. Otherwise, for each available port it groups the projected states by that port's value. A port qualifies if both groups have determinate answers to both questions. The first qualifying port in the offered order is used. If none qualifies, the clerk releases only what is already settled. It never chooses by a reward or a ranking of the devices.

## What to inspect

The high mark on day three gives identical inputs up to the first experiment. The clerk chooses a full start, C then R, and asks about the water. The first reading separates two live candidates. Many others remain. On day four it uses what it learnt without another experiment. On day five there is no dry lamp. On days six and seven a low mark has to be considered in its own right.

In `record.json`, only `book`, `mode`, `job`, replies to `committed` questions and any requested `reading` reach the worker. `before_reading` comes back from it. The later field `examiner_truth` stays outside. Model counts refer to different truth tables. They are neither probabilities nor independent trials.

`independent.json` contains checks by grouping the input rows, freely filling the missing outputs under each permitted dependency, constructing whole transition tables and closing by repeated set images. `controls.json` includes a change of the internal connection, consistent renaming, all real states on both devices, a contradictory record and the deliberately failing third device. `subsets.json` uses index zero for no new replies. Bit i of the index retains reply i+1. Each row gives total devices, devices licensing the old high-arm guarantee and devices licensing the dry lamp for this use.

The evidence with reply 2 omitted was assembled after the run. Two explicit candidates at `cuts.fixed_schedule_witnesses` show why the omitted measurement matters. Read each key's 32 output strings in binary input order from 00000 to 11111. They match on the six observations. One permits an up arm with an empty tank and one excludes it. The spare works on both. The test policy itself is hidden in this comparison, since an adaptive choice can carry information about a missing answer.

The check for every possible order here means both marks with the stated service and each of the two specified menus on the two named devices. It makes no claim about arbitrary books. A refusal to calculate an oversized family gives no answer. The feedback experiments concern cases within the declared small families. An unexpected observation would challenge the family, the measuring process and the assumed stability together.

## Research boundary

I wrote this demonstration for the present audit. The earlier thought experiment is in Computational Semantics, research 04, `06_research_agenda.md`, sections 1 to 3. The lamp work already used substitutions and joint-state comparison. The new clerk uses those familiar finite methods for the question of an unwarranted certificate. No previous experiment, Ada implementation or manuscript was edited.

The original four design notes retain their order. Plan preceded the first calculation. Follow-up followed the first comparison of languages. Continuing followed the first fresh-start inquiries. Controls followed the two histories and the initial omission check. The local hashes in `design.sha256` identify the notes. They are no external timestamp. The full subset calculation and the explanatory interpretation came later.

## A separate control after the third tank fooled the first worker

See `Agreement.md` and `agreement.sha256` for the fifth design note and its local identity. I added this step after the original four stages. The new worker starts directly with the broad review. The evidence of its calls and replies is in `agreement.json`. The earlier worker and its histories have not been rewritten. Run `python3 -ISB contrast.py` for a readable demonstration. Use `python3 -ISB agreement.py` for the new live histories or `python3 -ISB verify_agreement.py` for the second calculation. The main verification command now includes both.

The original clerk chose tests on which rival accounts differed. Here I supplied an additional procedure. Keep the opening, keys and port of each previous test on file. Try changing one opening bit where the changed opening is allowed and every remaining mechanism predicts exactly the original reply. The clerk states that prediction and then asks the copy. With these openings the side light is the only bit that can be varied alone. The setting makes the useful check easy. The same procedure could fail where a useful change involves two bits, another port, another key or an operation the clerk cannot yet imagine.

* In `transcripts.coupled` compare `rival`, `pause` and `recover`. These begin with the high job corresponding to the original third day. On all three, the same first four readings leave 2,352 possibilities. Each predicts full after C and R with the side light on. The rival-only clerk does not ask. On the next order she certifies an empty tank as full. The two additional workers agree to test an agreement. They get empty.
* Under the stipulated stable, repeatable measurements, the reply defeats every mechanism in the language. The other possibility in an actual investigation would be a defect in our assumptions about the copy or the measurements. Suspending the water claim protects against the false assurance. It also withdraws all water service. The arm reading remains usable.
* The recovery worker has a further representation I provided. It can treat the entire five-bit state as the condition for a transition. It starts from the opening states, retaining old readings and using reproducible paths to fill the missing transitions. It asks for 65 further individual readings of components, each on a fresh copy. Where tests reach the same state, it may reuse the same transitions. It closes on 14 states and checks its earlier observations against the resulting table. It uses the table on subsequent orders without a further test of the copy.
* With the spare it restored every missing answer on this device. Of its 14 reachable cases, the original opening rule got eight right and six wrong. The worker using rival tests alone had already fixed four of those six. The two remaining failures disappear in the worker that tests the agreement and rebuilds. Without the spare it gives the arm reading alone on all 14. On the two original devices no rebuild occurred and the issued answers were unchanged.
* Reversing the openings gives different tests. Now 100 devices are still possible when all predict empty and the test gives full. The resulting physical table and answers agree. Consistently renaming the ports and keys also preserves the choices. A separate unit test adds incompatible reports of two preparations the calibration record makes equivalent. The reconstructed account refuses the conflict.
* The fourth device was designed after the first extension. When the starting state is 01100, a further R drains the water without changing the lamp. From 00010, C then R then R now produces 00100. The clerk did ask what happens there, but only to the arm. She saw everything she saw on the first five broad-review orders of the filling device, including all the added checks. She asked the dry lamp in the live order and mistakenly certified full. Reading the water on the copy after that second R would distinguish the two. A working power to rebuild may never be used.

The second calculation recreates the four physical transition tables separately, checks the unanimous predictions against the surviving mechanisms, checks all the transitions built on the third device and tests each available branch of the answers across the reachable states. The physical state is assumed complete, the histories repeatable and the readings faithful. These assumptions, the new practice of testing an agreement and the permission to adopt a table are outside contributions. A table of effects can repair the use of a signal while leaving a question about why the device works as it does.
