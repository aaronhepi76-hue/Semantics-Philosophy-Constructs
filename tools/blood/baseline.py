"""Offline checks for the Blood trial. Python 3.11+, no external packages."""
import gzip
import hashlib
import json
import struct
import sys
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / 'experiments'
LIGHTS = ROOT / 'what-changed/evidence/records/motion.jsonl.gz'
MARKS = ROOT / 'unlabelled/evidence/readers.json'
PINS = {
    LIGHTS: 'df47bdd88d70b8c78b068f23d7035aa58dfc08e7a3913748644c0856c0c0d0e0',
    MARKS: '1f52354da548f28e31cdda0ff5f62678cb516d0ca9068dbb20187ac248888433',
}
ROW = struct.Struct('<HHH')
N = 6441


def require(ok, why):
    if not ok:
        raise ValueError(why)


def verify_inputs():
    for path, expected in PINS.items():
        with path.open('rb') as f:
            require(hashlib.file_digest(f, 'sha256').hexdigest() == expected, path)


def reports():
    # All three columns are unordered sets or combinations of sets.
    # Keep site order within each pattern and ignore visit multiplicity.
    with gzip.open(LIGHTS, 'rt', encoding='utf-8') as f:
        for line in f:
            raw = json.loads(line)['observations']
            joint = frozenset(tuple(map(tuple, report)) for report in raw)
            signs = frozenset(tuple(r[:3] for r in report) for report in joint)
            visits = frozenset(tuple((r[0], r[1], r[3]) for r in report) for report in joint)
            bare = signs, visits
            local = frozenset()
            if len(signs) > 1 and len(visits) > 1:
                require(len(signs) == len(visits) == 2, 'outside two-pattern family')
                i = next(i for i in range(2) if len({v[i] for v in visits}) == 2)
                require(len({s[i] for s in signs}) == 2, 'unusable place')
                local = frozenset(report[i] for report in joint)
            yield bare, (bare, local), joint


def encode():
    codes = [{}, {}, {}]
    out = bytearray()
    for row in reports():
        out.extend(ROW.pack(*(d.setdefault(v, len(d)) for d, v in zip(codes, row, strict=True))))
    require(len(out) == N * ROW.size, 'unexpected input count')
    return bytes(out)


def decode(data):
    require(len(data) == N * ROW.size, 'expected three 16-bit codes per input')
    return list(ROW.iter_unpack(data))


def scan(rows):
    # Every unordered pair, same predicate as the Blood binary.
    bare = kept = 0
    for i, (a, b, answer) in enumerate(rows):
        for j in range(i):
            other_a, other_b, other_answer = rows[j]
            if answer != other_answer:
                if a == other_a:
                    bare += 1
                if b == other_b:
                    kept += 1
    return bare, kept


def grouped(rows):
    # Each new row disagrees with all preceding rows sharing its view
    # except the ones which also share its answer.
    total, same = (Counter(), Counter()), (Counter(), Counter())
    bad = [0, 0]
    for a, b, answer in rows:
        for i, key in enumerate((a, b)):
            bad[i] += total[i][key] - same[i][key, answer]
            total[i][key] += 1
            same[i][key, answer] += 1
    return tuple(bad)


def check_encoding(data):
    raw = list(reports())
    decoded = decode(data)
    for col in range(3):
        seen = {}
        reverse = {}
        for row, code in zip(raw, decoded, strict=True):
            x, n = row[col], code[col]
            require(seen.setdefault(x, n) == n and reverse.setdefault(n, x) == x,
                    'label changed an equality')
    groups = defaultdict(Counter)
    for a, _, answer in raw:
        groups[a][answer] += 1
    require(len(groups) == 236 and sum(len(c) > 1 for c in groups.values()) == 42,
            'different group count')
    by_size = sum(c.total() ** 2 - sum(x*x for x in c.values()) for c in groups.values()) // 2
    result = grouped(raw)
    require(result == grouped(decoded) == (by_size, 0), 'different comparison')
    return result


def marks(kinds):
    # Direct enumeration of all named assignments and both fixed conventions.
    outcomes = defaultdict(set)
    for a, b, c in product(range(kinds), repeat=3):
        for p in (0, 1):
            x, y = p ^ (a != b), p ^ (b != c)
            for word in [(x,), (x, y)]:
                outcomes[word].add((p, int(a != c)))
    def display(pairs):
        return ''.join(next(iter(s)) if len(s) == 1 else '?'
                       for s in ({str(row[i]) for row in pairs} for i in (0, 1)))
    return {w: display(possible) for w, possible in outcomes.items()}


def collisions(q, extra=False):
    view = marks(q)
    return [(a, b, c) for a, b, c in product(range(2), repeat=3)
            if (not extra or a == b) and view[a,] == view[b,] and view[a, c] != view[b, c]]


def check_marks():
    archived = json.loads(MARKS.read_text())['preparations']['earlier_endpoint_uses']
    for q in [2, 3]:
        view = marks(q)
        require(len(view) == 6, 'missing signal')
        for x, y in product(range(2), repeat=2):
            case = archived[f'AB BC q{q} {x}{y}']
            require(case['prefixes'] == [view[x,], view[x, y]], case)
            require(case['direction'] == {'0':'left', '1':'right', '?':'open'}[view[x, y][1]], case)
        require(len(collisions(q)) == 4 and not collisions(q, True), 'control failed')


if __name__ == '__main__':
    match sys.argv[1:]:
        case ['scan']:
            print(*scan(decode(sys.stdin.buffer.read())))
        case ['group']:
            print(*grouped(decode(sys.stdin.buffer.read())))
        case ['direct']:
            print(*grouped(reports()))
        case ['encode']:
            sys.stdout.buffer.write(encode())
        case ['marks']:
            print([(collisions(q), collisions(q, True)) for q in [2, 3]])
        case []:
            verify_inputs()
            check_marks()
            data = encode()
            result = check_encoding(data)
            require(scan(decode(data)) == result, 'pair scan disagrees')
            print('8 archived histories agree. Conflicting input pairs before and after:', *result)
        case _:
            raise SystemExit('Expected no argument or scan, group, direct, encode or marks.')
