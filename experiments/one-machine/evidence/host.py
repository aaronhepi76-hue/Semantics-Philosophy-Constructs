"""Finite rows of data, no Python callbacks.

The outside examiner chooses a process to take one atomic step. Nothing in
a program can read the choice, a clock or another participant's stores.
"""

from collections import deque
from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

BLANK = ""
Letter = tuple[str, str]
Key = tuple[str, str, Letter | None]


def name(value):
    if type(value) is not str or not value:
        raise ValueError("a name or delivered letter must be a nonempty string")


def packet(value):
    if type(value) is not tuple or len(value) != 2:
        raise ValueError("expected a pair")
    for field in value:
        name(field)


@dataclass(frozen=True)
class Row:
    state: str
    write: str
    move: int
    send: Letter | None = None

    def __post_init__(self):
        name(self.state)
        if type(self.write) is not str or type(self.move) is not int or self.move not in (-1, 0, 1):
            raise ValueError("invalid tape operation")
        if self.send is not None:
            packet(self.send)


@dataclass(frozen=True)
class Program:
    start: str
    receive: frozenset[str]
    rows: Mapping[Key, Row]

    def __post_init__(self):
        name(self.start)
        object.__setattr__(self, "receive", frozenset(self.receive))
        for state in self.receive:
            name(state)
        frozen = dict(self.rows)
        for key, row in frozen.items():
            if type(key) is not tuple or len(key) != 3 or type(row) is not Row:
                raise ValueError("invalid row")
            state, symbol, incoming = key
            name(state)
            if type(symbol) is not str or (incoming is not None) != (state in self.receive):
                raise ValueError("invalid read")
            if incoming is not None:
                packet(incoming)
        object.__setattr__(self, "rows", MappingProxyType(frozen))


@dataclass(frozen=True)
class Event:
    """Examiner record of the row that fired, including silent moves."""
    part: str
    before: str
    symbol: str
    incoming: Letter | None
    after: str
    send: Letter | None
    to: Letter | None


class _Part:
    def __init__(self, program, tape, left):
        if type(program) is not Program:
            raise ValueError("a data table is required")
        self.program = program
        self.state = program.start
        self.inbox = deque()
        self.left = list(left)                    # top nearest
        self.right = list(reversed(tuple(tape)))  # top current
        if any(type(s) is not str for stack in (self.left, self.right) for s in stack):
            raise ValueError("invalid inscription")

    def lookup(self):
        symbol = self.right[-1] if self.right else BLANK
        incoming = None
        if self.state in self.program.receive:
            if not self.inbox:
                return None
            incoming = self.inbox[0]
        key = (self.state, symbol, incoming)
        row = self.program.rows.get(key)
        return None if row is None else (key, row)

    def perform(self, row):
        if self.state in self.program.receive:
            self.inbox.popleft()
        if self.right:
            self.right.pop()
        if row.move == 1:
            self.left.append(row.write)
        else:
            self.right.append(row.write)
            if row.move == -1:
                self.right.append(self.left.pop() if self.left else BLANK)
        self.state = row.state


class Engine:
    """Steps and external changes at cuts between steps. No implicit schedule."""

    def __init__(self):
        self._parts = {}
        self._wires = {}

    @property
    def names(self):
        return tuple(self._parts)

    @property
    def wires(self):
        return self._wires.copy()

    def _part(self, who):
        name(who)
        if who not in self._parts:
            raise ValueError("unknown process")
        return self._parts[who]

    def add(self, who, program, tape=(), *, left=()):
        name(who)
        if who in self._parts:
            raise ValueError("name already in use")
        self._parts[who] = _Part(program, tape, left)

    def remove(self, who):
        if self._part(who).inbox or any(
                who in (src, dst) for (src, _), (dst, _) in self._wires.items()):
            raise ValueError("pending delivery or connected process")
        del self._parts[who]

    def offer(self, who, pin, letter):
        packet((pin, letter))
        self._part(who).inbox.append((pin, letter))

    def change(self, who, pin, letter):
        packet((pin, letter))
        queue = self._part(who).inbox
        if not queue:
            raise ValueError("no pending delivery")
        queue[0] = (pin, letter)

    def wire(self, src, out, dst, pin):
        self._part(src)
        self._part(dst)
        name(out)
        name(pin)
        if (src, out) in self._wires:
            raise ValueError("outlet is in use")
        self._wires[src, out] = dst, pin

    def unwire(self, src, out):
        self._part(src)
        name(out)
        if (src, out) not in self._wires:
            raise ValueError("outlet is already free")
        del self._wires[src, out]

    def enabled(self, who):
        return self._part(who).lookup() is not None

    def step(self, who):
        part = self._part(who)
        found = part.lookup()
        if found is None:
            return None
        (state, symbol, incoming), row = found
        part.perform(row)
        to = None
        if row.send is not None:
            out, letter = row.send
            to = self._wires.get((who, out))
            if to is not None:
                dst, pin = to
                self._parts[dst].inbox.append((pin, letter))
        return Event(who, state, symbol, incoming, row.state, row.send, to)

    def view(self, who):
        """Examiner only. Omit blank padding and return detached values."""
        p = self._part(who)
        tape = {-i: s for i, s in enumerate(reversed(p.left), 1) if s != BLANK}
        tape.update({i: s for i, s in enumerate(reversed(p.right)) if s != BLANK})
        return p.state, tape, tuple(p.inbox)
