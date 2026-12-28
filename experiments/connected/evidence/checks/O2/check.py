"""O2 r1. Run with python3 -ISB checks/O2/check.py and no script arguments."""
from itertools import combinations, product
from pathlib import Path

out = Path(__file__).resolve().parent
bits = (0, 1)
cells = tuple(product(bits, repeat=2))
relations = tuple(r for n in range(1, 5) for r in combinations(cells, n))
functions = tuple(product(bits, repeat=2))
pairs = tuple(combinations(range(len(relations)), 2))
assert len(relations) == 15 and len(functions) == 4 and len(pairs) == 105


def name(r):
    return ".".join(str(x) + str(y) for x, y in r)


def describe(q):
    d, f, g = q
    return f"{d} {f[0]}{f[1]} {g[0]}{g[1]}"


def observations(protocol, r):
    table = {}
    for d in ("-", 0, 1):
        if d == "-" and protocol not in "AB":
            continue
        if d != "-" and protocol == "A":
            continue
        live = [(x, y) for x, y in r if d == "-" or x == d]
        if not live and protocol != "D":
            continue
        for f, g in product(functions, repeat=2):
            answers = frozenset(f[x] == g[y] for x, y in live)
            table[d, f, g] = {frozenset(): "ERR", frozenset([True]): "T",
                              frozenset([False]): "F", frozenset([True, False]): "OPEN"}[answers]
    return table


def conflicts(tables):
    edges = {}
    for i, j in pairs:
        for q, answer in tables[i].items():
            if q in tables[j] and answer != tables[j][q]:
                edges[i, j] = (q, answer, tables[j][q])
                break
    return edges


def solve(edges):
    """Enumerate unlabeled partitions keeping only independent classes."""
    forbidden = [set() for _ in relations]
    for i, j in edges:
        forbidden[j].add(i)
    classes = []
    counts = [0] * (len(relations) + 1)
    best = None

    def extend(j):
        nonlocal best
        if j == len(relations):
            counts[len(classes)] += 1
            if best is None or len(classes) < len(best):
                best = tuple(tuple(c) for c in classes)
            return
        for c in classes:
            if forbidden[j].isdisjoint(c):
                c.append(j)
                extend(j + 1)
                c.pop()
        classes.append([j])
        extend(j + 1)
        classes.pop()

    extend(0)
    return best, counts


def clique(edges):
    for size in range(len(relations), 0, -1):
        for subset in combinations(range(len(relations)), size):
            if all(pair in edges for pair in combinations(subset, 2)):
                return subset
    raise AssertionError("no clique")


def verify_reader(groups, tables):
    reader = {}
    encoding = {}
    for code, group in enumerate(groups):
        for i in group:
            assert i not in encoding
            encoding[i] = code
            for q, a in tables[i].items():
                assert reader.setdefault((code, q), a) == a
    assert sorted(encoding) == list(range(len(relations)))
    return sum(1 for i, t in enumerate(tables) for q, a in t.items()
               if reader[encoding[i], q] == a)


def show(group):
    return " ".join(name(relations[i]) for i in group)


def main():
    report = ["O2 r1", "Relations list xy cells joined by dots. Each line groups relations sharing one code."]
    witnesses = ["protocol left right delivery f g left_answer right_answer"]
    for p in "ABCD":
        tables = tuple(observations(p, r) for r in relations)
        edges = conflicts(tables)
        groups, counts = solve(edges)
        cert = clique(edges)
        checked = verify_reader(groups, tables)
        assert checked == sum(map(len, tables))
        assert len(groups) == len(cert)
        for i, j in combinations(cert, 2):
            q, a, b = edges[i, j]
            assert tables[i][q] == a and tables[j][q] == b and a != b
        for (i, j), (q, a, b) in edges.items():
            witnesses.append(f"{p} {show((i, j))} {describe(q)} {a} {b}")
        report.extend(["", f"{p} minimum {len(groups)}, conflicts {len(edges)}/105, uses checked {checked}",
                       "Valid partitions by number of codes " + str({i: n for i, n in enumerate(counts) if n}),
                       "Pairwise conflicts " + show(cert), "Encoding"])
        report.extend(show(g) for g in groups)
        # Same projections, distinct correlations, same visible public input.
        left, right = ((0, 0), (1, 1)), ((0, 1), (1, 0))
        assert all({c[k] for c in left} == {c[k] for c in right} for k in bits)
        q = ("-" if p in "AB" else 0, (0, 1), (0, 1))
        assert [tables[relations.index(r)][q] for r in (left, right)] == ["T", "F"]
        report.append(f"Projection collision {name(left)} {name(right)} {describe(q)} T F")
    result = "\n".join(report) + "\n"
    (out / "witnesses.txt").write_text("\n".join(witnesses) + "\n")
    (out / "results.txt").write_text(result)
    print(result, end="")


if __name__ == "__main__":
    main()
