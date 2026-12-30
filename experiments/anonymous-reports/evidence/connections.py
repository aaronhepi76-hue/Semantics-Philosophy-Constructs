"""Actual contacts, receipt-time installations, interventions and rival uses."""
from dataclasses import dataclass, replace
from hashlib import sha256
from itertools import product
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from stream import Stream, Bank, activate
from worlds import arrangements
from paired import EARLY, TICKS

OLD = HERE.parents[1] / "contact-basis" / "evidence"
assert sha256((OLD / "device.py").read_bytes()).hexdigest() == (
    "20851a755478a8a6bbd0027f3b5f30b7c29c0bd07bbaed773b9e13368d239f04")
sys.path.insert(0, str(OLD))
from device import Receiver as Addressed

MARKS = "01001101"
SIX = tuple(range(0, 12, 2))


def name(i):
    return "-" if i is None else chr(65 + i)


def names(indices):
    return "".join(map(name, indices))


def bits(mask):
    return ["!", "0", "1", "01"][mask]


@dataclass(frozen=True)
class Input:
    early: tuple
    limits: tuple
    ticks: tuple
    word: str
    marks: str = ""

    def __post_init__(self):
        assert len(self.ticks) == len(self.word)
        assert sorted(set(self.early+self.ticks)) == list(self.early+self.ticks)
        assert not self.marks or len(self.marks) == len(self.early)


def timing(ticks, early=SIX, limits=(11, 14)):
    return Input(early, limits, ticks, "0"*len(ticks))


def covered(*pairs):
    contacts = [(TICKS[2*j+k], v) for j, pair in enumerate(pairs)
                for k, v in enumerate(pair)]
    return Input(EARLY, (15, 18), tuple(t for t, _ in contacts),
                 "".join(v for _, v in contacts), MARKS)


def assignments(record, reuse=False):
    """A fresh calculation from the original record, no tracker or counts."""
    lo, hi = record.limits
    options = [[i for i, a in enumerate(record.early) if lo <= t-a <= hi]
               for t in record.ticks]
    rows = set()
    for order in product(*options):
        if not reuse and len(set(order)) != len(order):
            continue
        if record.marks and not any("".join(b[i] for i in order) == record.word
                                    for b in arrangements(record.marks)):
            continue
        rows.add(order)
    return rows


def resolved(rows, count):
    out = []
    for j in range(count):
        col = {row[j] for row in rows}
        out.append(col.pop() if len(col) == 1 else None)
    return out


def response(bank, pulse):
    return {"operands": names(i for i, _ in bank.reads),
            "old_bits": "".join(str(v) for _, v in bank.reads),
            "equal": "".join("-" if p is None else str(int(p)) for p in pulse)}


def read(subject):
    return response(subject.bank, subject.pulse())


def fresh(record, bank_bits):
    # Rival gets the raw record and local bits at activation alone.
    bank = Bank()
    bank.data = list(bank_bits)
    where = resolved(assignments(record), len(record.ticks))
    return response(bank, activate(bank, map(int, record.word), where))


def play(record, change=None):
    """No real origins or list of eligible places delivered as inputs."""
    device = Stream(record.limits, "covered" if record.marks else "timing")
    arrivals = {t: (int(s), j % 2) for j, (t, s) in
                enumerate(zip(record.early, record.marks or "0"*len(record.early)))}
    receipts = dict(zip(record.ticks, map(int, record.word)))
    stages = []
    altered = False
    for t in range(record.ticks[-1]+1):
        device.tick(arrivals.get(t), receipts.get(t))
        if t not in receipts:
            continue
        u = device.unit
        k = len(device.bits)
        original = replace(record, ticks=record.ticks[:k], word=record.word[:k])
        oracle = assignments(original)
        assert u.conflict == (not oracle)
        expected = resolved(oracle, k)
        stage = {"tick": t, "bit": receipts[t], "installed": names(u.installed),
                 "comparison": read(device)}
        if not altered:
            assert u.installed == expected
            assert stage["comparison"] == fresh(original, device.bank.data)
        if u.conflict:
            stage["conflict"] = True
            assert not device.bank.reads
        elif not record.marks:
            stage.update(waiting_or_copied=names(x.destination for x in u.tickets),
                         last_forward=name(u.p))
        else:
            stage.update(available=[bits(x) for x in u.enabled], remaining=u.remaining[:])
        if change is not None and k == 3:
            assert u.installed[2] is None and u.tickets[2].destination == 2
            if change == "waiting":
                u.tickets[2].destination = 3
            elif change == "release":
                u.tickets[2].lower = len(record.early)
            else:
                raise ValueError(change)
            altered = True
        stages.append(stage)
    return device, stages


