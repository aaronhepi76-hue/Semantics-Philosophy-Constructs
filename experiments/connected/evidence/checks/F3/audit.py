"""F3 r1. Reconstruct census 12 without importing or running any study code.

    python3 -I -B audit.py STUDY_ROOT

Read only the two census data files. The recipient below uses bits only.
The auditor computes two-sided effects and tests all-word agreement separately.
"""
from collections import Counter
from functools import reduce
from hashlib import sha256
from itertools import chain, product
from pathlib import Path
import argparse
import gzip
import json


def effects(bits, moves):
    """All raw nonempty transformations, grouped by exact context responses."""
    # Values are witness words. The identity belongs here only if generated.
    words = {moves[a]: a for a in 'ab'}
    todo = list(words)
    while todo:
        t = todo.pop()
        for a, transition in moves.items():
            z = tuple(t[i] for i in transition)  # prepend a
            if z not in words:
                words[z] = a + words[t]
                todo.append(z)
    # Empty contexts are always legal. Every left context selects a reachable
    # state. Every right context induces an output map on the raw states.
    left = sorted({0} | {t[0] for t in words})
    right = sorted({bits} | {tuple(bits[i] for i in t) for t in words})
    signature = {t: bytes(g[t[q]] for q in left for g in right) for t in words}
    return words, signature


def least_error(bits, moves, seeds, table):
    """Partition disjoint raw and proposed states by all suffixes to depth d."""
    n = len(bits)
    code = {row: n+i for i, row in enumerate(table)}
    output = bits + tuple(r & 1 for r in table)
    follow = {a: moves[a] + tuple(code[table[r][seeds[a]]] for r in table)
              for a in 'ab'}
    block, d = output, 0
    while True:
        if any(block[follow[a][0]] != block[code[seeds[a]]] for a in 'ab'):
            return d+1
        keys = [(block[i], block[follow['a'][i]], block[follow['b'][i]])
                for i in range(len(block))]
        names = {k: j for j, k in enumerate(dict.fromkeys(keys))}
        if len(names) == len(set(block)):
            return None
        block = tuple(names[k] for k in keys)
        d += 1


def read(seeds, table, w):
    return reduce(lambda r, a: table[r][seeds[a]], w[1:], seeds[w[0]])


def verify_product(words, signature, seeds, table):
    """Check every raw witness and product against its exact signature."""
    exact = {}
    for t, w in words.items():
        r = read(seeds, table, w)
        assert exact.setdefault(signature[t], r) == r
    assert len(exact) == len(table) and set(exact.values()) == set(table)
    for t, u in product(words, repeat=2):
        tu = tuple(u[i] for i in t)
        assert table[exact[signature[t]]][exact[signature[u]]] == exact[signature[tu]]


def release(alphabet, answer, stats):
    """Yield a closed, consistent associative table after replay of the log.

    Rows are bit masks, least significant bit first. Keep the original tie
    order of pieces, contexts, representatives and contacts for comparison.
    """
    parts = dict.fromkeys(alphabet)
    contexts = [('', '')]
    ledger, masks = {}, {}
    require, before, peak = 0, 0, 0

    def register(w):
        if w not in ledger:
            ledger[w] = answer(w)
        return ledger[w]

    def include(w):
        parts.update(dict.fromkeys(w[i:i+j] for j in range(1, len(w)+1)
                                   for i in range(len(w)-j+1)))

    while True:
        pairs = (x+y for x, y in product(parts, repeat=2))
        for w in dict.fromkeys(chain(parts, pairs)):
            start, mask = masks.get(w, (0, 0))
            for i in range(start, len(contexts)):
                l, r = contexts[i]
                mask |= register(l+w+r) << i
            masks[w] = len(contexts), mask
        rows = {w: v for w, (_, v) in masks.items()}
        leader = {}
        for w in parts:
            leader.setdefault(rows[w], w)
        k = len(leader)
        assert k >= peak and k >= require
        peak, require = k, 0

        # A difference at bit i transfers its partner into context i.
        def clash():
            for x in parts:
                y = leader[rows[x]]
                if x != y:
                    for z in parts:
                        for p, q in ((z, ''), ('', z)):
                            d = rows[p+x+q] ^ rows[p+y+q]
                            if d:
                                l, r = contexts[(d & -d).bit_length()-1]
                                return l+p, q+r

        issue = clash()
        if issue is not None:
            assert issue not in contexts
            contexts.append(issue)
            stats['split'] += 1
            require = k+1
            continue
        missing = next((x+y for x, y in product(leader.values(), repeat=2)
                        if rows[x+y] not in leader), None)
        if missing is not None:
            parts[missing] = None
            stats['new'] += 1
            require = k+1
            continue
        # Any repair, including an admission of previously equal-row words,
        # must have made progress by the next consistent closed candidate.
        assert k > before
        before = k
        table = {r: {s: rows[x+y] for s, y in leader.items()}
                 for r, x in leader.items()}
        failure = next(((leader[i]+leader[j], leader[j]+leader[k_])
                        for i, j, k_ in product(table, repeat=3)
                        if table[table[i][j]][k_] != table[i][table[j][k_]]), None)
        if failure:
            parts.update(dict.fromkeys(failure))
            stats['association'] += 1
            continue
        seeds = {a: rows[a] for a in alphabet}
        old = next((w for w, bit in ledger.items()
                    if read(seeds, table, w) & 1 != bit), None)
        if old:
            include(old)
            stats['old contact'] += 1
            continue
        stats['stable'] += 1
        w = yield seeds, table, len(ledger), max(map(len, ledger))
        while True:
            stats['contact'] += 1
            if read(seeds, table, w) & 1 != register(w):
                include(w)
                break
            w = yield None


