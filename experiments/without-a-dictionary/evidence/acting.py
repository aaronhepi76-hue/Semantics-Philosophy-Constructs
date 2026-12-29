"""Physical, language and arithmetic contact under a fixed matching procedure."""
from itertools import permutations, product
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from episode import Episode, options
from parts import D, ORDERS

FUNCTIONS = ("112", "122")
MATCHES = ("012", "120")
FIELDS = tuple(map("".join, product("01", repeat=3)))


def move(values, name):
    return "".join(name[int(v)] for v in values)


def relabel(fn, name):
    arrows = {a: b for a, b in zip(name, move(fn, name))}
    return "".join(arrows[v] for v in D)


def destination(k, places, names):
    # Use the two directly deduced unique answers, in the proposed new labels.
    pairs = {name: places[int(value)] for name, value in zip(names, MATCHES[k])}
    return "".join(pairs[n] for n in D)


def check_steps(r):
    generated = lambda part: [e.send[1] for e in r.events if e.part == part and
                              e.send and e.send[0] == "try"]
    assert generated("words") == list(ORDERS)
    assert generated("numbers") == list(ORDERS) * len(ORDERS)
    assert sum(e.part == "test" and e.incoming[0] == "also" for e in r.events) == 36
    assert all(v == ("empty", {}, ()) for v in r.initial.values())
    assert not any(e.part in ("service", "expose") for e in r.events[:r.end])
    for i in D:
        got = [e.incoming[1] for e in r.events[:r.end] if e.part == "cell"+i]
        expected = "empty" if not got else got[0]
        assert len(got) <= 1 and r.late["cell"+i] == (expected, {}, ())
    assert all(not queue and not tape for _, tape, queue in r.late.values())


def check_contact(r, word, site, colours, target=None):
    actual = target or site
    assert r.act("look", word, target=target) == ("contact", colours[int(actual)], actual)
    assert [e.part for e in r.last] == ["service", "cell"+word, "service", "expose"]
    assert r.last[-2].send == ("aim", site)
    assert r.last[-1].incoming == ("aim", actual)


def check_movement(r, words, mapping, truth):
    origin, expected = move(words, mapping)
    actual = truth[int(origin)]
    verdict = "yes" if actual == expected else "no"
    assert r.act("check", words) == ("match", verdict)
    assert [e.part for e in r.last] == ["service", "cell"+words[0], "service",
                                        "cell"+words[1], "service", "motor", "service"]
    assert r.last[-2].incoming == ("probe", origin)
    assert r.last[-2].send == ("reply", actual)
    assert r.last[-1].incoming == ("reply", actual)
    return verdict


def normal(r, k, law, colours, places=D, names=D):
    expected = destination(k, places, names)
    assert options(r.result) == (expected,)
    check_steps(r)
    for i in D:
        check_contact(r, i, expected[int(i)], colours)
    for words in ("01", "11"):
        assert check_movement(r, move(words, names), expected, law) == "yes"
    # Reuse the same preparation after the other contacts.
    check_contact(r, names[1], places[k+1], colours)


def streams():
    count = 0
    samples = []
    for k, order, old, lines, terms, field in product(
            (0, 1), permutations("PWM"), ("02", "20"),
            (("01", "11"), ("11", "01")), permutations("456"), FIELDS):
        law = FUNCTIONS[k]
        r = Episode(law, k, order=order, moves=old, words=lines, terms=terms, colours=field)
        ordinary = r.events[:r.collected]
        history = lambda part, port: [e.send[1] for e in ordinary
                                      if e.part == part and e.send and e.send[0] == port]
        assert history("motor", "result") == [law[int(i)] for i in old]
        assert history("utterance", "edge") == list(lines)
        assert history("calculate", "term") == list("".join("F("+s+")" for s in terms))
        assert history("structure", "operand") == list(terms)
        assert history("evaluator", "result") == ["456"[int(law[int(i)-4])] for i in terms]
        assert r.local == {"P": "1-2", "W": "11-", "M": law}
        normal(r, k, law, field)
        count += 1
        if (order, old, lines[0], terms, field) == (tuple("PWM"), "02", "01", tuple("456"), "010"):
            samples.append(r.details(full=k == 0))
    assert len(samples) == 2
    return dict(trials=count, examples=samples)


