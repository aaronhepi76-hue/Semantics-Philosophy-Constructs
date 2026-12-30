"""The one late sample, two distinct reads and a recalculating rival.

The old controller and local ports are formed before a payload appears.
The examiner changes either the shared controller or one connection to
it after the sample, then restores it. Compare actual output branches,
rather than treating a printed list as an active cause. See the protocol
at 021ef9e and the qualification of necessary routes at 54be713.
"""
from dataclasses import dataclass, replace
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from receiver import prepare, send, compare, move
from direct import examine


def row(*cols):
    return frozenset((1, c) for c in cols)


ONE, TWO, THREE = (1, 1), (1, 2), (1, 3)


def paths(bank):
    """Examiner. In each live set take all candidates. A path is compulsory
    there exactly when some bright requirement has no other witness.
    Finally require it for all live sets. No joint decision from marginals.
    """
    if not bank.live:
        return None
    possible, forced = set(), None
    for case in bank.live:
        need = set()
        for port in bank.ports:
            ways = port.options & case
            assert ways
            possible.update(port.connection(v) for v in ways)
            if len(ways) == 1:
                need.add(port.connection(next(iter(ways))))
        if bank.pending:
            possible.update(bank.pending.connection(v)
                            for v in bank.pending.options & case)
        forced = need if forced is None else forced & need
    return frozenset(possible), frozenset(forced)


@dataclass(frozen=True)
class Uses:
    """The prepared device keeps two local ports and one common control.
    Neither operation sees the pictures or the list of observations.
    """
    source: object
    destination: object
    control: frozenset

    def act(self, values, fresh, *, cable_out=None, cable_in=None):
        a = self.control if cable_out is None else cable_out
        b = self.control if cable_in is None else cable_in
        return (send(self.source, a, values[self.source.site]),
                compare(self.destination, b, values, fresh))


def connect(bank, early_site=ONE, late_site=TWO):
    if bank.pending or not bank.live:
        raise ValueError('missing reading or conflict')
    return Uses(bank.port(False, early_site), bank.port(True, late_site), bank.live)


@dataclass(frozen=True)
class Recalculate:
    """Rival. A display carries the same control value as in Uses, but
    each branch recomputes what it needs when the payload is presented.
    """
    photos: tuple
    display: frozenset

    def act(self, values, fresh):
        a = prepare(*self.photos)
        x = send(a.port(False, ONE), a.live, values[ONE])
        b = prepare(*self.photos)
        y = compare(b.port(True, TWO), b.live, values, fresh)
        return x, y


def canonical():
    return prepare(3, 8, row(1, 2, 4, 6), row(1, 2, 5), 2, (1, 4))


def flat(xy):
    return [[[p[1], v] for p, v in sorted(branch.items())] for branch in xy]


def exchange():
    base = canonical()
    states = (base.read(False), base.read(True))
    circuits = [connect(s) for s in states]
    assert circuits[0].control != circuits[1].control
    assert circuits[0].source == circuits[1].source == base.port(False, ONE)
    assert circuits[0].destination == circuits[1].destination == base.port(True, TWO)
    rivals = []
    for on, device in enumerate(circuits):
        new = row(1, 2, 5) | (row(4) if on else set())
        rivals.append(Recalculate((3, 8, row(1, 2, 4, 6), new, 2), device.control))
    # Form the altered immutable copies before introducing any payloads.
    swaps = [replace(circuits[i], control=circuits[1-i].control) for i in range(2)]
    displays = [replace(rivals[i], display=circuits[1-i].control) for i in range(2)]
    examples = {}
    tests = 0
    for a, b, fresh in product(range(4), repeat=3):
        vals = {ONE: a, TWO: b}
        for index, source in enumerate(circuits):
            other = circuits[1-index]
            control = source.control
            expected = source.act(vals, fresh)
            contrast = other.act(vals, fresh)
            assert rivals[index].act(vals, fresh) == expected
            visit = swaps[index]
            altered = visit.act(vals, fresh)
            assert altered == contrast
            out_only = source.act(vals, fresh, cable_out=other.control)
            in_only = source.act(vals, fresh, cable_in=other.control)
            assert out_only == (contrast[0], expected[1])
            assert in_only == (expected[0], contrast[1])
            restored = replace(visit, control=control)
            assert restored.act(vals, fresh) == expected
            display = displays[index]
            assert display.act(vals, fresh) == expected
            v = (a, b)[index]
            result = ({(TWO, ONE)[index]: a},
                      {(ONE, TWO)[index]: int(fresh > v)-int(fresh < v)})
            assert expected == result
            tests += 1
            if (a, b) in ((1, 3), (3, 1), (2, 2)) and fresh == 2:
                examples[f"{'AB'[index]}_old_{a}_{b}_new_{fresh}"] = dict(
                    ordinary=flat(expected), shared_changed=flat(altered),
                    out_changed=flat(out_only), in_changed=flat(in_only),
                    restored=flat(restored.act(vals, fresh)),
                    rival_display_changed=flat(display.act(vals, fresh)))
    return dict(examples=examples, payload_cases=tests,
                preparations=[sorted(sorted(c) for c in s.live)
                              for s in (base, *states)])


