"""Second phase. Retain earlier work, change future contacts, record deliveries.

The test operator can edit state in the separately marked intervention series.
The recipient has no access to this file's loop counters or logs.
"""
from collections import Counter
import csv
import io
from itertools import product
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from activity import RULES, compact_cycle, retained_counts
from apparatus import History, ITEMS
from prepare import (PASTS, PULSES, ORDERS, present, read, further, key, describe,
                     check_seal, encode, small)

MEMORIES = ("all", "three", "runs")
PATHS = ("CCABA", "D")
FIELDS = ("passed1", "passed2", "deposit1", "deposit2", "timer1", "timer2")


def csv_bytes(rows):
    out = io.StringIO(newline="")
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue().encode("ascii")


def letters(seq):
    return "".join(str(i) for i in seq) or "-"


def show(acts):
    passed = tuple("".join("EL"[i] for i in a.through) or "-" for a in acts)
    return (*passed, *(letters(a.deposits) for a in acts), *(a.tick for a in acts))


def age_text(table, pulse):
    return ",".join(map(str, sorted(table.current(pulse)))) or "-"


def trajectories(seal):
    rows = [("prefix", "changed_pulse", "memory", "rule", "sequence", "cycle",
             "added", "instant", "received", "sent", "admitted4", "admitted5", *FIELDS)]
    for past, order, pulse, memory, path in product(PASTS, ORDERS, PULSES, MEMORIES, PATHS):
        name = key(past, order)
        for rule in RULES:
            recipient, first, traces = present(past, order, memory, rule)
            frozen = json.loads(encode(describe(recipient, first, traces)))
            assert frozen == seal[name]
            common = (name, pulse, memory, rule, path)
            small_table, regs, bit, counts = small(past, order, memory)
            ledger = [first]
            for n, char in enumerate("." + path):
                if n:
                    r, sig = read(further(pulse, char))
                    recipient.example(r)
                    small_table.example(r)
                else:
                    sig = ("-",) * 3   # Repeat without changing evidence
                acts = recipient.cycle()
                ledger.append(acts)
                if rule == "depend":
                    assert acts == compact_cycle(regs, small_table, bit)
                    assert acts == retained_counts(regs, small_table, counts)
                rows.append((*common, n, char, *sig, age_text(recipient.table, 4),
                             age_text(recipient.table, 5), *show(acts)))
            # The external record is intentionally append-only and never supplied back.
            assert [a._asdict() for a in ledger[0]] == [a._asdict() for a in first]
            assert json.loads(encode([a._asdict() for a in ledger[0]])) == seal[name]["first"]
    return csv_bytes(rows)


def interventions():
    rows = [("series", "step", "admitted4", "admitted5", *FIELDS)]

    def log(label, machine, step):
        v = machine.cycle()
        rows.append((label, step, age_text(machine.table, 4), age_text(machine.table, 5),
                     *show(v)))
        return v

    def edit(machine, field, value):
        original = machine.records[0]
        machine.records[0] = original._replace(**{field: value})
        return original

    def add(machine, letter):
        machine.example(read(further(4, letter))[0])

    for moment in ("before", "suspended"):
        m, _, _ = present("JJ", (4, 5))
        if moment == "suspended":
            add(m, "C")
        start = log(moment, m, "initial")
        for kind, field, new in [("E", "values", (1, 1)), ("L", "values", (0, 0)),
                                 ("arrival", "late", 0), ("interval L", "ages", (6, 6))]:
            original = edit(m, field, new)
            log(moment, m, "change " + kind)
            m.records[0] = original
            assert log(moment, m, "restore " + kind) == start

    m, _, _ = present("JJ", (4, 5))
    prior = log("association", m, "before")
    saved = m.table.state[4]
    add(m, "C")
    stopped = log("association", m, "after C")
    m.pulses.reverse()
    log("association", m, "exchange stored pulse associations")
    m.pulses.reverse()
    assert log("association", m, "restore associations") == stopped
    emptied = m.table.state[4]
    m.table.state[4] = saved
    assert log("association", m, "restore earlier table entry") == prior
    m.table.state[4] = emptied
    assert log("association", m, "restore later table entry") == stopped

    for rule in ("depend", "delete", "fresh", "copy"):
        m, _, _ = present("JJ", (4, 5), "three", rule)
        label = "changed dormant input " + rule
        add(m, "C")
        log(label, m, "suspended")
        original = edit(m, "values", (0, 0))
        log(label, m, "change L")
        for n, char in enumerate("CABA", 1):
            add(m, char)
            log(label, m, str(n) + " add " + char)
        m.records[0] = original
        log(label, m, "restore L")

    for order in ((4, 4), (5, 5)):
        m, _, _ = present("JJ", order)
        label = "same class " + letters(order)
        log(label, m, "before")
        add(m, "C")
        log(label, m, "after C")
    return csv_bytes(rows)


def crossed():
    # All source and journey variants of the extra example, all item pairs at
    # first use. Both destinations get the same item pair; their hidden senders
    # may differ. Each fresh recipient gets exactly one post-use example.
    summary = Counter()
    for past, order, p, gap, source, transit, first, second in product(
            PASTS, ORDERS, PULSES, (1, 2), (0, 1), (4, 5, 6), ITEMS, ITEMS):
        target = History("01", "11", gap, source, transit, p, 0)
        rec, issued, _ = present(past, order, items=(first, second))
        t, regs, bit, counts = small(past, order, items=(first, second))
        assert issued == compact_cycle(regs, t, bit)
        r, _ = read(target)
        rec.example(r)
        t.example(r)
        result = rec.cycle()
        assert result == compact_cycle(regs, t, bit) == retained_counts(regs, t, counts)
        # Independent arithmetic prediction from the external experimenter's facts.
        arrival = source * gap + transit
        permits = 5 in (arrival, arrival - gap)
        for slot, a in enumerate(result):
            q = order[slot]
            which = 1 if past[q-4] == "I" else 0
            v = int(second[0] == (first, second)[which][1])
            assert issued[slot] == ((1,), (v,), 5)
            active = permits or p != q
            assert a == (((1,), (v,), 5) if active else ((), (), 5))
        summary[gap, "EL"[source], transit, arrival, arrival-gap, *show(result)[:2]] += 1
    cols = ("gap", "sender", "transit", "age_E", "age_L", "passed1", "passed2", "cases")
    return csv_bytes([cols, *[(*k, v) for k, v in sorted(summary.items())]])


def produce():
    seal = check_seal()
    return {"cycles.csv": trajectories(seal), "edits.csv": interventions(),
            "crossed.csv": crossed()}


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--record"]):
        raise SystemExit("Use assertions. No arguments for replay.")
    for name, data in produce().items():
        if sys.argv[1:]:
            with (ROOT / name).open("xb") as f:
                f.write(data)
        else:
            assert (ROOT / name).read_bytes() == data, name
        print(name, len(data.splitlines()) - 1, "rows")
