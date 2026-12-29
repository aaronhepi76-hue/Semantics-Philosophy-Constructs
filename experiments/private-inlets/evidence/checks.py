"""Compare the recipient to the examiner and exercise the selection theorems."""
from collections import Counter
from itertools import permutations, product
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kinds import Receiver, possible, supporting
import oracle


def one_based(result):
    out = sorted(i + 1 for i in result if i is not None)
    return out + (["none"] if None in result else [])


def agree(records, cap, j, i=1, k=0):
    received = possible(records, cap, i, j, k)
    expected = oracle.possible(records, cap, i, j, k)
    assert received == expected, (records, cap, i, j, k, received, expected)
    return received


def short():
    words = [w for n in range(4) for w in oracle.patterns(n)]
    totals = []
    for cap in range(6):
        tally = Counter()
        for a, b, c in product(words, repeat=3):
            for j in range(len(b)):
                result = agree((a, b, c), cap, j)
                if not result:
                    key = "conflict"
                elif result == {None}:
                    key = "absent"
                elif None in result:
                    key = "possible_absence"
                else:
                    key = "fixed" if len(result) == 1 else "several_required_one"
                tally[key] += 1
        assert sum(tally.values()) == 1620
        totals.append(dict(cap=cap, cases=sum(tally.values()), counts=tally))
    other = 0
    for records in [("aa", "aa"), ("01", "001", "000", "012"), ("", "0", "0", "", ""),
                    ("01", "001", "00", "011", "012", "10", "0", "11")]:
        for i, k in permutations(range(len(records)), 2):
            for j in range(len(records[i])):
                for cap in range(1, 6):
                    agree(records, cap, j, i, k)
                    other += 1
    return dict(triples=totals, other=other)


def renaming():
    cases = []
    for c, target in [("uuuvv", 1), ("vvuuu", 4)]:
        total = 0
        for ax, bx, cx in product(permutations("123"), permutations("123"), permutations("12")):
            new = ["".join(dict(zip(alphabet, name))[t] for t in word)
                   for alphabet, name, word in (("dae", ax, "dadeae"),
                                                ("xty", bx, "xxtyy"),
                                                ("uv", cx, c))]
            assert agree(new, 7, 2) == {target}
            receiver = Receiver(7)
            for pin, row in enumerate(new):
                for value in row:
                    receiver.take(pin, value)
            assert receiver.partners(1, 2, 0) == {target}
            assert receiver.partners(1, 2, 900) == {None}
            total += 1
        assert total == 72
        cases.append(dict(third=c, reference=target+1, renamed=total))
    return cases


def examples():
    result = []
    for w, j, cap, expected in [
            (("aba", "cac", "bcc"), 1, 5, {1, None}),
            (("aba", "cac", "ccb"), 1, 5, {1, None}),
            (("dadeae", "xxtyy"), 2, 7, {1, 4, None}),
            (("dadeae", "xxtyy", "uuuvv"), 2, 7, {1}),
            (("dadeae", "xxtyy", "vvuuu"), 2, 7, {4}),
            (("dadae", "xxtyy", "uuuvv"), 2, 7, {1, 3}),
            (("dadeae", "xxty", "uuuvv"), 2, 7, {1, 4}),
            (("daeae", "xxtyy", "vvuuu"), 2, 7, {1, 3}),
            (("dadeae", "xtyy", "vvuuu"), 1, 7, {1, 4}),
            (("daeead", "xxtyy", "uuvvu"), 2, 7, {1}),
            (("daeead", "xxtyy", "uvvuu"), 2, 7, {4}),
            (("tstasta", "pqqwq"), 3, 8, {3, 5, 6}),
            (("tstasta", "pqqwq", "vuvvuv"), 3, 8, {3}),
            (("tstasta", "pqqwq", "vuvuvv"), 3, 8, {6})]:
        choices = agree(w, cap, j)
        if len(expected) == 1:
            assert choices == expected
        else:
            assert choices.issuperset(expected)
        result.append(dict(records=w, cap=cap, designated=j+1, possible=one_based(choices)))
    for c, target in [("vuvvuvik", 3), ("vuvuvvik", 6)]:
        w = ("tstastalm", "pqqwqz", c)
        primary = possible(w, 10, 1, 3, 0)
        extra = possible(w, 10, 1, 5, 0)
        assert primary == {target} and {7, 8} <= extra
        result.append(dict(records=w, cap=10, designated=4, possible=one_based(primary),
                           partner_of_last_report=one_based(extra)))
    return result


def admits(w, cap, j, requested):
    # Only a witness for each indicated alternative is needed in a negative
    # test of uniqueness. Positive assertions always cover all completions.
    missing = set(requested)
    for word, options in supporting(w, cap, 1, j, 0):
        missing.difference_update(options)
        if not missing:
            return True
    return False


def trial(r, rank):
    a = "cdb" + "ab"*r
    b = "xyzxwxz"
    c = "uv" + "h"*rank + "uu" + "h"*(r-rank+1)
    subject = 4
    cap = 2*r + 5
    target = 3 + 2*(rank-1)
    w = (a, b, c)
    assert possible(w, cap, 1, subject, 0) == {target}
    assert not possible(w, cap-1, 1, subject, 0)
    assert admits(w, cap+1, subject, {None})
    if rank < r:
        gap, flank, alt = target+1, subject+1, target+2
    else:
        gap, flank, alt = target-1, subject-1, target-2
    assert a[gap] == "b" and b[flank] == "x"
    shorter_a = a[:gap] + a[gap+1:]
    shorter_b = b[:flank] + b[flank+1:]
    assert admits((shorter_a, b, c), cap, subject,
                  {x - int(x > gap) for x in (target, alt)})
    assert admits((a, shorter_b, c), cap, shorter_b.index("w"), {target, alt})
    return target+1


def family():
    tests = []
    for r in range(2, 11):
        a, b = "cdb"+"ab"*r, "xyzxwxz"
        cap = 2*r+5
        initial = possible((a, b), cap, 1, 4, 0)
        assert 4 in initial and a[4] == "b"
        refs = [trial(r, j) for j in range(1, r+1)]
        tests.append(dict(entries=r, cap=cap, before=one_based(initial), after=refs,
                          smaller_conflicts=r, larger_permit_absence=r,
                          changed_contexts_allow_another_rank=2*r))
    return tests


if __name__ == "__main__":
    print(json.dumps(dict(coverage=short(), renaming=renaming(), cases=examples(),
                          family=family()), indent=2, sort_keys=True))
