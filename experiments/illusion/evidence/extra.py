"""One more simultaneous intensity reading. Receiver and examiner are separate."""
from collections import Counter
from itertools import product
import json

LEVELS = (1, 2, 4)


def receive(readings):
    x, y, z = readings
    # The supplied connection licenses Z for this operation. Y is kept but unused.
    marks = {s: 0 for s in LEVELS}
    compatible = [s for s in LEVELS if s * z == x]
    if len(compatible) == 1:
        marks[compatible[0]] += 1
    return tuple(marks[s] for s in LEVELS)


def stage(triple, source):
    surface, local, reference = triple
    z = local if source == "local" else reference
    values = (surface * local, reference, z)
    return dict(input=values, marks=receive(values))


def experiment():
    cases = list(product(LEVELS, repeat=3))
    trials = [(scene, stage(scene, "local"), stage(scene, "remote"), stage(scene, "local"))
              for scene in cases]
    # The inspector now checks ground truth and the two routes.
    counts = Counter()
    for (surface, local, reference), start, other, restored in trials:
        assert start == restored
        assert start["marks"][LEVELS.index(surface)] == 1 and sum(start["marks"]) == 1
        assert other["input"][:2] == start["input"][:2]
        marks = other["marks"]
        status = "empty" if not sum(marks) else "correct" if marks[LEVELS.index(surface)] else "wrong"
        counts[status] += 1
        assert marks == tuple(int(s * reference == surface * local) for s in LEVELS)
    assert counts == {"correct": 9, "wrong": 10, "empty": 8}
    group = [scene for scene, item, _, _ in trials if item["input"][:2] == (4, 1)]
    assert group == [(1, 4, 1), (2, 2, 1), (4, 1, 1)]
    checks = []
    for mapping in product((0, 1), repeat=len(group)):
        merged = [pair for pair in ((0, 1), (0, 2), (1, 2)) if mapping[pair[0]] == mapping[pair[1]]]
        assert merged
        checks.append(dict(binary_outcomes=mapping, indices_together=merged))
    return dict(three_local_correct=len(trials), remote=counts, witness=group, binary=checks,
                field_order="triple, local, remote, restored. Input X,Y,Z. Marks in surface order 1,2,4.",
                trials=trials)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions enabled.")
    print(json.dumps(experiment(), sort_keys=True, indent=2))