def summarize(record):
    device, stages = play(record)
    order = sorted(names(x) for x in assignments(record))
    return {"ticks": record.ticks, "bits": record.word,
            "possible_origin_orders": order,
            "installed_after_each_receipt": [x["installed"] for x in stages],
            "first_conflict": next((k for k, row in enumerate(stages, 1)
                                    if row.get("conflict")), None),
            "last_comparison": stages[-1]["comparison"],
            "releases_tick_receipt_place": [[record.ticks[t], j+1, name(i)]
                                           for t, j, i in device.unit.copies]}


def delay_cases():
    three = [timing(t, (0, 2, 3), (4, 7)) for t in [(6, 8, 9), (6, 7, 9)]]
    assert [play(r)[0].unit.installed[0] for r in three] == [0, None]
    five = [timing(t) for t in [(13, 14, 17, 19, 20), (15, 16, 17, 21, 22),
                                (13, 14, 17, 21, 22), (15, 16, 17, 19, 20),
                                (13, 14, 17, 18, 21)]]
    checks = [summarize(r) for r in five]
    assert [x["first_conflict"] for x in checks] == [None, None, None, 5, None]
    tracks = ["".join(stage[2] for stage in x["installed_after_each_receipt"][2:])
              for x in checks]
    assert tracks == ["--C", "DDD", "---", "DD-", "---"]
    sorted_orders = [order for order in assignments(five[-1])
                     if order == tuple(sorted(order))]
    assert sorted_orders and all(x[2] == 2 for x in sorted_orders)
    return {"three_places": [summarize(r) for r in three], "six_places": checks,
            "if_overtaking_forbidden_last_row": sorted(map(names, sorted_orders))}


def perturb(record, index, other):
    device, _ = play(record)
    where = device.unit.installed
    old = where[index]
    assert old is not None and other != old and other not in where
    base = read(device)
    rival = fresh(record, device.bank.data)
    assert base == rival
    observed = {}
    for label, location in [("changed_selected_bit", old), ("changed_unused_bit", other)]:
        device.bank.data[location] ^= 1
        after = read(device)
        changed = [j for j, pair in enumerate(zip(base["equal"], after["equal"]))
                   if pair[0] != pair[1]]
        assert changed == ([index] if location == old else [])
        assert after == fresh(record, device.bank.data)
        observed[label] = after
        device.bank.data[location] ^= 1
    for label, patch in [("block", None), ("redirect", other), ("restore", old)]:
        where[index] = patch
        after = read(device)
        assert after["operands"] == names(x for x in where if x is not None)
        for j, (prior, now) in enumerate(zip(base["equal"], after["equal"])):
            assert (prior != now) == (j == index and patch != old)
        assert fresh(record, device.bank.data) == rival
        observed[label] = after
    assert observed["restore"] == base
    device.bank.data[other] = device.bank.data[old]
    before = read(device)
    where[index] = other
    after = read(device)
    assert before["equal"] == after["equal"] and before["operands"] != after["operands"]
    return {"original": base, **observed, "recalculation_under_link_changes": rival,
            "equal_bits_before_redirect": before, "equal_bits_after_redirect": after}


def crossed(record):
    base, rows = play(record)
    changed, altered = play(record, "waiting")
    held, _ = play(record, "release")
    assert base.unit.installed[2] == 2 and changed.unit.installed[2] == 3
    assert base.unit.tickets[2].start == changed.unit.tickets[2].start == 3
    assert held.unit.installed[2] is None and held.unit.tickets[2].destination == 2
    assert (4, 2, 2) in base.unit.copies and (4, 2, 3) in changed.unit.copies
    assert [x["installed"][2] for x in rows[2:5]] == ["-", "-", "C"]
    assert [x["installed"][2] for x in altered[2:5]] == ["-", "-", "D"]
    assert read(base) == fresh(record, base.bank.data)
    # The late calculation at the critical receipt ignores the mutated ticket.
    at_five = replace(record, ticks=record.ticks[:5], word=record.word[:5])
    recalculated = resolved(assignments(at_five), 5)
    assert recalculated[2] == 2
    changed_waiting = read(changed)
    changed.unit.installed[2] = None
    blocked = read(changed)
    changed.unit.installed[2] = 2
    recovered = read(changed)
    assert changed.unit.tickets[2].destination == 3
    assert recovered == read(base) and read(held) == blocked
    assert changed_waiting["operands"] == recovered["operands"].replace("C", "D")
    assert blocked["operands"] == recovered["operands"].replace("C", "")
    assert rows[1]["last_forward"] == "B" and rows[1]["waiting_or_copied"][1] == "A"
    return {"ordinary": rows, "after_waiting_change": altered,
            "recalculated_at_5": names(recalculated),
            "with_early_change_and_installed_block": blocked,
            "with_early_change_and_copy_restored": recovered,
            "release_held_separately": read(held)}


