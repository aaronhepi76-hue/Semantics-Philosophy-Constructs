"""Direct 13-site replay of pictures.md, exercise.md and repairs.md.

Compare ordinary frames with matched forks that intercept a pulse, omit an
increment or change one directed term. Any unexpected pulse, write, drive
or failed profile check stops the replay. The named cases, timing, grants
and profile criterion belong to the experimenter, never to the field.
"""

from fractions import Fraction as F
from itertools import combinations, product
import json


SITES = "123456789ohjl"
COLUMNS = ("147", "258", "369")
CUES = tuple(a + b for x, y in combinations(COLUMNS, 2) for a in x for b in y)


class Field:
    def __init__(self):
        self.row = {a: {b: F(0) for b in SITES if b != a} for a in SITES}
        self.last = set()

    def fork(self):
        other = Field.__new__(Field)
        other.row = {a: r.copy() for a, r in self.row.items()}
        other.last = self.last.copy()
        return other

    def frame(self, high="", middle="", *, cut="", omit=""):
        # cut is source then receiver. Ignore it only for this one response.
        drives = {}
        for a in middle:
            row = self.row[a]
            mean = sum(row.values()) / len(row)
            drives[a] = sum((mean - row[b] for b in self.last
                             if b != a and b + a != cut), F(0))
        self.last = set(high) | {a for a, d in drives.items() if d > 0}
        if len(self.last) > 1:
            dose = F(1, len(self.last) - 1)
            skipped = set(omit)
            for a, b in combinations(sorted(self.last), 2):
                if {a, b} != skipped:
                    self.row[a][b] += dose
                    self.row[b][a] += dose
        return drives

    def force(self, pattern, count=1):
        for _ in range(count):
            self.frame(pattern)

    def probe(self, cue, site):
        copy = self.fork()
        copy.force(cue)
        return copy.frame(middle=site)[site]


def prepare():
    field = Field()
    choices = [("", *("".join(p) for p in combinations(c, 2))) for c in COLUMNS]
    for picture in product(*choices):
        field.force("".join(picture))
    for helper in "hjl":
        for digit in "123456789":
            field.force(helper + digit, 5)
    field.force("oh")
    field.force("")
    return field


def start(prepared, picture):
    field = prepared.fork()
    field.force(picture)
    field.frame(middle=SITES)
    assert field.last == set("258o" if picture == "13" else "369o"), picture
    return field


def misses(field, picture):
    # Each comparison gets an independent copy. The target is supplied here.
    def columns(pair):
        return {i for i, col in enumerate(COLUMNS) if set(col) & set(pair)}

    return [cue for cue in CUES
            if (field.probe(cue, "o") > 0) != (columns(cue) == columns(picture))]


def separated(field, *, cut="", omit=""):
    before = field.row["h"]["j"], field.row["7"]["l"]
    field.force("24")
    outlet = field.frame(middle="o")["o"]
    d_h = field.frame("j", "h", cut=cut, omit=omit)["h"]
    h = int("h" in field.last)
    field.force("13")
    location = field.frame(middle="2")["2"]
    d_7 = field.frame("l", "7", cut=cut, omit=omit)["7"]
    seven = int("7" in field.last)
    assert field.row["h"]["j"] - before[0] == (h and omit != "hj")
    assert field.row["7"]["l"] - before[1] == (seven and omit != "7l")
    assert (d_h > 0) == (outlet > 0 and cut != "oh")
    assert (d_7 > 0) == (location > 0 and cut != "27")
    return outlet, location, h, seven


def shared_link(base, case, amount, drives, normal):
    """Compare intact, either direction removed, both removed and restored."""
    assert base.row["2"]["o"] == base.row["o"]["2"] >= amount
    for remove_o, remove_2 in product((False, True), repeat=2):
        field = base.fork()
        field.row["o"]["2"] -= amount * remove_o
        field.row["2"]["o"] -= amount * remove_2
        actual = separated(field.fork())
        expected = (drives[0] + F(5, 6) * amount * remove_o,
                    drives[1] - F(1, 6) * amount * remove_2,
                    int(remove_o or normal[0]), int(not remove_2 and normal[1]))
        assert actual == expected, (case, amount, actual, expected)
        field.row["o"]["2"] += amount * remove_o
        field.row["2"]["o"] += amount * remove_2
        assert separated(field) == (*drives, *normal)


