"""A movement table, a phrase, a unary sum and an independent actuator."""
from dataclasses import dataclass

from connections import Starts, Result, ABSENT, OPEN, CONFLICT


class Sum:
    """Only a positive sum of ones, supplied one token at a time."""
    def __init__(self):
        self.count = 0
        self.expect_one = True

    def take(self, token):
        if self.expect_one:
            if token != "1":
                raise ValueError("expected one")
            self.count += 1
        elif token != "+":
            raise ValueError("expected plus")
        self.expect_one = not self.expect_one

    def finish(self):
        if self.expect_one:
            raise ValueError("missing term")
        return self.count


@dataclass(frozen=True)
class Assertion:
    start: str
    target: str
    steps: int


def parse(text, instrument):
    """The grammar is supplied. Only the numerical result is used as distance."""
    parts = text.split()
    if len(parts) < 5 or parts[1] != "steps" or parts[-2] != "to":
        raise ValueError("expected a start, steps, a sum, to, and a new name")
    for token in parts[2:-2]:
        instrument.take(token)
    distance = instrument.finish()
    if type(distance) is not int or distance < 1:
        raise ValueError("expected a positive integer")
    return Assertion(parts[0], parts[-1], distance)


class Movement:
    """Pass in completed movement rows. A step has one result."""
    def __init__(self):
        self.next = {}

    def add(self, old, new):
        if self.next.setdefault(old, new) != new:
            raise ValueError("this table must be a partial function")

    def follow(self, entry, distance):
        for _ in range(distance):
            if entry not in self.next:
                return None
            entry = self.next[entry]
        return entry


class Binding:
    """One-way continuation. One assertion about one fresh target per trial.

    This rule propagates a direction forward through known movement rows.
    It makes no inference from the new assertion back to other assertions.
    """

    def __init__(self, publication):
        self._inlet = publication.copy()
        self._written = {}

    def apply(self, assertion, movement):
        a = assertion
        if a.target in self._inlet or a.target in self._written:
            raise ValueError("target already present")
        signal = self._inlet.get(a.start, ABSENT)
        if isinstance(signal, Result):
            if signal.kind == "fixed":
                signal = Starts(frozenset((signal.site,)), False)
            elif signal == ABSENT:
                # The relation has arrived but no prior address was delivered.
                self._written[a.target] = OPEN
                return
            else:
                self._written[a.target] = signal
                return
        if signal.elsewhere:
            result = OPEN
        else:
            positions = {movement.follow(p, a.steps) for p in signal.known}
            if None in positions:
                result = OPEN
            elif len(positions) == 1:
                result = Result("fixed", positions.pop())
            elif positions:
                result = OPEN
            else:
                result = CONFLICT
        self._written[a.target] = result

    def delivery(self):
        return self._written.copy()


class Actuator:
    def __init__(self, cells):
        self._cells = cells.copy()

    def address(self, name):
        return self._cells.get(name, ABSENT)

    def look(self, name, field):
        instruction = self.address(name)
        if instruction.kind == "fixed":
            return field[instruction.site]
        return instruction


def terrain(converge=False):
    """Two different grants for the same words and expression."""
    track = Movement()
    ends = ("D", "D", "D") if converge else ("J", "K", "L")
    for start, middle, last in zip("PQR", "ABC", ends):
        track.add(start, middle)
        track.add(middle, last)
    return track
