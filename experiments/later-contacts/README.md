# Why keep a report that changed nothing?

[What happened](../../reports/later-contacts/README.md) · [Question](../../agenda/later-contacts.md) · [Predictions, including the corrected control](../../agenda/later-contacts-test.md) · [Bounds](../../papers/after-the-sources-close.md) · [Construction](../../papers/what-a-later-sense-can-use.md)

Two additional parts each say that one of their entries goes to another. Only one of them says that the latter entry stays put. Which part reported that fact matters after one is withdrawn. No original source is asked to repeat itself.

## Try it

Use Python 3.11 or newer, without extra packages or a network. From the repository root run any of the following.

```sh
python3 -ISB experiments/later-contacts/evidence/demo.py
python3 -ISB experiments/later-contacts/evidence/demo.py --first 566 --remove second
python3 -ISB experiments/later-contacts/evidence/demo.py --case point
python3 -ISB experiments/later-contacts/evidence/demo.py --case withdraw
python3 -ISB tools/replay.py -v later-contacts
```

The first two displays alternate a new contact, conflict and two withdrawals. Change `--field 010` to `--field 011` to make Q and R give the same reading. The third display is the corrected point control. The last demonstration keeps the earlier direction the same, then withdraws the same part. [The reader](evidence/demo.py) imports no examiner's calculation.

## Use the receiver with other finite reports

Use the following from a Python interpreter in this study's `evidence` folder. Rows give an operation number, an ordered tuple of arguments, and the result. Each alphabet starts at zero within a view.

```python
from receiver import Language, Receiver, Reader

language = Language(n=2, arities=(1,), bound=1)
participant = Receiver(language)
actuator = Reader()
participant.add("places", language.seal([(0, (0,), 1)]))
actuator.install(participant.add("words", language.seal([(0, (0,), 1)])))
assert actuator.direct("words", 0, "places") == "open"
actuator.install(participant.add("new", language.seal([(0, (1,), 1)])))
assert actuator.direct("words", 0, "places") == 0
actuator.install(participant.drop("new"))
assert actuator.direct("words", 0, "places") == "open"
```

* [Language and receiver](evidence/receiver.py) accept zero, one or many named operations with specified finite arities, and a changing finite number of views. With no restrictions on possible forms, even one binary operation on four entries has 4 to the power 16 complete tables before removing renamings. Keep unrestricted examples small. Giving explicit complete forms changes the premise. Each such table lists results in operation order, then lexicographic argument order. All its renamings are allowed.
* `seal` compiles a single view into separate local projections for each type. A `Projection` is assumed to come from this compiler. Use the same language, including the bound, at all parts. `add` takes one such record. `drop` removes a whole view by name and its incident points. `point("p", "words", 0, "places", 1)` equates two entries until `release("p")` or removal of an endpoint. Capacity counts live point handles. No clock or weighting of different reports enters this step. The edit order and completion of each report are supplied.
* Each edit publishes every direction across distinct live parts. A new installation replaces all cells, including missing ones. `absent` means there is no delivered cell for this request. `open` means several destinations survive. `conflict` means none do. Exposure is an automatic contact with a separate field at a definite address. The receiver works within one finite common vocabulary at a time. It has no procedure for inventing that vocabulary.

## What ran?

| Procedure | Record | Check |
| --- | --- | --- |
| [Recovery and orientation](evidence/bounds.py) | [bounds.json](evidence/bounds.json) | Every subset through three entries, every pair of freely completable partial movements through three entries. First separating point sets with and without outsiders. |
| [Fixed entries and leaves](evidence/loops.py) | [loops.json](evidence/loops.json) | Every relevant point set for the specified fixed-place histories through six entries. All common compatible tests of three pairs of nine-entry records. These lists start at 1. |
| [Comparison](evidence/checking.py) | [checking.json](evidence/checking.json) | All two-entry unary rows and point subsets in one direction. Examples across multiple arities, a binary orientation and an independently named late view. The six-entry receiver is given the complete type. The separate fixed-place check derives the change from the later instrument. |
| [Withdrawals](evidence/withdraw.py) | [withdraw.json](evidence/withdraw.json) | All bit strings through six parts. From each post-delivery state try every continuation removing all but one part. Each comparison uses the same removals. |
| [Route of use](evidence/route.py) | [route.json](evidence/route.json) | Original contact machines, opposite orders, renaming handles, point, direct changes of the installed address, absence, whole delivery held, restoration. |

[Wider access](evidence/access.py) · [Follow-up results](evidence/access.json) after the first five checks. The examiner's tables include the complete movement before the first comparison between views. This matches the restriction of the supplied common type. A blank view has no rows, but supplies distinct names that points can reach. Code and record indices start at 0. The [report](../../reports/later-contacts/README.md#what-changed-when-we-let-the-acts-use-the-new-names) counts the entries from 1.

[Original instruments](../without-a-dictionary/evidence/contacts.py), their [table builder](../without-a-dictionary/evidence/parts.py) and [interpreter](../one-machine/evidence/host.py) are checked by file identity before import. [Signals](evidence/signals.py) runs these earlier programs, accepting just free edge deliveries, removes the processes, and returns local rows for sealing. The new receiver and actuator are separate Python objects in one process. They do not use the earlier matching program.

The examiner [calculates from whole rows](evidence/direct.py), ranging over placements of the views and checking that their combined rows can be made single-valued. It never uses the receiver's types or projections. This comparison applies to freely completable tables. A type supplied separately cannot be checked this way unless the rows already force it. The examiner's retained rows, alternative answers and record of exposures are unavailable to the actuator.

The five original checks and the additional access check print deterministic JSON for byte comparison. Run from this study's evidence directory with `python3 -ISB` and leave assertions enabled. [File identities](SHA256SUMS) cover the study. No conclusion about creativity, reliability of a source, physical identity or the origin of the common structure is tested.
