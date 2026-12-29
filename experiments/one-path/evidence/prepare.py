"""First phase. Present ordinary tick streams and collect real first deposits."""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from activity import Continuing, Shared, compact_start, compact_cycle, retained_counts
from apparatus import History, trial
from receiver import Register

PULSES = (4, 5)
ORDERS = ((4, 5), (5, 4))
PASTS = tuple("".join(choices) for choices in product("IJ", repeat=2))
# I = earlier constant prefix. J = history II in the plan.
TIMINGS = {"I": ((0, 5), (1, 5), (1, 5)),
           "J": ((1, 4), (0, 6), (0, 6))}
ITEMS = {"I": ("00", "11"), "J": ("01", "10")}


def earlier(worlds, pulse, step, items=None):
    world = worlds[pulse - 4]
    source, travel = TIMINGS[world][step]
    pair = (items or ITEMS[world]) if step == 2 else ("01", "11")
    return History(*pair, 1, source, travel, pulse, 0)


def further(pulse, name):
    gap, source, travel = {"A": (1, 0, 5), "B": (1, 1, 5),
                           "C": (2, 0, 6), "D": (2, 0, 5)}[name]
    return History("01", "11", gap, source, travel, pulse, 0)


def read(history):
    r = Register()
    frames = trial(r, history)
    signals = tuple("".join("." if v is None else str(v) for v in col)
                    for col in zip(*frames))
    return r, signals


def present(worlds, order, memory="all", rule="depend", items=None):
    recipient = Continuing(memory, rule)
    signals, deposits = [], []
    for p in PULSES:
        for step in (0, 1):
            r, trace = read(earlier(worlds, p, step))
            recipient.example(r)
            signals.append(trace)
    for p in order:
        r, trace = read(earlier(worlds, p, 2, items))
        deposits.append(recipient.start(r))
        signals.append(trace)
    return recipient, tuple(deposits), tuple(signals)


def small(worlds, order, memory="all", items=None):
    # This separate construction never receives a Continuing instance.
    table = Shared(memory)
    for p in PULSES:
        for step in (0, 1):
            table.example(read(earlier(worlds, p, step))[0])
    records, pulses = [], []
    for p in order:
        r = read(earlier(worlds, p, 2, items))[0]
        records.append(compact_start(r, table))
        pulses.append(r.elapsed)
    # The last entry is for the alternative implementation only.
    return table, tuple(records), pulses[0] - 4, tuple(pulses)


def describe(machine, first, signals):
    return dict(contacts=signals,
                admitted={str(p): sorted(machine.table.current(p)) for p in PULSES},
                observed=[r._asdict() for r in machine.records],
                matched=[p._asdict() for p in machine.pairs],
                measured=machine.pulses.copy(), first=[a._asdict() for a in first])


def key(worlds, order):
    return worlds + "-" + "".join(map(str, order))


def encode(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode("ascii")


def phase_one():
    rows = {}
    for worlds, order in product(PASTS, ORDERS):
        rec, first, traces = present(worlds, order)
        table, records, bit, counts = small(worlds, order)
        assert first == compact_cycle(records, table, bit)
        assert first == retained_counts(records, table, counts)
        rows[key(worlds, order)] = describe(rec, first, traces)
    return encode(rows)


def check_seal():
    data = (ROOT / "first.json").read_bytes()
    assert sha256(data).hexdigest() == (ROOT / "first.sha256").read_text().split()[0]
    assert phase_one() == data
    return json.loads(data)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave checks on.")
    if sys.argv[1:] == ["--record"]:
        data = phase_one()
        with (ROOT / "first.json").open("xb") as f:
            f.write(data)
        with (ROOT / "first.sha256").open("x") as f:
            f.write(sha256(data).hexdigest() + "  first.json\n")
    elif sys.argv[1:]:
        raise SystemExit("No arguments to replay.")
    print("First deliveries reproduced for", len(check_seal()), "prefixes.")
    print((ROOT / "first.sha256").read_text(), end="")
