"""Minimum assignment weights for a square table and for each specified link.

Each call uses one Hungarian assignment and one Floyd–Warshall calculation.
Both work directly with absent entries and signed integers. The calculation
uses O(n**3) arithmetic operations and O(n**2) temporary cells.
"""


def _assignment(rows):
    """Return the row occupying each column in one minimum assignment, or None."""
    n = len(rows)
    # Column n holds the new row at the root of each alternating tree.
    owner = [None] * (n + 1)
    u = [min((w for w in row if w is not None), default=0) for row in rows]
    v = [0] * (n + 1)
    for root in range(n):
        owner[n] = root
        x = n
        seen = [False] * (n + 1)
        parent = [None] * n
        slack = [None] * n
        while owner[x] is not None:
            seen[x] = True
            i = owner[x]
            delta = next_col = None
            for y, w in enumerate(rows[i]):
                if seen[y]:
                    continue
                if w is not None:
                    gap = w - u[i] - v[y]
                    if slack[y] is None or gap < slack[y]:
                        slack[y] = gap
                        parent[y] = x
                # An older tree row may reach y even when the new row cannot.
                if slack[y] is not None and (delta is None or slack[y] < delta):
                    delta, next_col = slack[y], y
            if delta is None:
                return None  # More rows in the tree than reachable columns.
            # Bring at least one further edge to equality, preserving all
            # matched equalities and u[i] + v[y] <= w on every present edge.
            for y in range(n + 1):
                if seen[y]:
                    u[owner[y]] += delta
                    v[y] -= delta
                elif slack[y] is not None:
                    slack[y] -= delta
            x = next_col
        while x != n:
            prev = parent[x]
            owner[x] = owner[prev]
            x = prev
    return owner[:n]


def _cycle_costs(rows, owner):
    """Compute all forced minima using a given minimum assignment."""
    total = 0
    dist = []
    for x, i in enumerate(owner):
        base = rows[i][x]
        total += base
        dist.append([None if w is None else w - base for w in rows[i]])

    # Negative arrows are possible, negative cycles would improve the minimum.
    for k, onward in enumerate(dist):
        for start in dist:
            first = start[k]
            if first is None:
                continue
            for y, second in enumerate(onward):
                if second is not None:
                    length = first + second
                    if start[y] is None or length < start[y]:
                        start[y] = length

    # The direct arrow x -> y must use row i. Only its return may take a detour.
    forced = [None] * len(rows)
    for x, i in enumerate(owner):
        rest = total - rows[i][x]
        forced[i] = tuple(
            None if w is None or dist[y][x] is None else rest + w + dist[y][x]
            for y, w in enumerate(rows[i])
        )
    return total, tuple(forced)


def costs(rows):
    """Return (minimum total, tuple of rows of minimum totals through each cell).

    The input is square. Entries are integers or None for a forbidden link.
    An impossible total is None, including at present links that cannot be
    completed. The empty assignment costs zero.
    """
    n = len(rows)
    for row in rows:
        if len(row) != n:
            raise ValueError("expected a square weight table")
        if any(w is not None and type(w) is not int for w in row):
            raise TypeError("weights must be integers or None")
    owner = _assignment(rows)
    if owner is None:
        return None, ((None,) * n,) * n
    return _cycle_costs(rows, owner)
