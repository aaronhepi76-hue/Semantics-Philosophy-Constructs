"""Apply the old Circle. The examiner controls input and inspects operations.

Run python3 -ISB operands.py. No write, random input or external package.
The old receiver gets only the two triples passed to step(). The observer
saves only the named inputs and results of the specified toy operations.
"""
from copy import deepcopy
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / 'what-changed' / 'evidence'
for line in (HERE / 'inputs.sha256').read_text().splitlines():
    digest, name = line.split()
    assert sha256((OLD / name).read_bytes()).hexdigest() == digest, name
sys.path.insert(0, str(OLD))
from circle import Circle, extend, compare, add


def views(sites, amounts=None):
    values = [0] * 6
    assert len(set(sites)) == len(sites) and sites == ''.join(sorted(sites))
    if amounts is None:
        amounts = (2,) * len(sites)
    for site, amount in zip(sites, amounts, strict=True):
        assert 0 < amount <= 3
        values[int(site)] = amount
    return tuple(tuple(values[(i + offset) % 6] + values[(i + offset + 1) % 6]
                       for i in (0, 2, 4)) for offset in (0, -1))


def inspect_step(receiver, signals, target):
    """Observe compare and add returns inside extend. Repeat unobserved.

    The predecessor site is the current loop's first field (named _). It is
    visible to this examiner. Compare receives the payload without that site.
    """
    plain = deepcopy(receiver)
    before = receiver.effects
    calls = []

    def observe(frame, event, result):
        if event != 'return' or frame.f_code not in (compare.__code__, add.__code__):
            return
        caller = frame.f_back
        assert caller.f_code is extend.__code__
        payload = frame.f_locals['payload']
        here = frame.f_locals['here']
        if here[0] != target:
            return
        old = caller.f_locals['_']
        assert (old, *payload) in caller.f_locals['choice']
        assert any((old, *payload) in group for group in before)
        if frame.f_code is compare.__code__:
            assert not calls or 'updated' in calls[-1]
            calls.append(dict(source=record(old, *payload), current=here, answer=result))
        else:
            assert calls[-1]['current'] == here and calls[-1]['source'] == record(old, *payload)
            calls[-1]['updated'] = record(target, *result)

    previous = sys.getprofile()
    try:
        sys.setprofile(observe)
        result = receiver.step(signals)
    finally:
        sys.setprofile(previous)
    assert plain.step(signals) == result and plain.state() == receiver.state()
    assert bool(calls) and all('updated' in c for c in calls)
    distinct = sorted({tuple(r[1:]) for report in result[1] for r in report if r[0] == target})
    assert distinct == sorted({c['answer'] for c in calls})
    return dict(target=target, views=signals, uses=calls, distinct=distinct, joint=result[1])


def record(site, n, total, visits):
    return dict(site=site, count=n, total=total,
                visits=[i for i in range(6) if (1 << i) & visits])


def single(step):
    only, = step['uses']
    return only


def signs(step):
    return sorted({x[1] for x in step['distinct']})


def prefix(frames, first, exclusive=True):
    w = Circle(exclusive=exclusive)
    for i, sites in enumerate(frames):
        data = w.step(views(sites, first if i == 0 else None))
        assert data is not None and not w.stopped
    return w


def run_copy(w, last='014', target=0):
    return inspect_step(deepcopy(w), views(last), target)


def swap_totals(w):
    fork = deepcopy(w)
    t = {i: total for i, n, total, mask in w.effects[0]}
    fork.effects = (tuple((i, n, t[{0: 5, 5: 0}.get(i, i)], mask)
                          for i, n, total, mask in fork.effects[0]),)
    return fork


def replace_remote(w, opposite):
    fork = deepcopy(w)
    other, = (x for x in opposite.effects[0] if x[0] not in (0, 5))
    fork.effects = (tuple(other if x[0] not in (0, 5) else x for x in w.effects[0]),)
    return fork


