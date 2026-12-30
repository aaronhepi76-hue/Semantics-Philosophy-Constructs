# CPU reference. Each lit sample is a (time from M, column, row) tuple.
def ref_accounts(x, m, y=None):
    from itertools import combinations
    lights = {(t, i % 4, i // 4) for t, mask in enumerate((x, m, y), -1)
              if mask is not None for i in range(16) if mask & (1 << i)}
    times = (-1, 0) if y is None else (-1, 0, 1)
    paths, cover = {}, {}
    for d in range(9):
        dx, dy = d % 3 - 1, d // 3 - 1
        for t, a, b in lights:
            if t == 0:
                path = {(s, (a + s*dx) % 4, (b + s*dy) % 4) for s in times}
                if path <= lights:
                    paths.setdefault(d, set()).add((a, b))
                    cover.setdefault(d, set()).update(path)
    # All complete paths in a support may coexist because overlap is allowed.
    for size in (1, 2):
        for support in combinations(paths, size):
            if set().union(*(cover[d] for d in support)) == lights:
                yield {d: paths[d] for d in support}


def ref_pairbit(a, b):
    lo, hi = sorted((a, b))
    return 1 << (hi * (hi + 1) // 2 + lo)


def ref_prefix(x, m):
    choices = edges = 0
    lists = [set() for _ in range(16)]
    for account in ref_accounts(x, m):
        choices |= ref_pairbit(min(account), max(account))
        for i, directions in enumerate(lists):
            a, b = i % 4, i // 4
            here = {d for d in account if (a, b) in account[d]}
            directions.update(here)
            for axis, site in enumerate((((a + 1) % 4, b), (a, (b + 1) % 4))):
                for u in here:
                    for v in account:
                        if site in account[v]:
                            edges |= 1 << (i + 16*axis + 32*(u != v))
    choices |= sum(1 << (45 + 9*i + d) for i in (0, 1) for d in lists[i])
    numbers = sum(len(s) << (4*i) for i, s in enumerate(lists))
    return choices, numbers, edges


def ref_ordered(x, m, y):
    return tuple(sorted({(u, v) for account in ref_accounts(x, m, y)
                         for u in account if (0, 0) in account[u]
                         for v in account if (1, 0) in account[v]}))


def ref_triple(x, m, y):
    # For the survey both target sites are lit in M.
    word = 0
    for u, v in ref_ordered(x, m, y):
        word |= ref_pairbit(u, v) | (1 << (45 + u)) | (1 << (54 + v))
    return word


def ref_events(xs, m, y):
    from itertools import combinations
    movies = [ref_ordered(x, m, y) for x in xs]
    legal = [r for r in movies if r]
    if not legal:
        return 0
    distinct = set(legal)
    kinds = {frozenset(a == b for a, b in r) for r in distinct}
    marginals = {tuple(map(frozenset, zip(*r))) for r in distinct}
    singles = {next(iter(p)) for p, q in marginals if len(p) == 1} - {4}
    flags = (True, len(legal) < len(movies), len(legal) >= 2, len(distinct) > 1,
             len(kinds) > 1, {frozenset([True]), frozenset([False])} <= kinds,
             any(a + b == 8 for a, b in combinations(singles, 2)),
             len(marginals) < len(distinct))
    return sum(int(flag) << i for i, flag in enumerate(flags))


def ref_samples():
    from random import Random
    rng = Random(247)
    cases = [(0x02af, 0x005f, 0x208f), (0x08af, 0x005f, 0x208f),
             (0, 3, 0), (0, 3, 3), (3, 3, 0), (3, 3, 3),
             (9, 3, 6), (0x9000, 3, 0x60), (1, 3, 5),
             (0xffff, 0xffff, 0xffff), (0x9009, 0x900b, 0x9009)]
    # Generate legal translations from masks at M. Test corrupted films too.
    for u in range(9):
        for v in range(u, 9):
            parts = [(u, rng.getrandbits(16) | 1), (v, rng.getrandbits(16) | 2)]
            film = []
            for t in (-1, 0, 1):
                image = 0
                for d, mask in parts:
                    for i in range(16):
                        if mask & (1 << i):
                            a = (i % 4 + t*(d % 3 - 1)) % 4
                            b = (i // 4 + t*(d // 3 - 1)) % 4
                            image |= 1 << (a + 4*b)
                film.append(image)
            x, m, y = film
            cases.extend([(x, m, y), (x, m, y ^ (1 << rng.randrange(16))),
                          (rng.getrandbits(16), m, y)])
    return cases
