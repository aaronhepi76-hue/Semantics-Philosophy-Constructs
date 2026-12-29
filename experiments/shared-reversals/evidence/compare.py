"""Compare exact sets of possible addresses with the physical examiner."""
from itertools import product
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import physical
from physical import forecast
from receiver import start, Display, Part, Table, direction, OPEN


def detach(state):
    """Rebuild from the declared fields, with no link to an earlier object."""
    def wire(item):
        if type(item) is str:
            return {"name": list(map(ord, item))}
        if type(item) is tuple:
            return [wire(x) for x in item]
        return item

    def tuples(obj):
        return tuple(map(tuples, obj)) if type(obj) is list else obj

    def pack(part):
        return part.table.fields(), part.changes, tuple(sorted(part.flags))

    def unpack(data):
        table, changes, flags = data
        return Part(Table(d, True, *(table or (None,))), changes, frozenset(flags))

    record = (state.d, state.kind, state.totals, tuple((g, pack(part)) for g, part in state.parts))
    payload = json.dumps(wire(record))
    d, kind, totals, parts = tuples(json.loads(payload, object_hook=lambda row:
                                                "".join(map(chr, row["name"]))))
    recovered = Display(d, kind, totals, tuple((g, unpack(item)) for g, item in parts))
    assert state == recovered and state is not recovered
    return recovered


def parse(word):
    # X and Y are in A. Z is in B and V in C. P, Q, R are operations.
    return tuple(("read", {"Z": "B", "V": "C"}.get(t[0], "A"), t[0], int(t[1]))
                 if len(t) == 2 else ("move", t) for t in word.split())


def run(word, d, kind, cut=None):
    initial = start(d, kind)
    if cut is None:
        return initial.after(word)
    state = detach(initial.after(word[:cut]))
    if kind.startswith("install-"):
        assert all(not p.changes for g, p in state.parts)
        state = state.install()
    return state.after(word[cut:])


def test(word, d, kind, cut=None, alternate=True):
    expected = forecast(word, d, common=kind.endswith("common"),
                        disjoint=kind == "disjoint",
                        cut=cut if kind.startswith("install-") else None)
    state = run(word, d, kind, cut)
    result = state.possibilities()
    assert result == expected, (word, d, kind, cut, state, result, expected)
    if alternate and kind in ("free", "common"):
        from choices import solve
        rows = state.rows()
        other = None if rows is None else solve(rows, d, kind == "common")
        assert other == result, (word, d, kind, rows, other, result)
    return result


def counter():
    return dict(records=0, conflicts=0, fixed=0, open=0)


def add(counts, result):
    counts["records"] += 1
    counts["conflicts"] += int(result is None)
    for key in result or {}:
        counts["open" if direction(result, key) == OPEN else "fixed"] += 1


def sweep(d, alternate=True):
    alphabet = parse("X0 X1 Z0 Z1 P Q")
    ordinary = {k: counter() for k in ("disjoint", "free", "common")}
    late = {k: counter() for k in ("free", "common")}
    shifts = {k: dict(any=0, direction=0, both_possible=0) for k in late}
    for size in range(6):
        for word in product(alphabet, repeat=size):
            reset = {}
            for kind in ordinary:
                result = test(word, d, kind, alternate=alternate)
                add(ordinary[kind], result)
                reset[kind] = result
            for cut in range(size + 1):
                if cut and word[cut-1][:2] == ("read", "B"):
                    break
                for kind in late:
                    prior = reset[kind]
                    silent = run(word, d, kind, cut).possibilities()
                    assert silent == prior
                    result = test(word, d, "install-" + kind, cut)
                    add(late[kind], result)
                    if prior == result:
                        continue
                    shifts[kind]["any"] += 1
                    assert prior is not None
                    if result is not None:
                        assert all(sites <= prior[key] for key, sites in result.items())
                        if any(direction(result, k) != direction(prior, k) for k in prior):
                            shifts[kind]["both_possible"] += 1
                    if any(direction(result, k) != direction(prior, k) for k in prior):
                        shifts[kind]["direction"] += 1
    assert ordinary["free"]["records"] == 9331
    assert shifts["common"]["both_possible"] > 0
    return dict(d=d, reset=ordinary, each_admissible_installation_cut=late,
                difference_from_silent=shifts)


def encode_case(word):
    def field(x):
        if type(x) is str and any(0xD800 <= ord(ch) <= 0xDFFF for ch in x):
            return {"code_points": list(map(ord, x))}
        return x
    return [[field(x) for x in event] for event in word]


def decode_case(case):
    def field(x):
        return "".join(map(chr, x["code_points"])) if type(x) is dict else x
    return tuple(tuple(field(x) for x in event) for event in case["events"])


def extended():
    # Cover later lines in the old part, same spelling in separate parts,
    # fresh controls and unregistered sites, shared and distinct causes.
    cases = [
        (parse("X0 X1 P Q X0 Y1 Y1 Z1 Y0 Z0 R V0 V1"), 3),
        (parse("X0 P P Q X1 X1 Z1 X1 X0 Z0 P V0 Q Y1 Y0"), 5),
        (parse("Y1 X0 X1 P Q Y0 V0 Z0 Z1 R X1 Y1 V1 R Z0"), 4),
        (parse("P Q X1 R Y0 X1 P Q X0 Y1 Z1 Z1 V0 R Y0"), 4),
        (parse("X0 Y1 X1 Y1 P Q Z0 Z1 Z0 P X0 X1 Q Y0 Y1"), 6),
        (parse("X1 Y0 X1 Y1 P Q Z0 Z1 Z0 P X0 X1 Q Y0 Y1"), 6),
        (parse("P Q X1 Z1 Z0 X0 Y1 Y0 Q R Z1 V0 V1 V0"), 2),
        (parse("X0 X1 Z0 Z1 V0 V1 Y1 Y0"), 1),
        (tuple(("read", g, "X", b) for g in "ABC" for b in (0, 1)), 2),
        ((("read", "A", "X", 1), ("move", "\ud800\udc00"),
          ("read", "A", "X", 0), ("move", "\U00010000"),
          ("read", "B", "X", 1), ("read", "B", "X", 0)), 3),
    ]
    details = []
    for word, cut in cases:
        counts = counter()
        for d in range(3):
            for kind in ("disjoint", "free", "common", "install-free", "install-common"):
                result = test(word, d, kind, cut)
                add(counts, result)
        case = dict(events=encode_case(word), cut=cut, **counts)
        saved = json.loads(json.dumps(case))
        assert decode_case(saved) == word
        details.append(saved)
    return details


if __name__ == "__main__":
    physical._check()
    print(json.dumps({"short": [sweep(d) for d in range(2)], "long": extended()},
                     indent=2, sort_keys=True))
