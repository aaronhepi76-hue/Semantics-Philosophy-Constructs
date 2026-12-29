"""Worked instances. The examiner alone indexes contacts and follows shells."""
import json
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from physical import histories, futures
from receiver import Receiver, Reading, compare


def drains(amounts):
    return tuple((v, v - 1) for v in amounts)


def partitions(word, k):
    return [h for h in histories(word) if len(set(h)) <= k]


def immediate(h):
    return {(i + 1, j + 1) for j, b in enumerate(h)
            for i in range(j) if h[i] == b and b not in h[i + 1:j]}


def required(word, k):
    return set.intersection(*(immediate(h) for h in partitions(word, k)))


def describe_uses(uses, names):
    return sorted([[names[u.earlier], names[u.later], u.left, u.right, u.direction]
                   for u in uses], key=lambda row: row[1])


def pending(device, names):
    return sorted([[x, names[l.earlier], names[l.later]]
                   for x, group in device.waiting.items() for l in group])


def ordinary(word, grades, k):
    assert len(word) == len(grades)
    device = Receiver(k)
    names, steps, done = {}, [], set()
    for j, ((x, y), grade) in enumerate(zip(word, grades), 1):
        reading, uses = device.accept(x, y, grade)
        assert not device.conflict
        names[reading] = j
        rows = describe_uses(uses, names)
        now = required(word[:j], k)
        assert done <= now
        assert rows == sorted([[a, b, grades[a-1], grades[b-1],
                                (grades[b-1] > grades[a-1]) - (grades[b-1] < grades[a-1])]
                               for a, b in now - done], key=lambda row: row[1])
        done = now
        steps.append(dict(input=[x, y, grade], starters=device.starters,
                          waiting=pending(device, names), uses=rows))
    return steps


def three_histories():
    examples = {
        'earlier_1': (3, 6, 5, 2, 3, 2, 7),
        'earlier_3': (3, 2, 3, 2, 6, 5, 7),
        'neither_forced': (3, 3, 6, 2, 5, 2, 7),
    }
    grades = (1, 3, 3, 2, 3, 3, 1)
    matched = Counter(zip(examples['earlier_1'], grades))
    expected = {
        'earlier_1': [[1, 4, 1, 2, 1]],
        'earlier_3': [[3, 4, 3, 2, -1]],
        'neither_forced': [],
    }
    outcomes = {}
    for name, amounts in examples.items():
        assert Counter(zip(amounts, grades)) == matched
        steps = ordinary(drains(amounts), grades, 4)
        assert all(not s['uses'] for s in steps[:-1])
        final = steps[-1]['uses']
        assert [r for r in final if r[1] == 4] == expected[name]
        assert [amounts.index(6)+1, amounts.index(5)+1, 3, 3, 0] in final
        possible = partitions(drains(amounts), 4)
        for h in possible:
            bodies = set(h)
            assert sorted(amounts[h.index(i)] for i in bodies) == [3, 3, 6, 7]
            assert sorted(amounts[len(h)-1-h[::-1].index(i)]-1 for i in bodies) == [1, 1, 4, 6]
        outcomes[name] = dict(steps=steps, possible_bearers=possible)
    old = examples['earlier_1']
    change = old[:-1] + (2,)
    revised = ordinary(drains(change), grades, 4)
    assert revised[:-1] == outcomes['earlier_1']['steps'][:-1]
    assert revised[-1]['starters'] == 4 and revised[-1]['uses'] == [[2, 3, 3, 3, 0]]
    assert ordinary(drains(old), grades, 4) == outcomes['earlier_1']['steps']
    flat = ordinary(drains(examples['neither_forced']), (2,) * 7, 4)
    assert flat[-1]['uses'] == [[3, 5, 2, 2, 0]]
    outcomes['last_2'] = revised[-1]
    outcomes['all_grades_equal'] = flat[-1]
    fault = Receiver(2)
    fault_result = []
    for v in (3, 3, 3, 2):
        sample, uses = fault.accept(v, v - 1, 1)
        assert not uses
        fault_result.append([v, sample is not None, fault.conflict])
    assert fault_result == [[3, True, False], [3, True, False],
                            [3, False, True], [2, False, True]]
    outcomes['conflict_amount_received_conflict'] = fault_result
    return outcomes