def renamings():
    live = structural = 0
    for k, places, names in product((0, 1), ORDERS, ORDERS):
        law = relabel(FUNCTIONS[k], places)
        args = dict(moves=move("02", places), words=tuple(move(w, names) for w in ("01", "11")))
        r = Episode(law, k, **args)
        normal(r, k, law, "010", places, names)
        live += 1
        for numbers in ORDERS:
            # A direct local presentation with an independently renamed table.
            renamed = relabel(FUNCTIONS[k], numbers)
            edges = tuple(i+renamed[int(i)] for i in D)
            r = Episode(law, k, terms="", extra=edges, **args)
            normal(r, k, law, "010", places, names)
            structural += 1
    return dict(live=live, with_renamed_direct_numerical_table=structural)


def disagreements():
    records, impact = {}, {}
    for k, actual in product((0, 1), repeat=2):
        truth = FUNCTIONS[actual]
        r = Episode(truth, k)
        assert options(r.result) == (MATCHES[k],)
        check_contact(r, "1", MATCHES[k][1], "010")
        outcomes = [check_movement(r, q, MATCHES[k], truth) for q in ("01", "11")]
        predicted = ["yes", "yes"]
        if k != actual:
            predicted[actual] = "no"
        assert outcomes == predicted
        records[f"actual {actual} calculator {k}"] = outcomes
        if k != actual:
            reference = Episode(truth, actual)
            altered = Episode(truth, actual, number=("5", str(5+k)))
            changed_term = Episode(truth, actual, term=("5", ("4", "6")[k]))
            recovered = Episode(truth, actual, number=("5", str(5+actual)))
            assert recovered.events == reference.events
            assert reference.local["M"] != r.local["M"]
            for s in (altered, changed_term):
                assert s.local == r.local
                assert s.events[s.collected:s.end] == r.events[r.collected:r.end]
                assert s.late == r.late
                check_contact(s, "1", MATCHES[k][1], "010")
                assert [check_movement(s, q, MATCHES[k], truth)
                        for q in ("01", "11")] == outcomes
            # Replacing the return preserves every computation on the instrument.
            inst = lambda s: [e for e in s.events if e.part in ("structure", "evaluator")]
            assert inst(altered) == inst(reference) and inst(changed_term) != inst(reference)
            impact[f"given {actual} made to read {k}"] = dict(
                outgoing=r.details(), changed_return=altered.details(),
                altered_term=changed_term.details())
    return dict(checks=records, substitutions=impact)


def omissions():
    out = {}
    for k, law in enumerate(FUNCTIONS):
        for missing in "456":
            r = Episode(law, k, terms="456".replace(missing, ""))
            check_steps(r)
            forced = (k, missing) in ((0, "4"), (1, "6"))
            assert options(r.result) == ((MATCHES[k],) if forced else MATCHES)
            if forced:
                check_contact(r, "1", MATCHES[k][1], "010")
            else:
                assert r.act("look", "1") == ("status", "open")
            out[f"{k} without {missing}"] = dict(local=r.local, links=options(r.result))
        r = Episode(law, k, detached=True)
        assert len([e for e in r.events if e.part == "calculate" and e.send
                    and e.send[0] == "edge" and e.to is None]) == 3
        assert r.local["M"] == "---" and options(r.result) == MATCHES
        assert r.act("look", "1") == ("status", "open")
        out[f"{k} detached"] = dict(local=r.local, links=options(r.result))
    return out


def branches():
    # Indices 0,1,2 here correspond to A,B,C in the all-partial example.
    out = {}
    for law, arrivals, target in (("111", ("01", "21"), "1"), ("102", ("02", "20"), "2")):
        r = Episode(law, 0, moves="0", words=("00",), terms="", extra=arrivals)
        assert all("-" in table for table in r.local.values())
        check_steps(r)
        check_contact(r, "0", target, "010")
        assert r.act("look", "1") == ("status", "open")
        out[law] = dict(local=r.local, marks=r.sent, links=options(r.result), where=target)

    altered_word = Episode("112", 0, words=("10", "00"))
    assert options(altered_word.result) == ("102",)
    check_contact(altered_word, "1", "0", "010")
    altered_movement = Episode("112", 0, movement=("0", "2"))
    assert options(altered_movement.result) == ("021",)
    check_contact(altered_movement, "1", "2", "010")
    trap = Episode("112", 0, terms="", extra=("01", "12", "20"))
    assert not options(trap.result)
    assert trap.act("look", "1") == ("status", "conflict")
    assert trap.act("check", "11") == ("status", "conflict")
    return dict(partial=out, other_words=altered_word.local, other_motion=altered_movement.local,
                cycle_with_fixed_site=trap.local)


