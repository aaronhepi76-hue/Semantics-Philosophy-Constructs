"""Run both old uses, a fresh use and the AC use on matched preparations."""
from functools import cache
from itertools import product
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from arrangement import BITS, OLD, LATE, SEPARATE
from run import Run

TRI = ("AB", "BC", "CA")
PATH = ("AB", "BC", "CD")
WORDS = tuple("".join(seq) for seq in product(BITS, repeat=3))
FIELDS = ("00", "01", "10", "11")


def opposite(bit):
    return "10"[int(bit)]


def code(bits):
    return {(): "-", (0,): "0", (1,): "1", (0, 1): "?"}[tuple(sorted(set(bits)))]


def relation(v):
    return {"0": "left", "1": "right", "?": "open", "-": "conflict"}[v]


@cache
def worlds(order, q):
    """Independent examiner. Enumerate named assignments without quotienting.
    Map every prefix to its possible laws, AC statuses and full witnesses.
    Keys depend only on the stated order and available raw contact values.
    """
    sites = sorted(set("".join(order)))
    result = {}
    for labels, law in product(product(range(q), repeat=len(sites)), (0, 1)):
        actual = dict(zip(sites, labels))
        word = ""
        for a, b in order:
            word += str(law ^ int(actual[a] != actual[b]))
            result.setdefault(word, []).append((law, actual))
    return result


def expected(order, q, prefix):
    options = worlds(order, q).get(prefix, ())
    return code(p for p, a in options) + code(int(a["A"] != a["C"]) for p, a in options)


def complete(run, destination, colours):
    assert run.engine.view("look")[0] == destination
    if destination in ("open", "conflict"):
        assert run.result() == ("status", destination)
    else:
        assert run.result() == ("contact", colours[int(destination == "right")])
    assert all(not run.engine.view(k)[2] for k in run.engine.names)


def check_reader_inputs(run, separated, p):
    # Separate the actual physical pair from the unlabelled delivery.
    for index, who in enumerate(OLD):
        assert run.received(who, "old") == str(int(separated[index]) ^ int(p))
    assert run.received("fresh", "new") == ""


def ordinary(order, q, word, p, marks, separate, colours, choice):
    r = Run(order, q, marks, p, separate, colours)
    assert r.word() == word
    check_reader_inputs(r, separate, p)
    assert r.steps == [expected(order, q, word[:n]) for n in range(1, len(word)+1)]
    law, ac = r.steps[-1]
    assert all(r.received(who, "law") == law for who in LATE[:3])
    assert r.received("ends", "relation") == ac
    assert r.before["fresh"] == ("ready:" + law, {}, ())
    for j, who in enumerate(OLD):
        target = relation(separate[j] if law in BITS else law)
        assert r.before[who] == ("ready:" + target, {}, ())
    assert r.before["ends"] == (relation(ac), {}, ())
    assert r.result() is None
    g = r.engine
    assert g.view("directive") == ("start", {}, ())
    # No other routes into an old reader or the fresh one.
    for name in LATE:
        actual = {src for src, dst in g.wires.items() if dst[0] == name}
        fixed = {("directive", name)}
        if name in OLD:
            fixed |= {("cycle", name), ("cycle", "to"+str(OLD.index(name)+1))}
        elif name == "fresh":
            fixed |= {("cycle", "new"), ("cycle", "to3")}
        else:
            fixed.add(("cycle", "ends"))
        assert actual == fixed
    if choice == "ends":
        target = relation(ac)
    else:
        target = relation(separate[LATE.index(choice)] if law in BITS else law)
    assert r.select(choice) == target
    complete(r, target, colours)
    selected = [e for e in r.events[r.pre_count:] if e.part == choice]
    assert selected[0].before == r.before[choice][0] and selected[0].incoming == ("cue", "use")
    assert selected[-1].send == ("move", target)
    if choice != "fresh":
        assert len(selected) == 1
    else:
        raw = str(int(separate[2]) ^ int(p))
        assert selected[1].incoming == ("new", raw)
        assert len(selected) == 2 and selected[0].send == ("trigger", "act")
    for other in LATE:
        if other != choice:
            assert r.engine.view(other) == r.before[other]
    return r


def sweep():
    totals = {}
    pre = {}
    samples = {}
    for order, q in product((TRI, PATH, TRI[:2]), (2, 3)):
        count = 0
        label = " ".join(order) + f" q{q}"
        table = {}
        for word, options in sorted(worlds(order, q).items()):
            if len(word) != len(order):
                continue
            table[word] = expected(order, q, word)
            # One actual arrangement per feasible (word, outside law).
            for outside, marks in dict(options).items():
                p = str(outside)
                for j, separate in enumerate(WORDS):
                    shared = None
                    for choice in LATE:
                        colours = FIELDS[j % len(FIELDS)]
                        r = ordinary(order, q, word, p, marks, separate, colours, choice)
                        count += 1
                        # Every choice starts with the same preparation.
                        before = r.events[:r.pre_count]
                        assert shared is None or before == shared
                        shared = before
                        law, ac = r.steps[-1]
                        if law in BITS:
                            for k, role in enumerate(OLD):
                                pair = r.received(role, "old") + law
                                previous = pre.setdefault(pair, r.before[role])
                                assert previous == r.before[role]
                        if order == TRI[:2] and choice == "ends" and separate == "000":
                            samples[label + " " + word] = dict(prefixes=r.steps, outcome=r.result(),
                                                               direction=r.engine.view("look")[0])
        totals[label] = dict(trials=count, tables=table)
    assert pre["00"] == pre["11"] and pre["01"] == pre["10"] and pre["00"] != pre["01"]
    return dict(contacts=totals, old_state_by_actual_input=pre, earlier_endpoint_uses=samples)