def shifted(w=8, old3=False, new0=False, added=False):
    first, next_ = row(1, 2, 4, 6), row(1, 2, 5)
    if old3:
        first |= row(3)
    if new0:
        next_ |= row(0)
    if added:
        first |= row(5, 9)
        next_ |= row(10)
    missing = (1, 4)
    pre = prepare(3, w, first, next_, 2, missing)
    assert paths(pre) == examine(3, w, first, next_, 2, unknown_new={missing})
    for on in (False, True):
        final = next_ | ({missing} if on else set())
        bank = pre.read(on)
        assert paths(bank) == examine(3, w, first, final, 2)
        assert paths(bank) == paths(prepare(3, w, first, final, 2))
    return pre


def controls():
    signals = {ONE: 1, TWO: 3, THREE: 4}
    cases = {}
    for old3, new0 in product((False, True), repeat=2):
        state = shifted(old3=old3, new0=new0).read(False)
        channels = connect(state)
        # Keep the value at 3 present even when that earlier site is dark.
        output = channels.act(signals, 2)
        out, comp = output
        assert out == ({(1, 0): 1, TWO: 1} if new0 else {TWO: 1})
        assert comp == ({ONE: 1, THREE: -1} if old3 else {ONE: 1})
        possible, needed = paths(state)
        assert set(out) == {b for a, b in possible if a == ONE}
        assert set(comp) == {a for a, b in possible if b == TWO}
        assert ((ONE, TWO) in needed) == (not (old3 and new0))
        assert ((THREE, TWO) in needed) == old3
        assert (ONE, (1, 0)) not in needed
        key = f"old3_{int(old3)}_new0_{int(new0)}"
        cases[key] = dict(outputs=flat(output),
                          required_out=sorted(b[1] for a, b in needed if a == ONE),
                          required_in=sorted(a[1] for a, b in needed if b == TWO))
    b = shifted(12)
    variant = shifted(12, added=True)
    assert not variant.read(False).live
    for conflict in (variant, variant.read(False)):
        try:
            connect(conflict)
        except ValueError:
            pass
        else:
            raise AssertionError('incomplete or conflicting input released')
    pad = [connect(s.read(True)).act(signals, 2) for s in (b, variant)]
    assert [set(o[0]) for o in pad] == [{ONE}, {TWO}]
    assert [set(o[1]) for o in pad] == [{TWO}, {ONE}]
    return dict(four=cases, both_new4_bright=[flat(o) for o in pad])


def small():
    # All possible measurements and both outcomes of one late site.
    # The 2x2 frame tests every velocity under exterior alternatives.
    trials, conflicts = 0, 0
    h, w = 2, 2
    cells = list(product(range(h), range(w)))
    pending = (0, 1)
    for bits in product([0, 1], repeat=7):
        old = {p for p, b in zip(cells, bits) if b}
        new = {p for p, b in zip([p for p in cells if p != pending], bits[4:]) if b}
        for k in (1, 2, 5, 9):
            pre = prepare(h, w, old, new, k, pending)
            assert paths(pre) == examine(h, w, old, new, k, unknown_new={pending})
            for on in (False, True):
                bank = pre.read(on)
                final = new | ({pending} if on else set())
                assert paths(bank) == examine(h, w, old, final, k)
                trials += 1
                conflicts += int(not bank.live)
    return dict(full=trials, partial=trials//2, conflicts=conflicts)


if __name__ == "__main__":
    print(json.dumps(dict(exchanges=exchange(), controls=controls(), small=small()),
                     sort_keys=True))