def rival():
    # After the initial study. Equal fixed counts vs the full common structure.
    placements = {"112": "012", "122": "120"}
    fixed = lambda law: sum(i == x for i, x in zip(D, law))
    table = {}
    for numerical in ("112", "122", "222", "102"):
        weak, = [p for law, p in placements.items() if fixed(law) == fixed(numerical)]
        edges = tuple(i+y for i, y in zip(D, numerical))
        r = Episode("112", 0, terms="", extra=edges)
        assert options(r.result) == ((weak,) if numerical in placements else ())
        if numerical not in placements:
            assert weak == "120"
            assert r.act("look", "1", target="2") == ("status", "conflict") and not r.redirected
        word = "".join("456"[int(y)] for y in numerical)
        table[word] = dict(fixed=fixed(numerical), count_rule=weak, installed=options(r.result))
    changed = Episode("112", 0, words=("02", "11"))
    assert options(changed.result) == ("021",)
    check_contact(changed, "1", "2", "010")
    opened = Episode("112", 0, terms="46")
    assert opened.act("look", "1", target="2") == ("status", "open")
    assert not opened.redirected
    return dict(counts=table, changed_one_token=changed.local, changed_binding=options(changed.result),
                attempted_aim_while_open=opened.redirected)


def delivery():
    out = {}
    for field in FIELDS:
        for name, settings in (("ordinary", {}), ("at exposure", {}),
                               ("installation", dict(put=("1", "001"))),
                               ("missing", dict(omit="1"))):
            r = Episode("112", 0, colours=field, **settings)
            assert options(r.result) == ("012",)
            check_steps(r)
            assert r.late["cell1"][0] == {"installation": "001", "missing": "empty"}.get(name, "010")
            check_contact(r, "0", "0", field)
            if name == "missing":
                assert r.act("look", "1") == ("status", "empty")
                assert r.act("check", "01") == ("status", "empty")
                assert not any(e.part == "motor" for e in r.last)
            else:
                new = name == "installation"
                check_contact(r, "1", "2" if new else "1", field,
                              "2" if name == "at exposure" else None)
                signal = check_movement(r, "01", "022" if new else "012", "112")
                assert signal == ("no" if new else "yes")
            assert r.act("point", "001") == ("contact", field[1], "1")
            if field == "000":
                out[name] = r.details()
    for k, true in enumerate(FUNCTIONS):
        # Withdraw the sole passing proposal before it enters the set.
        r = Episode(true, k, proposal=(ORDERS.index(MATCHES[k])+1, "skip"))
        assert not options(r.result)
        assert r.act("look", "1") == ("status", "conflict")
        assert r.changes[0][-2] == MATCHES[k]
    return dict(cases=8*4, removed_proposals=2, examples=out)


def cycles():
    out = []
    total = 0
    for field in FIELDS:
        both = []
        for edges, offset in ((("01", "12", "20"), 1), (("02", "21", "10"), 2)):
            params = dict(moves=D, words=edges, terms="", extra=("01", "12", "20"))
            r = Episode("120", 0, colours=field, **params)
            check_steps(r)
            assert all(r.sent[i] == "111" for i in D)
            assert len(options(r.result)) == 3
            both.append((params, r.result, offset))
        for i in (0, 1):
            params, original, step = both[i]
            _, other, backward = both[1-i]
            assert original != other
            for replacement, increment in ((None, step), (other, backward)):
                r = Episode("120", 0, colours=field, joint=replacement, **params)
                assert r.result == original and r.late["joint"][0] == (replacement or original)
                for w in D:
                    assert r.act("look", w) == ("status", "open")
                for w, where, target in product(D, repeat=3):
                    address = (int(where) + increment * (int(target) - int(w))) % 3
                    assert r.act("point", w+where+target) == ("contact", field[address], str(address))
                    assert [e.part for e in r.last] == ["service", "joint", "service", "expose"]
                    total += 1
                    if field == "010" and w+where+target == "001":
                        out.append(dict(orientation=step, installed=r.late, actual_mask=original,
                                        replacement=replacement, aimed=str(address)))
                assert r.act("look", "1") == ("status", "open")
    return dict(pointed_commands=total, examples=out)


if __name__ == "__main__":
    print(json.dumps(dict(full=streams(), renamings=renamings(),
                          limits=disagreements(), omissions=omissions(), changes=branches(),
                          writes=delivery(), cyclic=cycles(), rival=rival()), sort_keys=True, indent=2))
