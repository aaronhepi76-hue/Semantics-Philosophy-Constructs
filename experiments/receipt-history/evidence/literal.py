"""Walk actual contacts. Use only the observed pulses to read a remaining effect."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from functools import lru_cache
from itertools import product
from collections import defaultdict
from bench import actors, active, blank, emit, entries, force, give, intercept, label, q


@lru_cache(None)
def prepare(m):
    letters = actors(blank(m+2))[1:-1]
    return force(blank(m+2), 'S'+letters, *([letters]*m), '')


@lru_cache(None)
def cycle(state, received, counts):
    """The ordinary high, intermediate and low contacts, with local copies."""
    names = actors(state)[1:-1]
    m = len(names)
    assert len(counts) == m and set(received) <= set(names)
    state = give(give(state, 'C'), '', 'S')
    assert label(state) == 'S'
    held = ''.join(j for j in names if j not in received)
    copy = intercept(state, 'C', names, 'S', held)
    state = give(state, 'C', received)
    assert state == copy and set(label(state)) == set('C'+received)
    for j in names:
        state = give(state, 'S'+j)
    uses = []
    for j, count in zip(names, counts, strict=True):
        outcomes = []
        for _ in range(count):
            bits = []
            for other in ('C'*(m-1)+'S'):
                state = give(give(state, 'S'), other, j)
                bits.append(active(state, j))
                assert set(label(state)) == set(other + j*bits[-1])
            assert len(set(bits)) == 1
            outcomes.append(bits[0])
        assert outcomes == sorted(outcomes, reverse=True)
        uses.append(tuple(outcomes))
    for _ in range(m):
        state = give(state, names)
    state = give(state, 'SC')
    return state, tuple(uses)


@lru_cache(None)
def reveal(state, k):
    m = len(actors(state))-2
    _, replies = cycle(state, '', (k,)*m)
    return tuple(map(sum, replies))


def history(m, receipts, opportunities):
    state = prepare(m)
    replies = []
    for r, a in zip(receipts, opportunities, strict=True):
        state, u = cycle(state, r, a)
        replies.append(u)
    return state, replies, reveal(state, len(receipts))


@lru_cache(None)
def compact(state):
    assert label(state) in ('','SC')
    facts = [2*q(state,*e) for e in ('AS','BS','SC','AB','AC','BC')]
    assert all(v.denominator == 1 for v in facts)
    return tuple(map(int, facts))


def both(k):
    # Each contact list paired with all receipt sets. Altering an earlier
    # receipt in-place gives exactly another member of the same block.
    side = list(range(1 << k))
    pairs = list(product(side, repeat=2))
    offers = list(product(range(k+1), repeat=2))
    groups = defaultdict(set)
    cases = 0
    ordered = []
    subsets = [['A'*((a>>i)&1) + 'B'*((b>>i)&1) for i in range(k)]
               for a,b in pairs]
    for activity in product(offers, repeat=k):
        states = []
        for word in subsets:
            state = prepare(2)
            replies = []
            for arc, offer in zip(word, activity, strict=True):
                state, responses = cycle(state, arc, offer)
                replies.append(tuple(map(sum, responses)))
            states.append((compact(state), reveal(state, k), tuple(replies)))
        cases += len(states)
        for a,b in pairs:
            index = (a << k)+b
            left = tuple(states[((a&~omit) << k)+b][1][0] for omit in side)
            right = tuple(states[(a << k)+(b&~omit)][1][1] for omit in side)
            # Holding one altered coordinate fixed, the other coordinate
            # cannot change its replies. Check on every paired support.
            assert states[index][1] == (states[a << k][1][0], states[b][1][1])
            groups[states[index][0]].add((a, b, left, right))
            ordered.append((activity, a, b, states[index][0], states[index][2], left, right))
    # Obtain the predictions only after all ordinary contact histories ran.
    import joint
    reference, predicted = joint.groups(k)
    table = {key: {(x.receipts, y.receipts, x.answers, y.answers) for x,y in records}
             for key,records in reference.items()}
    assert predicted == cases and groups == table
    # A set indexed by terminal state alone could hide a permutation of
    # schedules. Also compare each observed history on its actual schedule.
    @lru_cache(None)
    def arithmetic(mask, opportunities):
        return joint.replay(k, mask, opportunities)

    assert len(ordered) == cases
    for activity, a, b, observed, pulses, left, right in ordered:
        ra = arithmetic(a, tuple(i for i, j in activity))
        rb = arithmetic(b, tuple(j for i, j in activity))
        assert joint.full_table(k, ra, rb) == observed
        assert pulses == tuple(zip(ra[1], rb[1], strict=True))
        assert left == ra[0].answers and right == rb[0].answers
    if k == 3:
        assert len(groups) == 125
    return dict(histories=cases, matched_by_opportunity_schedule=len(ordered), tables=len(groups),
                paired_histories_including_omissions=cases*len(pairs),
                distinct_support_answer_pairs_by_table=sum(map(len, groups.values())))


def higher(d, fixed):
    # All contacts stay the same downstream on each changed history.
    if fixed:
        words = ['1'*(d-1)+s for s in ('110','011')]
        calls = ['0'*d+'10']*2
    else:
        words = ['1'*(d+1)]*2
        calls = ['0'*(d-1)+s for s in ('10','01')]
    k = len(words[0])
    common = {j for j,(x,y) in enumerate(zip(*words)) if x == y == '1'}
    def run(omit):
        histories = []
        for w,a in zip(words,calls,strict=True):
            h = history(2, ['A' if v=='1' and t not in omit else '' for t,v in enumerate(w)],
                        [(int(v),0) for v in a])
            assert h[2][1] == 0
            histories.append(h)
        return histories
    x,y = run(set())
    assert x[0] == y[0] and x[2] == y[2] == (d,0)
    named = []
    legal = []
    for bits in product(range(2), repeat=k):
        positions = {j for j,bit in enumerate(bits) if bit}
        p,r = run(positions)
        if p[2] != r[2]:
            row = [len(positions),[j+1 for j in sorted(positions)],p[2][0],r[2][0]]
            named.append(row)
            if positions <= common:
                legal.append(row)
    assert min(legal)[0] == d and min(named)[0] == (1 if fixed else d)
    assert min(legal)[2:] == ([0,1] if fixed else [1,0])
    return dict(receipts=words,offers=calls,unaltered_uses=d,
                first_actual=min(legal),first_arbitrary=min(named))


def simultaneous(m, pair, partial=False):
    k = len(pair[0])
    names = actors(prepare(m))[1:-1]
    translate = str.maketrans('123456'[:m], names)
    acts = [(1,)*m]*k
    if partial:
        acts = [(0,)*m]*k
        acts[0] = (0,0,1,0,0,0)
    out = []
    for groups in pair:
        out.append(history(m, [w.translate(translate) for w in groups], acts))
    x,y = out
    assert (x[0] == y[0]) == (not partial)
    assert x[1] != y[1]
    if partial:
        assert x[2][2] == 1 and y[2][2] == 2
    else:
        assert x[2] == y[2] == (0,)*m
    return dict(sites=names,groups=pair,
                paired_entries=[entries(h[0]) for h in out],
                same_state=x[0]==y[0],active_counts_after_boundary=[h[2] for h in out])


def main():
    full = {k:both(k) for k in range(4)}
    six = (('123','123','123','1','2','3'),('12','12','13','13','23','23'))
    four = (('123','145','246','356'),('124','135','236','456'))
    return dict(exhaustion=full,
                separations=[higher(d,fixed) for d in range(1,5) for fixed in (False,True)],
                separation_columns='number removed, positions, counts revealed left and right',
                changed_multisets=[simultaneous(m, six) for m in (3,4,5)]+[simultaneous(6,four)],
                offer_once=simultaneous(6,four,True),
                total_distinct_contact_blocks=cycle.cache_info().misses)


if __name__ == '__main__':
    emit(main())
