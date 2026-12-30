"""Interventions on retained exclusions. Hidden histories belong to the examiner."""
from collections import Counter
from itertools import combinations, permutations
import json
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from interleaved import Subject
from stream import Bank

FIRST = "UXYZ110X11Y"
SECOND = "UX11YZ0XY11"
TOGETHER = "UXYZ110XY11"
BOTH = "UX11YZ0X11Y"


def name(i):
    return "-" if i is None else chr(65+i)


def mask(value):
    if value is None:
        return "-"
    return "".join(name(j) for j in range(value.bit_length()) if value >> j & 1) or "!"


def histories(word, quotas=None):
    marks = []
    reports = []
    rows = {()}
    for token in word:
        if token.isalpha():
            marks.append(token)
            continue
        extended = set()
        for row in rows:
            for i, kind in enumerate(marks):
                if i in row:
                    continue
                if token == "1":
                    used = sum(int(marks[j] == kind and b == "1")
                               for j, b in zip(row, reports, strict=True))
                    if used >= (quotas or {}).get(kind, 1):
                        continue
                extended.add(row+(i,))
        rows = extended
        reports.append(token)
    return rows


def separated(word):
    return "".join(c for c in word if c.isalpha()), "".join(c for c in word if c.isdigit())


def run(word, machine=None):
    d = Subject() if machine is None else machine
    for c in word:
        d.add(c)
    return d


def fetched(d, bank):
    bank.reads.clear()
    compared = d.compare(bank)
    return {"read": "".join(name(i) for i, _ in bank.reads), "equal": compared}


def trace(word):
    d, bank = Subject(), Bank()
    log = []
    for j, x in enumerate(word, 1):
        if x.isalpha():
            bank.data.append(len(bank.data) % 2)
        d.add(x)
        log.append({"in": x, "supply": d.capacity, "ones": d.ones,
                    "available": mask(d.available), "zero": mask(d.candidates),
                    "installed": name(d.installed), "use": fetched(d, bank)})
        rows = histories(word[:j])
        assert d.conflict == (not rows)
        if "0" in word[:j]:
            rank = word[:word.index("0")].count("1")
            allowed = {row[rank] for row in rows}
            assert d.candidates == sum(1 << i for i in allowed)
    return log


class Spare(Subject):
    """Intervention apparatus. Change no inputs or totals."""
    def __init__(self, keep):
        super().__init__()
        self.keep = keep

    def _filled(self):
        old = self.available
        super()._filled()
        if self.ones == 2:
            self.available |= old & self.keep


def mix(letters, count):
    length = len(letters) + count
    for indexes in combinations(range(length), count):
        it = iter(letters)
        yield "".join("1" if i in indexes else next(it) for i in range(length))


def ninety():
    records = {}
    for left in mix("UXYZ", 2):
        for right in mix("XY", 2):
            word = left + "0" + right
            assert separated(word) == ("UXYZXY", "11011") and word.index("0") == 6
            assert word not in records
            d = run(word)
            rows = histories(word)
            actual = {row[2] for row in rows}
            assert d.candidates == sum(1 << i for i in actual)
            assert d.conflict == (not rows)
            assert d.installed == (next(iter(actual)) if len(actual) == 1 else None)
            records[word] = mask(d.candidates)
    counts = Counter(records.values())
    assert len(records) == 90 and counts == {"B": 14, "C": 6, "BC": 21, "!": 49}
    return {"totals": dict(counts), "cases": records}


def arrangements_test():
    checks = []
    for r in range(2, 7):
        output = set()
        marks = "UVWXYZ"[:r]
        for order in permutations(marks):
            used = []
            for g in marks:
                d = run("".join(order) + "0")
                assert d.future() == (1 << r) - 1
                for ch in g + "1"*(r-1):
                    d.add(ch)
                    assert d.candidates == (1 << r)-1 and d.installed is None
                    assert d.future() == 1 << order.index(g)
                d.add("1")
                assert d.installed == order.index(g)
                used.append(d.installed)
            output.add(tuple(used))
        assert len(output) == factorial(r)
        checks.append({"r": r, "continuations_per_order": r, "distinct_responses": len(output)})
    return checks


