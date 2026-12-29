"""Static check 2 of act-on-the-result-test. Rows are simultaneous fillings."""

import json
from collections import Counter
from itertools import combinations, product


def subsets(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def eliminate_bit():
    # Once the neighbours are fixed, each link (or unary condition) leaves a
    # subset of the hidden bit. Repeated subsets have no effect, even if empty.
    families = list(subsets(("", "0", "1", "01")))
    for family in families:
        possible = any(all(bit in allowed for allowed in family) for bit in "01")
        local = all(family) and all(set(a) & set(b) for a, b in combinations(family, 2))
        assert possible == local, family
    trap = ["01", "02", "12"]
    assert all(set(a) & set(b) for a, b in combinations(trap, 2))
    assert not set.intersection(*map(set, trap))
    return {"binary_families": len(families), "three_state_counterexample": trap}


def boxes():
    # No remaining visible link can exclude a pair if it allows all four rows.
    target = frozenset(("000", "011", "101", "110"))
    for i, j in combinations(range(3), 2):
        assert {(r[i], r[j]) for r in target} == set(product("01", repeat=2))
    # Each hidden state contributes one box, possibly empty. Count ordered
    # choices of shapes with repetition, combining equal unions at each step.
    shapes = {frozenset(map("".join, product(*axes)))
              for axes in product(("", "0", "1", "01"), repeat=3)}
    assert len(shapes) == 28
    counts = Counter({frozenset(): 1})
    by_states = {}
    for k in range(1, 5):
        updated = Counter()
        for rows, n in counts.items():
            for shape in shapes:
                updated[rows | shape] += n
        counts = updated
        safe = {rows for rows in counts if rows <= target}
        assert sum(counts.values()) == 28 ** k
        assert safe == {frozenset(s) for s in subsets(target) if len(s) <= k}
        assert counts[target] == (24 if k == 4 else 0)
        by_states[k] = {"ordered_choices": sum(counts.values()),
                        "distinct_unions": len(counts),
                        "most_correct_without_error": max(map(len, safe)),
                        "exact_choices": counts[target]}
    return {"xyd": sorted(target), "shapes_including_empty": len(shapes),
            "by_states": by_states}


def closure(rows):
    # The strongest unary and pair conditions consistent with the chosen rows.
    # Every filling left by these tests must survive any weaker restrictions.
    domains = [sorted(set(col)) for col in zip(*rows, strict=True)]
    pairs = {(i, j): {(r[i], r[j]) for r in rows}
             for i, j in combinations(range(len(domains)), 2)}
    return ["".join(r) for r in product(*domains)
            if all((r[i], r[j]) in allowed for (i, j), allowed in pairs.items())]


def ambiguous(rows):
    # Row order within each string is x, y, the whole carrier, hidden state.
    equal = {r[2:-1] for r in rows if r[0] == r[1]}
    unequal = {r[2:-1] for r in rows if r[0] != r[1]}
    return equal & unequal


def shared_forms():
    # Choose one witness per input, the first two sharing their form. Complement
    # carrier columns to make that form all zero. On the other two witnesses a
    # column can then be 00 (constant), 01, 10 or 11. Drop constants and repeats.
    # Restore the omitted columns on any forced row and undo the complements.
    # Every pair of its values still occurs among the four original witnesses.
    profiles = []
    for columns in subsets(("01", "10", "11")):
        c = "0" * len(columns)
        p = "".join(col[0] for col in columns)
        q = "".join(col[1] for col in columns)
        if c not in (p, q):  # Otherwise the chosen rows already disagree at c.
            profiles.append((c, c, p, q))
    assert len(profiles) == 5
    tests = controls = 0
    for inputs in (("00", "11", "01", "10"), ("01", "10", "00", "11")):
        for forms in profiles:
            visible = [xy + form for xy, form in zip(inputs, forms, strict=True)]
            for states in product("012", repeat=4):
                rows = [v + h for v, h in zip(visible, states, strict=True)]
                forced = closure(rows)
                assert set(rows) <= set(forced) and ambiguous(forced), (rows, forced)
                tests += 1
            # As a control, allow four states and give each input its own.
            control = [v + h for v, h in zip(visible, "0123", strict=True)]
            assert closure(control) == sorted(control) and not ambiguous(control)
            controls += 1
    example = ["000000", "110001", "010112", "101012"]
    extra = sorted(set(closure(example)) - set(example))
    assert extra == [xy + "0012" for xy in ("00", "01", "10", "11")]
    assert (tests, controls) == (810, 10)
    return {"profiles_ccpq": profiles, "sharing_choices": 2,
            "three_state_closures_with_conflict": tests,
            "four_state_controls_without_conflict": controls,
            "example_xy_carrier_state": {"chosen": example, "forced_extra": extra}}


def two_places():
    # Each entry lists allowed visible-bit / driver-state pairs. I means idle.
    links = {
        "x0": (0, 3, {"00", "01", "1I"}),
        "y0": (1, 3, {"00", "11", "0I", "1I"}),
        "d0": (2, 3, {"00", "11", "0I", "1I"}),
        "x1": (0, 4, {"0I", "10", "11"}),
        "y1": (1, 4, {"00", "11", "0I", "1I"}),
        "d1": (2, 4, {"01", "10", "0I", "1I"}),
    }
    rows = list(map("".join, product("01", "01", "01", "I01", "I01")))
    expected = ["0000I", "0111I", "101I0", "110I1"]
    exact = []
    omissions = {}
    for kept in subsets(links):
        tests = [links[name] for name in kept]
        legal = [r for r in rows if all(r[i] + r[j] in ok for i, j, ok in tests)]
        assert set(expected) <= set(legal)
        wrong = [r for r in legal if int(r[2]) != (int(r[0]) ^ int(r[1]))]
        if not wrong:
            exact.append(kept)
        if len(kept) == 5:
            missing, = links.keys() - set(kept)
            assert len(wrong) == 2, missing
            omissions[missing] = {"fillings": len(legal), "wrong": wrong}
        if len(kept) == 6:
            complete = legal
            assert complete == expected
    assert exact == [tuple(links)] and len(omissions) == 6
    return {"candidate_fillings": len(rows), "legal_xyd_driver0_driver1": complete,
            "link_subsets": 2 ** len(links), "exact_subsets": exact,
            "single_omissions": omissions}


if __name__ == "__main__":
    print(json.dumps({"elimination": eliminate_bit(), "single_bit": boxes(),
                      "shared_form": shared_forms(), "two_places": two_places()},
                     indent=2, sort_keys=True))
