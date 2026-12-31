"""Independent, connected 4K 06 check. Run python3 -B band.py > band.json.

The first frame agrees. For either side, let d=1 be the row adjoining
the join. With spacing one, only d=1 on that side can directly see a
change on the other side. From the first possible difference at tick 1
a wire can move at most one row per tick. At tick t neither firing nor
deliveries on that side can differ at d>t. Keep d=1..T for T frames.

The outermost row of the crop could receive a wrong reading at tick 0.
The resulting error too can move at most one row per tick. Pad each side
with another T rows. Every retained centre is then at least T steps from
a suspect row at tick 0. Neighbours needed at tick t-1 are also safe.
The original left and right edges remain in place. This deliberately
weaker bound needs neither a saved outcome nor the sharper travel bound.
"""
import json
from pathlib import Path

import numpy as np

import movies
from oracle import detail_reference


H, W = 2160, 3840
D = movies.detail_cases('First look', W)[6]
T = D['ticks']
JOIN = H // 2
START = JOIN - 2*T
ORDER = ('++', '+-', '-+', '--')


def render(texture, plan, version):
    """Read the full-height texture, wrapping the source column within each strip."""
    frames = np.empty((T, 4*T, W), dtype=np.uint8)
    x = np.arange(W)
    for side, period in enumerate((D['up'], D['down'])):
        row = side * 2*T
        source = texture[START + row:START + row + 2*T]
        for t, shift in enumerate(plan[:, version, side, 0]):
            frames[t, row:row + 2*T] = np.take(source, (x - shift) % period, axis=1)
    return frames


def word(mask):
    return ''.join(c for i, c in enumerate('NESW') if mask & (1 << i)) or '-'


def compare(a, b, pulses, images, below):
    """Compare the same exterior recipients throughout, in all four directions."""
    # Coordinates in the replay arrays include one extra source row on either side.
    mid = T + 1
    lo, hi = (mid + 1, mid + T) if below else (mid - T, mid - 1)
    p, q = pulses[a], pulses[b]
    f, g = images[a], images[b]
    changed = np.any(p[:, lo:hi] != q[:, lo:hi], axis=0)
    arrivals = np.zeros_like(changed)
    exposed = np.zeros_like(changed)
    lower, upper = 128 - D['half'], 128 + D['half']
    first = T
    # For s=1 a neighbour is both the optical source and the wire sender.
    # Its facing bit is evaluated one tick before the optical sample.
    for dy, dx, facing in ((-1, 0, 4), (0, 1, 8), (1, 0, 1), (0, -1, 2)):
        x0, x1 = max(0, -dx), min(W, W - dx)
        src = (slice(lo + dy, hi + dy), slice(x0 + dx, x1 + dx))
        light = f[:, *src]
        assert np.array_equal(light, g[:, *src])  # stronger than category equality
        different = ((p[:-1, *src] ^ q[:-1, *src]) & facing) != 0
        arrivals[:, x0:x1] |= different.any(axis=0)
        exposed[:, x0:x1] |= (different & (light[1:] >= lower) &
                               (light[1:] < upper)).any(axis=0)
        ticks = np.flatnonzero(different.any(axis=(1, 2)))
        if ticks.size:
            first = min(first, 1 + int(ticks[0]))
    assert not (exposed & ~arrivals).any() and not (changed & ~exposed).any()
    rows = np.flatnonzero(arrivals.any(axis=1)) + JOIN + lo - mid
    return dict(pair=[ORDER[a], ORDER[b]], rows_with_arrivals=rows.tolist(),
                first_arrival_tick=first if first < T else None,
                arrivals=int(arrivals.sum()), intermediate=int(exposed.sum()),
                changed_firing=int(changed.sum()))


def example(a, b, x, pulses, images):
    y = T - 1  # global row JOIN-2, with a retained source row above d=T
    versions = (a, b)
    sender = [int(pulses[v][7, y + 1, x]) for v in versions]
    return dict(x=x, y=JOIN-2, pair=[ORDER[v] for v in versions],
                sender_tick_7=[word(z) for z in sender],
                south_delivery_tick_8=[z & 1 for z in sender],
                south_byte_tick_8=[int(images[v][8, y + 1, x]) for v in versions],
                firing_tick_8=[word(pulses[v][8, y, x]) for v in versions])


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    assert D['kind'] == 'independent' and D['s'] == 1 and START > 0
    texture, plan = movies.detail_texture(H, D), movies.detail_plan(D)
    assert np.all(plan[0] == plan[0, 0])
    assert np.all(plan[..., 1] == 0) and np.all(plan[..., 2] == 1)
    images, pulses = [], []
    keep = slice(T - 1, 3*T + 1)
    for v in range(4):
        frames = render(texture, plan, v)
        images.append(frames[:, keep].copy())
        pulses.append(detail_reference(frames, s=D['s'], half=D['half'], mode=0)[0][:, keep].copy())
        del frames
    checks, examples = {}, []
    for key, a, upper, lower, x in (('exterior', 0, 1, 2, 10), ('minus_exterior', 3, 2, 1, 28)):
        top = compare(a, upper, pulses, images, False)
        bottom = compare(a, lower, pulses, images, True)
        totals = {k: top[k] + bottom[k] for k in ('arrivals', 'intermediate', 'changed_firing')}
        checks[key] = dict(above=top, below=bottom, totals=totals)
        examples.append(example(a, upper, x, pulses, images))

    # Read old evidence only after all four films and all comparisons.
    saved = json.loads(Path(movies.__file__).with_name('pixels.json').read_text())
    original, = (r for r in saved if r['tag'] == 'uhd-06')
    assert (original['h'], original['w'], original['result']['film']) == (H, W, D)
    wired = original['result']['readings'][0]
    for key, result in checks.items():
        assert wired[key] == [0] * 7
        assert result['totals']['changed_firing'] == wired[key][1]
        # Equal firing histories from blank states imply equal final pulses,
        # strengths and isolated responses. No replay of the later tests here.
    for result, send, bit, light, fire in zip(examples, (['S', 'NS'], ['NS', 'S']),
                                               ([0, 1], [1, 0]), (47, 77), ('NE', 'E')):
        assert result['sender_tick_7'] == send and result['south_delivery_tick_8'] == bit
        assert result['south_byte_tick_8'] == [light]*2 and result['firing_tick_8'] == [fire]*2
    print(json.dumps(dict(tag='uhd-06', film=D, connected=True, width=W, height=H,
                          replay_rows_inclusive=[START, JOIN + 2*T - 1],
                          compared_exterior_distances=[2, T], checks=checks, examples=examples,
                          saved_connected_exterior_zeros_confirmed=True), indent=2))


if __name__ == '__main__':
    main()
