"""Check the small-array shortcut against ordinary four-site field.step calls."""
import hashlib
import json
from collections import Counter
from pathlib import Path

import numpy as np

import field
from oracle import detail_reference


DIRECTIONS = ((-1, 0), (0, 1), (1, 0), (0, -1))
PAIRS = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
SITES = set(range(4))
DARK = (-1,) * 4


def forced_probes(state, available, counts):
    """In disconnected copies clear pulses, force a legal group and test i."""
    clear = field.step(state, DARK)
    word = 0
    for i in range(4):
        for offset, j in enumerate(sorted(SITES - {i})):
            for base, group in [(0, {j}), (12, SITES - {i, j})]:
                if not (group | {i}) <= available:
                    counts['unavailable_bits'] += 1
                    continue
                forced = field.step(clear, tuple(1 if k in group else -1 for k in range(4)))
                assert forced.pulses == sum(1 << k for k in group)
                test = tuple(0 if k in available - group else -1 for k in range(4))
                result = field.step(forced, test)
                word |= ((result.pulses >> i) & 1) << (base + 3*i + offset)
                counts['forced_singletons' if base == 0 else 'forced_pairs'] += 1
    return word


def check(movie, s, half, mode, counts):
    pulses, weights, probes = detail_reference(movie, s, half, mode)
    ticks, h, w = movie.shape
    assert pulses.shape == movie.shape and pulses.dtype == np.uint8
    assert weights.shape == (6, h, w) and weights.dtype == np.uint16
    assert probes.shape == (h, w) and probes.dtype == np.uint32

    def region(y):
        return -1 if y < h//2 - s else 1 if y >= h//2 + s else 0

    old = {(y, x): field.blank(4) for y in range(h) for x in range(w)}
    for t, frame in enumerate(movie):
        new = {}
        for (y, x), state in old.items():
            contacts = []
            for i, (dy, dx) in enumerate(DIRECTIONS):
                target = y + s*dy, x + s*dx
                pixel = int(frame[target]) if target in old else -1
                if pixel < 128 - half:
                    contacts.append(-1)
                elif pixel >= 128 + half:
                    contacts.append(1)
                else:
                    other = y + dy, x + dx
                    joined = mode == 0 or (mode == 1 and region(y) == region(other[0]))
                    # A delivered pulse on intermediate has the effect of high.
                    facing = (old[other].pulses >> ((i+2) % 4)) & 1
                    contacts.append(facing if joined else 0)
            new[y, x] = field.step(state, contacts)
            assert new[y, x].pulses == pulses[t, y, x], (s, half, mode, t, y, x)
        old = new
    for (y, x), state in old.items():
        expected = [state.loads[i][j] for i, j in PAIRS]
        assert expected == weights[:, y, x].tolist(), (s, half, mode, y, x)
        available = {i for i, (dy, dx) in enumerate(DIRECTIONS)
                     if (y + s*dy, x + s*dx) in old}
        expected = forced_probes(state, available, counts)
        assert expected == probes[y, x], (s, half, mode, y, x)
        counts['observed_probe_bits'] |= expected
    counts['replays'] += 1
    counts['pulse_words'] += ticks*h*w
    counts['pair_strengths'] += 6*h*w
    return pulses, weights, probes


def main():
    if not __debug__:
        raise RuntimeError('run without -O')
    counts = Counter()
    rng = np.random.default_rng(247)
    # Include values immediately on either side of both thresholds.
    for shape, s, half in [((19, 7, 13), 1, 24), ((17, 8, 11), 2, 1),
                           ((13, 9, 10), 3, 127), ((7, 3, 2), 1, 24),
                           ((4, 1, 6), 2, 0), ((1, 1, 1), 5, 24),
                           ((21, 15, 11), 3, 127)]:
        levels = [0, 127-half, 128-half, 127, 128, 127+half, 128+half, 255]
        movie = rng.choice(np.array(levels, dtype=np.uint8), size=shape)
        runs = [check(movie, s, half, mode, counts) for mode in range(3)]
        if shape[1] == 9:
            # At s=3 one end of each severed wire lacks its optical pixel.
            assert np.array_equal(runs[0][0], runs[1][0])
        elif shape[1] >= 7:
            assert np.any(runs[0][0] != runs[1][0]) and np.any(runs[1][0] != runs[2][0])
    assert counts['observed_probe_bits'] == 0xffffff

    # Bottom left corner from raster.md. NE differs, but S and W are missing.
    a = np.zeros((5, 3, 2), dtype=np.uint8)
    a[0, 2, 0] = a[0, 1, 1] = a[2, 0, 0] = a[4, 2, 1] = 255
    a[3, 2, 0] = a[4, 1, 0] = 128
    b = a[[0, 2, 1, 3, 4]]
    p, w, q = check(a, 1, 24, 0, counts)
    r, v, z = check(b, 1, 24, 0, counts)
    assert (p[-1, 2, 0], r[-1, 2, 0]) == (3, 2)
    assert np.argwhere(w != v).tolist() == [[0, 2, 0]]
    assert np.array_equal(q, z) and q[2, 0] == 0

    # After one or three NE writes add a common NS. N after S is bit 1.
    ne = np.zeros((3, 3), dtype=np.uint8)
    ne[0, 1] = ne[1, 2] = 255
    ns = ne.copy()
    ns[1, 2], ns[2, 1] = 0, 255
    before, after = [], []
    for n in (1, 3):
        before.append(int(check(np.stack([ne]*n), 1, 24, 2, counts)[2][1, 1]))
        after.append(int(check(np.stack([ne]*n + [ns]), 1, 24, 2, counts)[2][1, 1]))
    assert before[0] == before[1] and [n >> 1 & 1 for n in after] == [0, 1]
    print(json.dumps(dict(counts, field_sha256=hashlib.sha256(Path(field.__file__).read_bytes()).hexdigest(),
                          corner_NE_only=True, N_after_S_following_NS=[0, 1]), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