def histories():
    middle = ('035', '025')
    arms = [prefix(('034', m), (1, 2, 3)) for m in middle]
    pure = [prefix(('025', '034', m), (1, 2, 3)) for m in middle]
    assert Circle().step(views('024', (1, 2, 3))) is None
    assert pure[0].effects[0][1][1:] == pure[1].effects[0][1][1:] == (3, 6, 12)
    assert arms[0].effects[0][1][1:] != arms[1].effects[0][1][1:]
    report = {}
    for a, m in enumerate(middle):
        w, other = arms[a], arms[1 - a]
        expected = ('below', 'above')[a]
        selected = (5, 0)[a]
        assert [x for x in w.effects[0] if x[0] in (0, 5)] == [
            (0, 2, 3, 1), (5, 2, 5, 48)]
        ordinary = run_copy(w)
        assert single(ordinary)['source']['site'] == selected
        assert signs(ordinary) == [expected]
        forward = deepcopy(w)
        assert inspect_step(forward, views('014'), 0) == ordinary
        later = inspect_step(forward, views('245'), 5)
        assert single(later)['source'] == single(ordinary)['updated']
        assert signs(later) == [expected]
        switched = swap_totals(w)
        assert switched.state() == prefix(('034', m), (3, 2, 1)).state()
        swap = run_copy(switched)
        assert signs(swap) == [('above', 'below')[a]]
        assert single(swap)['source']['site'] == selected
        restored = swap_totals(switched)
        assert restored.state() == w.state() and run_copy(restored) == ordinary

        for variants in (arms, pure):
            alt = replace_remote(variants[a], variants[1 - a])
            assert alt.state() == variants[1 - a].state()
            assert run_copy(alt) == run_copy(variants[1 - a])
            back = replace_remote(alt, variants[a])
            assert back.state() == variants[a].state() and run_copy(back) == run_copy(variants[a])
        isolated = run_copy(pure[a])
        assert single(isolated)['source']['total'] == (7, 5)[a]
        assert signs(isolated) == [expected]
        last_only = deepcopy(w)
        last_only.exclusive = False
        reuse_end = run_copy(last_only)
        last_only.exclusive = True
        assert run_copy(last_only) == ordinary
        reuse_all = run_copy(prefix(('034', m), (1, 2, 3), False))
        for trial, length in ((reuse_end, 2), (reuse_all, 3)):
            assert signs(trial) == ['above', 'below']
            assert len({(x['source']['site'], x['source']['total'],
                         tuple(x['source']['visits'])) for x in trial['uses']}) == length
        variations = []
        for x, y in product((1, 2, 3), repeat=2):
            trial = run_copy(prefix(('034', m), (x, 2, y)))
            read = single(trial)
            value = (y, x)[a]
            assert read['source']['total'] == value + 2
            assert read['source']['site'] == selected
            assert read['answer'][1] == {1:'above', 2:'equal', 3:'below'}[value]
            variations.append(dict(opening=[x, 2, y], source=selected,
                                   total=read['source']['total'], answer=read['answer']))
        report[m] = dict(opening=views('034', (1, 2, 3)), middle=views(m),
                         before=[record(*p) for p in w.effects[0]], at_014=ordinary,
                         at_245=later, with_totals_swapped=swap, totals_restored=True,
                         with_remote_record_replaced=run_copy(replace_remote(w, other)),
                         longer_prefix=[record(*p) for p in pure[a].effects[0]],
                         after_longer_prefix=isolated,
                         remote_replacement_and_restoration_match_natural_states=True,
                         reuse_final=reuse_end, reuse_throughout=reuse_all,
                         restored_exclusion=True, variations=variations)
    alternatives = {}
    for finish in ('014', '013', '012'):
        read = run_copy(arms[1], finish)
        assert single(read)['source']['site'] == (0 if finish == '014' else 5)
        assert read['views'][0][0] == 4 and read['views'][1][0] == 2
        alternatives[finish] = read
    assert alternatives['013']['views'][1] == alternatives['014']['views'][1]
    return dict(incoming=report, same_prefix_034_025=alternatives)


