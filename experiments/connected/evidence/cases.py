"""Predictions 01 and 02, with the 3,072 old devices and fresh controls."""
from collections import Counter
from itertools import product
from hashlib import sha256
import json
import gzip
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from receiver import run
from outside import study_cases, Device, openings


def raw(obj):
    return (json.dumps(obj, separators=(',', ':'), sort_keys=True, ensure_ascii=True)+'\n').encode()


def deposit(name, obj):
    path = HERE / 'records' / name
    stream = name.endswith('.gz')
    data = (b''.join(raw(row) for row in obj) if stream else
            (json.dumps(obj, sort_keys=True, indent=2)+'\n').encode())
    if path.exists():
        old = path.read_bytes()
        assert data == (gzip.decompress(old) if stream else old), name
    elif '--record' in sys.argv:
        with path.open('xb') as f:
            f.write(gzip.compress(data, mtime=0) if stream else data)
    else:
        raise FileNotFoundError(path)
    print(name, len(obj), sha256(data).hexdigest()[:16], flush=True)


def compare(w, device, **kw):
    result, log = run(w, device.reply, **kw)
    length = device.check(w, result, log, **kw)
    return result, log, length


def old():
    summary, selected, saved = Counter(), [], []
    for i, (w, d) in enumerate(study_cases()):
        r, log, length = compare(w, d)
        reverse, _, _ = compare(w, d, reverse=True)
        assert r['fixed'] == reverse['fixed'] and r['forms'] == reverse['forms']
        cat, clog, catlength = compare('qruv', d, bound=4, catalogue_only=True)
        assert r['fixed'] == cat['fixed']
        item = dict(i=i, w=w, result=r, acts=len(log), longest=length,
                    digest=sha256(raw(log)).hexdigest(), plain=dict(
                        fixed=cat['fixed'], acts=len(clog), longest=catlength,
                        digest=sha256(raw(clog)).hexdigest()))
        saved.append(item)
        if i in {0, 2, 4, 52, 244, 1507, 3043}:
            selected.append(dict(record=item, rules=d.rules, acts=log, plain=clog))
        n = len(r['forms'])
        summary[f'forms {n}'] += 1
        summary[f'exposed {len(r["fixed"])}'] += 1
        summary[f'roots {len(r["roots"])}'] += 1
        if n > 1:
            summary["open"] += 1
        elif len(r['fixed']) < 4:
            summary['unique with hidden marks'] += 1
        else:
            summary["unique with all exposed"] += 1
    deposit('01-earlier.jsonl.gz', saved)
    deposit('01-readings.jsonl.gz', selected)
    deposit('01-counts.json', dict(summary))
    print(dict(summary), flush=True)


def small():
    # Every three-symbol instrument with arities 0,1,2 and a leaf.
    # Some instruments have no single term using all three symbols.
    # The catalogue-only procedure admits these as well.
    letters = 'abc'
    alphabet = [(k, x) for k in range(3) for x in product((0, 1), repeat=2**k)]
    counts, observed = Counter(), []
    examples = {}
    for laws in product(alphabet, repeat=3):
        if all(k > 0 for k, table in laws):
            continue
        for default in (0, 1):
            d = Device(dict(zip(letters, laws)), default)
            r, log, n = compare(letters, d, bound=2, catalogue_only=True)
            group = f'{len(r["roots"])} at root, {len(r["fixed"])} exposed'
            counts[group] += 1
            examples.setdefault(group, dict(rules=d.rules, result=r, log=log))
            observed.append((laws, default, r["fixed"], len(log), n, sha256(raw(log)).hexdigest()))
    deposit('02-small.jsonl.gz', observed)
    deposit('02-examples.json', examples)
    deposit('02-counts.json', dict(counts))
    print(dict(counts), flush=True)


if __name__ == '__main__':
    if not __debug__:
        sys.exit("Run with assertions enabled")
    old()
    small()
