"""Check the shared-relation darkness witness by literal masks at time 1."""
import json
from itertools import combinations, product

M, Y = 0x0B03, 0xA0F0
P, Q, Z = (0, 0), (1, 0), (0, 2)
V = [(a, b) for b in range(-1, 2) for a in range(-1, 2)]
W, U, D = (-1, -1), (0, -1), (0, 1)
name = dict(zip(V, "W U N L S R SW D SE".split()))


def bits(points):
    return sum(1 << (4*y + x) for x, y in set(points))


def frame(history, time):
    return bits(((x + (time-1)*a) % 4, (y + (time-1)*b) % 4)
                for (a, b), mask in history for x, y in mask)


def assignments():
    sites = {(i % 4, i // 4) for i in range(16) if M & (1 << i)}
    masks = [set(c) for n in range(1, len(sites)+1)
             for c in combinations(sorted(sites), n)]
    for v in V:
        yield ((v, sites),)
    for v, w in combinations(V, 2):
        for m, n in product(masks, repeat=2):
            if m | n == sites:  # Intersections are allowed.
                yield ((v, m), (w, n))


# A time-3 source of Z must start at a lit M site and pass through a lit Y site.
sources = []
for v in V:
    a, b = v
    origin = ((Z[0]-2*a) % 4, (Z[1]-2*b) % 4)
    ray = [(v, {origin})]
    if frame(ray, 1) & M and frame(ray, 2) & Y:
        sources.append((origin, v))
assert sources == [(P, D)]

movies = {0x3020: [], 0x7020: []}
total = compatible = lit = 0
for h in assignments():
    total += 1
    assert frame(h, 1) == M
    if frame(h, 2) != Y:
        continue
    compatible += 1
    light = bool(frame(h, 3) & bits([Z]))
    p = {v for v, m in h if P in m}
    q = {v for v, m in h if Q in m}
    assert light == (D in p)
    lit += light
    X = frame(h, 0)
    if X in movies:
        movies[X].append((p, q, light, {name[v]: f'{bits(m):04x}' for v, m in h}))
assert total == 9 + 36 * (3**M.bit_count() - 2)
assert (compatible, lit) == (18, 6)


def names(vs):
    return sorted(name[v] for v in vs)


def report(X, rows):
    relation = {(v, w) for p, q, _, _ in rows for v in p for w in q}
    on = {w for _, q, light, _ in rows if light for w in q}
    off = {w for _, q, light, _ in rows if not light for w in q}
    assert relation == {(W, U), (W, D), (D, D)}
    assert on == {D} and off == ({U} if X == 0x3020 else {U, D})
    assert len(rows) == (2 if X == 0x3020 else 4)
    return dict(relation=sorted(name[v]+name[w] for v, w in relation),
                q_light=names(on), q_dark=names(off),
                histories=[dict(masks_M=m, light=l) for _, _, l, m in rows])


print(json.dumps(dict(M=f'{M:04x}', Y=f'{Y:04x}', p=P, q=Q, sample_t3=Z,
                      sole_source_at_M=sources[0], M_assignments=total,
                      MY_assignments=compatible, MY_light=lit, MY_dark=compatible-lit,
                      velocities={name[v]: v for v in [W, U, D]},
                      movies={f'{X:04x}': report(X, r) for X, r in movies.items()}),
                 indent=2))
