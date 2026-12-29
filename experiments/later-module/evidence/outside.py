"""Examiner only. Reconsider the raw receipts and every physical dictionary."""

from itertools import permutations, product


def placements(receipts, off):
    """List site-to-count permutations satisfying every unsuspended receipt."""
    return tuple(
        cups
        for cups in permutations((1, 2, 3))
        if all(
            off & (1 << slot) or cups[site] == count
            for slot, (site, count) in enumerate(receipts)
        )
    )


def assignments(receipts, off, clauses, point=None):
    """Return (placement, sites) pairs in lexical order for Dax, Bim, Ker.

    Each clause gives two name indices and the three actual replies indexed
    by the right count, starting at 1. A point fixes Dax's physical site.
    """
    rows = []
    for cups in placements(receipts, off):
        for sites in permutations((0, 1, 2)):
            if point is not None and sites[0] != point:
                continue
            for left, right, replies in clauses:
                if cups[sites[left]] != replies[cups[sites[right]] - 1]:
                    break
            else:
                rows.append((cups, sites))
    return tuple(rows)


def self_check():
    """Hand-worked B and C cases, then all possible single-claim replies."""
    b = ((0, 1), (0, 1), (1, 2))
    c = ((0, 1), (0, 1), (2, 3))
    settled = (1, 2, 3)
    other = (1, 3, 2)
    more = (2, 3, 4)
    claim = ((0, 1, more),)
    chain = claim + ((1, 2, more),)
    one = ((settled, (1, 0, 2)), (settled, (2, 1, 0)))
    both = ((settled, (2, 1, 0)),)

    assert len(assignments((), 0, ())) == 36
    assert placements(((0, 1), (0, 2)), 0) == ()
    for off in (0, 1, 2, 4, 5, 6, 7):
        assert placements(b, off) == placements(c, off)
    for history in (b, c):
        assert assignments(history, 0, claim) == one
        assert assignments(history, 0, chain) == both
    assert assignments(b, 3, chain) == both + (((3, 2, 1), (0, 1, 2)),)
    assert assignments(c, 3, chain) == both + (((2, 1, 3), (2, 0, 1)),)

    # Suspending Middle 2 preserves four combinations before pointing.
    assert assignments(b, 4, claim) == one + (
        (other, (1, 2, 0)), (other, (2, 0, 1))
    )
    assert assignments(b, 4, claim, 1) == (one[0], (other, (1, 2, 0)))
    assert assignments(b, 4, claim, 2) == (one[1], (other, (2, 0, 1)))
    for off in (4, 0):
        assert assignments(b, off, claim, 0) == ()
    assert assignments(b, 0, claim, 1) == (one[0],)
    assert assignments(b, 0, claim, 2) == (one[1],)
    assert assignments(b, 0, claim) == one

    # In the settled layout count k occupies site k-1. Build pairs directly
    # from the reply table and recover Ker's site by subtraction.
    for replies in product(range(5), repeat=3):
        expected = []
        for bim, dax in enumerate(replies, 1):
            if 1 <= dax <= 3 and dax != bim:
                expected.append((settled, (dax - 1, bim - 1, 5 - dax - bim)))
        assert assignments(b, 0, ((0, 1, replies),)) == tuple(sorted(expected))
    for replies, expected in (
        ((2, 2, 4), ()),
        ((0, 1, 2), ((settled, (0, 1, 2)),)),
    ):
        changed = ((0, 1, replies), (1, 2, replies))
        assert assignments(b, 0, changed) == expected


if __name__ == "__main__":
    self_check()
