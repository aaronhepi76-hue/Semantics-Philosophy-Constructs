# One continuing machine

[Worked example](../../reports/one-machine/README.md) · [General argument](../../papers/acting-together.md) · [Predictions, rivals and corrections](../../agenda/one-machine-test.md) · [Adding a process](../../reports/one-machine/interface.md) · [Checksums](SHA256SUMS)

## Try it

From this directory, use Python 3.11 or later with the standard library. Keep assertions enabled. No network or additional packages are used.

```sh
python3 -ISB evidence/demo.py
python3 -ISB evidence/demo.py different/10 different/11 both/01
python3 -ISB evidence/demo.py --use agreement --flip both
python3 -ISB evidence/demo.py --inside --b-first different/01 quote-both/11 different/11 both/01
```

A and B start high unless changed with `--x 0` or `--y 0`. The pair after the slash gives the outside left and right marks. Zero is low. One is high. The earliest active directive must be *different*. B uses a rule prepared for a low left and a high right on that occasion. After it returns, either active word is permitted. Any quoted directive leaves both switches alone. Try `--help` for all options. The examiner has access to site contents and computes the intended opening separately. A and B receive neither solution nor score.

The ordinary example opens left, right, right. With the first sites reversed it opens left, left, left. Changing both returned calculations can separate early use from recalculation on agreement. There is no separate return to change in the integrated arithmetic variant.

## What to check

From the repository root, run the complete replay in a temporary copy.

```sh
python3 -ISB tools/replay.py -v one-machine
```

Or run any of the following five procedures separately inside [evidence](evidence). Each prints precisely the contents of its corresponding JSON file. The records concern the toy apparatus and the finite mathematical checks.

| Procedure | Record | What a disagreement would threaten |
| --- | --- | --- |
| [local.py](evidence/local.py) | [Local tables](evidence/local.json) | The exact size of the first impossible restriction and the signal alphabet required before the use is known. |
| [service.py](evidence/service.py) | [Serial use](evidence/service.json) | The procedures available after a destructive reading, the handling of silence and the criterion for repeated use by one collection of rules. |
| [tapes.py](evidence/tapes.py) | [Direct comparison](evidence/tapes.json) | Preservation of local steps, queues and permitted interventions on compilation. |
| [contacts.py](evidence/contacts.py) | [What was used](evidence/contacts.json) | Physical feedback, the two words, intervening on the actual term or its return, and what was selected in three mechanisms. |
| [signals.py](evidence/signals.py) | [Direction of communication](evidence/signals.json) | Reuse of the earlier bit versus fresh opportunities in the opposite direction. |

The first, second and fifth procedures are independent finite mathematical comparisons. They are not activities of the switch programs. The fourth actually uses [the interpreter](evidence/host.py), [supplied programs](evidence/parts.py) and [outside preparation](evidence/scene.py). The third checks the interpreter against absolute tape coordinates, sharing only the program descriptions and the tested history as specifications. The [short demonstration](evidence/demo.py) calls the same participants as the fourth.

## Extent and limits

* Local functions were compared with the coefficient argument on all 65,532 combinations of nonempty access families and target functions for one to three binary contacts, including parts with a constant input. Further comparisons cover 25,075 cases with sums modulo 3, 4 or 6, 6,560 targets across all nonempty restrictions of a three-bit input with three individual switches, and all 65,536 binary tables on a two-bit record, later choice of index and other bit. The proofs concern more than these checks.
* With all sixteen individual binary tests available on two marks and one destructive return, 88 of 256 ordered pairs can be served when known in advance. A common bit can encode at most two different ordered replies. Four functions on four inputs are constant as pairs. For each of six choices of two different pairs, fourteen assignments use both. The total is 4 + 6 × 14. This counting proof uses a free choice of the one test. The code also includes explicit refusal, reported absence and silence. Its calls are blocking. With no return the operation cannot finish. A separate permitted activity that can proceed while the call remains quiet can give a different result, as in [the erasure case](../../papers/continuing-access.md#when-an-inspection-changes-what-is-left). The repeated-use comparison follows all continuations for 1,024 small two-state graphs and the named controls.
* The absolute tape and two-store descriptions agreed at 40,877 comparisons in 3,108 histories including 516 blocked attempts. See the separate proof for the six rows that reverse a finite binary word in [tapes.py](evidence/tapes.py). This is a finite check of the implementation. [General construction](../../papers/a-machine-for-many-senses.md).
* In 3,072 three-act histories, each combination of the three readers, separate or internal arithmetic, and two priorities was checked on all first bits and all three pairs of outside sites. Each of those twelve constructions had 64 histories with the first sites reversed. Of the 32 with a high intervening mark, all 32 directed the third act incorrectly. Sixteen had equal final sites and therefore no difference in the final mark. Ordinary calibrated operation was also checked on all 24,576 four-act histories with the first pair fixed to 01, including all three subsequent words and pairs. The ordinary first act is always *different*. Every quoted word in the separate checks is followed by an active directive. The retained cells and the delivered terms are recorded separately from what the examiner wanted the opening to be.
* The first outside check assumed a process given priority had to set its switch first. A held arithmetic reply defeated this assumption because A could still move. In [contacts.py](evidence/contacts.py) the corrected check explicitly requires A to have committed by the time the pending reply reaches B. Ninety-six interruptions were resumed in the same recipient. Both schedules exhaust their available moves in the ordinary trials. The 64-iteration guard in the examiner would report failure if reached. It is invisible to the programs.
* For two successive products after the first *different*, with equal-value pairs delivering fresh marks, all 46,656 policies of the sending part were tested even allowing a recognizable unused window. Exactly 13,824 admitted compatible settings throughout. All these needed two transmissions on some history. The direct checks also follow 9,360 circumstances of lengths one to four. [Argument for any length](../../papers/continuing-access.md#with-a-restricted-connection).

None of the counts measures an objective for Ada. No finding here shows acquisition of the supplied rules or ownership of an investigator's reason for testing them.
