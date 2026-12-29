"""Separate arrivals, local transfer and a local read. No rise order enters here.

Index labels in moves identify wires to the examiner. They are not fields on
the arriving pulse. Each instance represents a fixed finite arrangement.
"""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

HERE = Path(__file__).resolve().parent


def pinned_operation():
    files = {}
    for line in (HERE / 'inputs.sha256').read_text().splitlines():
        digest, name = line.split('  ')
        rel = Path(name).relative_to('experiments')
        if '..' in rel.parts:
            raise ValueError('Invalid dependency')
        path = HERE.parents[1] / rel
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError('Different operation: ' + name)
        files[path.name] = path
    spec = spec_from_file_location('prior_relay', files['relay.py'])
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


prior = pinned_operation()


def x(i, k):
    return 'R' if i == k + 1 else 'X' + str(i)


def y(i):
    return 'L' if i == 0 else 'Y' + str(i)


def primary(k):
    return tuple((y(i), x(i + 1, k)) for i in range(k + 1))


def compare(amounts, sample, replacement=None):
    """The only numerical operation. Return the operands for the examiner."""
    assert sample in (1, 2, 3)
    amounts = tuple(amounts)
    if not amounts:
        return amounts, 0, 0, 'empty'
    pair = prior.old.add((1, v) for v in amounts)
    if replacement is None:
        result = prior.old.contrast(sample, pair)
    else:
        assert replacement in prior.SIGNS
        result = replacement
    return amounts, *pair, result


class Circuit:
    def __init__(self, k, rule='close', extra=(), together=(), bypass=()):
        assert rule in ('close', 'share', 'pulse') and k > 0
        self.k = k
        self.rule = rule
        self.line = primary(k)
        self.sites = set(extra).union(*self.line)
        self.gates = set()
        self.marks = {v: {v} for v in self.sites}
        # Cell (a,h) holds the amount from beginning a after primary h.
        # h = a-2 is the live source. h = a-1 is the first receiving tap.
        self.cells = {}
        self.blocked = set()
        self.sensors = []
        for i in range(1, k + 1):
            if rule == 'share':
                self.sensors.append((x(i, k), y(i), i, i))
            for j in range(i, k + 1):
                if rule == 'pulse':
                    self.sensors.append((x(j + 1, k), y(i - 1), i, j))
                else:
                    self.sensors.append((y(j), x(i, k), i, j))

        # Optional consumer. Marks and amounts travel to it separately.
        self.joint = tuple(together)
        assert not self.joint or (rule == 'close' and set(together) <= set(range(1, k + 1)))
        self.joins = {(x(i, k), y(i)) for i in self.joint}
        self.extra_marks = {v: {v} for v in self.sites} if self.joint else {}
        self.alarms = set()
        self.shared_inputs = {}

        # Additional tracks for the one-connection controls only.
        self.opposite = None
        self.direct = None
        self.bypass = tuple(bypass)
        assert not bypass or (k == 1 and bypass[0] == 'X1' and bypass[-1] == 'R')
        self.by = {}

    def edge(self, u, v):
        assert u in self.sites and v in self.sites and u != v
        self.gates.add((u, v))

    def level(self, a, value):
        assert 1 <= a <= self.k and value in (1, 3)
        assert self.cells.get((a, a-2), value) == value
        self.cells[a, a-2] = value

    def right(self, value):
        assert self.k == 1 and value in (1, 3) and self.opposite in (None, value)
        self.opposite = value

    @staticmethod
    def signals(kind, marks, gates):
        for u, v in gates:
            for z in marks[u] - marks[v]:
                yield kind, z, u, v

    def enabled(self):
        # Each move reads its local source and contact only.
        yield from self.signals('mark', self.marks, self.gates)
        for z, end, i, j in self.sensors:
            if z in self.marks[end] and (i, j) not in self.blocked:
                yield 'block', z, end, i, j
        for i, j in self.blocked:
            if i > 1 and (i - 1, j) not in self.blocked:
                yield 'extend', i, j, i - 1, j
            if j < self.k and (i, j + 1) not in self.blocked:
                yield 'extend', i, j, i, j + 1
        for a, h in self.cells:
            if h < self.k and self.line[h+1] in self.gates and (a, h+1) not in self.cells:
                yield 'carry', a, h, h + 1
        if self.joint:
            yield from self.signals('other', self.extra_marks, self.gates | self.joins)
            for i in self.joint:
                if y(i) in self.extra_marks[x(i, self.k)] and i not in self.alarms:
                    yield 'alarm', i
                if (i, i) in self.cells and i not in self.shared_inputs:
                    yield 'copy', i
        if self.opposite is not None and ('R', 'L') in self.gates and self.direct is None:
            yield 'return',
        for j, edge in enumerate(zip(self.bypass, self.bypass[1:])):
            if (edge in self.gates and j not in self.by
                    and ((j == 0 and (1, 0) in self.cells) or (j - 1 in self.by))):
                yield 'bypass', j

    def move(self, step):
        """The examiner selects one enabled transmission. No general clock."""
        assert step in self.enabled(), step
        name, *p = step
        if name in ('mark', 'other'):
            z, u, v = p
            (self.marks if name == 'mark' else self.extra_marks)[v].add(z)
            return z
        if name in ('block', 'extend'):
            self.blocked.add(tuple(p[-2:]))
            return 'on'
        if name == 'carry':
            a, h, dest = p
            self.cells[a, dest] = self.cells[a, h]
            return self.cells[a, dest]
        if name == 'alarm':
            self.alarms.add(p[0])
            return 'on'
        if name == 'copy':
            self.shared_inputs[p[0]] = self.cells[p[0], p[0]]
            return self.shared_inputs[p[0]]
        if name == 'return':
            self.direct = self.opposite
            return self.direct
        assert name == 'bypass'
        j = p[0]
        self.by[j] = self.cells[1, 0] if not j else self.by[j-1]
        return self.by[j]

    def usable(self, b):
        assert 1 <= b <= self.k
        return tuple(i for i in range(1, b+1)
                     if (i, b) in self.cells and (i, b) not in self.blocked)

    def test(self, b, sample=2, replacement=None):
        return compare((self.cells[i, b] for i in self.usable(b)), sample, replacement)

    def tap(self, a, sample=2):
        return compare([self.cells[a, a-1]] if (a, a-1) in self.cells else [], sample)

    def on_both(self, sample=2):
        assert self.joint
        ready = all(i in self.shared_inputs for i in self.joint) and not self.alarms
        return compare([self.shared_inputs[i] for i in self.joint] if ready else [], sample)

    def across(self, sample=2):
        assert self.k == 1
        return prior.read(self.cells.get((1, 1)) if (1, 1) not in self.blocked else None,
                          self.direct, sample)

    def with_bypass(self, sample=2):
        assert self.bypass
        if self.usable(1):
            return 'candidate', self.test(1, sample)
        end = len(self.bypass) - 2
        if end in self.by:
            return 'other', compare([self.by[end]], sample)
        return 'neither', compare([], sample)


def allow(device, reverse=False, hold=lambda op: False, log=None):
    """Outside schedule. The read has no access to the loop or stopping test."""
    while True:
        ready = [op for op in device.enabled() if not hold(op)]
        if not ready:
            return
        op = (max if reverse else min)(ready)
        signal = device.move(op)
        if log is not None:
            log.append([op, signal])
