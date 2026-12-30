"""Actual picture responses and all offered receptions at a changing destination.
No read on a probe copy is fed back into the continuing schedule.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from collections import Counter
from itertools import product
from paths import (EXPECTED, F, GRID, PRIOR, TAILS, State, active, begin,
                   emit, inputs, ix, mask, profile_witness, q, send,
                   series, twelve, unit, who, word)

CASES = tuple(product((0, 1), repeat=2))  # (b,u)
# Only 2, o, 4 and j can be intermediate. The first forced picture replaces
# the entire previous pulse set and makes the same addition for a given cue.
USED = tuple(ix(x) for x in '2o4j')
CACHE = {}
ACTUAL = Counter()


def signature(s, helper):
    key = (helper, *(s.loads[j] for j in USED))
    if key in CACHE:
        ACTUAL['same_four_rows'] += 1
        return CACHE[key]
    ACTUAL['distinct_four_rows'] += 1
    rows = []
    for pic in GRID:
        cue = send(s, pic)
        pair = send(cue, '58' if helper else '', '2o')
        b = active(pair, '2')
        u = active(pair, 'o')
        reply = send(pair, '', '4j')
        pair0 = pair.loads[ix('4')][ix('j')]
        scale = unit(pair)
        changes = []
        replies = []
        for altb, altu in CASES:
            at = inputs(pair, altb, altu)
            assert at.loads is pair.loads and inputs(at, b, u) == pair
            y = send(at, '', '4j')
            p4, pj = active(y, '4'), active(y, 'j')
            assert y.loads[ix('4')][ix('j')]-pair0 == p4*pj*scale
            if (altb, altu) == (b, u):
                assert y == reply
            replies.append((p4, pj))
            changes.append(p4*pj)
        ACTUAL['ordinary_picture_uses'] += 1
        ACTUAL['receiver_copies'] += len(CASES)
        # Index by 2*b+u, where b is the pulse from 2, u the pulse from o.
        rows.append((b, u, tuple(replies), tuple(changes), twelve(cue, '2'),
                     twelve(cue, 'o')))
    CACHE[key] = tuple(rows)
    return CACHE[key]


def check(s, name, i, k, t, boundary):
    h, c = int(name != 'K'), int(i == 2)
    rows = signature(s, h)
    dr = tuple(twelve(State(mask(('58' if h else '')+
                                 ('2' if b else '')+('o' if u else '')), s.loads), 'j')
               for b, u in CASES)
    transmits = all((w > 0) == bool(u) for w, (_, u) in zip(dr, CASES))
    if boundary:
        T = (45+h+c*(t+k)+
             {'K': 2*t, 'H': 2*t, 'first': 2*t+(1-c)*max(0,t-15),
              'four': 4*t, 'six': 6*t, 'conditional': (3-c)*t}[name])
        assert sum(s.loads[ix('j')]) == T*unit(s) and q(s,'jo') == 0
        w = T-60-(8 if name == 'six' else 4)*t
        z = w-2*t if name == 'four' else w
        assert dr == tuple(2*h*z+b*w+u*T for b, u in CASES), (name,i,k,t,dr,T,w,z)
    bad = [[], [], [], [], [], []]
    for pic, ideal, data in zip(GRID, EXPECTED[i], rows):
        b, u, offers, changes, db, du = data
        current = 2*b+u
        p4, pj = offers[current]
        for idx, ((bb, uu), (_, jj)) in enumerate(zip(CASES, offers)):
            assert jj == int(dr[idx] > 0)
            if boundary and name in ('K', 'H'):
                assert changes[idx] == jj, (name,i,k,t,pic,bb,uu,dr,offers)
        checks = (u == ideal, pj == ideal, changes[current] == ideal,
                  not u or (pj and not offers[2*b][1]),
                  all(offers[2*b+x][1] == x for x in (0, 1)),
                  pj == u)
        for ids, ok in zip(bad, checks):
            if not ok:
                ids.append(pic)
        if pic == '13' and name != 'first':
            assert (b,u) == (i != 0,c) and (p4,pj) == (i != 0,c), (name,i,k,t,offers)
            if i == 1:
                assert not offers[0][0]
        if boundary:
            compare_formula(name, i, k, t, pic, b, u, pj, db, du)
    return tuple(tuple(x) for x in bad), transmits, dr


def compare_formula(name, i, k, t, pic, b, u, pj, db, du):
    # Drives here are twelve times the signed sums, including the cue's own write.
    a, c = int(i == 0), int(i == 2)
    left = set('147').intersection(pic)
    mid = set('258').intersection(pic)
    two = '2' in pic
    if c:
        alpha = 3 if name == 'K' else 1
        if mid:
            assert du == 2*((-5 if two else 1)*k-alpha*t)
        else:
            assert du > 0
        assert u == (not mid or (not two and k > alpha*t))
    else:
        assert u == bool(left and mid)
    if name == 'K':
        if c:
            r = len(set('35678').intersection(pic))
            raw = (F(32,5) if not mid else -F(52,5)) + 2*k + (6-4*r)*t
            if two:
                raw = -F(39,5)+k+(3-4*r)*t
            assert db == raw, (pic,k,t,db,raw)
        assert pj == (u or c and k > t+15)
    if name == 'H':
        if not c and left and mid:
            e, g = int('1' in pic), int('7' in pic)
            raw = (-F(44,5)+a*(1-12*e)+(3-a-4*g)*t if two else
                   -F(42,5)+a*(2-12*e)+4*(a-1-g)*t)
            assert db == raw, (pic,i,k,t,db,raw)
        assert pj == ((u or k > t+14) if c else (u and (not t or (t < 9 and not b))))


def stable_checks(name, k, t, scans):
    # All three histories. A full local relay means both values at either b,
    # independently of whether the ordinary picture uses all four possible inputs.
    source = all(not bad[0] for bad, _, _ in scans)
    dest = all(not bad[1] for bad, _, _ in scans)
    full = source and all(relay for _, relay, _ in scans)
    along = all(not bad[2] for bad, _, _ in scans)
    where = (name,k,t,[(bad[:2], yes) for bad,yes,_ in scans])
    assert source == (k <= (3 if name == 'K' else 1)*t), where
    if name == 'K':
        assert full == dest == (source and k <= t+15), where
    elif name == 'H':
        assert full == (k == t == 0), where
        assert dest == (k <= t <= 2), where
        if 1 <= t <= 2:
            assert '13' in scans[1][0][4]
    elif name in ('four', 'six', 'conditional'):
        assert full == (source and (name != 'four' or t >= 3*k-42)), where
    if full:
        assert dest and along, where
    if name in ('H', 'K') and dest:
        assert along and all(not bad[3] for bad, _, _ in scans)
    return source, dest, full, along


def motion(name, k):
    states = tuple(begin(name,i,k) for i in range(3))
    limit = max(30,k+3,3*k-34+int(name == 'four'))
    activity = word(name)
    transitions, stages = [], 0
    last = None
    samples = {}
    for t in range(limit+1):
        boundary = tuple(check(s,name,i,k,t,True) for i,s in enumerate(states))
        before = stable_checks(name,k,t,boundary)
        if (k,t) in ((0,0),(0,1),(0,2),(0,3),(0,4),(0,9),(0,15),(0,16),
                     (0,27),(0,28),(0,30),(22,24),(24,8),(24,9),(30,48),(30,54)):
            samples[str(t)] = {key: {'errors': bad, 'transmits': relay,
                                    'offered_drives_x12': list(map(str,dr))}
                               for key,(bad,relay,dr) in zip('ABC',boundary)}
        always = before[2]
        for z, contact in enumerate(activity,1):
            states = tuple(series(s, contact) for s in states)
            probes = tuple(check(s,name,i,k,t,False) for i,s in enumerate(states))
            stages += 1
            for i,(bad,relay,dr) in enumerate(probes):
                if bad[0] or not relay:
                    always = False
                else:
                    assert not bad[1] and not bad[2], (name,k,t,z,i,bad)
            if name == 'four' and z == 4:
                assert probes[2][2][2] == 3*k-36-t
            if name in ('six', 'conditional', 'four'):
                assert bool(probes[2][0][0]) == (t + int(z >= 2) < k)
        if name in ('six', 'conditional', 'four', 'K'):
            target = {'K':max((k+3)//3,k-14), 'four':max(k,3*k-36),
                      'six':k, 'conditional':k}[name]
            assert always == (t >= target), (name,k,t,always,target)
        line = tuple(int(b) for b in before+(always,))
        if line != last:
            transitions.append([t,*line])
            last = line
    return {'through_t':limit, 'partial_positions':stages,
            'changes':transitions, 'examples':samples}


def main():
    result = {name:{str(k):motion(name,k) for k in PRIOR} for name in TAILS}
    emit({'checks':dict(ACTUAL), 'picture_order':GRID,
          'changes_columns':['t, applies until next change or through_t','all o',
                             'all j','all o and offered relay','all 4j',
                             'all o and offered relay including next block stages'],
          'errors_columns':['o versus relation','j versus relation','4j versus relation',
                            'positive o fails to be necessary and effective',
                            'fails both offered o values at actual 2',
                            'j differs from current o'],
          'offered_drives_order':['neither optional pulse','o','2','2o'],
          'ordinary_boundary_results':result})


if __name__ == '__main__':
    main()