def reconstruct(bits, moves, alphabet, words, signature):
    def answer(w):
        return bits[reduce(lambda q, a: moves[a][q], w, 0)]

    stats = Counter()
    receiver = release(alphabet, answer, stats)
    stage = next(receiver)
    m, first = len(set(signature.values())), len(stage[1])
    opened = []
    # Binary numerals after deleting their leading 1 give length order,
    # with ties interpreted in the same alphabet as the receiver.
    translate = str.maketrans('01', alphabet)
    while True:
        seeds, table, attempts, longest = stage
        d = least_error(bits, moves, seeds, table)
        assert len(table) <= m and (d is None) == (len(table) == m)
        if d is None:
            verify_product(words, signature, seeds, table)
            break
        assert d <= m + len(table) - 1
        while True:
            w = bin(2 + stats['contact'])[3:].translate(translate)
            assert len(w) <= d
            stage = receiver.send(w)
            if stage is not None:
                assert len(w) == d and len(stage[1]) > len(table)
                opened.append(w)
                break
    return dict(rows=m, first=first, opened=opened, visited=stats['contact'],
                attempts=attempts, events=dict(stats), longest=longest)


def main(root):
    files = [root/'records'/f'12-{s}' for s in ('census.jsonl.gz','summary.json')]
    for path in files:
        print(path.name, sha256(path.read_bytes()).hexdigest())
    stored = {}
    with gzip.open(files[0], 'rt', encoding='utf-8') as stream:
        for line in stream:
            bits, jumps, pair = json.loads(line)
            key = (tuple(bits), *zip(*jumps, strict=True))
            assert key not in stored and len(pair) == 2
            stored[key] = pair
    summary, classes, outcomes, openings = [], Counter(), Counter(), Counter()
    events, changes, examples = [Counter(), Counter()], Counter(), []
    earliest, maxima = Counter(), Counter()
    for n in (1, 2, 3):
        totals = Counter(cases=0, largest_class_count=0, largest_opening_length=0)
        for a, b in product(product(range(n), repeat=n), repeat=2):
            moves = dict(a=a, b=b)
            for mask in range(2**n):
                bits = tuple((mask >> i) & 1 for i in range(n))
                key = bits, a, b
                expect = stored.pop(key)
                words, sig = effects(bits, moves)
                classes[len(set(sig.values()))] += 1
                totals['cases'] += 1
                results = []
                for j, order in enumerate(('ab', 'ba')):
                    r = reconstruct(bits, moves, order, words, sig)
                    assert r == expect[j], (key, order, r, expect[j])
                    results.append(r)
                    events[j].update(r['events'])
                    openings[(order, len(r['opened']))] += 1
                    for field in ('attempts', 'visited', 'longest'):
                        maxima[order, field] = max(maxima[order, field], r[field])
                    if r['opened']:
                        earliest[order, len(r['opened'][0])] += 1
                        totals[f'needed_more_order_{j}'] += 1
                        totals['largest_opening_length'] = max(
                            totals['largest_opening_length'], *map(len, r['opened']))
                    totals['largest_class_count'] = max(totals['largest_class_count'], r['rows'])
                x, y = results
                changes.update(k for k in x if x[k] != y[k])
                pattern = bool(x['opened']), bool(y['opened'])
                outcomes[pattern] += 1
                if pattern == (False, True):
                    examples.append((bits, list(zip(a, b)), x['first'], y['first'], y['opened']))
        assert totals['cases'] == n**(2*n) * 2**n
        summary.append([n, dict(totals)])
        print(n, dict(totals), flush=True)
    assert not stored and summary == json.loads(files[1].read_text(encoding='utf-8'))
    print('Exact two-sided uses by number of cases', sorted(classes.items()))
    print('Further encounters required in ab, ba', sorted(outcomes.items()))
    print('Number of openings in each order', sorted(openings.items()))
    print('First opening lengths in each order', sorted(earliest.items()))
    print('Largest values across runs', sorted(maxima.items()))
    print('Different fields between orders by number of cases', dict(changes))
    print('Example (bits, transitions, first ab, first ba, opened ba)', min(examples))
    for order, counts in zip(('ab', 'ba'), events):
        print(order, 'events', dict(counts))
    print(f'PASS. {classes.total()} machines, {2*classes.total()} runs, all census fields and summary matched.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('study_root', type=Path)
    main(parser.parse_args().study_root)
