"""Independent audit of the seven 20-* records. Run with positional STUDY_ROOT.

The two final checks add longer insertions and a single source for a finite
family. These are retrospective tests, separate from the deposited replies.
"""
import argparse
from functools import lru_cache
import gzip
from itertools import combinations, product
import json
from pathlib import Path

ABC = 'abAB'
PAIRS = ('aA', 'bB')


def check(condition, *details):
    if not condition:
        raise AssertionError(details)


def words(stop):
    for n in range(1, stop + 1):
        for letters in product(ABC, repeat=n):
            yield ''.join(letters)


def insert(w, piece):
    for n in range(len(w) + 1):
        yield w[:n] + piece + w[n:]


def ordinary_through_four():
    # Generate positives by the inverse of erasure. No stack or evaluator.
    four = {s for p in PAIRS for q in PAIRS for s in insert(p, q)}
    check(len(four) == 8)
    return {w: int(w in PAIRS or w in four) for w in words(4)}


def disjoint(rules):
    # Slide one occurrence over the other, checking even full inclusions.
    check(len(set(rules)) == len(rules))
    for p, q in product(rules, repeat=2):
        for start in range(len(p)):
            if start == 0 and p == q:
                continue
            length = min(len(p) - start, len(q))
            check(p[start:start + length] != q[:length], p, q, start)


@lru_cache(maxsize=32768)
def ends(w, rules):
    # Branch at every occurrence of every rule. Memoize equal descendants.
    forms = set()
    for p in rules:
        j = w.find(p)
        while j >= 0:
            forms.update(ends(w[:j] + w[j + len(p):], rules))
            j = w.find(p, j + 1)
    return frozenset(forms or [w])


def form(w, rules=PAIRS):
    terminal = ends(w, rules)
    check(len(terminal) == 1, w, terminal)
    return next(iter(terminal))


def bit(w, rules):
    check(w, 'empty contact')
    return int(form(w, rules) == '')


def frame(x, k=6):
    # At each join choose the first safe letter in alphabet order.
    c = next(l for l in 'ab' if l + x[:1] not in PAIRS)
    z = next(l for l in 'AB' if x[-1:] + l not in PAIRS)
    return 'a' * k + 'b' + c, z + 'B' * k


def equal(actual, expected, label):
    # Distinguish JSON booleans and floats from integer bits.
    check(json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True),
          label, actual, expected)


def read(folder, name):
    path = folder / ('20-' + name)
    if path.suffix == '.gz':
        with gzip.open(path, 'rt', encoding='utf-8') as stream:
            return [json.loads(row) for row in stream]
    return json.loads(path.read_text(encoding='utf-8'))


def pairs(folder, prior, candidates):
    before = read(folder, 'before.jsonl.gz')
    after = read(folder, 'after.jsonl.gz')
    tested = set()
    counts = {2: 0, 4: 0}
    positives = [w for w in prior if prior[w]]
    # With disclosed bound 2, the complete short history fixes the deletions.
    bounded = tuple(w for w in positives if len(w) <= 2)
    check(bounded == PAIRS)
    schedule = combinations(candidates, 2)
    for i, ((y, x), plan, result) in enumerate(zip(schedule, before, after, strict=True)):
        l, r = frame(x)
        equal(plan, [x, y, l, r], ('before', i))
        extra = l + x + r
        rules = PAIRS + (extra,)
        if extra not in tested:
            disjoint(rules)
            for w, b in prior.items():
                check(bit(w, rules) == b, 'old reading', w, rules)
            tested.add(extra)
        ports, n = [], 0
        for w, expected in ((x, 1), (y, 0)):
            original = w or 'aA'
            observed = bit(l + original + r, rules)
            check(observed == expected == bit(l + w + r, rules), 'pair', i, w)
            check(bit(l + original + r, bounded) == 0, 'bound', i, w)
            ports.append(observed)
            for p in positives:
                for v in insert(w, p):
                    check(form(v) == w, 'remainder', i, v, w)
                    check(bit(l + v + r, rules) == observed, 'insert', i, v)
                    counts[len(p)] += 1
                    if len(p) == 2:
                        n += 1
        equal(result, [ports, n], ('after', i))
    check(len(tested) == len(candidates) - 1 == 66)
    check(len(before) == len(after) == 2211)
    print(f'20-history, before, after agree for {len(before)} pairs and {counts[2]} pair insertions.')
    print(f'{len(tested)} distinct extensions preserve all {len(prior)} old bits. Bound 2 gives 0 in both arms of every pair.')
    print(f'Additional check passed for {counts[4]} insertions of positives of length four.')


