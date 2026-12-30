"""Constructing common witnesses. The pulse test sees none of the work here."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from study import (F, NAMES, State, active, at, blank, check_repeat, d, emit,
                   ix, mask, q, send, series, start, unit, visual)
from exercise import K


@lru_cache(None)
def groups(n, size):
    return tuple(''.join(g) for g in combinations(NAMES[:n], size))


def histories(n):
    commands = sum((groups(n, k) for k in range(n+1)), ())
    return [w for length in (0, 1, 2) for w in product(commands, repeat=length)]


@lru_cache(None)
def inverse(n, word):
    result = []
    for g in word:
        if 2 <= len(g) < n:
            result.extend(x for x in groups(n, len(g)) if set(x) != set(g))
    return tuple(result)


def normalized(t):
    vals = tuple(row[j] for i, row in enumerate(t.loads) for j in range(i))
    return tuple(x-min(vals) for x in vals)


def positive(t):
    return tuple(x for x in NAMES[:len(t.loads)] if d(t, x) > 0)


def observation(t, steps, reads):
    # One outcome, the parity of the named pulses. With one named read
    # it is just that pulse. With two reads it reports a change.
    y = 0
    for pos, item in enumerate(steps):
        t = series(t, item)
        if pos in reads:
            y ^= active(t, reads[pos])
    return y


def make_slice(test, samples):
    steps, reads = test
    baseline = observation(blank(3), steps, reads)
    w, s = next((w, s) for w, s in samples.items()
                if observation(s, steps, reads) != baseline)
    last = w[-1]
    remove = inverse(3, (last,))
    rolled = ((last,)+steps, {p+1: site for p, site in reads.items()})
    words = (remove, w+remove)
    assert observation(series(blank(3), *words[0]), *rolled) == baseline
    assert observation(series(blank(3), *words[1]), *rolled) != baseline
    return rolled, words


def find_edge(i, rolled, words):
    """Locate a change along a path. Check the domination bound explicitly."""
    witnesses = [series(blank(3), *w) for w in words]
    largest = max(sum(row)//unit(t) for t in witnesses for row in t.loads)
    limit = 4*(largest+len(rolled[0]))+1
    a, b = [x for x in '123' if x != i]
    walk = (i+a, i+a, i+a, i+b)*limit
    ends = [observation(series(t, *walk), *rolled) for t in witnesses]
    assert ends[0] == ends[1]
    for w, t in zip(words, witnesses):
        initial = observation(t, *rolled)
        if initial == ends[0]:
            continue
        for n, increment in enumerate(walk):
            u = send(t, increment)
            if observation(u, *rolled) != initial:
                return w+walk[:n], increment[1]
            t = u
    raise AssertionError('No incident pair mattered')


def expose(first, second):
    """Find unequal present positivity with forced contacts, if required."""
    w, s = first
    _, t = second
    if positive(s) != positive(t):
        return ()
    assert normalized(s) != normalized(t)
    v = inverse(3, w)
    a, b = series(s, *v), series(t, *v)
    assert not any(normalized(a))
    for site in '123':
        if positive(send(a, site)) != positive(send(b, site)):
            return v+(site,)
    raise AssertionError('No difference exposed')


def three(test):
    prep = {w: series(blank(3), *w) for w in histories(3)}
    classes = {}
    for w, t in prep.items():
        classes.setdefault((normalized(t), positive(t)), (w, t))
    assert len(prep) == 73 and len(classes) == 13
    # Two frames cannot build the strict order q13 > q23 > q12.
    # Supply the length-three nonconstant witness without expanding the pair census.
    witnesses = dict(prep)
    extra = ('23', '13', '13')
    witnesses[extra] = series(blank(3), *extra)
    rolled, words = make_slice(test, witnesses)
    edges = {i: find_edge(i, rolled, words) for i in '123'}
    count = Counter()
    longest = 0
    for x, y in combinations(classes.values(), 2):
        expose_word = expose(x, y)
        z = [(w, s, series(s, *expose_word)) for w, s in (x, y)]
        i = min(set(positive(z[0][2])) ^ set(positive(z[1][2])))
        z.sort(key=lambda obj: i in positive(obj[2]))
        assert i not in positive(z[0][2]) and i in positive(z[1][2])
        target, partner = edges[i]
        suffix = inverse(3, z[1][0]+expose_word) + target + (rolled[0][0],)
        inputs = [expose_word+middle+suffix for middle in [(), ((partner, i),)]]
        out = [[observation(series(s, *w), *test) for _, s, _ in z] for w in inputs]
        assert out[0][0] == out[1][0] and out[0][1] != out[1][1]
        # Select offline. No reading-dependent decision is sent to the field.
        mixed = int(out[0][0] == out[0][1])
        use = inputs[mixed]
        assert all(isinstance(item, str) or (len(item[0]) == len(item[1]) == 1)
                   for item in use)
        assert sum(not isinstance(item, str) for item in use) == mixed
        assert len({observation(series(s, *use), *test) for _, s, _ in z}) == 2
        longest = max(longest, len(use))
        count['conditional_used' if mixed else 'forced_chosen'] += 1
    assert sum(count.values()) == 78
    return {'chosen_preparations': dict(count), 'longest_constructed_prefix': longest}


def vector(t, cue, senders, recipient):
    """The protected drives, for examination before the exercise only."""
    def contrast(i, other):
        return d(State(mask(other), t.loads), i)
    return (tuple(contrast(z, cue) for z in senders)
            + tuple(contrast(recipient, z) for z in senders))


@lru_cache(maxsize=40000)
def terminal(t):
    return active(series(t, '1', ('', '23'), ('', '4')), '4')


@lru_cache(maxsize=40000)
def stripped(t):
    return vector(t, '1', '23', '4')


@lru_cache(maxsize=40000)
def prefix(t, word):
    return series(t, *word)


def four():
    h = histories(4)
    states = [series(blank(4), *w) for w in h]
    vectors = [stripped(t) for t in states]
    multiplicities = Counter(Counter(vectors).values())
    assert multiplicities == {43: 1, 13: 10, 1: 10, 2: 45}
    # No deduplication of history pairs. Reuse a trajectory after identical states.
    truth_table = {}
    def check_all(index):
        if index not in truth_table:
            truth_table[index] = bytes(terminal(prefix(states[index], w)) for w in h)
        return truth_table[index]
    equal = different = 0
    by_coord = [0]*4
    for a, b in combinations(range(len(states)), 2):
        if vectors[a] == vectors[b]:
            assert check_all(a) == check_all(b)
            equal += 1
            continue
        different += 1
        for index in range(4):
            if vectors[a][index] == vectors[b][index]:
                continue
            lo, hi = (a, b) if vectors[a][index] < vectors[b][index] else (b, a)
            word = isolate(h[lo], states[lo], states[hi], index)
            assert terminal(prefix(states[lo], word)) == 0
            assert terminal(prefix(states[hi], word)) == 1
            by_coord[index] += 1
    assert (len(h), equal, different) == (273, 1728, 35400)
    assert by_coord == [27846]*4
    return {'pairs': equal+different, 'equal': equal, 'unequal': different,
            'all_short_prefixes_on_equal_pairs': equal*len(h),
            'forced_separators_per_disputed_coordinate': by_coord,
            'tuple_count_by_multiplicity': dict(multiplicities)}


@lru_cache(maxsize=18000)
def isolate(history, lo, hi, index):
    """Construct the actual forced sequence from the disputed coordinate."""
    word = inverse(4, history)
    a, b = [prefix(t, word) for t in (lo, hi)]
    _, y = ('23' if index % 2 == 0 else '32')
    assert stripped(a)[index] == 0 < stripped(b)[index]
    sender = index % 2
    other = 1-sender
    if index >= 2:
        # Each star increases each sender drive by 1/3. Row 4 stays uniform
        # modulo its earlier entries.
        stars = 1+int(max(0, *(-3*stripped(t)[sender] for t in (a, b))))
        groups4 = ('41', '42', '43')*stars
        word += groups4
        a, b = [prefix(t, groups4) for t in (a, b)]
    # One pair y1 lowers the y drive by 2/3.
    quiet = 1+int(max(0, *(F(3, 2)*stripped(t)[other] for t in (a, b))))
    word += (y+'1',)*quiet
    if index < 2:
        on = 1+int(max(0, *(-3*stripped(t)[2+sender] for t in (a, b))))
        word += ('41',)*on
    return word


def joint_example():
    raw = visual()
    added = ('24', '23')+('26',)*4
    for p in ('12', '15', '13'):
        a = series(start(raw, p), *K)
        b = series(a, *added)
        assert vector(a, '13', '2o', 'j') == vector(b, '13', '2o', 'j')
        if p == '15':
            original, modified = a, b
        if p in ('12', '15'):
            assert active(series(a, *K), '4') == (p == '15')
            assert not active(series(b, *K), '4')
    data = []
    for t in (original, modified):
        assert check_repeat(t, K, 30)['first_failure'] is None
        assert not active(series(t, *K), 'j')
        row = []
        for high, mid in [('2', '4'), ('4', '2')]:
            initial = send(t, high)
            outer = send(initial, 'o', mid)
            result = series(outer, *K)
            row.append([str(d(initial, mid)), str(d(send(outer, '13'), 'o')), active(result, 'j')])
        data.append(row)
    assert data == [[['11/60', '1/6', 1], ['11/60', '1/6', 1]],
                    [['-11/15', '0', 0], ['-19/60', '0', 0]]]
    return data


def controls():
    a, b = blank(3), send(blank(3), '123')
    assert a != b and normalized(a) == normalized(b) and positive(a) == positive(b)
    simple = ('1', ('', '2'), ('', '3'))
    b = send(a, '12')
    assert series(a, *simple).pulses == series(b, *simple).pulses == 0
    assert [active(series(t, '23', '13', '13', *simple), '3') for t in (a, b)] == [1, 0]
    # Need the possibility of forced steps after a first conditional write.
    s = series(a, '12', '12')
    versions = [send(s, z) for z in '23']
    commands = [(x, y) for x in '123' for y in '123' if y != x]
    assert all(at(series(t, c), '2', '1') == 0 for t in versions for c in commands)
    assert [at(series(t, ('3', '1'), '13', '13'), '2', '1') for t in versions] == [0, 1]
    # Only a high 5 cannot deliver a change involving 3 or 4 to 1.
    sources = (blank(5), series(blank(5), '34', ''))
    for t in sources:
        for x in '1234':
            assert send(t, '5', x).loads[0] == t.loads[0]
    # High 1 paired with a responsive 3, after a singleton 2.
    assert [at(series(t, '2', ('1', '3')), '2', '1') for t in sources] == [0, 1]


def permission(n):
    cases = foils = 0
    for i, b in product(NAMES[:n], repeat=2):
        if i == b:
            continue
        c = next(x for x in NAMES[:n] if x not in (i, b))
        end = i+c
        common = [z for z in groups(n, 2) if set(z) != set(end)]
        first = series(blank(n), i+b, *common, end)
        other = send(first)
        assert positive(first) == (i,) and positive(other) == ()
        assert first.loads == other.loads
        # Any initial force gives exact equality. Check all exceptional
        # choices if the conditional step is instead taken immediately.
        for high, mid in product(NAMES[:n], repeat=2):
            if high == mid:
                continue
            pair = [send(t, high, mid) for t in (first, other)]
            if (high, mid) == (b, i):
                tail = [b+k for k in NAMES[:n] if k not in (i, b)]
                tested = [series(t, *tail, c) for t in pair]
                assert [d(t, b) for t in tested] == [F(1, n-1), 0]
                assert [active(send(t, '', b), b) for t in tested] == [1, 0]
                cases += 1
            else:
                assert pair[0].loads[ix(b)] == pair[1].loads[ix(b)]
                foils += 1
    return dict(missing_choices=cases, retained_alternatives=foils)


def run():
    controls()
    tests = {'transmission': (('1', ('', '2'), ('', '3')), {2: '3'}),
             'initial': ((('', '1'),), {0: '1'}),
             'change': ((('', '1'), '2', ('', '1')), {0: '1', 2: '1'}),
             'two_cues': (('2', ('', '1'), '3', ('', '1')), {1: '1', 3: '1'})}
    emit({'three': {label: three(ts) for label, ts in tests.items()},
          'four': four(), 'thirteen': joint_example(),
          'permission': {n: permission(n) for n in range(3, 8)}})


if __name__ == '__main__':
    run()
