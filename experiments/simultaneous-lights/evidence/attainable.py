"""Preparation checks and the obstruction at n=8. No long uniform schedule is expanded."""
from fractions import Fraction as F
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from grid_receipt import certify, _controls
from twelve import build


def check(n):
    ideal, t = build(n), build(n,True)
    def contrast(machine):
        q = lambda x,y: machine.strength(machine.initial,x,y)
        return q('V0','a')-q('V0','c')-q('g','a')+q('g','c')
    assert contrast(ideal) == -ideal.t
    if n == 8:
        assert (contrast(ideal)*t.grid).denominator == 19
    assert (contrast(t)*t.grid).denominator == 1
    rows = tuple(tuple(F(x,t.scale) for x in row) for row in t.initial.loads)
    certificate = certify(rows)
    assert certificate['grid_denominator'] == t.grid
    # Apply the indicated shift and check the ordinary field on actual contacts.
    shift = F(certificate['uniform_shift'])
    shifted = t.change(t.initial, [(x,y,shift) for i,x in enumerate(t.sites) for y in t.sites[:i]])
    schedule = t.prefix(7,14) + t.suffix(2)
    ordinary = t.sequence(t.initial,schedule)
    from_blank = t.sequence(shifted,schedule)
    for i,(x,y) in enumerate(zip(ordinary,from_blank)):
        assert x.pulses == y.pulses
        for site in schedule[i][1]:
            assert t.amount(ordinary[i-1] if i else t.initial,site) == t.amount(
                from_blank[i-1] if i else shifted,site)
    return dict(n=n, ideal_contrast=str(contrast(ideal)), reachable_contrast=str(contrast(t)),
                setup=certificate, baseline=t.base)


if __name__ == '__main__':
    print(json.dumps(dict(control=_controls(), preparations=[check(n) for n in range(7,14)]),
                     indent=2,sort_keys=True))
