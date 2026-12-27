"""Follow-up checks of the display counts and uncertain exposures.
Standard Python 3.10+, no external inputs. Run after count.py.
"""
from pathlib import Path
from itertools import product,permutations
from math import comb
import json
if not __debug__:
    raise SystemExit('Use Python with checks enabled.')
saved=json.loads((Path(__file__).resolve().parent/'results.json').read_text())
for m in (3,4):
    h=2**(m-1)
    q=2**m
    def total(n):
        return comb(n+q-1,q-1) if n>=0 else 0
    def distinct(n):
        return total(n)-total(n-h)
    for ntext,row in saved['binary_3' if m==3 else 'binary_4_all_triples'].items():
        n=int(ntext)
        if m==3:
            row=row['pairs']
            assert row['ambiguous_reports']==distinct(n-h)
        assert row['scenes']==total(n)
        assert row['different_reports']==distinct(n)
print('Display counts agree with the independent formula for every saved size.')


def possible(x,y):
    return all(a==b or '?' in (a,b) for a,b in zip(x,y,strict=True))


def options(left,right):
    return [p for p in permutations(range(len(left))) if all(
            possible(x,right[j]) for x,j in zip(left,p,strict=True))]


a,b=('10','11','01'),('1?','11','?1')
assert options(a,b)==[(0,1,2)]
assert len(options(('1?','11','?1'),b))==6
for pair in product('01?',repeat=2):
    assert possible(*pair)==any(all(t in (value,'?') for t in pair) for value in '01')
print('The partial histories give one matching and then six as claimed.')
