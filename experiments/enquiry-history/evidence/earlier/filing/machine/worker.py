"""What gets a place on the desk? LLM-assisted. 2026-12-20.
Commit the clerks' choices. No realized filing or score enters this file.
Python 3.12 standard library. See PLAN.md for sources, assumptions and limits.
"""
from functools import cache
from gzip import GzipFile
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

PEOPLE = range(3)
INNS = range(4)
VALUES = (20, 14, 8)
TYPES = ((3, 1, 2, 2), (4, 0, 2, 2), (3, 2, 1, 2))
IDENTITY = (0, 1, 2)
ROSTERS = (IDENTITY, (1, 0, 2), (1, 2, 0))
TERMS = (4, 16, 28)
EARLIER = ((16, 16, 16), (16, 4, 16), (16, 28, 16))
SHIFTS = tuple(product(INNS, repeat=3))
POLICIES = ('Carry', 'Queue', 'Current', 'Place', 'Contrast', 'Receipts',
            'Pool', 'NoCall', 'Plain')
NIL = -1


def rotate(tape, steps):
    return tape[-steps:] + tape[:-steps]


def revenue(fitting, prices):
    a, b, c, d = prices
    if fitting == 'P':
        return 2 * (a + b + c + d)
    return a + b + 2*c + 4*d


def select_fitting(costs):
    # Both candidates were available on previous paid shifts.
    return min((fee, fit) for fit, fee in costs.items()
               if all(revenue(fit, (price,)*4) == 8*price
                      for price in (6, 8, 10, 12)))[1]


FITTING = select_fitting({'P': 1, 'Q': 3})


def movement(tape, filed):
    prices = tuple(8 + 8*(j == filed) for j in INNS)
    return revenue(FITTING, prices) - sum(a*b for a, b in zip(tape, prices))


ARCHIVE = tuple(tuple(movement(t, j) - movement(t, NIL) for j in INNS)
                for t in TYPES)
LIMIT = max(abs(change) for row in ARCHIVE for change in row)


def consequence(balance):
    return int(balance >= 36) - int(balance < 0)


def concern(room):
    return min(0, consequence(room - LIMIT)) or max(0, consequence(room + LIMIT))


def register(before, ledger, fraction=(1, 2)):
    # Only receipted entries change what the office is owed.
    now = before
    for entry, certified in ledger:
        if certified:
            now = entry
    a, b = fraction
    prior = tuple(concern(x)*k for x, k in zip(before, VALUES))
    live = tuple(concern(x)*k for x, k in zip(now, VALUES))
    return tuple(b*x+(a*y if x*y > 0 else 0) for x, y in zip(live, prior))


def queue(before, now):
    # An unsigned schedule of unfinished jobs. No register lookup.
    work = []
    for i, value in enumerate(VALUES):
        active = concern(now[i]) != 0
        continued = active and concern(now[i]) == concern(before[i])
        work.append(value*(2*active + continued))
    return tuple(work)


def sign(x):
    return (x > 0) - (x < 0)


def focus(code, now=None):
    i = max(PEOPLE, key=lambda i: abs(code[i]))
    if not code[i]:
        return 0
    direction = sign(code[i]) if now is None else concern(now[i])
    return (i+1)*direction


def learned(now, assigned):
    # Use the archive to predict a useful coincidence, then verify one tape.
    groups = [[] for j in INNS]
    for i, x in enumerate(now):
        if d := concern(x):
            j = max(INNS, key=lambda j: d * ARCHIVE[assigned[i]][j])
            groups[j].append(i)
    group = max(groups, key=lambda g: sum(VALUES[i] for i in g))
    if not group:
        return (0, 0, 0)
    return tuple(VALUES[i]*concern(now[i])*(i in group) for i in PEOPLE)


def prepare(item, q):
    return item if item and VALUES[abs(item)-1] > q else 0


def one_tape(item, assigned, now, q, read):
    if not item:
        return NIL, NIL
    row = assigned[abs(item)-1]
    changes, effects = read(row)
    inn = max(INNS, key=lambda j: sign(item)*changes[j])
    if sign(item)*changes[inn] <= 0:
        return NIL, NIL
    owner, events = effects
    # Four times the conditional total value of affected services.
    amount = 4 * VALUES[owner] * bool(events[inn])
    amount += sum(VALUES[i] for i in PEOPLE if i != owner and concern(now[i]))
    return inn, inn if amount > 8*q else NIL


def all_tapes(read, q):
    groups = [[0]*3 for _ in INNS]
    for row in PEOPLE:
        _, (i, events) = read(row)
        for j, event in enumerate(events):
            groups[j][i] = event * VALUES[i]
    totals = [sum(map(abs, group)) for group in groups]
    best = max(INNS, key=totals.__getitem__)
    if not totals[best]:
        return 0, NIL, NIL
    return focus(groups[best]), best, best if totals[best] > 2*q else NIL


