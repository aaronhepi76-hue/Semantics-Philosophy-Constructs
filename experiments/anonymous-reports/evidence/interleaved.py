"""No tick input. Each event is an arrival with a mark, or a report bit.

Processing class: at most one 0. Every earlier place can give at most one
report. A supplied limit by kind applies to reports of 1. No list of complete
worlds, sender names, or record of the interleaving is retained here.
"""


class Subject:
    def __init__(self, quotas=None):
        self.quotas = {} if quotas is None else dict(quotas)
        if any(type(v) is not int or v < 0 for v in self.quotas.values()):
            raise ValueError("nonnegative whole limits required")
        self.members = {}
        self.size = self.ones = self.capacity = 0
        self.available = 0
        self.candidates = None
        self.conflict = False
        self.installed = None
        self.has_zero = False

    def _fail(self):
        self.conflict = True
        self.available = self.candidates = 0
        self.installed = None

    def _filled(self):
        # This can run before there is any zero to locate.
        for kind, places in self.members.items():
            if places.bit_count() <= self.quotas.get(kind, 1):
                self.available &= ~places

    def add(self, token):
        if len(token) != 1 or token not in "01ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            raise ValueError("one arrival mark or one bit expected")
        if token == "0":
            if self.has_zero:
                raise ValueError("second zero is outside this receiver's domain")
            self.has_zero = True
        if self.conflict:
            return
        if token == "1":
            self.ones += 1
            if self.ones > self.capacity:
                self._fail()
                return
            if self.ones == self.capacity:
                self._filled()
        elif token == "0":
            self.candidates = self.available
        else:
            places = self.members.get(token, 0)
            if places.bit_count() < self.quotas.get(token, 1):
                self.capacity += 1
            bit = 1 << self.size
            self.members[token] = places | bit
            self.available |= bit
            self.size += 1
        if self.candidates is not None:
            self.candidates &= self.available
            if not self.candidates:
                self._fail()
            elif self.candidates.bit_count() == 1 and self.installed is None:
                self.installed = self.candidates.bit_length() - 1

    def compare(self, bank):
        if self.installed is None:
            return None
        return bank.fetch(self.installed) == 0

    def future(self):
        """An examiner's read of current state, never used to update or act."""
        if self.candidates is None:
            return None
        fixed = singles = 0
        for kind, places in self.members.items():
            here = self.candidates & places
            if places.bit_count() > self.quotas.get(kind, 1):
                fixed |= here
            if here.bit_count() == 1:
                singles |= here
        if fixed:
            return fixed if fixed.bit_count() == 1 else 0
        return singles
