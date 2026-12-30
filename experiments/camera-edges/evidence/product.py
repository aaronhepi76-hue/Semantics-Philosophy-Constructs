"""Test the geometry and dependence on whole groups of contacts.

Before tests: 5f1c327 and ed5689c. Start from old images and motion grants,
not the proposed blocks as receiver inputs. Inspect the actual state formed.
A dark challenge attaining the predicted threshold should lose stationarity
exactly for old images with all the selected lights present. Verify the same
outcome with all remaining sites bright. Removing just one tested dark site
must restore the route. Change the permission for outside paths separately.
"""
import json
import sys
from itertools import product
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from camera import S, advance, frame, prepare, rectangle


def geometry(c, k, m):
    L = m+c*(k-1)+2
    N = 4*(c+1)*L
    field = rectangle(0, N, 0, N)
    corner = rectangle(N//2, N, N//2, N)
    p = {(i, a): ((i+1)*L, (c-i)*L-a) for i in range(c) for a in range(m)}
    def b(i, r, a):
        return N-i*(k-1)-r, N-1-a
    def v(i, r, a):
        return advance(b(i, r, a), p[i, a], -1)

    main = [(S, *(v(i, r, 0) for r in range(1, k))) for i in range(c)]
    moving = [v for case in main for v in case[1:]]
    extra = [(v, (N+1, 0)) for v in moving+[(-1, 0)]]
    blocks = {}
    occupied = set()
    for (i, a), old in p.items():
        assert old in field - corner
        assert all(v(i, r, a) == main[i][r] for r in range(1, k))
        sites = frozenset([old]+[b(i, r, a) for r in range(1, k)])
        assert len(sites) == k and sites <= field and not occupied & sites
        blocks[i, a] = sites
        occupied.update(sites)
        for j, grant in enumerate(main):
            for motion in grant[1:]:
                assert all(2*value > N for value in motion)
                assert (advance(old, motion, 1) in field) == (i == j)
    assert not occupied & {(N, N), (N-1, N)}
    assert not set(p.values()) & corner
    return field, corner, p, main, extra, blocks, (N, N)


def test(c, k, m):
    field, corner, p, main, extra, blocks, q = geometry(c, k, m)
    w = q[0]-1, q[1]
    laws = main+extra
    names = tuple(frozenset(h) for h in main)
    supplementary = tuple(frozenset(h) for h in extra)
    unblocked = {advance(q, v, 1) for case in laws for v in case}
    outputs = set()
    queries = altered = old_records = 0
    for selection in product(range(1 << m), repeat=c):
        chosen = {key for key in p if selection[key[0]] >> key[1] & 1}
        earlier = frame(-1, field, corner | {p[key] for key in chosen})
        state = prepare(earlier, field, 0, (-1, q), laws)
        cases = {h.allowed: h for h in state.cases}
        assert len(cases) == len(laws)
        assert all(h.possible == field for h in cases.values())
        assert all(not cases[h].needs for h in supplementary)
        assert set(state.contact().send(1)) == unblocked
        for i in range(c):
            assert cases[names[i]].needs == {blocks[i, a] for a in range(m) if (i, a) in chosen}
        # Directly omit the extra cases for a separate conflict detector.
        basic = type(state)(state.field, tuple(cases[h] for h in names), False)
        sig = []
        old_records += 1
        for challenge in product(range(m), repeat=c):
            wanted = set(enumerate(challenge))
            zeros = frozenset().union(*(blocks[key] for key in wanted))
            assert len(zeros) == c*k
            response = state.contact(dark=zeros)
            assert response == state.contact(light=field-zeros, dark=zeros)
            available = response.send(12)
            assert w in available
            assert set(available) - {q} == unblocked - {q}
            assert (q not in available) == (wanted <= chosen)
            assert bool(basic.contact(dark=zeros).surviving) == (q in available)
            sig.append(q in available)
            queries += 1
            for z in zeros:
                assert q in state.contact(dark=zeros-{z}).send(12)
                assert basic.contact(dark=zeros-{z}).surviving
                altered += 1
        outputs.add(tuple(sig))
    assert len(outputs) == 1+((1 << m)-1)**c
    return dict(c=c, k=k, m=m, earlier_images=old_records, threshold=c*k,
                product_challenges=queries, one_removed=altered,
                distinguishable_merged=len(outputs), side=q[0]+1)


def unprotected():
    field, corner, p, main, extra, blocks, q = geometry(2, 2, 1)
    x = advance(q, main[0][1], 1)
    result = []
    for protected in (True, False):
        laws = main+(extra if protected else extra[1:])
        outside = []
        for bit in (0, 1):
            old = corner | {p[1, 0]} | ({p[0, 0]} if bit else set())
            rec = prepare(frame(-1, field, old), field, 0, (-1, q), laws)
            resp = rec.contact(dark=blocks[0, 0])
            assert q in resp.send(0) and x not in field
            outside.append(x in resp.send(0))
        assert outside == [True, protected]
        result.append(dict(protected=protected, outside=x, possible_by_bit=outside))
    return result


if __name__ == "__main__":
    sizes = ((1, 2, 3), (2, 2, 1), (2, 2, 2), (2, 3, 2), (3, 3, 1), (1, 4, 2))
    print(json.dumps(dict(tested=[test(*spec) for spec in sizes], control=unprotected()),
                     sort_keys=True, indent=2))
