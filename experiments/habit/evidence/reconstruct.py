"""Finite reconstruction of the duplicate study. No study modules or records are inputs.

Only the listed eight-job arrangements are claimed. Times and explanatory fields
in the output belong to the examiner. The worker sees each job when it begins,
then the contents of the contacts that actually close.
"""
from collections import Counter
from itertools import combinations, product

G, L, R, C, D = range(5)
PLACES = range(9)
LINK = (D, L, 4)
DUPLICATES = ((9, 9), (9, 10), (10, 9), (10, 10), (None, None), ('direct', 'direct'))


def histories():
    return product(('short', 'full'), ('sample', 'request'), product((0, 1), repeat=2),
                   DUPLICATES, (0, 1, None))


def display(column_values):
    return ''.join(str(column_values.get(j, '.')) for j in PLACES)


def schedule(profile, readings, duplicates, value, *, cancel=False, delay=0,
             replacement=None, gate=None, earlier_gate=0, layout=(0, 1, 2, 3, 4),
             omit43=False):
    """External schedule only. No requests, contact movements or replies are specified."""
    g, l, r, c, d = layout
    end = 56 + delay
    signals = [{} for _ in range(end)]
    starts = {0: d, 6: d, 12: c, 18: c, 27: c, 36: c, 42: r}
    for visit, t in enumerate((0, 6, 12, 18)):
        signals[t][g] = 0
        for k, column in enumerate((l, r, c if visit < 2 else d), 1):
            signals[t + k][column] = visit % 2
    for t, bit, duplicate in zip((27, 36), readings, duplicates, strict=True):
        signals[t][g] = earlier_gate
        if duplicate != 'direct':
            signals[t - 2][l] = bit
        if duplicate is not None:
            signals[t + (1 if duplicate == 'direct' else duplicate - 9)][l] = bit
        signals[t + 2][r] = signals[t + 3][d] = bit
    signals[42][g] = int(profile == 'short') if gate is None else gate
    for t, column in enumerate((l, c, d), 43):
        signals[t][column] = 0
    if omit43:
        del signals[43][l]
    if value is not None:
        signals[49][l] = value
    if not cancel:
        starts[51 + delay] = c
        signals[51 + delay][g] = 0
        if replacement is not None:
            signals[52 + delay][l] = replacement
    for t, frame in enumerate(signals):
        yield starts.get(t), frame


def initial_table(layout):
    # Eight rows. In the first four the second bit follows the third.
    # In the last four the second bit alternates independently.
    table = []
    for gate, mark, other in product((0, 1), repeat=3):
        row = dict.fromkeys(PLACES, 0)
        row[9] = 1
        row.update(zip(layout, (gate, other if gate else mark, mark, mark, mark), strict=True))
        table.append(row)
    return table


def only(grounds):
    choices = {item[-1] for item in grounds}
    return next(iter(choices)) if len(choices) == 1 else None


class Comparison:
    """Use explicit partial rows. Recompute all agreements from those rows."""
    def __init__(self, layout):
        self.rows = initial_table(layout)
        self.target = None

    def grounds(self, goal):
        votes = [[0, i, -1, -1, row[goal]] for i, row in self.compatible if goal in row]
        donors = []
        for j in PLACES:
            if j == goal:
                continue
            pairs = {(row[j], row[goal]) for row in self.rows if j in row and goal in row}
            if pairs and all(x == y for x, y in pairs):
                if j in self.current:
                    votes.append([1, j, -1, -1, self.current[j]])
                else:
                    donors.append(j)
        return votes, donors

    def prepare(self, target):
        if target is not None:
            assert self.target is None and len(self.rows) < 16
            self.current = {9: 1}
            self.tried = set()
            self.target = target
        if self.target is None:
            return None
        self.compatible = []
        for i, row in enumerate(self.rows):
            common = row.keys() & self.current.keys()
            if common and all(row[j] == self.current[j] for j in common):
                self.compatible.append((i, row))
        grounds, donors = self.grounds(self.target)
        reasons = {j: [['donor', 1, j, -1, -1]] for j in donors}
        voters = [(i, row) for i, row in self.compatible if self.target in row]
        # List each pair when its later member is reached (archive print order).
        for (a, x), (b, y) in sorted(combinations(voters, 2), key=lambda pair: pair[1][0]):
            if x[self.target] != y[self.target]:
                for j in x.keys() & y.keys():
                    if x[j] != y[j]:
                        reasons.setdefault(j, []).append(['divide', a, -1, -1, b, -1, -1])
        menu = sorted(set(reasons) - self.tried - {self.target, 9})
        ask = menu[0] if menu and len(self.tried) < 6 else None
        premises = [] if ask is None else self.grounds(ask)[0]
        return dict(ask=ask, forecast=only(grounds), grounds=grounds, menu=menu,
                    predict=only(premises), premises=premises, why=reasons.get(ask, []))

    def register(self, move, reply):
        if move is None:
            return
        address = move['ask']
        if address is None:
            self.rows.append(self.current)
            self.target = None
        else:
            self.tried.add(address)
            if reply is not None:
                self.current[address] = reply


