"""Independent four-site checks. Run with python3 -ISB companion_reference.py."""
import json
from fractions import Fraction
from itertools import combinations


SITES = "ABCS"
EDGES = ["".join(pair) for pair in combinations(SITES, 2)]
RECEIPTS = ("AB", "A", "B", "none")
PREP = "ABC SC A ?S S?AB".split()
SAME = "C C?B C S?A BC SAB A S?B SAB AC".split()
SIX = ("C S?A ACS C S?A AC C C?A AS AS AS C S?A "
       "ACS ACS ACS C C?A AS C CS?A C S?B").split()


def change(schedule, changes):
    return [changes.get(step, contact) for step, contact in enumerate(schedule, 1)]


# Entries are the first round and the schedule repeated after it.
SCHEDULES = {
    "same": (SAME, SAME),
    "six": (SIX, SIX),
    "late": (change(SAME, {8: "A?B", 10: "CS"}), SAME),
    "six_swap": (change(SIX, {21: "S?A", 23: "CS?B"}), SIX),
    "omit_s": (change(SAME, {9: "AB"}), SAME),
    "extra_c": (change(SAME, {5: "ABC", 6: "BCS", 9: "ACS", 10: "AB"}), SAME),
    "gates": (change(SAME, {6: "AC?S", 8: "A?BS", 10: "BS"}), SAME),
    "reorder": ("C C?B C BS?A SAB SAB A ?B BC AC?S".split(), SAME),
}


def run(name, receipt, block_later_a=False):
    first, repeated = SCHEDULES[name]
    q = dict.fromkeys(EDGES, Fraction())
    previous = set()

    def play(schedule, preparation=False):
        nonlocal previous
        reads = []
        for step, contact in enumerate(schedule, 1):
            high, _, intermediate = contact.partition("?")
            firing = set(high)
            for site in intermediate:
                senders = previous - {site}
                if preparation and step == 5 and site not in receipt:
                    senders = senders - {"S"}
                # Each arriving pulse gives one row sum minus three times
                # the recipient's connection to its sender.
                total = sum(q[edge] for edge in q if site in edge)
                value = sum((total - 3 * q["".join(sorted((site, sender)))]
                             for sender in senders), Fraction())
                reads.append([step, site, str(value), int(value > 0)])
                if value > 0:
                    firing.add(site)
            for pair in combinations(sorted(firing), 2):
                q["".join(pair)] += Fraction(1, len(firing) - 1)
            previous = firing
        return reads

    start = play(PREP, preparation=True)
    assert start[0] == [4, "S", "1", 1]
    assert [r[3] for r in start[1:]] == [int(i in receipt) for i in "AB"]
    initial = play(first)
    table = [str(q[edge]) for edge in EDGES]
    if block_later_a:
        assert repeated == SAME
        repeated = change(repeated, {4: "S"})
    later = [play(repeated) for _ in range(2, 13)]
    return {"q": table, "first": initial, "later": later}


def main():
    cases = {name: {r: run(name, r) for r in RECEIPTS} for name in SCHEDULES}
    for name, (_, repeated) in SCHEDULES.items():
        if repeated == SAME:
            for receipt in RECEIPTS:
                blocked = run(name, receipt, block_later_a=True)
                observed = cases[name][receipt]["later"]
                assert blocked["later"] == [[r for r in group if r[1] == "B"]
                                            for group in observed]
    print(json.dumps({"edges": EDGES, "cases": cases}, separators=(",", ":")))


if __name__ == "__main__":
    main()