def order_changes():
    result = []
    for word, order, q, p in (
            ("0011", ("AB", "BC", "CA", "AD"), 2, "1"),
            ("0011", ("AD", "BC", "CA", "AB"), 2, "0"),
            ("110001", ("AE", "AF", "AB", "BC", "CD", "DA"), 3, "1"),
            ("110001", ("AB", "BC", "CD", "AE", "AF", "DA"), 3, "0")):
        record = {}
        for w, law in ((word, p), ("".join(map(opposite, word)), opposite(p))):
            options = worlds(order, q)
            marks = dict(options[w])[int(law)]
            # Check exactly what is possible before the *last* pair.
            a, b = order[-1]
            relations = {s[a] != s[b] for _, s in options[w[:-1]]}
            if q == 3:
                assert relations == {False, True}
            r = ordinary(order, q, w, law, marks, "001", "01", "fresh")
            assert r.steps[-1][0] == law
            if q == 2:
                assert r.steps[2][0] == (law if order[0]=="AB" else "?")
            # Only the pair and the unannotated bit reach a local candidate
            # alongside the contributions already made on that pass.
            for key in r.candidates:
                seen = [e.incoming[1][:3] for e in r.events if e.part == key]
                assert seen == [pair + bit for pair, bit in zip(r.order, w)]
            # Hold all independent raw bits fixed too. Unlike the first control,
            # the outside relations now differ for opposite conventions.
            separate = "".join(str(int(x) ^ int(law)) for x in "001")
            matched = {}
            for name in ("fresh", "first", "second"):
                fixed = ordinary(order, q, w, law, marks, separate, "01", name)
                inlet = fixed.received("cycle", "contact")
                assert inlet == "00" + w + ("1" if name == "fresh" else "")
                matched[name] = dict(inlet=inlet, opening=fixed.engine.view("look")[0])
            assert r.engine.view("look")[0] == "right"
            record[w] = dict(values=marks, final_pair_possible=sorted(relations),
                             law=law, stages=r.steps, opening=r.engine.view("look")[0],
                             inlet=r.received("cycle", "contact"), fixed_signals=matched)
        values = list(record.values())
        assert values[0]["values"] == values[1]["values"]
        result.append(dict(order=order, cases=record))
    for a, b in ((result[0], result[1]), (result[2], result[3])):
        for w in a["cases"]:
            for who in ("fresh", "first", "second"):
                x, y = (v["cases"][w]["fixed_signals"][who] for v in (a, b))
                assert x["inlet"] == y["inlet"] and x["opening"] != y["opening"]
    return result


def controlled():
    # Same initial raw replies 01, fresh raw 1 under opposite conventions.
    # Then vary each earlier pair and vary the fresh return independently.
    samples = []
    contrasts = 0
    for raw, choice, colours in product(WORDS, LATE[:3], FIELDS):
        routes = []
        for word, law in (("001", "1"), ("110", "0")):
            marks = dict(A=0, B=1, C=0)
            separated = "".join(str(int(x) ^ int(law)) for x in raw)
            s = ordinary(TRI, 3, word, law, marks, separated, colours, choice)
            assert s.received("cycle", "contact")[:2] == raw[:2]
            if choice == "fresh":
                assert s.received("fresh", "new") == raw[-1]
            routes.append(s.engine.view("look")[0])
            if raw == "011" and colours == "01":
                samples.append(s.describe(detail=(word == "001" and choice == "fresh")))
        assert set(routes) == {"left", "right"}
        contrasts += 1
    return dict(contrasts=contrasts, examples=samples)


