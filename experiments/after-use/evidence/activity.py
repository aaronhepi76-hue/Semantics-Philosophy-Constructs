"""A recipient and its continuing activities. No source names, truth or outcomes.

A supplied schedule separates examples, first uses and subsequent cycles.
Registers are local. Only a register's readings enter through example or start.
"""
from typing import NamedTuple

WINDOW = 3


class Shared:
    """Ordinary intersection, a moving window, or runs of consecutive occurrences."""
    def __init__(self, memory):
        if memory not in ("all", "three", "runs"):
            raise ValueError(memory)
        self.memory = memory
        self.state = {}

    def add(self, pulse, ages):
        if self.memory == "all":
            self.state[pulse] = self.state.get(pulse, ages) & ages
        elif self.memory == "three":
            rows = self.state.get(pulse, ())
            self.state[pulse] = (rows + (ages,))[-WINDOW:]
        else:
            total, runs = self.state.get(pulse, (0, {}))
            self.state[pulse] = (
                min(total + 1, WINDOW),
                {a: min(runs.get(a, 0) + 1, WINDOW) for a in ages})

    def example(self, register):
        assert register.returned and len(register.entries) == 2
        self.add(register.elapsed, frozenset(cell.age for cell in register.entries))

    def current(self, pulse):
        value = self.state[pulse]
        if self.memory == "all":
            return value
        if self.memory == "three":
            return frozenset.intersection(*value)
        target, runs = value
        return frozenset(a for a, length in runs.items() if length == target)


class Observation(NamedTuple):
    values: tuple
    ages: tuple
    late: int


class Pair(NamedTuple):
    index: int
    age_at_use: int


class Act(NamedTuple):
    through: tuple      # Local records actually sent to the comparator this cycle
    deposits: tuple     # Equality results. A lone 0 is an actual deposit.
    tick: int           # Observed firing of the separate timer this cycle


def timer(age):
    # One new timer cycle. The old clock reading supplies the initial count.
    left = age
    for tick in range(1, 11):
        left -= 1
        if left == 0:
            return tick
    raise ValueError(age)


def compare(value, late):
    return int(value == late)


def deliver(record, indices):
    return Act(indices, tuple(compare(record.values[i], record.late) for i in indices),
               timer(record.ages[1]))


RULES = ("depend", "keep", "global", "any", "fresh", "delete", "copy")


class Continuing:
    """One automatic transition for every slot. No control inputs to cycle."""
    def __init__(self, memory="all", rule="depend"):
        if rule not in RULES:
            raise ValueError(rule)
        self.table = Shared(memory)
        self.rule = rule
        self.records = []
        self.pairs = []
        self.pulses = []
        self.copies = []

    def example(self, register):
        self.table.example(register)

    def start(self, register):
        assert register.returned and len(register.entries) == 2
        pulse = register.elapsed
        admitted = self.table.current(pulse)
        match = register.attach({(a, pulse) for a in admitted})
        (i,) = match.records   # Restricted to unique first matches in this study
        ages = tuple(e.age for e in register.entries)
        record = Observation(register.contents(), ages, match.delayed)
        self.records.append(record)
        self.pairs.append(Pair(i, ages[i]))
        self.pulses.append(pulse)
        first = deliver(record, (i,))
        if self.rule == "copy":
            self.copies.append(first.deposits)
        return first

    def cycle(self):
        sets = [self.table.current(p) for p in self.pulses]
        allowed = [pair is not None and pair.age_at_use in ages
                   for pair, ages in zip(self.pairs, sets, strict=True)]
        out = []
        for k, obs in enumerate(self.records):
            pair = self.pairs[k]
            passed = allowed[k]
            if self.rule == "keep":
                passed = True
            elif self.rule == "global":
                passed = all(allowed)
            elif self.rule == "any":
                passed = bool(sets[k])
            elif self.rule == "delete" and not passed:
                self.pairs[k] = None
            if self.rule == "fresh":
                indices = tuple(i for i, age in enumerate(obs.ages) if age in sets[k])
            else:
                indices = (pair.index,) if passed else ()
            act = deliver(obs, indices)
            # An unguarded stored result can still reach the destination after
            # the comparator stops. No comparison is repeated on that bypass.
            if self.rule == "copy" and not act.through:
                act = act._replace(deposits=self.copies[k])
            out.append(act)
        return tuple(out)


class SmallRecord(NamedTuple):
    value: int
    late: int
    age: int


def compact_start(register, table):
    pulse = register.elapsed
    match = register.attach({(a, pulse) for a in table.current(pulse)})
    (i,) = match.records
    assert i == 1
    cell = register.entries[i]
    return SmallRecord(cell.value, match.delayed, cell.age)


def compact_cycle(records, table, order):
    """Two destinations, {4,5} once each, first matches L. One ordering bit.

    Caller retains table, old operands and age in both cases. No old pulse
    counts, timestamps or histories enter this operation through other paths.
    """
    if len(records) != 2 or order not in (0, 1):
        raise ValueError
    return tuple(Act((1,), (compare(r.value, r.late),), timer(r.age))
                 if r.age in table.current(4 + (order ^ k))
                 else Act((), (), timer(r.age))
                 for k, r in enumerate(records))


def retained_counts(records, table, counts):
    """An alternative that never stored a separate pairing-to-class pointer."""
    return tuple(Act((1,), (compare(r.value, r.late),), timer(r.age))
                 if r.age in table.current(p) else Act((), (), timer(r.age))
                 for r, p in zip(records, counts, strict=True))
