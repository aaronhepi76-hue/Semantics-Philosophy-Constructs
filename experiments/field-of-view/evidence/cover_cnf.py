"""Supply a finite examiner with a two-exposure counterexample question.

Planning documents at 7d88650. One variable per brightness site per
exposure, then one per movement to be allowed. All other variables are
existential permissions to name a witness. No fixed photos supplied.
"""
from itertools import combinations, product
import argparse


V = tuple((x, y) for y in (-1, 0, 1) for x in (-1, 0, 1))


def translate(w, h, i, d, sign):
    dx, dy = V[d]
    x = i % w + sign * dx
    y = i // w + sign * dy
    return y*w+x if 0 <= x < w and 0 <= y < h else None


def instance(w, h, k, test):
    """test is a named forbidden velocity. Find a positive local endpoint."""
    assert 1 <= k < 9 and test in range(9)
    assert 1 <= h <= w
    cells = range(w*h)
    clauses = []
    n = 0

    def fresh():
        nonlocal n
        n += 1
        return n

    def witness(*required):
        says = fresh()
        for r in required:
            clauses.append((-says, r))
        return says

    fields = [[fresh() for _ in cells] for _ in range(2)]
    moves = [fresh() for _ in V]
    # Extend one permitted law witnessing the actual movie to k motions.
    # Any viable law containing test would refute the counterexample.
    clauses.append((-moves[test],))
    for grp in combinations(moves, k+1):
        clauses.append(tuple(-d for d in grp))
    clauses.extend(combinations(moves, 10-k))

    # Existentially name an earlier light whose marked endpoint passes.
    candidates = []
    for i in cells:
        j = translate(w, h, i, test, 1)
        if j is None:
            candidates.append(fields[0][i])
        else:
            candidates.append(witness(fields[0][i], fields[1][j]))
    clauses.append(tuple(candidates))

    # On each bright site require a possible event under the actual law.
    for t, sign in enumerate((1, -1)):
        for i in cells:
            allowed = []
            for d in range(9):
                j = translate(w, h, i, d, sign)
                if j is None:
                    allowed.append(moves[d])
                else:
                    allowed.append(witness(moves[d], fields[1-t][j]))
            clauses.append((-fields[t][i], *allowed))

    # Every k-law containing the marked displacement must miss a light.
    # Its other endpoints have to be observed dark, not outside.
    for group in combinations([d for d in range(9) if d != test], k-1):
        blocked = []
        for t, sign in enumerate((1, -1)):
            for i in cells:
                ends = [translate(w, h, i, d, sign) for d in (*group, test)]
                if None not in ends:
                    failed = [-fields[1-t][j] for j in ends]
                    blocked.append(witness(fields[t][i], *failed))
        clauses.append(tuple(blocked))
    return n, clauses


def dimacs(w, h, k, test):
    n, clauses = instance(w, h, k, test)
    return f"p cnf {n} {len(clauses)}\n" + "".join(
        " ".join(map(str, clause))+" 0\n" for clause in clauses)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("width", "height", "k", "velocity_index"):
        parser.add_argument(field, type=int)
    cfg = parser.parse_args()
    print(dimacs(cfg.width, cfg.height, cfg.k, cfg.velocity_index), end="")
