"""Follow-up: pass each newly installed place and saved bit to a continuing device."""
from itertools import product
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from connections import Addressed, MARKS, Bank, Stream, bits, covered, name, pins, EARLY
from worlds import arrangements, table
from order_use import Subject, run, fetched


class ReceivingEnd(Addressed):
    def __init__(self):
        super().__init__(2)
        self.calls = []

    def assert_value(self, i, v):
        super().assert_value(i, v)
        self.calls.append((i, v))


class Relay:
    """Only ever invoked on a compatible stream. Silence never revokes a pin."""
    def __init__(self, destination):
        self.destination = destination
        self.sent = set()

    def transmit(self, installed, retained):
        for report, place in enumerate(installed):
            if place is not None and report not in self.sent:
                self.destination.assert_value(place, retained[report])
                self.sent.add(report)


def gate(old):
    return tuple(sum(1 << v for v in (0, 1) if old.pulse(i, v)) for i in range(8))


def effect(old):
    return {"assertions": [name(i) + "=" + str(v) for i, v in old.calls],
            "admitted": [bits(m) for m in gate(old)]}


def coupled(record, change=None, visit=None):
    sender, receiver = Stream(record.limits, "covered"), ReceivingEnd()
    link = Relay(receiver)
    early = {tick: (int(s), 0) for tick, s in zip(EARLY, MARKS)}
    late = dict(zip(record.ticks, map(int, record.word), strict=True))
    for t in range(record.ticks[-1]+1):
        sender.tick(early.get(t), late.get(t))
        if t in early:
            receiver.arrive(early[t][0])
        if t in late:
            assert not sender.unit.conflict
            if t == record.ticks[-1] and change is not None:
                change(sender)
            link.transmit(sender.unit.installed, sender.bits)
            assert link.destination is receiver
            if visit is not None:
                visit(t, receiver)
    return sender, receiver


def all_records():
    oracle = table(MARKS)
    worlds = list(arrangements(MARKS))
    stages = assertions = final_flips = 0
    for r, (origin, values) in oracle.items():
        if not any(r):
            continue
        trace = covered(*r)
        prefix = [""]*4
        required, usage = [], set()

        def check(t, old):
            nonlocal stages, assertions
            j = (t - 17) // 4
            prefix[j] += trace.word[sum(map(len, prefix))]
            options = oracle[tuple(prefix)][0]
            for index, mask in enumerate(options):
                if mask.bit_count() == 1 and index not in usage:
                    usage.add(index)
                    required.append((mask.bit_length()-1, int(trace.word[index])))
                    assertions += 1
            assert old.calls == required
            allowed = [s for s in worlds if all(int(s[i]) == b for i, b in required)]
            assert allowed
            predicted = tuple(sum(1 << int(v) for v in set(column))
                              for column in zip(*allowed))
            assert gate(old) == predicted
            stages += 1

        sender, old = coupled(trace, visit=check)
        assert sender.unit.origins == origin and sender.unit.enabled == values
        assert all(m & v == v for m, v in zip(gate(old), values))
        final_flips += gate(old) != values
    empty = ReceivingEnd()
    for s in MARKS:
        empty.arrive(int(s))
    assert gate(empty) == oracle[("",)*4][1] and not empty.calls
    return {"records": len(oracle), "after_receipt_checks": stages, "assertions": assertions,
            "records_with_loss_at_one_or_more_places": final_flips}


