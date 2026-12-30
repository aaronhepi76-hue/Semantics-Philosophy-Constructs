"""The earlier two uses and a simultaneous release on four local lines.

Every film has the same 3 by 8 camera and k=2. Points are (row, column).
Only the middle row lights. Column 4 at the second exposure is read last.
The device gets the earlier two-use preparation and one more early port.
The examiner supplies a destination switch per source and values at both
sources even when a switch is open. None is an open switch or silent line.

Compare all three uses with literal sets of paths. An unintended release,
a change on an untouched branch, or an effect of the rival's display would
refute the wiring claim. The local controls do not fix the whole film's
list of individual routes. See the cheaper accounts below.
"""
from dataclasses import dataclass, replace
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from receiver import Port, prepare
from uses import ONE, TWO, Uses, Recalculate, canonical, connect, flat, paths, row
from direct import _films, examine


SITES = (ONE, TWO)
LINES = tuple(product(SITES, repeat=2))


def release(first, second, control, targets, values):
    """One common permission for all requested lines. Retain separate
    outputs even for two simultaneous contributions at the same place.
    """
    steps = set()
    for port, target in zip((first, second), targets):
        if target is not None:
            step = (target[0] - port.site[0], target[1] - port.site[1])
            if step not in port.options:
                return False, (None,) * 4
            steps.add(step)
    opened = any(steps <= pair for pair in control)
    return opened, tuple(values[p] if opened and targets[i] == q else None
                         for i, p in enumerate(SITES) for q in SITES)


@dataclass(frozen=True)
class Prepared:
    old: Uses
    second: Port
    gate_cable: frozenset | None = None

    def act(self, values, fresh, targets):
        old = self.old.act(values, fresh)
        shared = self.old.control if self.gate_cable is None else self.gate_cable
        gate = release(self.old.source, self.second, shared, targets, values)
        return old, gate

    def exchange(self, control):
        return replace(self, old=replace(self.old, control=control))


def recalculate(rival, values, fresh, targets):
    """The rival keeps photographs and a display. Recompute separately
    for each of the two earlier uses and again for the joint operation.
    """
    old = rival.act(values, fresh)
    bank = prepare(*rival.photos)
    gate = release(bank.port(False, ONE), bank.port(False, TWO), bank.live,
                   targets, values)
    return old, gate


def physical(worlds, values, fresh, targets):
    """Examiner only. Look for a single actual history with all the paths."""
    may = frozenset.union(*worlds)
    sent = {b: values[a] for a, b in may if a == ONE}
    compared = {a: (1 if fresh > values[a] else -1 if fresh < values[a] else 0)
                for a, b in may if b == TWO}
    need = {(p, q) for p, q in zip(SITES, targets) if q is not None}
    allowed = any(need <= history for history in worlds)
    lines = tuple(values[a] if allowed and (a, b) in need else None
                  for a, b in LINES)
    return (sent, compared), (allowed, lines)


def two_bits(odd, selector):
    """A four-entry lookup just for these local examples."""
    left, rest, right = (0, -1), (0, 0), (0, 1)
    across = frozenset((left, right))
    fixed = left if selector else right
    if odd:
        return frozenset((across, frozenset((fixed, rest))))
    return frozenset((frozenset((left, rest)) if selector else across,))


def from_singles(singles):
    """A rival given *all* visible-source lists. Any source with one
    possible step forces it. Each other step must fit with it at k=2.
    All movements in these films occur on visible-source paths.
    """
    forced, = next(options for options in singles if len(options) == 1)
    return frozenset(frozenset((forced, v))
                     for v in frozenset.union(*singles) if v != forced)


def alternatives(device, photos, bank):
    _, _, early, late, _ = photos
    union = frozenset.union(*device.old.control)
    odd, bright, six = len(early) % 2, (1, 4) in late, (1, 6) in early
    # Every example forces the only step from either old 6 or old 4.
    # At k=2, each other possible velocity must work with that step.
    forced = (0, -1) if six else (0, 1)
    pairs = frozenset(frozenset((forced, v)) for v in union if v != forced)
    assert pairs == device.old.control
    singles = tuple(p.options & union for p in bank.ports if not p.late)
    recovered = from_singles(singles)
    assert recovered == device.old.control
    return {
        'individual': device.exchange(frozenset((union,))),
        'parity_late4': device.exchange(two_bits(odd, bright)),
        'parity_switched': device.exchange(two_bits(odd, six if odd else bright)),
        'union_and_forced': device.exchange(pairs),
        'all_visible_singles': device.exchange(recovered),
    }


def switches(base, donor, rival):
    here, there = base.old.control, donor.old.control
    exchanged = base.exchange(there)
    gate_only = replace(base, gate_cable=there)
    ordinary_only = replace(exchanged, gate_cable=here)
    restored = exchanged.exchange(here)
    display = replace(rival, display=there)
    reset = replace(display, display=here)
    assert restored == base and reset == rival
    return exchanged, gate_only, ordinary_only, restored, display, reset


def columns(edges):
    return sorted((a[1], b[1]) for a, b in edges)


