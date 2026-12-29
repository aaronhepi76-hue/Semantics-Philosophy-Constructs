"""Reconstruct transition classes from physical schedules and test the actual recipients."""
from csv import DictReader
from itertools import product
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from prepare import compact_cycle, further, present, read, small


def table(name):
    with (ROOT / name).open(newline="", encoding="ascii") as handle:
        return list(DictReader(handle))


def trace_checks():
    prefixes = json.loads((ROOT / "first.json").read_bytes())
    assert len(prefixes) == 8
    for order in ("45", "54"):
        for past in ("II", "IJ", "JI", "JJ"):
            assert prefixes[past + "-" + order] == prefixes["II-" + order]
    reduced = [{k: v for k, v in p.items() if k not in ("measured", "contacts")}
               for p in prefixes.values()]
    assert all(p == reduced[0] for p in reduced)
    changes = [r for r in table("cycles.csv")
               if (r["cycle"], r["changed_pulse"], r["rule"], r["memory"], r["added"])
               == ("1", "4", "depend", "three", "C")]
    assert {r["prefix"] for r in changes} == prefixes.keys() and len(changes) == 8
    assert len({(r["instant"], r["received"], r["sent"]) for r in changes}) == 1
    for r in changes:
        assert (r["deposit1"], r["deposit2"]) == tuple("1" if p == "5" else "-"
                                                       for p in r["prefix"][-2:])
        assert r["timer1"] == r["timer2"] == "5"

    # Decode recorded contacts without using the stored age columns.
    streams = {}
    for line in (ROOT / "order.txt").read_text().splitlines()[1:4]:
        name, _, _, immediate, received, sent = line.split()
        arrival = received.index("1")
        assert received.rindex("1") - arrival == 4 and sent.index("1") == arrival
        ages = {arrival - i for i, digit in enumerate(immediate) if digit != "."}
        streams[name] = immediate, received, sent, ages

    def history(word):
        rows = [streams[letter][3] for letter in word]
        return [set.intersection(*rows[max(0, i-3):i]) for i in range(2, len(rows)+1)]

    x, y = "ABCBCA", "ABCCBA"
    assert sorted(x) == sorted(y) and x[-1] == y[-1]
    assert all(streams[a][1:3] == streams[b][1:3] for a, b in zip(x, y))
    assert [k for k, (a, b) in enumerate(zip(x, y)) if streams[a][0] != streams[b][0]] == [3, 4]
    assert history(x) == history(y)
    assert (history(x + "A")[-1], history(y + "A")[-1]) == ({4}, {5})


def partitions():
    # A bit at position k represents an available opening k ticks old.
    pairs = set()
    for gap, source, delay in product((1, 2, 3), (0, 1), (4, 5, 6)):
        arrival = delay + source * gap
        pairs.add((1 << arrival) | (1 << (arrival - gap)))
    assert len(pairs) == 15
    observed = set()
    for r in table("starts.csv"):
        t = r["received"].index("1")
        observed.add(sum(1 << (t - r["immediate"].index(i)) for i in "01"))
    assert observed == pairs
    triples = list(product(sorted(pairs), repeat=3))
    for full, expected in ((True, (23, 73, 129, 129)), (False, (2, 3, 4, 4))):
        now = [x & y & z for x, y, z in triples]
        if not full:
            now = [bool(bits & (1 << 5)) for bits in now]
        groups = dict(zip(triples, now, strict=True))
        sizes = [len(set(now))]
        while True:
            future = [tuple(groups[y, z, t] for t in sorted(pairs)) for _, y, z in triples]
            ids = {}
            groups = {s: ids.setdefault((groups[s], v), len(ids))
                      for s, v in zip(triples, future, strict=True)}
            sizes.append(len(ids))
            if sizes[-1] == sizes[-2]:
                break
        assert tuple(sizes) == expected
        assert len(set(future)) == (58 if full else 3)
        assert len(set(zip(future, now))) == expected[-1]


def controls():
    for kind in ("runs", "three"):
        for path, each in product(("CCABA", "CAAA"), (True, False)):
            machine = present("JJ", (4, 5), kind, "delete")[0]
            for letter in path:
                machine.example(read(further(4, letter))[0])
                if each:
                    machine.cycle()
            assert machine.table.current(4) == ({4, 5} if path == "CAAA" else {5})
            assert machine.cycle()[0].deposits == (() if each else (1,))
        for path, pulse in product(("CAA", "AAA"), (None, 4, 5)):
            machine = present("JJ", (4, 5), kind)[0]
            for letter in path:
                machine.example(read(further(4, letter))[0])
            if pulse:
                machine.example(read(further(pulse, "A"))[0])
            assert bool(machine.cycle()[0].deposits) == (path == "AAA" or pulse == 4)
        for path in ("", "C", "CC", "CCABA"):
            machine = present("JJ", (4, 5), kind)[0]
            table, records, bit, _ = small("JJ", (4, 5), kind)
            for letter in path:
                r = read(further(4, letter))[0]
                table.example(r)
                machine.example(r)
            initial = machine.cycle()
            assert initial == compact_cycle(records, table, bit)
            saved = machine.records[0]
            machine.records[0] = saved._replace(ages=(6, 6))
            edited = (records[0]._replace(age=6), records[1])
            full, shared = machine.cycle(), compact_cycle(edited, table, bit)
            assert full[1] == shared[1] == initial[1]
            assert full[0].tick == shared[0].tick == 6
            assert full[0].deposits == initial[0].deposits
            assert bool(shared[0].deposits) == (path == "CC")
            machine.records[0] = saved
            assert machine.cycle() == initial


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions enabled.")
    trace_checks()
    partitions()
    controls()
    print("Checked eight prefixes, order, transition classes and sampling and timer controls.")