def ports(folder, prior):
    order = list(prior)
    chosen = ['aB', 'bA', 'aaAB', 'bbBA']
    held = [form(w) for w in chosen]
    check(all(prior[w] == 0 for w in chosen))
    check(form('bbAA') == 'bbAA' and held == ['aB', 'bA'] * 2)
    equal(read(folder, 'carried.json'),
          dict(source_order=list(prior.items()), private_indices=[order.index(w) for w in chosen],
               carried=held), 'carried')
    l, r = frame('aB')
    source = PAIRS + (l + 'aB' + r,)
    actions = {}
    for name, route in [('normal', [0, 1, 2, 3]), ('first_reassigned', [1, 1, 2, 3]),
                        ('lost', [0, 0, 0, 0]), ('restored', [0, 1, 2, 3])]:
        actions[name] = [l + held[i] + r for i in route]
        for i, w in zip(route, actions[name], strict=True):
            check(w not in prior and bit(w, source) == bit(l + chosen[i] + r, source), name, w)
    equal(read(folder, 'acts.json'), actions, 'acts')
    def panel(rules):
        return {n: [bit(w, rules) for w in rows] for n, rows in actions.items()}
    old, new = panel(PAIRS), panel(source)
    check(all(v == [0] * 4 for v in old.values()))
    check(list(new.values()) == [[1, 0, 1, 0], [0, 0, 1, 0], [1] * 4, [1, 0, 1, 0]])
    equal(read(folder, 'ports.json'),
          dict(unchanged=old, extension=new, surroundings=[l, r]), 'ports')
    print('20-carried, acts, ports agree. Extension gives 1010, 0010, 1111, 1010. Ordinary gives only 0.')
    w = 'aab'
    check(ends(w, ('aa', 'ab', 'ba', 'bb')) == {'a', 'b'})
    rows = [[v, int(len(v) % 2 == 0), int(all(x == 'a' for x in v))]
            for v in [w, w[2:], w[:-2]]]
    equal(read(folder, 'withdraw.json'), rows, 'withdraw')
    print('20-withdraw agrees. The new all-a test distinguishes aab from a.')


def one_source(prior, candidates):
    # Separate, subsequent test of the guarded finite-family construction.
    n = max(map(len, candidates))
    h = max(1, (len(candidates) - 2).bit_length())
    k = 1 + max(max(map(len, prior)), n + 2, h)
    frames = {}
    for x, code in zip(candidates[1:], product('ab', repeat=h)):
        l, r = frame(x, k)
        frames[x] = (l[:-1] + ''.join(code) + 'b' * (n + 1) + l[-1], r)
    check(len(frames) == len(candidates) - 1)
    rules = PAIRS + tuple(l + x + r for x, (l, r) in frames.items())
    disjoint(rules)
    check(all(bit(w, rules) == b for w, b in prior.items()))
    signatures = {y: [] for y in candidates}
    longer = []
    for x, (l, r) in frames.items():
        for y in candidates:
            b = bit(l + (y or 'aA') + r, rules)
            check(b == bit(l + y + r, rules))
            signatures[y].append(b)
            if len(y) <= len(x):
                check(b == int(y == x), 'family', x, y)
            elif b:
                longer.append((x, y))
    check(len(set(map(tuple, signatures.values()))) == len(candidates))
    check(('a', 'Aaa') in longer)
    print(f'Additional one-source test passed for {len(signatures)} distinct response columns across {len(frames)} frames, h={h}, k={k}.')
    print(f'{len(longer)} longer alternatives also gave 1 in shorter frames, including Aaa in the frame for a.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('STUDY_ROOT', type=Path)
    folder = parser.parse_args().STUDY_ROOT / 'records'
    prior = ordinary_through_four()
    equal(read(folder, 'history.json'), prior, 'history')
    check(len(prior) == 340 and all(bit(w, PAIRS) == b for w, b in prior.items()))
    candidates = [''] + [w for w in words(3) if form(w) == w]
    check(len(candidates) == 67)
    pairs(folder, prior, candidates)
    ports(folder, prior)
    one_source(prior, candidates)


if __name__ == '__main__':
    main()
