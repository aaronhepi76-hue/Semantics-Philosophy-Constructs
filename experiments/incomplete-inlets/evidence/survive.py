"""Trials of an inlet blind to its partners' target mark."""
from itertools import combinations
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from selection import select


def fits(word, text):
    here = iter(word)
    return all(letter in here for letter in text)


def deletions(text, q):
    for k in range(q + 1):
        for lost in combinations(range(len(text)), k):
            yield "".join(letter for i, letter in enumerate(text) if i not in lost)


def disjoint(r, j, q):
    u = q + 1
    gap = "b" * u
    flank = "c" * u
    a = "a" + (gap + "a") * (r-1)
    b = flank + "a" + flank
    c = gap * (j-1) + flank * 2 + gap * (r-j)
    pos = (j-1) * (u+1)
    witness = a[:pos] + b + a[pos+1:]
    assert len(witness) == r + (r+1)*u
    return (a, b, c), witness


def overlap(n, j, q):
    # A has two a's on opposite sides of each complete block of b's.
    u = q + 1
    run = "b" * u
    frame = "y" * u
    a = "x" + ("a" + run + "ax") * n
    b = frame + "x" + frame + "a" + frame + "x" + frame
    i = (j+1)//2
    left, right = ("xa" + run + "a") * (i-1), ("a" + run + "ax") * (n-i)
    middle = frame + "xa" + run + frame + "a" + frame + "x" + frame
    if j % 2:
        middle = middle[::-1]
    witness = left + middle + right
    c = witness.replace("a", "")
    assert witness.replace("y", "") == a
    assert len(witness) == 2*n + n*u + n+1 + 4*u
    return (a, b, c), witness


def check(r, q, shared):
    observations = set()
    checked = separate = damaged = 0
    for j in range(1, r+1):
        words, witness = overlap(r//2, j, q) if shared else disjoint(r, j, q)
        a, b, c = words
        cap = len(witness)
        assert "a" not in c and a.count("a") == r and b.count("a") == 1
        assert all(fits(witness, row) and len(row) < cap for row in words)
        # Count every deletion of positions even if marks repeat.
        seen = {}
        for shortened in deletions(c, q):
            updated = (a, b, shortened)
            if shortened not in seen:
                seen[shortened] = select(updated, cap)
            assert seen[shortened].reference == j, (words, shortened, cap, j)
            observations.add(updated)
            checked += 1
        assert select(words, cap+1).missing
        separate += 1
        if q == 0:
            for idx in range(len(c)):
                less = c[:idx] + c[idx+1:]
                relation = select((a, b, less), cap)
                assert j in relation.entries and len(relation.entries) > 1
                if c[idx] == "c":
                    assert len(relation.entries) == r
                damaged += 1
    return dict(candidates=r, deletions_permitted=q, K=cap,
                trials=checked, distinct_records=len(observations),
                additional_event_allows_no_partner=separate,
                selection_lost_on_single_deletion=damaged)


if __name__ == "__main__":
    print(json.dumps(dict(disjoint=[check(r, q, False) for q in (0, 1, 2)
                                    for r in range(2, 9 if q == 0 else 6)],
                          extra_shared_mark=check(16, 1, True)),
                     indent=2, sort_keys=True))
