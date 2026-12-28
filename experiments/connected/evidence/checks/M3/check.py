"""M3 r1. Independently check the timing and order trials. Usage: python3 check.py STUDY_ROOT."""
import argparse
import gzip
import json
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path

PIECES = ('aaB', 'abA', 'baB', 'bbA')
WORDS = ['aA'+r[0]+'bB'+r[1:]+'aA' for r in PIECES]
BITS = [[int(b) for b in f'{i:02b}'] for i in range(4)]
USES = [[int(b) for b in f'{i:04b}'] for i in range(16)]


def equal(actual, expected, where):
    if actual != expected:
        raise ValueError(f'{where} mismatch, got {actual!r}, expected {expected!r}')


def rows(file):
    with gzip.open(file, 'rt', encoding='ascii') as stream:
        for line in stream:
            yield json.loads(line)


def order(records):
    # Link the fixed outlets to physical residues via the assignment and
    # the known input order, before using either set of saved labels.
    files = (rows(records/f'24-{name}.jsonl.gz') for name in ('conditions', 'formed', 'after'))
    canonical = [{}, {}]
    overwritten = {}
    count = 0
    coverage = set()
    for ix, ((schedule, i, j), src, dest) in enumerate(zip(*files, strict=True)):
        equal(sorted(schedule), BITS, ix)
        rev = int(src['known'] == WORDS[::-1])
        equal(src['known'], WORDS[::1-2*rev], ix)
        equal(src['calibration'], schedule[::1-2*rev], ix)
        equal(src['report'], [schedule[i][0], schedule[j][1]], ix)
        equal(dest['index'], ix, ix)
        equal(dest['status'] == 'unchanged', i == j, ix)
        count += 1
        coverage.add((tuple(map(BITS.index, schedule)), rev, i, j))
        if src['calibration'] != BITS or i != j:
            continue
        slot = BITS.index(src['report'])
        equal(dest['selected'], i, ix)
        equal(src['members']['fixed'], [PIECES[i]], ix)
        outputs = dest['outlets']['fixed']
        equal(outputs, [u[i] for u in USES], ix)
        canonical[rev][slot] = outputs
        overwritten[slot] = outputs  # historical unqualified last assignment
    equal(count, 768, '24 length')
    equal(coverage, set(product(permutations(range(4)), range(2), range(4), range(4))), '24 coverage')

    def profiles(cols):
        return [[cols[i][h] for i in range(4)] for h in range(16)]
    forward, backward = map(profiles, canonical)
    equal(forward, USES, 'forward')
    equal(backward, [u[::-1] for u in USES], 'reverse')
    equal(profiles(overwritten), backward, 'unqualified overwrite')
    equal(sum(u != v for u, v in zip(forward, backward)), 12, 'changed profiles')
    print('24 checked 768 histories across 24 assignments, two orders and 16 paths, 4 + 4 canonical unchanged cases')
    print('Unqualified overwrite reversed 12 of 16 profiles visibly, e.g. 0001 became 1000')
    return forward


def verify_json(path, obj):
    equal(path.read_text(encoding='ascii'), json.dumps(obj, sort_keys=True, indent=2)+'\n', path.name)


