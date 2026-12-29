"""Follow-ups about the richer delivery. Ordered rows in output use X,Y,W."""
from dataclasses import asdict
from itertools import product
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from connections import OPEN, ABSENT, Starts
from episodes import use, actual_options, on_demand, fixed, Field
from switches import CUTS, Bench, example, run
from later import terrain, Binding, Sum, Actuator, parse
import delay


def joint(packet, lines="XYW"):
    """All injective combinations, using separate fresh sites where permitted."""
    possibilities = []
    for w in lines:
        options = sorted(packet[w].known)
        if packet[w].elsewhere:
            options.append(w.lower())
        possibilities.append(options)
    return {p for p in product(*possibilities) if len(set(p)) == len(p)}


def before_and_after():
    out = {}
    for case in CUTS:
        events = example(case, extra=case == "conflict").contacts
        packets = []
        for seq in events[:-1], events:
            r = run(seq)
            hand = r.hand_over(True)
            actual = {tuple(a[w] or w.lower() for w in "XYW") for a in actual_options(seq)}
            assert actual == joint(hand)
            packets.append(dict(W=sorted(hand["W"].known), outside=hand["W"].elsewhere,
                                address=asdict(r.address("W")), simultaneous=len(actual)))
        if case in ("first", "second"):
            assert packets[0]["outside"] and not packets[1]["outside"]
            assert packets[0]["W"] == packets[1]["W"] == ["R" if case == "first" else "P"]
        out[case] = packets
    return out


def cardinality():
    """Same original controls, allowance and rows. Vary just one reading."""
    high = example("open")
    low = Bench(high.drivers)
    for w in "XYW":
        low.read(w)
    low.take("W")  # second low waits throughout the operations
    for sequence in ("PQR", "RQP"):
        for move in sequence:
            low.operate(move)
        low.read("X")
        low.read("Y")
    low.deliver("W")
    assert high.contacts[:-1] == low.contacts[:-1]
    assert (high.contacts[-1], low.contacts[-1]) == (("read", "W", 1), ("read", "W", 0))
    a, b = (run(x.contacts) for x in (high, low))
    assert a.hand_over() == b.hand_over() == dict.fromkeys("XYW", OPEN)
    u, v = a.hand_over(True), b.hand_over(True)
    assert u["X"] == v["X"] and u["Y"] == v["Y"]
    assert u["W"].known == v["W"].known == frozenset("PQR")
    assert not u["W"].elsewhere and v["W"].elsewhere
    rows = []
    for record, hand, expected in [(high, u, fixed("D")), (low, v, OPEN)]:
        before, visit, _ = use(hand.copy(), "W steps 1 + 1 to Dax", terrain(True), Sum())
        assert before == on_demand(record.contacts, 2, terrain(True)) == expected
        assert visit == (["D"] if expected == fixed("D") else [])
        rows.append(dict(last=record.contacts[-1], familiar=sorted(hand["W"].known),
                         outside=hand["W"].elsewhere, visited=visit))
    return rows


def replace_and_select():
    reports = [run(example(case).contacts).hand_over(True) for case in ("first", "second")]
    result = []
    for i, (a, b) in enumerate((reports, reports[::-1])):
        mixed = {**a, "W": b["W"]}
        assert not joint(mixed) and len(joint(a)) == len(joint(b)) == 2
        changes = []
        for version in (a, mixed, b, a):
            status, visits, _ = use(version.copy(), "W steps 1 + 1 to Dax", terrain(), Sum())
            assert visits == [status.site]
            changes.append(visits[0])
        assert changes == (list("LJJL") if i == 0 else list("JLLJ"))
        # Select neither name during writing. Two possible selection orders
        # act on the same pair, including after a request for an absent name.
        writer = Binding(a)
        for phrase in ("W steps 1 to Luma", "W steps 1 + 1 to Dax"):
            writer.apply(parse(phrase, Sum()), terrain())
        actor = Actuator(writer.delivery())
        del writer
        field = Field(False)
        for name in ("Luma", "Dax", "NoEntry", "Dax", "Luma"):
            observed = actor.look(name, field)
            assert observed == (ABSENT if name == "NoEntry" else 0)
        assert field.visits == list("CLLC" if i == 0 else "AJJA")
        result.append(dict(first_mixed_second_first=changes, legal=[True, False, True, True],
                           later_selections=field.visits))
    return result


def shared_allowance():
    x, xx = ("read", "X", 0), ("read", "X", 1)
    y, yy = ("read", "Y", 0), ("read", "Y", 1)
    p, q = ("move", "P"), ("move", "Q")
    a, b = (x, y, p, q, yy, xx), (x, y, p, yy, q, xx)
    old = run(a, 1).hand_over(True)
    assert old == run(b, 1).hand_over(True)
    assert all(v == Starts(frozenset("PQ"), True) for v in old.values())
    sets = []
    for seq in a, b:
        lines, worlds = delay._worlds("".join(e[1] for e in seq))
        readings = tuple(tuple(e[2] for e in seq if e[1] == w) for w in lines)
        fits = {pair for pair, streams in worlds.items() if readings in streams[1]}
        assert all({p[i] for p in fits} == {"P", "Q", w.lower()} for i, w in enumerate(lines))
        sets.append(fits)
    assert sets[0] - sets[1] == {("x", "Q")}
    assert len(sets[0]) == 6 and len(sets[1]) == 5
    return dict(independent_combinations=sorted(joint(old, "XY")), actual=[sorted(g) for g in sets])


if __name__ == "__main__":
    print(json.dumps(dict(first_entry=before_and_after(), coverage=cardinality(),
                          edits=replace_and_select(), common_allowance=shared_allowance()),
                     indent=2))
