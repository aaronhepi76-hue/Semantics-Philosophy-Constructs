"""Check sampling schedules and separate fields for the timer and pairing."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from activity import Act, timer, compare, compact_cycle, retained_counts
from prepare import ORDERS, PASTS, PULSES, present, read, further, small


def schedules():
    for path in ("CCABA", "CAAA"):
        summary = Counter()
        for schedule in product((False, True), repeat=len(path)):
            m, _, _ = present("JJ", (4, 5), "three", "delete")
            seen_invalid = False
            for char, sample in zip(path, schedule, strict=True):
                m.example(read(further(4, char))[0])
                if sample:
                    seen_invalid |= 5 not in m.table.current(4)
                    m.cycle()
            assert 5 in m.table.current(4)
            a, b = m.cycle()
            assert b.deposits == (1,) and a.tick == b.tick == 5
            assert a.deposits == (() if seen_invalid else (1,))
            summary[bool(a.deposits)] += 1
        print(path, "sample opportunities followed by final demand.",
              "Silent", summary[False], "delivers", summary[True])


def isolated(old, times, table, bit):
    # Separate selector input from the interval, even if their numbers agree.
    # No access to the earlier episodes, pulse vector or destination truth.
    result = []
    for slot, (r, t) in enumerate(zip(old, times, strict=True)):
        p = 4 + ((bit + slot) % 2)
        ok = r.age in table.current(p)
        result.append(Act((1,) if ok else (),
                          (compare(r.value, r.late),) if ok else (), timer(t)))
    return tuple(result)


def shared_age():
    count = 0
    print("Step, admitted, full deposit, shared field, separate fields, edited tick")
    for worlds, order, p in product(PASTS, ORDERS, PULSES):
        m, _, _ = present(worlds, order, "three")
        table, old, bit, counts = small(worlds, order, "three")
        for n, char in enumerate(".CCABA"):
            if n:
                r = read(further(p, char))[0]
                m.example(r)
                table.example(r)
            baseline = m.cycle()
            assert baseline == compact_cycle(old, table, bit)
            for slot, age in product((0, 1), range(1, 11)):
                record = m.records[slot]
                times = [r.age for r in old]
                times[slot] = age
                m.records[slot] = record._replace(ages=(record.ages[0], age))
                full = m.cycle()
                edited = list(old)
                edited[slot] = old[slot]._replace(age=age)
                single = compact_cycle(edited, table, bit)
                assert single == retained_counts(edited, table, counts)
                fixed = isolated(old, times, table, bit)
                assert fixed == full
                assert single[1-slot] == full[1-slot] == baseline[1-slot]
                assert full[slot].tick == single[slot].tick == age
                assert full[slot].deposits == baseline[slot].deposits
                assert bool(single[slot].deposits) == (age in table.current(order[slot]))
                if (worlds, order, p, slot, age) == ("JJ", (4, 5), 4, 0, 6):
                    print(n, sorted(table.current(p)),
                          *(str(a[slot].deposits[0]) if a[slot].deposits else "-"
                            for a in (full, single, fixed)), age)
                m.records[slot] = record
                assert m.cycle() == baseline
                count += 1
    print("Separate timer restored agreement on", count, "edited two-slot cycles.")


def warm():
    """Attempt a three-state update emitter, then ask for the last value separately."""
    combos = set()
    for h in product("AC", repeat=3):
        for next_char in "AC":
            streak = 0
            for c in h:
                streak = streak + 1 if c == "A" else 0
            counter = min(streak, 2)
            incoming = next_char == "A"
            emit = (counter == 2 and incoming)
            newer = min(counter+1, 2) if incoming else 0
            history = "".join(h) + next_char
            assert emit == history.endswith("AAA")
            assert newer == (2 if history.endswith("AA") else int(history.endswith("A")))
            combos.add((newer, int(emit)))
    print("Capped progress plus retained output", sorted(combos))
    assert combos == {(0, 0), (1, 0), (2, 0), (2, 1)}
    for next_p in (4, 5):
        outcomes = []
        for history in ("CAA", "AAA"):
            m, _, _ = present("JJ", (4, 5), "three")
            for c in history:
                m.example(read(further(4, c))[0])
            m.example(read(further(next_p, "A"))[0])
            outcomes.append(int(bool(m.cycle()[0].deposits)))
        assert outcomes == ([1, 1] if next_p == 4 else [0, 1])
        print("Next A in group", next_p, "after CAA versus AAA. Delivery", outcomes)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave checks on.")
    schedules()
    shared_age()
    warm()