def opening(policy, before, now, assigned, previous, q, inspect, cut=None):
    """The first decision and the decision after an unrelated task.
    The shared ledger is immutable. No feedback or actual filing is supplied.
    """
    current = tuple(concern(x)*k for x, k in zip(now, VALUES))
    if policy == 'Queue':
        code = queue(before, now)
    elif policy == 'Contrast':
        code = tuple(x*max(map(abs, ARCHIVE[t]))
                     for x, t in zip(current, assigned))
    elif policy == 'Receipts':
        code = learned(now, assigned)
    elif policy in ('Carry', 'Place'):
        history = [(now, True)]
        if cut == 'rumor':
            history.append((EARLIER[0], False))
        fraction = {'quarter': (1, 4), 'tie': (3, 7), 'zero': (0, 1)}
        code = register(before, history, fraction.get(cut, (1, 2)))
        if cut == 'quiet':
            code = register(EARLIER[0], history)
        if cut == 'stale':
            code = (code[0], register(before, [(before, True)])[1], code[2])
        if cut == 'blank':
            code = (0, 0, 0)
        if cut == 'swap':
            code = (code[1], code[0], code[2])
        if cut == 'reverse':
            code = tuple(-x for x in code)
    elif policy == 'Plain':
        code = (0, 0, 0)
    else:
        code = current

    def retrieve(use_current):
        if use_current:
            return focus(current)
        return focus(code, now if policy == 'Queue' else None)

    prep = prepare(retrieve(cut == 'change_form'), q)
    # An unrelated job occupies the interval. Only the public record and
    # priority code are available to the next decision, never the form.
    seen = []

    def read(row):
        seen.append(row)
        return inspect(row)

    if policy == 'Pool':
        thought, proposed, call = all_tapes(read, q)
    elif policy in ('Plain', 'NoCall'):
        thought, proposed, call = 0, NIL, NIL
    else:
        thought = retrieve(cut == 'change_search')
        rows = previous if policy == 'Place' else assigned
        proposed, call = one_tape(thought, rows, now, q, read)
    assert len(seen) <= (3 if policy == 'Pool' else 1)
    if cut == 'late':
        code = tuple(-x for x in code)
    return (prep, thought, tuple(sorted(seen)), proposed, call)


def settle(call, events, q):
    """After the call deadline, every clerk has all three tapes."""
    def buy(reply):
        consistent = [j for j in (NIL, *INNS)
                      if call == NIL or (j == call) == reply]
        weights = [q-4 if j == NIL else 1 for j in consistent]
        mask = 0
        for i in PEOPLE:
            for bit, d in enumerate((-1, 1)):
                benefit = sum(w for j, w in zip(consistent, weights)
                              if events[i][j] == d)
                if 2*benefit > sum(weights):
                    mask |= 1 << (2*i + bit)
        return mask
    return buy(False), buy(True)


CUTS = ('blank', 'swap', 'reverse', 'quiet', 'change_form', 'change_search',
        'late', 'rumor', 'stale', 'zero', 'quarter', 'tie')


def office(q, now, assigned, before, shifts, flat=False):
    tapes = tuple(rotate(tape, pos) if not flat or i != assigned[0] else (2,)*4
                  for i, (tape, pos) in enumerate(zip(TYPES, shifts)))
    # Only an inspect request releases a row to the opening decision.
    @cache
    def inspect(row):
        i = assigned.index(row)
        changes = tuple(movement(tapes[row], j) for j in INNS)
        return changes, (i, tuple(consequence(now[i]+x) for x in changes))

    @cache
    def orders(call):
        events = tuple(inspect(row)[1][1] + (consequence(now[i]),)
                       for i, row in enumerate(assigned))
        return settle(call, events, q)

    actions = {p: opening(p, before, now, assigned, IDENTITY, q, inspect)
               for p in POLICIES}
    if not flat:
        assert actions['Carry'] == actions['Queue']
    if q == 5 and not flat and now[0] != 16 and now[2] == 16 and before[1] != 16:
        for cut in CUTS:
            actions[cut] = opening('Carry', before, now, assigned, IDENTITY,
                                   q, inspect, cut)
        # Rename whole tours, including their historical labels and records.
        # The ids used by Receipts and Contrast also name the archival types,
        # so the new physical address is translated at the access boundary.
        rename = (2, 0, 1)
        for p in ('Carry', 'Place', 'Queue', 'Current', 'Pool'):
            relink = tuple(rename[i] for i in assigned)
            result = opening(p, before, now, relink, rename, q,
                             lambda r: inspect(rename.index(r)))
            rows = tuple(sorted(rename.index(r) for r in result[2]))
            assert result[:2] + (rows,) + result[3:] == actions[p]
    # Settlement can see ordinary tapes only after all call choices are made.
    return {key: action + orders(action[-1]) for key, action in actions.items()}


def writes():
    for q, now, roster, before, shifts in product(
            (5, 10), product(TERMS, repeat=3), ROSTERS, EARLIER, SHIFTS):
        yield ('main', q, now, roster, before, shifts,
               office(q, now, roster, before, shifts))
        if q == 5 and before == EARLIER[0] and shifts[roster[0]] == 0:
            yield ('flat', q, now, roster, before, shifts,
                   office(q, now, roster, before, shifts, flat=True))


def main(folder):
    assert FITTING == 'P' and select_fitting({'P': 3, 'Q': 1}) == 'Q'
    path = folder / 'orders.jsonl.gz'
    with path.open('wb') as handle, GzipFile(filename='', fileobj=handle,
                                            mode='wb', mtime=0) as zipped:
        for row in writes():
            zipped.write((json.dumps(row, separators=(',', ':'))+'\n').encode())
    print(sha256(path.read_bytes()).hexdigest(), '', path.name)


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd())
