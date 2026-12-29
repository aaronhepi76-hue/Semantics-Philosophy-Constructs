"""Intervene upstream of the sealed transfer. The original receiver is unchanged."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from apparatus import Apparatus, Handover
from exposure import deliver, orders, sample, strip
from first import First
from positions import placements
from selection import Relation, current


def pair(packet):
    rail = Handover.unpack(packet).connect()
    return tuple(rail.move(phase)["destination"] for phase in ("out", "back"))


def rank(value):
    return Relation("fixed", (value,))


def deliveries(case, order="AAABBCCCB"):
    queues, cap = sample(case)
    assert cap == 5
    return deliver(queues, order)


def witnesses():
    result = {}
    for b, c, expected in [("ca", "bcc", ["abcac", "abcca"]), ("cac", "bcc", ["abcac"]),
                           ("cac", "ccb", ["cacba"]), ("abc", "bcc", ["abacc", "abcac", "abcca"])]:
        records = ("aba", b, c)
        values = ["".join(w) for w in product("abc", repeat=5)
                  if all(list(placements(w, r)) for r in records)]
        assert values == expected
        result[" / ".join(records)] = values
    assert all(list(placements("bcabaxx", r)) for r in
               ("aax", "bbx", "aa", "bb", "cab", "cba", "bc", "bc"))
    return result


def same_when_undisturbed(case, required):
    counts = Counter()
    for order in orders():
        front, keep = Apparatus(5), First()
        writes = []
        for time, item in enumerate(deliveries(case, order), 1):
            front.deliver(*item)
            write = keep.update(front)
            if write is not None:
                writes.append((time, write))
        assert front.ready() and not keep.blocked
        assert len(writes) == 1 and writes[0][1] == required
        assert front.transfer() == keep.transfer(front)
        assert pair(keep.transfer(front)) == (required*10+7, required*10)
        counts[writes[0][0]] += 1
    assert sum(counts.values()) == 1680
    return dict(write_on_delivery=counts, entry=required)


def test(case, edit=None, extra=None):
    front, keep = Apparatus(5), First()
    events = list(deliveries(case))
    if extra:
        events.insert(8, ("A", strip(9, {"b": 5, "c": 7}[extra])))
    record = []
    desired = 2 if case == "second" else 1
    swap = 3 - desired
    writing = []
    for time, item in enumerate(events, 1):
        calculated = front.deliver(*item).reference
        if time == 8:
            assert not keep.accepted and calculated == desired and not front.ready()
        if time == 8 and edit == "incoming" or time == len(events) and edit == "latest":
            assert calculated == desired
            front.link = rank(swap)
        offered = front.link.reference
        entered = keep.update(front)
        if entered is not None:
            writing.append((time, entered))
        changed = []
        if time == 8:
            if edit in ("stored", "restore", "erase"):
                keep.entry = None if edit == "erase" else swap
                changed.append(keep.entry)
                if edit == "restore":
                    keep.entry = desired
                    changed.append(keep.entry)
            if edit == "original":
                front.link = rank(swap)
        record.append(dict(delivery=time, inlet=item[0], computed=calculated,
                           offered=offered, wrote=entered, injected_store=changed,
                           original_after=front.link.reference, retained_after=keep.entry,
                           blocked=keep.blocked, ready=front.ready()))
    assert front.ready() and keep.accepted
    assert writing == [(8, swap if edit == "incoming" else desired)]
    assert keep.blocked == (extra == "b")
    old, new = front.transfer(), keep.transfer(front)
    assert json.loads(old)[:3] == json.loads(new)[:3] == [[10, 20], 1, 7]
    original, retained = pair(old), pair(new)
    normal = (desired*10+7, desired*10)
    changed = (swap*10+7, swap*10)
    none = (None, None)
    if extra == "b":
        assert original == retained == none and keep.entry == desired
    else:
        assert original == (changed if edit == "latest" else normal)
        assert retained == (none if edit == "erase" else changed if edit in ("incoming", "stored") else normal)
    return dict(case=case, edit=edit, extra_A=extra, last_deliveries=record[6:],
                original_packet=json.loads(old), retained_packet=json.loads(new),
                original_movement=original, retained_movement=retained)


def another_subject():
    front, keep = Apparatus(5), First()
    for item in deliveries("first"):
        front.deliver(*item)
        keep.update(front)
    assert front.ready() and keep.entry == 1
    first = front.target
    front.deliver("B", "add")
    write = keep.update(front)
    assert write == 2 and current(front.organiser, "B", first, "A") == rank(1)
    assert keep.operation == front.target != first
    assert not front.ready()
    for sender in (front.transfer, lambda: keep.transfer(front)):
        try:
            sender()
        except ValueError:
            continue
        raise AssertionError("no release at an incomplete instruction")
    return dict(old_report_entry=1, new_report_entry=2, instruction_ready=False)


if __name__ == "__main__":
    ordinary = {case: same_when_undisturbed(case, r)
                for case, r in (("first", 1), ("second", 2), ("other_B", 1))}
    variants = [test(case, edit) for case in ("second", "other_B")
                for edit in (None, "original", "incoming", "stored", "erase", "restore", "latest")]
    variants.extend([test("second", None, "b"), test("second", None, "c"),
                     test("second", "stored", "c")])
    print(json.dumps(dict(ordinary=ordinary, edits=variants, source_words=witnesses(),
                          subject=another_subject()), indent=2, sort_keys=True))