def stage_change():
    a, b = run("UXYZ11"), run("UX11YZ")
    different = sorted(k for k in vars(a) if vars(a)[k] != vars(b)[k])
    assert different == ["available"]
    before = [mask(a.available), mask(b.available)]
    a.available, b.available = b.available, a.available
    swapped = [mask(run("0XY11", d).candidates) for d in (a, b)]
    assert swapped == ["C", "BC"]
    bank = Bank()
    bank.data = [0, 1, 0, 1, 0, 1]
    reads = [fetched(d, bank) for d in (a, b)]
    assert [x["read"] for x in reads] == ["C", ""]
    matrix, uses, intact = {}, {}, {}
    for word, results in [(FIRST, ["B"]*4), (SECOND, ["C", "C", "BC", "BC"]),
                          (TOGETHER, ["BC"]*4), (BOTH, ["!", "!", "B", "B"])]:
        devices = [run(word, Spare(keep)) for keep in range(4)]
        obtained = [mask(d.candidates) for d in devices]
        uses[word] = [fetched(d, bank)["read"] for d in devices]
        assert uses[word] == [x if x in ("B", "C") else "" for x in results]
        possible = {r[2] for r in histories(word)}
        intact[word] = name(possible.pop()) if len(possible) == 1 else ""
        assert intact[word] == uses[word][0] == fetched(run(word), bank)["read"]
        assert obtained == results and obtained[0] == mask(run(word).candidates)
        matrix[word] = obtained
    return {"restored_in_order": ["none", "A", "B", "A and B"],
            "final_zero_options": matrix, "prefixes": ["UXYZ11", "UX11YZ"],
            "state_fields_that_differ": different, "prior_availability": before,
            "after_exchange_and_0XY11": swapped, "reads_after_exchange": reads,
            "reads_after_individual_restorations": uses, "new_calculation_intact_log": intact}


def routes():
    records = {}
    for word, target in [(FIRST, 1), (SECOND, 2)]:
        rows = histories(word)
        assert all(len({row[j] for row in rows}) > 1 for j in (0, 1, 3, 4))
        assert {row[2] for row in rows} == {target}
        d = run(word)
        assert d.installed == target
        bank = Bank()
        bank.data = [0, 1, 0, 1, 0, 1]
        original = fetched(d, bank)
        d.installed = 3-target
        changed = fetched(d, bank)
        assert original["read"] == name(target) and changed["read"] == name(3-target)
        assert original["equal"] != changed["equal"]
        d.installed = target
        assert fetched(d, bank) == original
        log = trace(word)
        release = next(i for i, step in enumerate(log) if step["installed"] != "-")
        assert release == word.rindex("1")
        records[word] = {"ordinary": original, "changed": changed,
                         "restored": fetched(d, bank), "events": log,
                         "orders": sorted("".join(map(name, row)) for row in rows)}
    assert (0, 1, 2, 3, 4) not in histories(FIRST)
    assert (0, 1, 2, 3, 4) in histories(FIRST, {"X": 2})
    revised = run(FIRST, Subject({"X": 2}))
    assert revised.candidates & 4 and revised.installed is None
    records["X_can_send_two_ones"] = {"word": FIRST, "actual": "ABCDE",
                                     "unchanged_inputs_old_rule_reads": "B",
                                     "revised_possible": mask(revised.candidates)}
    return records


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(json.dumps({"ordinary_and_rerouted": routes(), "earlier_update": stage_change(),
                      "continuing_uses": arrangements_test(), "fourth": trace(BOTH),
                      "open": trace(TOGETHER), "all_interleavings": ninety()}, indent=2))
