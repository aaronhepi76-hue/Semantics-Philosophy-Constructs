"""Reuse one finite table to check all subsets of four optional fields."""
import gzip
import json
import struct
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from baseline import LIGHTS, N, reports, require, verify_inputs

# Six u16 fields. In the fast reader, view the four optional ones as one u64.
SIX = struct.Struct('<6H')
PACKED = struct.Struct('<HQH')


def archive():
    with gzip.open(LIGHTS, 'rt') as f:
        for line, (bare, _, joint) in zip(f, reports(), strict=True):
            displays = [tuple(map(tuple, x)) for x in json.loads(line)['views']]
            require(len(displays) == 4, 'expected four displays')
            yield bare, *displays, joint


def encode(rows):
    labels = [{} for _ in range(6)]
    data = bytearray()
    for row in rows:
        data.extend(SIX.pack(*(d.setdefault(x, len(d)) for d, x in zip(labels, row, strict=True))))
    require(0 < len(data) <= 65535 * SIX.size, 'expected 1 to 65535 rows')
    return bytes(data)


def measure(packed):
    """Match the Blood count and first evidence in one pass per subset."""
    result = []
    for subset in range(16):
        mask = sum(65535 << (i*16) for i in range(4) if subset & (1 << i))
        groups = {}
        conflicts = left = right = 0
        for line, (base, optional, answer) in enumerate(packed, 1):
            key = base, optional & mask
            old = groups.get(key)
            if old is None:
                groups[key] = line, answer, False
            elif not old[2] and old[1] != answer:
                if not conflicts:
                    left, right = old[0], line
                conflicts += 1
                groups[key] = old[0], old[1], True
        result.append((subset, len(groups), conflicts, left, right))
    return result


def validate(rows, result):
    """Re-form each view directly, with no numeric coding or computed masks."""
    require(len(result) == 16, 'missing subset')
    for flags in product([False, True], repeat=4):
        fields = [0] + [i for i, on in enumerate(flags, 1) if on]
        index = sum(n for n, on in zip((1, 2, 4, 8), flags) if on)
        subset, n, conflicts, a, b = result[index]
        require(subset == index, 'wrong field selection')
        def view(row):
            return tuple(row[i] for i in fields)
        allowed = {}
        for r in rows:
            allowed.setdefault(view(r), set()).add(r[5])
        require(n == len(allowed) and conflicts == sum(len(x) > 1 for x in allowed.values()),
                'wrong conflict count')
        if conflicts:
            require(1 <= a < b <= len(rows), 'bad example indices')
            x, y = rows[a-1], rows[b-1]
            require(view(x) == view(y) and x[5] != y[5], 'false example')
        else:
            require(a == b == 0, 'spurious example')


def check(data, expected):
    actual = [tuple(map(int, line.split())) for line in data.splitlines()]
    require(actual == expected, 'sweep mismatch')


def example():
    verify_inputs()
    rows = list(archive())
    require(len(rows) == N, 'wrong number of histories')
    data = encode(rows)
    result = measure(list(PACKED.iter_unpack(data)))
    validate(rows, result)
    require([s for s, _, c, _, _ in result if not c] == [3, 7, 11, 15],
            'unexpected surviving selections')
    return data, result


if __name__ == '__main__':
    if sys.argv[1:] == ['encode']:
        verify_inputs()
        sys.stdout.buffer.write(encode(archive()))
    elif not sys.argv[1:]:
        _, answer = example()
        print('subset groups conflicting_groups example_a example_b')
        for row in answer:
            print(*row)
    else:
        raise SystemExit('Use no argument or encode.')
