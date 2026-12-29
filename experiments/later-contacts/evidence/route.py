"""What reached the continuing receiver and which direction did it use?"""
from itertools import product
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from checking import Comparison, unary
from direct import answers
from receiver import Language, ABSENT, CONFLICT, OPEN
import signals

X = "words", 1, "places"
W = "words", 0, "places"
DESTINATIONS = [(0, 1, 2), (1, 2, 0)]


def triplet(reader):
    return tuple(reader.direct("words", i, "places") for i in range(3))


def episode(first, drops_first, handles, swap=False):
    c = Comparison(Language(3, (1,), 2))
    order = ["places", "words"]
    if swap:
        order.reverse()
    for name in order:
        if name == "places":
            c.add(name, signals.physical(("112", "122")[first]))
        else:
            c.add(name, signals.words())
    exposed = [triplet(c.actuator)]
    a, b = handles
    c.add(a, signals.numbers(first))
    exposed.append(triplet(c.actuator))
    c.point("numeral", a, 0, "places", 0)
    assert triplet(c.actuator) == exposed[-1]
    c.release("numeral")
    c.add(b, signals.numbers(1 - first))
    exposed.append(triplet(c.actuator))
    c.drop(a if drops_first else b)
    exposed.append(triplet(c.actuator))
    c.drop(b if drops_first else a)
    exposed.append(triplet(c.actuator))
    assert exposed == [(OPEN,) * 3, DESTINATIONS[first], (CONFLICT,) * 3,
                       DESTINATIONS[first ^ int(drops_first)], (OPEN,) * 3]
    assert c.records == {"words": unary("11-"), "places": unary("1-2")}
    return exposed


class Field:
    """Each actual contact leaves a mark for the examiner."""
    def __init__(self, colours):
        self.colours = colours
        self.visits = []

    def __getitem__(self, j):
        self.visits.append(j)
        return self.colours[j]


def isolated(reader, field):
    # No updater, original rows, arithmetic setting or law is an argument.
    replies = tuple(reader.expose(*key, field) for key in (W, X))
    assert field.visits == [j for j, value in replies if value is not None]
    return replies


def interventions(k, changed, colours):
    c = Comparison(Language(3, (1,), 2))
    c.add("places", signals.physical())
    c.add("words", signals.words())
    delivery = c.add("numbers", signals.numbers(k))
    reader = c.actuator
    # Install then erase the sending object. The installed value must persist.
    delivery.clear()
    actual = isolated(reader, Field(colours))
    w, x, _ = DESTINATIONS[k]
    assert changed != x
    assert actual == ((w, colours[w]), (x, colours[x]))

    # Replace only the installed X address. The outside calculation still
    # has every row and is executed after the replacement.
    reader._cells[X] = changed
    altered = isolated(reader, Field(colours))
    late = answers(3, (1,), c.records)
    assert altered == (actual[0], (changed, colours[changed]))
    assert (late[W], late[X]) == (w, x) and late == c.r.publish()

    held = c.r.publish()
    del held[X]
    reader.install(held)
    withheld = isolated(reader, Field(colours))
    assert withheld == (actual[0], (ABSENT, None))
    reader.install(c.r.publish())
    restored = isolated(reader, Field(colours))
    assert restored == actual

    # The examiner now withholds an entire publication. Use the old cells
    # although the updated receiver has returned to ambiguity.
    revised = c.r.drop("numbers")
    blocked = isolated(reader, Field(colours))
    assert blocked == actual and revised[X] == OPEN
    reader.install(revised)
    after = isolated(reader, Field(colours))
    assert after == ((OPEN, None), (OPEN, None))
    return dict(setting=k, colours=colours, before=actual, altered=altered,
                late_direction=late[X], withheld_X=withheld,
                restored=restored, update_held=blocked, update_installed=after)


def study():
    assert signals.words() == unary("11-")
    assert signals.physical("112") == signals.physical("122") == unary("1-2")
    assert signals.numbers(0) == unary("112")
    assert signals.numbers(1) == unary("122")
    paths = []
    for first, drop in product((0, 1), repeat=2):
        common = episode(first, drop, ("a", "b"))
        for labels, reverse in product([("a", "b"), ("late-71", "late-35")], [False, True]):
            assert episode(first, drop, labels, reverse) == common
        paths.append(dict(first=first, withdraw_first=bool(drop), acts=common))
    changes = []
    for k, j in product((0, 1), range(3)):
        if j != DESTINATIONS[k][1]:
            for field in product("01", repeat=3):
                changes.append(interventions(k, j, "".join(field)))
    equal = [row for row in changes if row["before"][1][1] == row["altered"][1][1]]
    assert len(changes) == 32 and len(equal) == 16
    examples = [row for row in changes if row["setting"] == 0 and
                row["altered"][1][0] == 2 and row["colours"] in ("010", "011")]
    return dict(paths=paths, cases=len(changes), equal_reading=len(equal), examples=examples)


if __name__ == "__main__":
    print(json.dumps(study(), indent=2))