def check_separated(prepared):
    result = {}
    for case, picture in enumerate(("12", "24", "13")):
        field = start(prepared, picture)
        assert 30 * field.probe("13", "2") == (-14, 16, 16)[case]
        field.force("23")
        field.force("26")
        normal = (int(case != 2), int(case != 0))
        drives = (F(normal[0], 3), F((-29, 1, 1)[case], 30))
        if case == 2:
            shared_link(field, picture, F(1, 3), drives, normal)
        uniform = field.fork()
        uniform.force(SITES, 3)
        shared_link(uniform, picture, F(1, 4), drives, normal)
        first = field.fork()
        assert separated(first) == (*drives, *normal)
        assert 12 * first.probe("l", "7") == -13 - 11 * normal[1]
        failed_tune = first.fork()
        failed_tune.force("7l", 4)
        assert 12 * failed_tune.probe("l", "7") == -57 - 11 * normal[1]
        common = first.fork()
        common.force("236o")
        shared_link(common, picture, F(1, 3), (drives[0] - F(1, 6), drives[1]), normal)

        for i, (cut, pair, tune, times, receiver, cue, quiet) in enumerate((
            ("oh", "hj", "hj", 4, "h", "j", 2),
            ("27", "7l", "78", 14, "7", "l", 1),
        )):
            expected = list(normal)
            expected[i] = 0
            assert separated(field.fork(), cut=cut) == (*drives, *expected)
            skipped = field.fork()
            assert separated(skipped, omit=pair) == (*drives, *normal)
            for branch, written in ((first.fork(), normal[i]), (skipped, 0)):
                branch.force(tune, times)
                assert 12 * branch.probe(cue, receiver) == quiet - 11 * written

        ends = []
        for word in ("KUKVKVK", "KVKUKVK", "K" * 7, "KKKKKU" * 4):
            branch = field.fork()
            x = 0
            trace = ""
            for event in word:
                if event == "K":
                    d = drives[1] + F(x, 6)
                    assert separated(branch) == (drives[0], d, normal[0], int(d > 0))
                    trace += str(int(d > 0))
                    x += 1
                else:
                    branch.force({"U": "23", "V": "26"}[event])
                    x += {"U": -5, "V": 1}[event]
            assert not misses(branch, picture)
            if len(word) == 7:
                result.setdefault(word, []).append(trace)
            if "V" in word:
                ends.append(branch)
        left, right = ends
        for source in "2o":
            assert left.row[source] == right.row[source]
        assert right.row["7"]["l"] - left.row["7"]["l"] == normal[1]
        first.force("o4")
        assert separated(first)[2:] == (0, normal[1])
        first.force("o6", 5)
        assert separated(first)[2:] == normal
        errors = len(misses(first, picture))
        assert errors == (10, 10, 15)[case]
        result.setdefault("o4_then_5o6_misses", []).append(errors)
    return result


def joint(field, *, cut="", omit="", split=False, extra=False):
    old_2o, old_4j = field.row["2"]["o"], field.row["4"]["j"]
    send = receive = ""
    stages = (("2", "4"), ("o", "j")) if split else (("2o", "4j"),)
    for source, target in stages:
        field.force("13", 2 if extra else 1)
        field.frame(middle=source, omit=omit)
        send += "".join(str(int(s in field.last)) for s in source)
        field.frame(middle=target, cut=cut)
        receive += "".join(str(int(s in field.last)) for s in target)
    assert field.row["2"]["o"] - old_2o == (send == "11" and not split and not omit)
    assert field.row["4"]["j"] - old_4j == (receive == "11" and not split)
    return send, receive


