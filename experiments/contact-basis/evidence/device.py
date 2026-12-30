"""Two receivers for balanced binary records. Arrival places start at zero."""


def _bit(value):
    if not isinstance(value, int) or value not in (0, 1):
        raise ValueError("expected a bit")
    return int(value)


class Receiver:
    """Each of two marks has 'copies' objects of each covered value.

    Both receivers write the same equal-signal rows, including the place
    itself. The examiner can exchange links or retained signals at closure,
    before asserting any pins. Only an assertion updates the pulse controls.
    """

    __slots__ = ("copies", "recompute", "closed", "signals", "links",
                 "pins", "reads", "conflict", "enabled")

    def __init__(self, copies, recompute=False):
        if type(copies) is not int or copies not in (1, 2):
            raise ValueError("expected one or two copies")
        self.copies = copies
        self.recompute = bool(recompute)
        self.closed = False
        self.signals = ()
        self.links = ()
        size = 4 * copies
        self.pins = (None,) * size
        self.reads = ((),) * size
        self.conflict = False
        self.enabled = ((True, True),) * size

    def arrive(self, bit):
        if self.closed:
            raise ValueError("all arrivals received")
        bit = _bit(bit)
        place = len(self.signals)
        peers = tuple(i for i, old in enumerate(self.signals) if old == bit)
        if len(peers) >= 2 * self.copies:
            raise ValueError("unbalanced signal record")
        rows = list(self.links)
        for i in peers:
            rows[i] += (place,)
        rows.append(peers + (place,))
        self.links = tuple(rows)
        self.signals += (bit,)
        if len(self.signals) == len(self.pins):
            self.closed = True
            if not self.recompute:
                self.signals = None

    def _check_place(self, place):
        if not self.closed:
            raise ValueError("still receiving signals")
        if type(place) is not int or not 0 <= place < 4 * self.copies:
            raise IndexError(place)

    def assert_value(self, place, bit):
        self._check_place(place)
        if self.pins[place] is not None:
            raise ValueError("one assertion per place")
        self.pins = self.pins[:place] + (_bit(bit),) + self.pins[place + 1:]
        self._refresh()

    def _refresh(self):
        reads, enabled = [], []
        conflict = False
        for i, own in enumerate(self.pins):
            if self.recompute:
                row = tuple(j for j, bit in enumerate(self.signals)
                            if bit == self.signals[i])
            else:
                row = self.links[i]
            values = tuple(self.pins[j] for j in row)
            reads.append(row)
            zeros, ones = values.count(0), values.count(1)
            if max(zeros, ones) > self.copies:
                conflict = True
            if own is None:
                enabled.append((zeros < self.copies, ones < self.copies))
            else:
                enabled.append((own == 0, own == 1))

        # A shared overflow check can shut even the other block.
        self.conflict = conflict
        self.enabled = ((False, False),) * len(enabled) if conflict else tuple(enabled)
        self.reads = tuple(reads)

    def uses(self, place):
        """Pin addresses read for this count on the last assertion, or () before it."""
        self._check_place(place)
        return self.reads[place]

    def pulse(self, place, bit):
        self._check_place(place)
        return self.enabled[place][_bit(bit)]

    def snapshot(self):
        """All stored fields. Tuples and their contents are immutable."""
        return {name: getattr(self, name) for name in self.__slots__}
