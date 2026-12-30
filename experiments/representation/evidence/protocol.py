"""Construct an examiner's decision tree offline. All trials remain separate."""
from functools import lru_cache
from collections import Counter
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bench import State, frame, emit, all_middle
from comparison import prepared, generate, O

MASKS = sorted(range(1, 512), key=lambda p: (p.bit_count(), p))


def initial():
    s = prepared()
    seen = {}
    for p in range(512):
        mid = generate(s, p)
        seen.setdefault(mid.loads, p)
    assert len(seen) == 506
    return {p: q for q, p in seen.items()}


@lru_cache(maxsize=32768)
def profile(row):
    """All answers in mask order. Forcing a picture never writes to o."""
    mean_times_12 = sum(row)
    shifts = [0]
    for link in row[:9]:
        a = mean_times_12 - 12 * link
        shifts.extend([v + a for v in shifts])
    return bytes(x > 0 for x in shifts)


def children(states, q):
    groups = ({}, {})
    for key, loads in states.items():
        # The forced picture overwrites all previous pulses.
        mid = all_middle(frame(State(0, loads), q))
        bit = mid.pulses >> O & 1
        assert bit == profile(loads[O])[q]
        groups[bit][key] = mid.loads
    if any(len(set(g.values())) != len(g) for g in groups):
        return None
    return groups


def splits(states):
    n = len(states)
    rows = [profile(s[O]) for s in states.values()]
    if len(set(rows)) == 1:
        return []
    totals = dict(enumerate(map(sum, zip(*rows))))
    # This ordering only determines which offline witness is printed.
    return sorted((q for q in MASKS if 0 < totals[q] < n),
                  key=lambda q: abs(2*totals[q] - n))


def build(states):
    if not states:
        return -1
    if len(states) == 1:
        return next(iter(states))
    choices = splits(states)
    for q in choices or MASKS:
        groups = children(states, q)
        if groups is None:
            continue
        if not choices and not splits(groups[0] or groups[1]):
            continue
        branches = []
        for g in groups:
            child = build(g)
            if child is None:
                break
            branches.append(child)
        if len(branches) == 2:
            return [q, *branches]
    return None


def replay(root, start):
    lengths = Counter()
    sequences = set()
    for target, loads in start.items():
        node = root
        s = State(0, loads)
        word = ''
        while isinstance(node, list):
            s = all_middle(frame(s, node[0]))
            pulse = s.pulses >> O & 1
            node = node[1 + pulse]
            word += str(pulse)
        assert node == target and word not in sequences
        sequences.add(word)
        lengths[len(word)] += 1
    return sorted(lengths.items())


def main():
    states = initial()
    tree = build(states)
    assert tree is not None
    print(json.dumps({'tree': tree, 'depths': replay(tree, states)}, separators=(',', ':')))


if __name__ == '__main__':
    main()
