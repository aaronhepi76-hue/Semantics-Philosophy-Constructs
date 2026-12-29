"""Check a calculation by separate matchings and a wide physical record."""
from itertools import product
import json
from math import factorial
from pathlib import Path
import random
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from receiver import start, shared
from choices import solve


def check(rows, d):
    for common in (True, False):
        reference = shared(rows, d, common)
        by_site = solve(rows, d, common)
        assert by_site == reference, (rows, d, common, reference, by_site)


def small():
    # Each of two parts has a line that could cost 0, 1, 2, or be missing
    # at either P or an unregistered control. Exercise both settings.
    options = []
    for bit in (0, 1):
        for named, fresh in product((None, (0, False), (0, True), (1, True), (2, True)),
                                    (None, (0, True), (1, True), (2, True))):
            options.append({p: (link[0], bit, link[1])
                            for p, link in (("P", named), (None, fresh)) if link})
    count = 0
    for a, b, d in product(options, options, range(4)):
        check({("A", "line"): a, ("B", "line"): b}, d)
        count += 2
    return count


def varied():
    seed, cases = 775, 3500
    source = random.Random(seed)
    for _ in range(cases):
        rows = {}
        n = source.randrange(1, 4)
        m = source.randrange(1, 3)
        sites = ("P", "Q", "R")[:source.randrange(4)] + (None,)
        for g in "ABC"[:n]:
            for i in "XY"[:m]:
                bit = source.randrange(2)
                row = rows[g, i] = {}
                for p in sites:
                    if source.randrange(5):
                        a = source.choice((0, 0, 1, 2))
                        row[p] = a, bit, bool(a or p is None or source.randrange(2))
        check(rows, source.randrange(5))
    return dict(seed=seed, comparisons=cases * 2)


def larger():
    sites = tuple("P" + str(j) for j in range(8))
    groups = ["G" + str(j) for j in range(12)]
    word = [("read", g, str(i), int(i >= 4)) for g in groups for i in range(8)]
    word.extend(("move", p) for p in sites)
    word.extend(("read", g, str(i), int(i < 4)) for g in groups for i in range(8))
    extra = [("read", "added", "Z", 0), ("move", sites[0]), ("read", "added", "Z", 1)]
    extra.extend(("move", p) for p in sites[1:])
    observed = {}
    for kind in ("free", "common"):
        base = start(0, kind)
        whole = base.after(word)
        by_part = [base.after(e for e in word if e[0] == "move" or e[1] == group)
                   for group in groups]
        assert whole == by_part[0].combine(*by_part[1:])
        before = solve(whole.rows(), 0, common=kind == "common")
        assert len(before) == 96 and all(ps == set(sites) for ps in before.values())
        updated = whole.combine(base.after(extra))
        after = solve(updated.rows(), 0, common=kind == "common")
        assert len(after) == 97 and after["added", "Z"] == {sites[0]}
        for g in groups:
            for i in range(8):
                expected = sites[1:] if i >= 4 and kind == "common" else sites
                assert after[g, str(i)] == set(expected)
        # The two samples must bracket the first movement. The first
        # delivery can be delayed until after that movement as well.
        both_after_first = (extra[1], extra[0], *extra[2:])
        still_early = whole.combine(base.after(both_after_first))
        checked = solve(still_early.rows(), 0, common=kind == "common")
        assert checked == after
        late = whole.after((extra[0], extra[2]))
        delayed = solve(late.rows(), 0, common=kind == "common")
        assert all(delayed[k] == sites_before for k, sites_before in before.items())
        observed[kind] = dict(both_after_first=sum(len(checked[k]) for k in before),
                              after_both_delayed=sum(len(delayed[k]) for k in before),
                              before=sum(map(len, before.values())),
                              before_rows=len(before),
                              after_old=sum(len(after[k]) for k in before),
                              new_line=sorted(after["added", "Z"]))
    return dict(parts=len(groups), sites=len(sites), each_local_assignments=factorial(len(sites)),
                logical_product_before_filter=factorial(len(sites)) ** len(groups),
                measured_links=observed)


if __name__ == "__main__":
    print(json.dumps(dict(pairs=small(), varied=varied(), wide=larger()),
                     indent=2, sort_keys=True))
