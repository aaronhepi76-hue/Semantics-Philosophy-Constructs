"""External instrument. A hidden shutter opens once. Zeros travel like ones."""
from itertools import product
from typing import NamedTuple

LENGTHS = (4, 5, 6)
ITEMS = ("00", "01", "10", "11")
GAPS = (1, 2, 3)
ROUNDS = {
    "same": ((4, 4), (5, 5), (6, 6)) * 3,
    "reversed": ((4, 6), (5, 5), (6, 4)) * 3,
    "independent": tuple(product(LENGTHS, repeat=2)),
}


class Path:
    def __init__(self, length):
        self.channel = [None] * length

    def set_length(self, length):
        assert all(bit is None for bit in self.channel)
        self.channel[:] = [None] * length

    def step(self):
        first = self.channel.pop(0)
        self.channel.append(None)
        return first

    def send(self, bit):
        assert self.channel[-1] is None
        self.channel[-1] = bit


class History(NamedTuple):
    first: str
    second: str
    gap: int
    source: int
    travel: int
    test: int
    exchange: int


def histories():
    for row in product(ITEMS, ITEMS, GAPS, (0, 1), LENGTHS, LENGTHS, (0, 1)):
        yield History(*row)


def episode(register, openings, source, travel, test, exchange, *, disconnect=False,
            restore=False):
    """Caller supplies the outside history. Only two values per tick cross inward."""
    path = Path(travel)
    frames = []
    for tick in range(32):
        instant = None
        incoming = path.step()
        if tick in openings:
            position, item = openings[tick]
            instant = int(item[0])
            if position == source:
                path.send(int(item[1]))
        action = register.tick(instant, incoming)
        frames.append((instant, incoming, action))
        if action is not None:
            if disconnect:
                # Break the outgoing connection. Compare only the receipt prefix.
                return tuple(frames)
            original = path
            if exchange:
                path = Path(test)
            else:
                path.set_length(test)
            if restore:
                path = original
                path.set_length(travel)
            path.send(action)
        elif incoming is not None:
            return tuple(frames)
    raise AssertionError("Episode did not finish within the allotted ticks")


def trial(register, h, **control):
    return episode(register, {0: (0, h.first), h.gap: (1, h.second)}, h.source,
                   h.travel, h.test, h.exchange, **control)