AMOUNTS = (5, 4, 3, 7, 6, 8)
GRADES = (2, 1, 2, 1, 3, 2)
ORDINARY = [[1, 2, 2, 1, -1], [2, 3, 1, 2, 1], [4, 5, 1, 3, 1]]
STRONGER = [[1, 2, 2, 3, 1], [2, 3, 3, 2, -1], [4, 5, 1, 3, 1]]


def intervene(edit, copies=False):
    device = Receiver(3, copies=copies)
    names = {}
    records = [None]
    for j, (amount, grade) in enumerate(zip(AMOUNTS[:-1], GRADES[:-1]), 1):
        reading, uses = device.accept(amount, amount - 1, grade)
        assert not uses
        names[reading] = j
        records.append(reading)
    assert device.starters == 2 and set(device.waiting) == {4, 3, 6}
    a, b, c = [device.waiting[x][0] for x in (4, 3, 6)]
    endpoints = [a.earlier, a.later, b.earlier, b.later, c.earlier, c.later]
    if copies:
        assert not set(names).intersection(endpoints) and len(set(endpoints)) == 6
        for obj, index in zip(endpoints, (1, 2, 2, 3, 4, 5)):
            names[obj] = index  # origin of the copy for display
    else:
        assert a.later is b.earlier is records[2]
        assert endpoints == [records[i] for i in (1, 2, 2, 3, 4, 5)]
    before = pending(device, names)
    live = (device.starters, dict(device.count), dict(device.donor))
    if edit in ('grade', 'grade_restored'):
        a.later.grade = 3
        if edit == 'grade_restored':
            a.later.grade = 1
    if edit in ('remove', 'remove_restored'):
        device.waiting[3].remove(b)
        if edit == 'remove_restored':
            device.waiting[3].append(b)
    if edit in ('reconnect', 'reconnect_restored'):
        b.earlier = records[1]
        if edit == 'reconnect_restored':
            b.earlier = records[2]
    assert (device.starters, dict(device.count), dict(device.donor)) == live
    if edit != 'grade' or copies:
        assert tuple(r.grade for r in records[1:]) == GRADES[:-1]
    after = pending(device, names)
    wiring = [(l.earlier, l.later) for group in device.waiting.values() for l in group]
    _, operations = device.accept(8, 7, GRADES[-1])
    assert [(u.earlier, u.later) for u in operations] == wiring
    rows = describe_uses(operations, names)
    if edit == 'grade' and copies:
        assert rows == STRONGER[:1] + ORDINARY[1:]
    elif edit == 'grade':
        assert rows == STRONGER
    elif edit == 'remove':
        assert rows == ORDINARY[::2]
    elif edit == 'reconnect':
        assert rows == [ORDINARY[0], [1, 3, 2, 2, 0], ORDINARY[-1]]
    else:
        assert rows == ORDINARY
    return dict(shared_middle_before=a.later is endpoints[2], before=before, after=after, uses=rows)


def late(edit, same_grades):
    """Separate rival for the release case. No pair of source and destination is saved."""
    history = []
    grades = [None]
    permission = [False]
    for amount, value in zip(AMOUNTS[:-1], GRADES[:-1]):
        history.append((amount, amount - 1))
        grades.append(Reading(value))
        permission.append(True)
    if same_grades:
        if edit == 'grade':
            grades[2].grade = 3
        if edit == 'remove':
            permission[3] = False
    # No saved endpoint can be reconnected. An unchanged archive ignores all edits.
    history.append((8, 7))
    grades.append(Reading(GRADES[-1]))
    permission.append(True)
    pairs = required(tuple(history), 3)
    rows = describe_uses([compare(grades[i], grades[j]) for i, j in pairs if permission[j]],
                         {r: i for i, r in enumerate(grades)})
    expected = {'grade': STRONGER, 'remove': ORDINARY[::2]} if same_grades else {}
    assert rows == expected.get(edit, ORDINARY)
    return rows


