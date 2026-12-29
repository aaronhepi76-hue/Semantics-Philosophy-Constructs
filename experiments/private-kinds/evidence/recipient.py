"""Three local senses, a pattern-only integrator and a separate physical use."""
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / "incomplete-inlets" / "evidence"
old_rail = (OLD / "rail.py").read_bytes()
if (sha256(old_rail).hexdigest() != "906e82dc2fedbd3aaf63c9a1199edd7d1e84e6710f230fe4bb4307f80d2e430f"
    or sha256((OLD / "apparatus.py").read_bytes()).hexdigest() !=
        "5db2fe471ec2c90c8ff0f13d34f8ffcbd0e1183e7adba73a8995f6618b62eed6"
    or old_rail.replace(b"TOTALS = tuple(map(str, range(10)))",
                        b"TOTALS = tuple(map(str, range(25)))") != (HERE / "wider.py").read_bytes()):
    raise ValueError("unexpected change to the earlier transducers or the rail")
sys.path.insert(1, str(OLD))
from apparatus import evaluate, transduce
from wider import Rail
from kinds import Receiver


def digit(text):
    if (type(text) is not str or len(text) != 4 or text[:2] != "n("
            or text[-1] != ")" or text[2] not in "01234"):
        raise ValueError("one numeral from zero through four required")
    return text[2]


class Arithmetic:
    """No access to physical coordinates, language or the source's state."""

    def __init__(self):
        self.previous = 0
        self.count = self.total = 0

    def compose(self, text, connected=True):
        return digit(text) + "+" + str(self.previous if connected else 0)

    def receive(self, sequence):
        if not 1 <= len(sequence) <= 2 or any(type(v) is not int or v not in range(6)
                                                for v in sequence):
            raise ValueError("bounded evaluation samples required")
        self.count += 1
        self.total += sequence[-1]
        self.previous = sequence[-1] % 2
        return ("even", "odd")[self.previous]

    def contact(self, text, replacement=None, connected=True):
        term = self.compose(text, connected)
        emitted = evaluate(term)
        received = emitted if replacement is None else emitted[:-1]+(replacement,)
        mark = self.receive(received)
        # For inspection. None of this dictionary is retained or sent to the rail.
        return dict(external=text, term=term, emitted=emitted, received=received, mark=mark)


class Speech:
    def __init__(self):
        self.words = []
        self.subject = None

    def receive(self, word):
        if word in ("up", "down"):
            result = "direction"
            self.subject = len(self.words)
        elif word == "please":
            result = "courtesy"
        elif word in ("move", "it", "now"):
            result = "other"
        else:
            raise ValueError("unknown word")
        self.words.append(word)
        return result

    def sign(self):
        return {("please", "move", "it", direction, "now"): sign
                for direction, sign in (("up", 1), ("down", -1))}.get(tuple(self.words))


@dataclass(frozen=True, slots=True)
class Operands:
    positions: tuple
    sign: int
    amount: int


def reference(outcomes):
    if len(outcomes) == 1 and None not in outcomes:
        index, = outcomes
        return index + 1
    return None


def seal(private, offered):
    return json.dumps([private.positions, private.sign, private.amount, reference(offered)])


def start(packet):
    positions, sign, amount, entry = json.loads(packet)
    return Rail(tuple(positions), sign, amount, entry)


class Machine:
    def __init__(self, cap):
        self.integrator = Receiver(cap)
        self.speech = Speech()
        self.arithmetic = Arithmetic()
        self.positions = []

    def take(self, pin, raw, replacement=None, connected=True):
        report = None
        if pin == "A":
            mark, site = transduce(raw)
            if mark is None:
                return
            self.positions.append(site)
        elif pin == "B":
            mark = self.speech.receive(raw)
        elif pin == "C":
            report = self.arithmetic.contact(raw, replacement, connected)
            mark = report["mark"]
        else:
            raise ValueError("unwired private inlet")
        self.integrator.take(pin, mark)
        return report

    def operands(self):
        sign = self.speech.sign()
        if sign is None or self.arithmetic.count != 6 or not 2 <= len(self.positions) <= 8:
            raise ValueError("private inputs incomplete")
        return Operands(tuple(self.positions), sign, self.arithmetic.total)

    def calculate(self):
        if self.speech.subject is None:
            raise ValueError("no direction to relate")
        return self.integrator.partners("B", self.speech.subject, "A")


def integrated(deliveries):
    """A single routine shares the sensors and general comparison. No motor."""
    state = Machine(8)
    for pin, data in deliveries:
        state.take(pin, data)
    private = state.operands()
    index = reference(state.calculate())
    if index is None:
        return (None, None)
    value = private.positions[index-1]
    return (value + private.sign*private.amount, value)
