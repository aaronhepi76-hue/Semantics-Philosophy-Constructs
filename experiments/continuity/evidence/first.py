"""Investigator. Only the carried quantities and current levels enter receive."""
from pathlib import Path
import itertools
from hashlib import sha256
import sys, json
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
if not __debug__:
    raise SystemExit('Run with assertions enabled.')


def digest(name):
    return sha256((HERE/name).read_bytes()).hexdigest()


plan = digest('Before-the-first-check.txt')
assert plan == '507cf7efe67cd7c4e1e5e2f2b7f312b0d6c752e9a7230c3ff97d0a0861da5f82'
assert digest('sense.py') == 'e3dc102ad23c10add13317c261960c5f9c79ce05c5dbff7b53885a595ebaa287'
from receiving import blank, carry, receive, step, add, EMPTY
from sense import PulseFile

FIRST = ((1,0,0,0),(1,0,0,2),(0,3,0,3),(0,2,2,0),(0,2,2,0))
SECOND = FIRST[:2]+((3,3,0,0),)+FIRST[3:]


def collect(course, rule=carry):
    assert 0 < len(course) <= 8
    m = blank(len(course[0]))
    log = []
    for levels in course:
        ready = rule(m, levels)
        view, after = receive(ready, levels)
        log.append(dict(input=levels, before=m, prior=ready,
                        registered=view, after=after))
        m = after
    return log


def local(previous, levels):
    return tuple(old if x else EMPTY for x,old in zip(levels,previous))


def whole(course):
    # A single earlier mean of every active contribution, offered everywhere.
    count = total = 0
    result = []
    for xs in course:
        prior = ((count,total),)*len(xs)
        view, _ = receive(prior,xs)
        result.append(dict(input=xs, count=count, total=total, registered=view))
        count += sum(x>0 for x in xs)
        total += sum(xs)
    return result


def earlier(course):
    old = PulseFile(len(course[0]))
    log = []
    for xs in course:
        k = len(old.rows)
        old.step(*(9 if x else 0 for x in xs))
        log.append(dict(levels=tuple(old.states), lengths=tuple(old.ages),
                        written=old.rows[k:], since=old.since))
    return log


def copied(row):
    levels = row['input']
    prior = row['prior']
    assert prior[1][1] == prior[2][1]
    altered = list(prior)
    for i in (1,2):
        altered[i] = prior[3-i][0], prior[i][1]
    changed = tuple(altered)
    restored = list(changed)
    for i in (1,2):
        restored[i] = prior[i][0], changed[i][1]
    result = {}
    for name,ready in [('original',prior),('exchange',changed),('restore',tuple(restored))]:
        view,after = receive(ready,levels)
        result[name]=dict(prior=ready,registered=view,after=after)
    assert result['original']==result['restore']
    return result


def renamed(course):
    # Change only our channel order consistently across the whole exposure.
    base = collect(course)
    for p in itertools.permutations(range(4)):
        def shuffled(xs):
            return tuple(xs[i] for i in p)
        case = collect(tuple(shuffled(r) for r in course))
        for old,new in zip(base,case):
            for key in old:
                assert shuffled(old[key])==new[key]
        yield p


def main():
    runs = {}
    for label,course in [('first',FIRST),('second',SECOND)]:
        intact = collect(course)
        local_only = collect(course,local)
        pooled = whole(course)
        earlier_file = earlier(course)
        swap = copied(intact[3])
        joint = collect(course[:4]+((2,0,0,2),))
        runs[label]=dict(intact=intact, without_release=local_only, one_mean=pooled,
                         pulse_file=earlier_file, edit=swap, both_move=joint[-1],
                         renamings=list(renamed(course)))
    a,b = runs.values()
    assert [r[1:3] for r in FIRST] == [r[1:3] for r in SECOND]
    assert list(map(sum,FIRST))==list(map(sum,SECOND))
    for x, other in ((a,b),(b,a)):
        assert x['intact'][2]['registered'].count('above')==2
        assert x['edit']['exchange']==other['edit']['original']
        assert x['both_move']['prior']==((7,14),EMPTY,EMPTY,(7,14))
        assert x['both_move']['registered']==('equal','quiet','quiet','equal')
        assert x['intact'][4]['before']==x['intact'][3]['after']
    assert a['both_move']['after']==b['both_move']['after']
    assert a['pulse_file'][3]['lengths'][1:3]==b['pulse_file'][3]['lengths'][1:3]==(2,1)
    for k in (3,4):
        assert a['without_release'][k]['registered']==b['without_release'][k]['registered']
        assert a['one_mean'][k]['registered']==b['one_mean'][k]['registered']
        assert a['intact'][k]['registered'][1:3]==('above','below')
        assert b['intact'][k]['registered'][1:3]==('below','above')
    print(json.dumps(dict(plan=plan, receiver=digest('receiving.py'),runs=runs),
                     indent=1,sort_keys=True))

if __name__=='__main__':
    main()