BLOCKS = {'R': ('02', '15', '25'), 'E': ('03', '14', '25')}


def early(word, opening):
    route = ['25']
    for letter in word:
        route.extend(BLOCKS[letter])
    return prefix(route[:-1], opening)


def blocks():
    assert all(views(r)[0] == views(e)[0] for r,e in zip(*BLOCKS.values()))
    assert sum(views(r)[1] != views(e)[1] for r,e in zip(*BLOCKS.values())) == 2
    mixed = {}
    for x,y in (('02', '14'), ('03','15')):
        w = prefix(('25', x), (1, 3))
        result = w.step(views(y))
        assert w.stopped and result[1] == ()
        mixed[x + '-' + y] = dict(recovered=result[0], no_assignments=True)
    records = []
    for r in range(1, 6):
        for word in map(''.join, product('RE', repeat=r)):
            w = early(word, (1, 3))
            step = single(run_copy(w, '25', 2))
            expected = word.count('E') % 2
            assert step['source']['count'] == 3*r
            assert step['source']['total'] == 6*r - 1 + 2*expected
            assert step['answer'][1] == ('above','below')[expected]
            records.append(dict(blocks=word, operand=step['source'], answer=step['answer']))
    controls = []
    for word, (u,v,finish) in BLOCKS.items():
        for amounts in ((2, 2), (1, 3), (3, 1)):
            w = prefix(('25', u), (1, 3))
            penultimate = w.step(views(v, amounts))
            last = single(run_copy(w, finish, 2))
            controls.append(dict(block=word, amounts=amounts, prior=penultimate[1], final=last))
        equal, = (c for c in controls[-3:] if c['final']['answer'][1] == 'equal')
        assert equal['prior'] == controls[-3]['prior']
        assert sum(c['final']['answer'][1] == 'equal' for c in controls[-3:]) == 1
    same = {}
    for word in ('REE', 'EEE'):
        even = early(word, (2, 2))
        changed = early(word, (1, 2))
        # Post-result check on the same two histories. The last report
        # emitted before the identical states is not part of those states.
        route = ['25'] + [sites for letter in word for sites in BLOCKS[letter]]
        prior_copy = prefix(route[:-2], (2, 2))
        previous_report = prior_copy.step(views(route[-2]))
        assert prior_copy.state() == even.state()
        assert previous_report[1][0][1][-1] == ('new' if word == 'REE' else 'again')
        assert even.state() == (False, (((1,9,18,63), (4,9,18,63)),))
        after = single(run_copy(changed, '25', 2))
        assert after['source']['total'] == (17 if word == 'REE' else 18)
        same[word] = dict(previous_report=previous_report, before=even.state(),
                          final=run_copy(even, '25', 2),
                          changed_before=changed.state(), changed_final=after)
    assert same['REE']['final'] == same['EEE']['final']
    return dict(blocks=BLOCKS, mixed=mixed, trials=records, different_strengths=controls,
                equal_whole_states=same)


def ambiguity():
    open_case = run_copy(prefix(('12', '12'), (1, 3)), '12', 1)
    forced = run_copy(prefix(('12', '03'), (1, 3)), '12', 1)
    assert views('12')[0] == views('03')[0]
    assert signs(open_case) == ['above', 'below'] and signs(forced) == ['above']
    two = run_copy(prefix(('12',), (1, 3)), '12', 1)
    assert {tuple(x[2] for x in row) for row in two['joint']} == {
        ('above','below'),('below','above')}
    repeated = run_copy(prefix(('014',), (1, 3, 2)), '014', 4)
    assert len(repeated['uses']) == 2 and repeated['uses'][0] == repeated['uses'][1]
    return dict(through_12=open_case, through_03=forced, back_to_12=two, back_to_014=repeated)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Leave checks enabled.')
    print(json.dumps(dict(three=histories(), two=blocks(), contrast=ambiguity()),
                     indent=1, sort_keys=True))
