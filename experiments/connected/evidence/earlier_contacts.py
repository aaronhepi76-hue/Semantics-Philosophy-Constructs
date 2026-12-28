"""Reassess old data alone, separate from further contact."""
from collections import Counter
from pathlib import Path
from itertools import product
import gzip
import json
import sys
root = Path(__file__).resolve().parent
sys.path.insert(0, str(root))
from receiver import possible
from cases import deposit
from outside import Device

prior = root/'earlier'/'What-Ada-can-build'/'records'


def rows(path):
    with gzip.open(path) as f:
        for row in f:
            yield json.loads(row)


def main():
    counts = Counter()
    cases = []
    paired = zip(rows(prior/'19-plans.jsonl.gz'), rows(prior/'19-return.jsonl.gz'),
                 rows(root/'records'/'01-earlier.jsonl.gz'), strict=True)
    for i, (p, result, new) in enumerate(paired):
        w = ''.join(p["opening"])
        assert w == new["w"] and i == new["i"]
        order = tuple(dict.fromkeys(w))
        log = {''.join(name): bit for name, bit in p["earlier"]}
        # In this family the opening has length five, so its first mark
        # cannot be a leaf. Its lone reading fixes the default.
        d = log[w[0]]
        assert d == result[2]
        hits = [s for s, v in log.items() if v != d]
        counted = [a for a in possible(w, {}) if all(
            sum(a[t] for t in s) == len(s)-1 for s in hits)]
        by_count = {tuple(a[x] for x in order) for a in counted}
        initial = {tuple(r) for r, _ in p['initial']}
        full_fit = {tuple(r) for r, _, _ in p['uses']}
        after = {tuple(r) for r, _ in result[3]['final'][2]}
        exposed = {tuple(a[x] for x in order) for a in new['result']['forms']}
        assert after == exposed and after <= full_fit <= initial
        assert full_fit <= by_count
        def pack(sets):
            return [''.join(map(str, r)) for r in sorted(sets)]
        tags = dict(count=by_count, old=initial, fit=full_fit, later=after)
        counts[tuple(len(v)==1 for v in tags.values())] += 1
        cases.append((i, {key: pack(vals) for key, vals in tags.items()}))
        if i == 52:
            controls(log, d)
    deposit('06-old-availability.jsonl.gz', cases)
    deposit('06-split.json', [dict(count=a, old=b, fit=c, later=t, cases=n)
        for (a,b,c,t),n in sorted(counts.items())])
    print('Unique by counts, early operation, full old fit, after contact', dict(counts))


def controls(log, d):
    records = json.loads((prior/'19-conditions.json').read_bytes())
    matches = []
    for shape in [(2,2,0,0), (2,1,1,0)]:
        functions = [product((0,1), repeat=2**n) if n else [(log[t],)]
                     for n,t in zip(shape, 'qruv')]
        for options in product(*functions):
            subject = Device(dict(zip('qruv', zip(shape, options))), d)
            if all(subject.reply(w) == v for w,v in log.items()):
                matches.append([shape, options, subject.reply('rrv')])
    assert len(matches)==9 and all(val == (shape[1]==1) for shape, tables, val in matches)
    checks = {}
    for label in ('free', 'inverse', 'false_sharing'):
        occurrences, _, operations = records[label]['final']
        assert len(occurrences)==1
        s, val, path = occurrences[0]
        assert s == list('rrv') and path == 'free'
        literal = {tuple(a) for a,_ in operations}
        conditional = {a for a,_,res in matches if res == val}
        assert (literal == conditional) == (label == 'free')
        checks[label] = dict(bit=val, used=sorted(literal), fixed_shared_law=sorted(conditional))
    deposit('06-rrv.json', dict(matches=matches, comparison=checks))


if __name__ == '__main__':
    main()