def isolate():
    # Use exactly one candidate for a partition. Intervene only at its inlet.
    records = {}
    for title, change, law in (("intact", None, "1"),
                               ("suppress survivor", (3, (0, 1, 0), "1"), "-"),
                               ("keep additional", (3, (0, 0, 0), "0"), "?"),
                               ("open ends", (3, (0, 1, 2), "1"), "1")):
        for selection in LATE:
            run = Run(TRI, 3, {"A": 0, "B": 1, "C": 0}, "1", "110", one_case=change)
            assert run.word() == "001" and run.steps[-1][0] == law
            assert run.received("cycle", "contact") == "00001"
            last = [e for e in run.events if e.part in run.candidates][-len(run.candidates):]
            assert all(e.incoming[1][2] == ("0" if change and run.candidates[e.part]
                                           == change[1:] else "1") for e in last)
            assert all(run.received(who, "law") == law for who in LATE[:3])
            if change and run.edits[0][1] == last[-1].part:
                # The last element sends no bit onwards. Only the summary travels.
                assert len(run.edits) == 1 and len(last[-1].send[1]) == 2
            elif change:
                assert len(run.edits) == 2
                label, part, before, after = run.edits[1]
                assert label == "restore at next inlet" and before[2] == "0" and after[2] == "1"
                assert next(e for e in last if e.to[0] == part).send == ("out", before)
                assert next(e for e in last if e.part == part).incoming == ("in", after)
            ac = "?" if title == "open ends" else ("0" if law != "-" else "-")
            assert run.steps[-1] == law + ac
            endpoints = relation(ac)
            outcome = (endpoints if selection == "ends" else
                       relation("110"[LATE.index(selection)] if law == "1" else law))
            assert run.select(selection) == outcome
            complete(run, outcome, "01")
            if selection == "first":
                records[title] = run.describe(detail=True)
                records[title]["selections"] = {}
            records[title]["selections"][selection] = outcome
    return records


def transfers():
    count = 0
    interruptions, shifted = [], []
    for old, p, affected, called, field in product(WORDS, BITS, LATE[:3], LATE, FIELDS):
        params = (TRI, 3, {"A": 0, "B": 1, "C": 0}, p, old, field)
        changed = Run(*params, change=affected)
        pending = Run(*params, hold=affected)
        normal = Run(*params)
        # All three procedures receive identical returns and form the
        # same convention before any copy is altered or withheld.
        assert changed.steps == pending.steps == normal.steps
        assert changed.steps[-1][0] == p
        assert len({r.received("cycle", "contact") for r in (normal, pending, changed)}) == 1
        for who in LATE:
            if who == affected:
                assert changed.received(who, "law") == opposite(p)
                assert pending.received(who, "law") == ""
                assert normal.received(who, "law") == p
            else:
                assert changed.before[who] == pending.before[who] == normal.before[who]
        required = "left" if called == "ends" else relation(old[LATE.index(called)])
        assert normal.select(called) == required
        complete(normal, required, field)
        target = (relation(opposite(old[LATE.index(called)])) if called == affected
                  else required)
        assert changed.select(called) == target
        complete(changed, target, field)
        status = pending.select(called)
        waiting = pending.engine.view(affected)
        if called == affected:
            assert status == "start" and pending.result() is None
            assert waiting[0].startswith("pending") and not waiting[2]
        else:
            assert status == required
            complete(pending, required, field)
        assert pending.release() == required
        complete(pending, required, field)
        assert pending.result() == normal.result()
        assert pending.engine.view(affected) == normal.engine.view(affected)
        if (old, p, field) == ("101", "1", "00"):
            shifted.append(dict(changed=affected, selected=called, ordinary=required,
                                site=target, received=changed.result()))
            if called == affected:
                interruptions.append(dict(held=affected, pending=waiting, during=status,
                                          restored=pending.describe()))
        count += 1
    return dict(triplets=count, held_examples=interruptions, changed_examples=shifted)


def endpoints():
    # A different site can carry either the same or a different mark.
    reports = {}
    for d, replace in ((0, False), (0, True), (1, True)):
        marks = {"A": 0, "B": 0, "C": 0, "D": d}
        s = Run(TRI, 2, marks, "0", "011", substitute=(3, "CD") if replace else None)
        changed = d == 1 and replace
        assert s.word() == ("001" if changed else "000")
        assert s.steps[-1][0] == ("1" if changed else "0")
        assert s.select("fresh") == ("left" if changed else "right")
        assert s.received("fresh", "new") == "1"
        reports[f"D{d} changed {replace}"] = s.describe()
        if not replace:
            baseline = [e for e in s.events if e.part != "meter"]
        if replace and not d:
            assert baseline == [e for e in s.events if e.part != "meter"]
    # Actual repeated physical contact. Change only the final bit delivered.
    order = TRI + ("AC",)
    for who, altered in product(LATE, (None, 4)):
        s = Run(order, 2, {"A": 0, "B": 0, "C": 0}, "0", "011", flip_contact=altered)
        assert s.word() == ("0001" if altered else "0000")
        if altered:
            assert s.steps[-1] == "--" and not s.kept()
            assert s.select(who) == "conflict" and s.result() == ("status", "conflict")
        else:
            assert s.select(who) in ("left", "right")
        if who == "fresh":
            reports["repeated, altered" if altered else "repeated, intact"] = s.describe()
    return reports


if __name__ == "__main__":
    print(json.dumps(dict(preparations=sweep(), order=order_changes(), cross=controlled(),
                          contributions=isolate(), readers=transfers(), changes=endpoints()),
                     sort_keys=True, indent=2))