def pins(record, device):
    previous = Addressed(2)
    for v in record.marks:
        previous.arrive(int(v))
    sent = []
    for when, j, where in device.unit.copies:
        v = int(record.word[j])
        previous.assert_value(where, v)
        sent.append([record.ticks[when], j+1, name(where), v])
    return {"receipt_ticks": record.ticks, "settled_reports": sent,
            "old_G": "".join(str(v) for v in (0, 1) if previous.pulse(6, v))}


def consequences():
    case = covered("01", "00")
    placed, stages = play(case)
    sent = pins(case, placed)
    assert sent["old_G"] == "01" and not placed.unit.admit(6, 0)
    short, _ = play(covered("01", "0"))
    assert short.unit.admit(6, 0)
    same_channel = []
    for pair, result in (("00", "1"), ("01", "0")):
        r = covered("1", pair, "11")
        d, log = play(r)
        restricted = pins(r, d)
        assert restricted["settled_reports"] == [[26, 1, "A", 1]]
        assert bits(d.unit.enabled[6]) == result
        same_channel.append({"inside": r.word, "restricted": restricted,
                             "required_G": result, "steps": log})
    assert same_channel[0]["restricted"] == same_channel[1]["restricted"]
    identical_origins = []
    for pair, result in (("00", "1"), ("11", "0"), ("01", "01")):
        r = covered("", pair)
        d, _ = play(r)
        assert sorted(map(names, assignments(r))) == ["CD", "DC"]
        assert bits(d.unit.enabled[6]) == result
        identical_origins.append({"word": r.word, "origin_orders": ["CD", "DC"],
                                  "required_G": result})
    return {"01_00": stages, "passed_to_old": sent,
            "G_without_second_CD_zero": bits(short.unit.enabled[6]),
            "identical_timed_settled_streams": same_channel,
            "CD_only": identical_origins}


def covered_cases():
    examples = []
    for r, first, when in [(covered("01", "00"), 1, 4),
                           (covered("01", "11"), 0, 4),
                           (covered("01", "01"), None, None),
                           (covered("01", "00", "01"), 1, 4),
                           (covered("01", "01", "00"), 0, 6),
                           (covered("01", "01", "01"), None, None)]:
        d, stages = play(r)
        assert not d.unit.conflict and stages[2]["installed"][0] == "-"
        assert d.unit.installed[0] == first
        dates = [step+1 for step, j, i in d.unit.copies if j == 0]
        assert dates == ([] if when is None else [when])
        examples.append(summarize(r))
    conflict = summarize(covered("00", "00"))
    assert conflict["first_conflict"] == 4
    examples.append(conflict)
    return examples


def errors():
    example = timing((13, 14, 17, 19, 20))
    worlds = []
    for order, upper, reuse in (("ABCDE", 14, False), ("ABDCE", 15, False), ("ABDEE", 14, True)):
        # Examiner sends only the anonymous contacts generated by these causes.
        ids = tuple(ord(x) - 65 for x in order)
        ages = [t - SIX[i] for t, i in zip(example.ticks, ids)]
        visible = tuple(sorted((SIX[i]+lag, "0") for i, lag in zip(ids, ages)))
        packet = timing(tuple(t for t, _ in visible))
        assert packet == example
        allowed = replace(example, limits=(11, upper))
        possibilities = assignments(allowed, reuse)
        assert ids in possibilities
        d, _ = play(packet)
        if reuse or upper > 14:
            assert resolved(possibilities, 5)[2] is None
        assert d.unit.installed[2] == 2
        worlds.append({"outside": order, "actual_ages": ages,
                       "receiver_used": read(d)["operands"],
                       "correct_3": ids[2] == 2,
                       "third_possible_under_actual_law": names(sorted({x[2] for x in possibilities}))})
    return worlds


def main():
    ordinary = timing((13, 14, 17, 19, 20))
    with_f = timing(ordinary.ticks + (23,))
    sliding = timing((11, 12, 15, 18, 19), (0, 2, 4, 6, 7), (9, 13))
    assert [i for i, a in enumerate(sliding.early) if 9 <= 15-a <= 13] == [1, 2, 3]
    return {"legend": "A is first, dash inactive. Equal 1 means comparison true.",
            "timing": delay_cases(), "covered": covered_cases(),
            "scope_changes": errors(),
            "waiting_and_release": {"extra_F": crossed(with_f),
                                    "raw_B_held_C": crossed(sliding)},
            "installed_and_operands": {"at_5": perturb(ordinary, 2, 3),
                                       "two_live": perturb(with_f, 2, 3),
                                       "first_B": perturb(covered("01", "00"), 0, 2),
                                       "second_A": perturb(covered("01", "00"), 1, 3)},
            "boundary": consequences()}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(json.dumps(main(), indent=2))