def switching():
    edges = ((0, 1), (1, 0))
    word = (edges[0], edges[1], edges[0])
    collect = {}
    for name, suffix, expected in [('ABA', (), []), ('ABAA', (edges[0],), [(1, 2)]),
                                   ('ABABB', (edges[1],) * 2, [(2, 3)])]:
        record = word + suffix
        steps = ordinary(record, (1, 2, 3, 1, 2)[:len(record)], 2)
        uses = [r for s in steps for r in s['uses'] if r[1] <= 3]
        assert [tuple(u[:2]) for u in uses] == expected
        collect[name] = dict(steps=steps, first_three_assignments=sorted(
            {p[:3] for p in partitions(record, 2)}))
    closure = list(futures(word, edges, (0, 1), 2))
    assert all({h[0] == h[2] for h in patterns} == {True, False}
               for suffix, patterns in closure)
    collect['closure'] = [
        dict(extension=''.join('AB'[x] for x, y in suffix), first_three=sorted(patterns))
        for suffix, patterns in closure]
    return collect


def swapped():
    results = {}
    for swap, order in [(False, (0, 0, 1)), (True, (0, 1, 0))]:
        levels = [3, 5]
        amounts = []
        for i, shell in enumerate(order):
            amounts.append(levels[shell])
            levels[shell] -= 1
            if not i and swap:
                levels.reverse()
        record = ordinary(drains(amounts), (1, 3, 2), 2)
        results['exchange' if swap else 'intact'] = dict(bodies=order, observed=record)
    assert results['intact']['observed'] == results['exchange']['observed']
    assert record[-1]['uses'] == [[1, 2, 1, 3, 1]]
    larger = ordinary(drains(amounts), (1, 3, 2), 3)
    assert all(not s['uses'] for s in larger)
    assignments = partitions(drains(amounts), 3)
    assert (0, 1, 2) in assignments and (0, 0, 1) in assignments
    results['three_permitted'] = dict(possible_bearers=assignments, observed=larger)
    return results


def less_precise():
    evidence = {}
    for end, want in [((), {True, False}), ((5,), {True}), ((2, 2), {False})]:
        matches = []
        for v in (2, 3):
            amounts = (3, v) + end
            for pattern in partitions(drains(amounts), 2):
                matches.append(dict(amounts=amounts, bodies=pattern))
        assert {p['bodies'][0] == p['bodies'][1] for p in matches} == want
        evidence['3 ?' + ''.join(' ' + str(a) for a in end)] = matches
    return evidence


if __name__ == '__main__':
    edits = ('none', 'grade', 'remove', 'reconnect')
    print(json.dumps({
        'key': {'waiting': ['state of wait', 'earlier', 'later'],
                'uses': ['earlier', 'later', 'earlier grade', 'later grade', 'direction'],
                'direction': 'sign of later grade minus earlier grade',
                'numbers': 'Contacts start at 1. Outside bearer names begin at 0.'},
        'matched': three_histories(),
        'interventions': {
            'amounts': AMOUNTS, 'grades': GRADES,
            'linked': {e: intervene(e) for e in edits + tuple(
                e + '_restored' for e in edits[1:])},
            'copies': {e: intervene(e, True) for e in ('none', 'grade', 'grade_restored')},
            'separate_log': {e: late(e, False) for e in edits},
            'late_with_permissions': {e: late(e, True) for e in edits}},
        'flip': switching(), 'transfer': swapped(), 'coarse': less_precise(),
    }, indent=2, sort_keys=True))
