"""Three bounded transducers, a mark-only comparison and a separate rail.

A sample of the field is a 32-cell strip of intensities. A spoken input is
represented by a word. A mathematical input has exactly two printed digits
with an operator between them. None has an external moment number.
"""
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import sys

PRIOR = Path(__file__).resolve().parents[2] / "one-machine" / "evidence"
if sha256((PRIOR / "host.py").read_bytes()).hexdigest() != (
        "d4b2852c46adc0d034d10b7bbdc8efea28d721e95fcbd7b0979b98fd904c9e36"):
    raise ValueError("different interpreter")
sys.path.insert(1, str(PRIOR))
from inlets import Receiver
from selection import current, Relation
from rail import Rail


def transduce(strip):
    """Levels 0 and 1 cannot excite a cell. More than one active cell is invalid."""
    if len(strip) != 32 or any(type(x) is not int or not 0 <= x <= 7 for x in strip):
        raise ValueError("expected a 32-cell strip with intensities 0 through 7")
    active = [p for p, x in enumerate(strip) if x >= 2]
    if not active:
        return None, None
    if len(active) != 1:
        raise ValueError("more than one active site")
    p, = active
    return "abc"[(strip[p] - 2)//2], p


def evaluate(term):
    """A bounded lens reads glyphs, the evaluator changes one unit at a time."""
    digits = "0123456789"
    if (type(term) is not str or len(term) != 3 or term[0] not in digits
            or term[2] not in digits or term[1] not in "+-"):
        raise ValueError("expected a digit, + or -, and a digit")
    n, change, times = int(term[0]), (1 if term[1] == "+" else -1), int(term[2])
    states = [n]
    for _ in range(times):
        states.append(states[-1] + change)
    return tuple(states)


WORDS = {"please": "c", "now": "c", "add": "a", "subtract": "a", "it": "b"}
GRAMMAR = {form: sign for action, sign in (("add", 1), ("subtract", -1))
           for form in (("please", action, "now"), (action, "it", "now"))}


class Field:
    def __init__(self):
        self.entries = []

    def receive(self, strip):
        mark, location = transduce(strip)
        if mark == "a":
            self.entries.append(location)
        return mark


class Speech:
    def __init__(self):
        self.words = []

    def receive(self, word):
        if word not in WORDS:
            raise ValueError("word outside the grammar's vocabulary")
        self.words.append(word)
        return WORDS[word]

    def sign(self):
        return GRAMMAR.get(tuple(self.words))


class Arithmetic:
    def __init__(self):
        self.total = self.delivered = 0

    def receive(self, term):
        value = evaluate(term)[-1]
        mark = {3: "b", 2: "c"}.get(value)
        if mark is not None:
            self.delivered += 1
            self.total += value
        return mark


@dataclass(frozen=True, slots=True)
class Handover:
    positions: tuple
    sign: int
    total: int
    reference: int | None

    def packet(self):
        # All fields are finite integers, a tuple of integers, or null.
        return json.dumps([self.positions, self.sign, self.total, self.reference])

    @classmethod
    def unpack(cls, encoded):
        cells, sign, total, slot = json.loads(encoded)
        return cls(tuple(cells), sign, total, slot)

    def connect(self):
        return Rail(self.positions, self.sign, self.total, self.reference)


class Apparatus:
    def __init__(self, cap):
        self.field, self.speech, self.math = Field(), Speech(), Arithmetic()
        self.units = {"A": self.field, "B": self.speech, "C": self.math}
        self.organiser = Receiver(cap)
        self.target = None
        self.link = Relation("pending")

    def deliver(self, inlet, raw):
        mark = self.units[inlet].receive(raw)
        if mark is None:
            return self.link
        o = self.organiser
        o.take(inlet, mark)
        if o.links is None:
            self.link = Relation("conflict")
        else:
            if inlet == "B" and mark == "a":
                self.target = len(o.words["B"]) - 1
            if self.target is not None:
                self.link = current(o, "B", self.target, "A")
        return self.link

    def ready(self):
        return (self.speech.sign() is not None and self.math.delivered == 3
                and 2 <= len(self.field.entries) <= 8)

    def transfer(self):
        if not self.ready():
            raise ValueError("private inputs for the movement have not arrived")
        return Handover(tuple(self.field.entries), self.speech.sign(),
                        self.math.total, self.link.reference).packet()

    def value_only(self):
        # A different duty. A common value can work without a single address.
        if self.ready():
            value = self.link.common_value(self.field.entries)
            if value is not None:
                return value + self.speech.sign() * self.math.total
        return None


def integrated(deliveries, cap):
    """Single ordinary procedure. No packet. Same mark-only calculation."""
    field, speech, maths = Field(), Speech(), Arithmetic()
    inputs = {"A": field, "B": speech, "C": maths}
    organiser = Receiver(cap)
    action = None
    for inlet, raw in deliveries:
        mark = inputs[inlet].receive(raw)
        if mark is not None:
            organiser.take(inlet, mark)
            if inlet == "B" and mark == "a" and organiser.links is not None:
                action = len(organiser.words["B"]) - 1
    if (action is None or organiser.links is None or speech.sign() is None
            or maths.delivered != 3 or not 2 <= len(field.entries) <= 8):
        return None, None
    reference = current(organiser, "B", action, "A").reference
    if reference is None:
        return None, None
    value = field.entries[reference-1]
    return value + speech.sign() * maths.total, field.entries[reference-1]
