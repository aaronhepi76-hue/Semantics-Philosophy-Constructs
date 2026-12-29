# Did the same individual return?

[Read the result](../../reports/enduring/README.md) · [Question](../../agenda/enduring.md) · [Proposed argument](../../reports/enduring/argument.md) · [Predictions with revisions](../../agenda/enduring-test.md)

Use Python 3.11 or later from the repository root with assertions enabled.

```sh
python3 -ISB tools/replay.py -v enduring
```

On a separate copy, [the replay tool](../../tools/replay.py) runs [the exhaustive checks](evidence/check_all.py) and [the worked cases](evidence/uses.py). It compares the outputs byte for byte with [the counts](evidence/check_all.json) and [the record of uses](evidence/uses.json).

- [The recipient](evidence/receiver.py) has a bound, counts, possible donors and waiting connections. No examiner names, numbering or history tables enter it. It compares the grades obtained through the two references of an eligible link. A switch supplies an exact transition. In the vessel examples the amount fixes its successor.
- [The calculation under test](evidence/theory.py) predicts from initial demands. [The outside examiner](evidence/physical.py) separately follows possible bodies. It generates partitions of all contacts into bodies without imposing K, and separately follows exactly K labelled bodies with idle ones allowed. In the latter calculation, every future is covered once there are no more distinct sets of prefix assignments and current configurations. The same set always has the same successors.
- In the worked record, amounts are given before each drain, grades range from 1 to 3 and contacts start at 1. An entry in `waiting` lists the state, earlier contact and later contact. An entry in `uses` gives earlier and later contacts, their grades and the sign of the change. With separate copies the contact numbers describe the origins of copies. In `flip`, state 0 stands for A. Names of outside bodies start at 0. The identity of the shell is kept by the examiner even in the exchange control.
- Check `matched` for the three histories, `interventions` for a source changed with the history intact, `flip.closure` for the nine reachable sets after A B A, `transfer` for the shell exchange, and `coarse` for the blurred second contact. The history readers are separate controls for the specified release case. They are given the earlier history.

The calculations were specified in b0c4412 and 71c06c6. The bound counts all bodies that could have taken part in a single activity. The proofs require exact states, no unreported changes and free presentation of any eligible body. Changed assumptions are controls on interpretation. No account of learning these rules, or of a choice to look for a difference, is claimed.