def census(records, uses):
    # Try every deterministic reader on the four two-bit observations.
    # For each predecessor and mask the reader either returns one bit
    # across all allowed paths, or has no well-defined old consequence.
    successors = {sum(1 << j for j, b in enumerate(flags) if b):
                  [j for j, b in enumerate(flags) if b]
                  for flags in USES if any(flags)}
    readers = []
    for reader in product('01', repeat=4):
        table = {}
        for i, (a, _) in enumerate(BITS):
            for mask, js in successors.items():
                out = {reader[BITS.index([a, BITS[j][1]])] for j in js}
                table[i, mask] = out.pop() if len(out) == 1 else '?'
        readers.append(table)
    examples = {}
    counts = Counter()
    hits = Counter()
    relations = product(sorted(successors), repeat=4)
    with gzip.open(records/'25-relations.jsonl.gz', 'rt', encoding='ascii') as stream:
        for rule, line in zip(relations, stream, strict=True):
            feasible = set()
            for table in readers:
                profile = ''.join(table[i, m] for i, m in enumerate(rule))
                if '?' not in profile:
                    feasible.add(int(profile, 2))
            hits.update(feasible)
            old = [[i for i, m in enumerate(rule) if BITS[i][0] == a and
                    any(BITS[j][1] == d for j in successors[m])] for a, d in BITS]
            # For each A, try both uniform bit changes independently.
            split = sum(any(all(BITS[i][1] ^ BITS[j][1] == change
                                for i, m in enumerate(rule) if BITS[i][0] == a
                                for j in successors[m]) for change in (0, 1)) for a in (0, 1))
            equal(len(feasible), 4 << split, rule)
            equal(all(len(v) <= 1 for v in old), split == 2, rule)
            counts[split, len(feasible)] += 1
            row = dict(relation=rule, possible_old=old, guaranteed=sorted(feasible))
            equal(line, json.dumps(row, sort_keys=True, separators=(',', ':'))+'\n', rule)
            if rule in {(1,2,4,8), (5,10,5,10), (10,5,10,5), (10,5,5,10),
                        (1,2,15,15), (15,15,15,15)}:
                examples[str(rule)] = row

    split_rules = 2 * 3**2
    other_rules = 15**2 - split_rules
    equal(counts, {(0,4): other_rules**2, (1,8): 2*split_rules*other_rules,
                   (2,16): split_rules**2}, 'analytic counts')
    for h, (a, b, c, d) in enumerate(uses):
        equal(hits[h], (225 if a == b else 18)*(225 if c == d else 18), f'use {h}')
    verify_json(records/'25-totals.json', dict(register=BITS, uses=uses,
                                               examples=examples, counts=sorted(counts.items())))
    print('25 checked', sum(counts.values()), 'relations, all fields, six examples and totals')
    print('Separated A groups, guaranteed uses and relation counts', sorted(counts.items()))
    print('Relations guaranteeing each use in frame order', [hits[h] for h in range(16)])


def controls(records):
    # Positions a b c d e f encode old A B, new A B, B change and row change.
    modes = {'two_times':'ad', 'together':'ab', 'whole_present':'acd',
             'retained_sample':'abd', 'changed':'ade', 'late_copy':'adcd',
             'did_subject_change':'adf'}
    paths = {}
    for i, (a,b) in enumerate(BITS):
        for j, (c,d) in enumerate(BITS):
            paths[i,j] = dict(zip('abcdef', [a,b,c,d,b^d,(a^c)|(b^d)]))
    out = []
    for name, keys in modes.items():
        views = []
        for reading in product((0,1), repeat=len(keys)):
            pairs = [p for p, values in paths.items()
                     if all(values[k] == v for k, v in zip(keys, reading))]
            if pairs:
                old = sorted({i for i, _ in pairs})
                views.append(dict(observed=reading, compatible=pairs, old=old))
        ambiguous = sum(len(v['old']) > 1 for v in views)
        shared = any((0,2) in v['compatible'] and (1,2) in v['compatible'] for v in views)
        equal(shared, name in {'two_times','whole_present','late_copy','did_subject_change'}, name)
        equal(ambiguous > 0, shared, name)
        out.append(dict(mode=name, views=views, exact=not ambiguous))
        print(name, ambiguous, 'ambiguous of', len(views))
    verify_json(records/'25-added.json', out)
    print('25 checked all seven modes, each reading, compatible histories and old candidates')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('STUDY_ROOT', type=Path)
    root = parser.parse_args().STUDY_ROOT
    for label in ('26-four','27-timing','28-order'):
        path = root/'plans'/f'{label}.txt'
        equal(sha256(path.read_bytes()).hexdigest(), path.with_suffix('.sha256').read_text().split()[0], label)
    records = root/'records'
    census(records, order(records))
    controls(records)
    print('M3 r1 passed')


if __name__ == '__main__':
    main()