def check_contacts(initial, case):
    original = initial.probe("13", "2")
    for cue, sixths in (("16", 0), ("26", 1), ("23", -5)):
        branch = initial.fork()
        branch.force(cue)
        branch.force("13")
        assert branch.frame(middle=SITES)["2"] == original + F(sixths, 6)

    expected = (("00", "10", "11"), ("00", "00", "01"), ("00", "10", "11"),
                ("00", "10", "10"), ("00", "10", "11"))
    field = initial.fork()
    if case == 1:
        assert joint(field.fork(), cut="24") == ("10", "00")
    if case == 2:
        assert joint(field.fork(), cut="oj") == ("11", "10")
    trace = []
    contacts = (("", 0), ("23", 1), ("26", 3), ("o3", 1), ("o6", 2))
    for index, (pair, count) in enumerate(contacts):
        if count > 1:
            short = field.fork()
            short.force(pair, count - 1)
            still_lost = ("00", "00", "11") if pair == "26" else ("00", "10", "10")
            assert joint(short)[1] == still_lost[case]
        field.force(pair, count)
        send, receive = joint(field)
        assert send == expected[index][case], (case, index, send)
        assert receive == ("11" if send == "01" else send)
        trace.append(receive)
    return trace


def repair(field, k, case):
    for _ in range(k - 1):
        field.force("2")
        field.frame("h", "o")
        assert ("o" in field.last) == (case != 2)
    field.force("o369", 3 * k - 2)
    field.force("o58", 2 * k - 1)
    assert sum(field.row["o"].values()) == 6 * k - (1 if case == 2 else 2)


def check_joint(prepared):
    pictures = ("12", "15", "13")
    starts = [start(prepared, p) for p in pictures]
    for site in "4j":
        assert starts[0].row[site] == starts[1].row[site] == starts[2].row[site]
    traces = [check_contacts(s, i) for i, s in enumerate(starts)]
    counts = {}
    repaired_misses = 0
    for case, (initial, picture) in enumerate(zip(starts, pictures)):
        expected = ("00", "10", "11")[case]
        assert not misses(initial, picture)
        for variant in ({"omit": "2o"}, {"split": True}, {"extra": True}):
            field = initial.fork()
            for _ in range(2):
                assert joint(field, **variant) == (expected, expected)
                assert bool(misses(field, picture)) == ("extra" in variant and case == 2)
        field = initial.fork()
        for k in range(1, 31):
            assert joint(field) == (expected, expected)
            if 12 < k < 30:
                continue
            errors = misses(field, picture)
            assert len(errors) == (12 if case == 2 else 0)
            assert ("15" in errors) == (case == 2)
            assert 6 * field.probe("15", "o") == (k if case == 2 else 2)
            if k == 1:
                suppressed = field.fork()
                suppressed.force("23")
                repair(suppressed, k, case)
                assert not misses(suppressed, picture)
                assert joint(suppressed)[1] == ("00", "00", "11")[case]
            repaired = field.fork()
            repair(repaired, k, case)
            remaining = misses(repaired, picture)
            assert not remaining, (picture, k, remaining)
            repaired_misses += len(remaining)
            assert joint(repaired.fork()) == (expected, expected)
            # A common continuation distinguishes even the k=1 repairs.
            # Before repair the starting row has total 2 and load 1 on
            # this cue. Afterwards the load is k in A/B and 1 in C.
            assert initial.probe("1hjl", "o") <= 0 < repaired.probe("1hjl", "o")
            if k in (1, 2, 12, 30):
                counts.setdefault(k, []).append(len(errors))
    return {"recipients_by_cycle": list(zip(*traces)), "misses_before": counts,
            "misses_after": repaired_misses, "distinguishing_cue": "1hjl"}


if __name__ == "__main__":
    assert len(set(CUES)) == 27
    prepared = prepare()
    print(json.dumps({"separated": check_separated(prepared), "joint": check_joint(prepared)},
                     sort_keys=True, separators=(",", ":")))