def interventions():
    def alter(tag):
        def change(s):
            if tag == "block":
                s.unit.installed[0] = None
            elif tag == "redirect":
                s.unit.installed[0] = 1
            elif tag == "change_data":
                s.bits[0] ^= 1
            elif tag == "clear_copy_log":
                s.unit.copies.clear()
            elif tag == "change_other_register":
                s.unit.bits[0] ^= 1
        return change

    rows = {}
    for middle, g in (("00", 2), ("01", 1)):
        record = covered("1", middle, "11")
        checks = {}
        for tag, need in [("ordinary", [(0,1)]), ("block", []), ("redirect", [(1,1)]),
                          ("change_data", [(0,0)]), ("clear_copy_log", [(0,1)]),
                          ("change_other_register", [(0,1)]), ("restored", [(0,1)])]:
            sender, receiver = coupled(record, alter(tag))
            assert receiver.calls == need
            assert sender.unit.enabled[6] == g and gate(receiver)[6] == 3
            assert gate(receiver) == tuple(1 << dict(need)[i] if i in dict(need) else 3
                                           for i in range(8))
            replay = pins(record, sender)
            assert replay["settled_reports"] == ([] if tag == "clear_copy_log"
                                                  else [[26, 1, "A", 1]])
            checks[tag] = dict(live=effect(receiver), replay=replay["settled_reports"])
        rows[record.word] = dict(original_G=bits(g), results=checks)
    return rows


def rivals():
    # A complementary value would reproduce an ordinary pair.
    def flip_second(s):
        s.bits[1] ^= 1

    pair = covered("01", "00")
    _, intact = coupled(pair)
    altered, two = coupled(pair, flip_second)
    assert intact.calls == [(1, 0), (0, 1)] and two.calls == [(1, 0), (0, 0)]
    assert gate(two)[0] == 1 and gate(intact)[0] == 2
    assert 1 - altered.bits[0] != two.pins[0]

    def flip_earlier(s):
        assert s.unit.installed[0] == 0 and s.bits[0] == 1
        s.bits[0] = 0

    record = covered("1", "00", "11", "1")
    snapshots = []
    sender, continuing = coupled(record, flip_earlier,
                                 lambda t, recv: snapshots.append(tuple(recv.calls)))
    assert snapshots == [()] * 4 + [((0, 1),), ((0, 1), (6, 1))]
    rebuilt = ReceivingEnd()
    for v in MARKS:
        rebuilt.arrive(int(v))
    Relay(rebuilt).transmit(sender.unit.installed, sender.bits)
    assert rebuilt.calls == [(0, 0), (6, 1)]
    assert gate(continuing)[2:4] == (1,1) and gate(rebuilt)[2:4] == (3,3)
    return {"ordinary_pair": effect(intact), "second_bit_altered": effect(two),
            "old_data_changed_after_delivery": {"continuing": effect(continuing),
                                                "rebuilt": effect(rebuilt)}}


def natural_control():
    # Only availability at B differs. Supply all bank bits at the arrivals.
    counts = {"ordinary_C_reads": 0, "changed_C_reads": 0, "ordinary_C_zero": 0,
              "changed_C_zero": 0}
    for local in product((0, 1), repeat=6):
        for swap in (False, True):
            a, b = Subject(), Subject()
            banks = (Bank(), Bank())

            def deliver(d, bank, word):
                for c in word:
                    if c.isalpha():
                        bank.data.append(local[len(bank.data)])
                    d.add(c)

            for d, bank, word in zip((a,b), banks, ("UX11YZ", "U1XYZ1")):
                deliver(d, bank, word)
            assert [k for k in vars(a) if vars(a)[k] != vars(b)[k]] == ["available"]
            assert a.available == 12 and b.available == 14
            if swap:
                a.available, b.available = b.available, a.available
            for d, bank in zip((a,b), banks):
                deliver(d, bank, "0XY11")
                assert tuple(bank.data) == local
            outputs = [fetched(d, bank) for d, bank in zip((a,b), banks)]
            assert outputs[not swap] == {"read": "", "equal": None}
            assert outputs[swap] == {"read": "C", "equal": local[2] == 0}
            label = "changed" if swap else "ordinary"
            counts[label+"_C_reads"] += 1
            counts[label+"_C_zero"] += outputs[swap]["equal"]
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(json.dumps({"links": interventions(), "rivals": rivals(),
                      "one_bit_exchange": natural_control(), "canonical": all_records()}, indent=2))