def run():
    four = (1, 4)
    pictures = dict(A=(row(1, 2, 4, 6), row(1, 2, 5)),
                    B=(row(1, 2, 4, 6), row(1, 2, 4, 5)),
                    C=(row(1, 2, 4, 5, 6), row(1, 2, 4, 5)),
                    D=(row(1, 2, 4), row(1, 2, 5)),
                    E=(row(1, 2, 6), row(1, 2, 5)))
    assert pictures['D'][1] == pictures['E'][1]
    assert len(pictures['D'][0]) == len(pictures['E'][0])
    devices, rivals, cheap, worlds, report = {}, {}, {}, {}, {}
    ports = set()
    for name, (early, late) in pictures.items():
        photos = (3, 8, early, late, 2)
        pre = prepare(3, 8, early, late - {four}, 2, four)
        if name in 'AB':
            assert pre == canonical()
        bank = pre.read(four in late)
        device = Prepared(connect(bank), bank.port(False, TWO))
        assert connect(prepare(*photos)) == device.old
        ports.add((device.old.source, device.old.destination, device.second,
                   bank.port(True, ONE)))
        devices[name] = device
        rivals[name] = Recalculate(photos, bank.live)
        cheap[name] = alternatives(device, photos, bank)

        films = worlds[name] = tuple(_films(*photos, frozenset(), frozenset()))
        may, must = frozenset.union(*films), frozenset.intersection(*films)
        assert paths(bank) == examine(*photos) == (may, must)
        assert all(a[0] == b[0] == 1 for a, b in may)
        directions = {frozenset((0, b[1] - a[1]) for a, b in f) for f in films}
        assert directions == bank.live
        if name in 'CDE':
            assert set(LINES) <= may and must.isdisjoint(LINES)
            assert frozenset.union(*directions) == {(0, i) for i in (-1, 0, 1)}
            assert must == {((1, 4 if name == 'D' else 6), (1, 5))}
        report[name] = dict(early=sorted(p[1] for p in early),
                            late=sorted(p[1] for p in late), histories=len(films),
                            possible=columns(may), compulsory=columns(must),
                            control=sorted(sorted(v[1] for v in c) for c in bank.live),
                            allowed=[], examples={})
    assert len(ports) == 1

    # All preparations, cable exchanges, display copies and restorations
    # exist before the examiner selects any line or supplies any values.
    pairs = {(a, b): switches(devices[a], devices[b], rivals[a])
             for a in devices for b in devices if a != b}
    changes = {a + b: [0, 0] for a, b in pairs}
    misses = {key: [] for key in cheap['A']}
    trials = exchanges = 0
    for x, y, fresh in product(range(4), repeat=3):
        values = {ONE: x, TWO: y}
        for targets in product((None, ONE, TWO), repeat=2):
            args = values, fresh, targets
            code = ''.join('-' if q is None else str(q[1]) for q in targets)
            actual = {}
            for name, device in devices.items():
                result = actual[name] = device.act(*args)
                assert result == physical(worlds[name], *args)
                assert result == recalculate(rivals[name], *args)
                old, (allowed, lines) = result
                if (x, y, fresh) == (0, 0, 0) and allowed:
                    report[name]['allowed'].append(code)
                if (x, y, fresh) in ((0, 3, 0), (3, 0, 0)) and code in ('22', '21', '11'):
                    example = report[name]['examples'].setdefault(
                        f'{x}_{y}_{fresh}', dict(old=flat(old), lines={}))
                    example['lines'][code] = lines
                for key, model in cheap[name].items():
                    prediction = model.act(*args)
                    assert prediction[0] == old
                    if prediction[1] != result[1]:
                        misses[key].append(name + code)
                trials += 1
            for i in (0, 1):
                assert len({tuple(sorted(actual[n][0][i].items())) for n in 'ABC'}) == 3
            assert actual['C'][0] == actual['D'][0] == actual['E'][0]
            assert actual['C'] == actual['E']
            for (a, b), copies in pairs.items():
                exchanged, gate_only, ordinary_only, restored, display, reset = copies
                before, donor = actual[a], actual[b]
                altered = exchanged.act(*args)
                assert altered == donor
                assert gate_only.act(*args) == (before[0], donor[1])
                assert ordinary_only.act(*args) == (donor[0], before[1])
                assert restored.act(*args) == before
                assert recalculate(display, *args) == recalculate(reset, *args) == before
                for i in (0, 1):
                    changes[a + b][i] += int(altered[i] != before[i])
                exchanges += 1

    assert trials == 5 * 9 * 64 and exchanges == 20 * 9 * 64
    assert len({tuple(r['allowed']) for r in report.values()}) == 4
    assert report['C']['allowed'] == report['E']['allowed']
    assert set(report['C']['allowed']) - set(report['D']['allowed']) == {'11'}
    assert set(report['D']['allowed']) - set(report['C']['allowed']) == {'22'}
    assert all('21' in report[n]['allowed'] for n in 'CDE')
    assert sorted(misses['individual']) == sorted(['C22', 'D11', 'E22'] * 64)
    assert sorted(misses['parity_late4']) == sorted(['E11', 'E22'] * 64)
    assert not misses['parity_switched'] and not misses['union_and_forced']
    assert not misses['all_visible_singles']
    return dict(films=report, line_order=columns(LINES), ordinary_trials=trials,
                ordered_exchange_trials=exchanges,
                changed_old_and_gate=changes,
                cheaper_gate_misses={k: sorted(set(v)) for k, v in misses.items()})


if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True, separators=(',', ':')))