class ContactBank:
    """Record when each contact last moved. Coefficients count past changes."""
    def __init__(self, span, threshold, lifetime, route):
        self.span, self.threshold, self.lifetime = span, threshold, lifetime
        self.route = route
        self.last = {}
        self.retained = {}
        self.weights = Counter()
        self.support = set()
        self.pending = ()

    def prepare(self, t, report, forced=None, freeze=False):
        now = set() if report is None else {g[-1] for g in report['grounds']}
        change = self.support != now
        if change and not freeze:
            self.weights.update(self.pending)
        self.support = now
        self.pending = ()
        self.retained = {k: entry for k, entry in self.retained.items()
                         if t - entry[0] < self.lifetime}
        contributions = [[self.weights[(j, i, t - self.last[j])]
                          if j in self.last and i != j and t - self.last[j] <= self.span else 0
                          for j in PLACES] for i in PLACES]
        force = list(map(sum, contributions))
        impulses = [i for i in PLACES if force[i] >= self.threshold]
        ask = None if report is None else report['ask']
        active = impulses if ask is None else [ask]
        if forced is not None:
            assert ask is None
            active = list(forced)
        self.paths = {i: tuple((j, i, t - self.last[j]) for j in PLACES
                               if j not in active and j in self.last and t - self.last[j] <= self.span)
                      for i in active}
        self.last.update(dict.fromkeys(active, t))
        event = dict(edge=change, rails=[int(x in now) for x in (0, 1)], force=force,
                     move=report, proposals=impulses, request=ask, strokes=active)
        return event, contributions

    def receive(self, t, event, bits, *, credit=None, discard=False):
        event['sampled'] = []
        for i in event['strokes']:
            if i in bits:
                event['sampled'].append([i, bits[i]])
                self.retained[i] = t, bits[i], self.paths[i]
        at = event['request']
        source, reply, path = self.retained.get(at, (None, None, ()))
        event['heard'] = reply
        route = credit or self.route
        if reply is None:
            self.pending = ()
        elif route == 'request':
            self.pending = self.paths.get(at, ())
        elif route == 'sample':
            self.pending = path
        else:
            raise ValueError(route)
        if discard:
            for i, bit in event['sampled']:
                self.retained.pop(i)
        return source, reply


def run(profile='short', route='sample', readings=(0, 1), duplicates=(9, 9), value=1, *,
        layout=(0, 1, 2, 3, 4), threshold=3, lifetime=6, span=None, gate=None,
        cancel=False, delay=0, replacement=None, intervention=None, forced=None,
        credit37=None, discard49=False, freeze_at=None, inspect=None,
        earlier_gate=0, silence=False, alternate=None, omit43=False):
    worker = Comparison(layout)
    bank = ContactBank(span or (6 if profile == 'short' else 12), threshold, lifetime, route)
    programme = schedule(profile, readings, duplicates, value, cancel=cancel, delay=delay,
                          replacement=replacement, gate=gate, earlier_gate=earlier_gate, layout=layout,
                          omit43=omit43)
    for t, (job, bits) in enumerate(programme):
        if alternate is not None and 42 <= t < 46:
            job = alternate if t == 42 else None
            bits = {i: int(i == G and profile == 'short') for i in PLACES if i != alternate}
        if t == 49 and intervention is not None:
            intervention(worker, bank)
        move = worker.prepare(job)
        override = forced if t == 49 else None
        if silence and t >= 49 and (move is None or move['ask'] is None):
            override = ()
        event, terms = bank.prepare(t, move, override, freeze_at is not None and t >= freeze_at)
        # The first and only display access by the apparatus on this step.
        source, reply = bank.receive(t, event, bits, credit=credit37 if t == 37 else None,
                                     discard=discard49 and t == 49)
        worker.register(move, reply)
        if inspect is not None:
            inspect(t, worker, bank)
        kept = {k: entry[1] for k, entry in bank.retained.items()}
        remain = [bank.lifetime - (t - bank.retained[k][0]) if k in kept else 0 for k in PLACES]
        # The examiner can record this information. None is sent back to the worker.
        yield dict(activity=event, input=display(bits), job=None if job is None else [job, 1],
                   q=remain, stored=display(kept), source=source, terms=terms[layout[1]],
                   link=bank.weights[layout[4], layout[1], 4],
                   path=[[i, j, lag - 1] for i, j, lag in bank.pending])
