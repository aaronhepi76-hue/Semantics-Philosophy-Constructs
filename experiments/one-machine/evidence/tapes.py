"""Compare the interpreter with absolute tapes after every action (plan §2).

The two descriptions share the supplied program and the examiner's choices.
Only the examiner sees names, wiring and full configurations. No program
can ask for any of them. Run with python3 -ISB tapes.py.
"""

from collections import Counter
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from host import Program, Row, Engine


class Tape:
    """Absolute integer positions. Moving never shifts or copies cells."""

    def __init__(self, program, inscription, left=()):
        self.state = program.start
        self.receive = set(program.receive)
        self.rules = {key: (r.state, r.write, r.move, r.send)
                      for key, r in program.rows.items()}
        cells = enumerate((*left, *inscription), start=-len(left))
        self.cells = {i: s for i, s in cells if s}
        self.head = 0
        self.pending = []

    def view(self):
        relative = {i - self.head: s for i, s in self.cells.items()}
        return self.state, relative, tuple(self.pending)

    def instruction(self):
        incoming = None
        if self.state in self.receive:
            if not self.pending:
                return None
            incoming = self.pending[0]
        return self.rules.get((self.state, self.cells.get(self.head, ""), incoming))

    def step(self):
        rule = self.instruction()
        if rule is None:
            return None
        incoming = self.pending.pop(0) if self.state in self.receive else None
        self.state, write, move, send = rule
        if write:
            self.cells[self.head] = write
        else:
            self.cells.pop(self.head, None)
        self.head += move
        return incoming, send


class Comparison:
    """Drive separate configurations in lockstep. Only removal can be refused
    among the edits used here. Compare even after a refusal or blocked step.
    """

    def __init__(self, counts):
        self.counts = counts
        self.counts["histories"] += 1
        self.engine = Engine()
        self.live = {}
        self.wires = {}
        self.outside = []
        self.check()

    def check(self):
        self.counts["configurations"] += 1
        assert set(self.engine.names) == set(self.live)
        assert self.engine.wires == self.wires
        for name, tape in self.live.items():
            assert self.engine.view(name) == tape.view(), (name, tape.view())
            assert self.engine.enabled(name) == (tape.instruction() is not None)

    def edit(self, action, name, *args, **kwargs):
        match action:
            case "add":
                assert name not in self.live
                self.live[name] = Tape(*args, **kwargs)
            case "wire":
                outlet, target, pin = args
                assert name in self.live and target in self.live
                assert (name, outlet) not in self.wires
                self.wires[name, outlet] = target, pin
            case "unwire":
                del self.wires[name, args[0]]
            case "offer":
                self.live[name].pending.append(args)
            case "change":
                self.live[name].pending[0] = args
            case "remove":
                connected = any(name in (s, t) for (s, _), (t, _) in self.wires.items())
                if connected or self.live[name].pending:
                    try:
                        self.engine.remove(name)
                    except ValueError:
                        self.counts["refused removals"] += 1
                        self.check()
                        return
                    raise AssertionError(("forbidden removal", name))
                del self.live[name]
            case _:
                raise ValueError(action)
        getattr(self.engine, action)(name, *args, **kwargs)
        self.counts["edits"] += 1
        self.check()

    def step(self, name):
        tape = self.live[name]
        before, symbol = tape.state, tape.cells.get(tape.head, "")
        expected = tape.step()
        to = None
        if expected is not None:
            incoming, send = expected
            if send is not None:
                outlet, letter = send
                to = self.wires.get((name, outlet))
                if to is not None:
                    target, pin = to
                    self.live[target].pending.append((pin, letter))
            expected = incoming, send, to
        event = self.engine.step(name)
        actual = None if event is None else (event.incoming, event.send, event.to)
        assert actual == expected, (name, actual, expected)
        if event is None:
            self.counts["blocked attempts"] += 1
        else:
            assert (event.part, event.before, event.symbol, event.after) == (
                name, before, symbol, tape.state)
            self.counts["moves"] += 1
            if event.send and event.to is None:
                self.outside.append((name, *event.send))
        self.check()


def crossings(counts):
    # The pin specifies motion, the letter specifies the new inscription.
    # Emit the old symbol, so a displaced read is also visible outside.
    directions = {"left": -1, "stay": 0, "right": 1}
    writes = {"erase": "", "mark": "x"}
    actions = list(product(directions, writes))
    writer = Program("go", {"go"}, {
        ("go", old, (pin, letter)): Row("go", writes[letter], directions[pin],
                                       ("saw", old or "blank"))
        for old in ("", "a", "b", "x") for pin, letter in actions
    })
    for sequence in product(actions, repeat=4):
        for padding in ((), ("", "")):
            run = Comparison(counts)
            run.edit("add", "W", writer, ("a", "", "b") + padding,
                     left=padding + ("b", "a"))
            for arrival in sequence:
                run.edit("offer", "W", *arrival)
                run.step("W")


def deliveries(counts):
    relay = Program("ready", {"ready"}, {
        ("ready", old, ("in", s)): Row("ready", s, 0, ("out", s))
        for old in ("", "a", "b") for s in "ab"
    })
    run = Comparison(counts)
    run.edit("add", "A", relay, ())
    run.step("A")  # empty
    run.edit("offer", "A", "in", "?")
    run.edit("offer", "A", "in", "b")
    run.step("A")  # invalid letter obstructs b
    run.edit("change", "A", "wrong", "a")
    run.step("A")  # valid letter, invalid pin
    run.edit("change", "A", "in", "a")
    run.edit("wire", "A", "out", "A", "in")
    run.step("A")  # consume a and append it behind b
    assert run.live["A"].pending == [("in", "b"), ("in", "a")]
    run.edit("unwire", "A", "out")
    run.edit("add", "B", relay, ())
    run.edit("wire", "A", "out", "B", "in")
    run.edit("remove", "B")  # incoming wire, empty queue
    run.step("A")
    run.edit("unwire", "A", "out")
    run.edit("add", "C", relay, ())
    run.edit("wire", "A", "out", "C", "in")
    run.step("A")
    run.edit("remove", "A")  # outgoing wire, empty queue
    run.edit("remove", "B")  # isolated but b already arrived
    run.step("C")
    run.step("B")
    run.edit("unwire", "A", "out")
    for name in "ABC":
        run.edit("remove", name)
    assert run.outside == [("C", "out", "a"), ("B", "out", "b")]

    # The first autonomous send must ignore the still pending second arrival.
    buffered = Program("take", {"take"}, {
        ("take", "", ("trigger", "a")): Row("give", "a", 0),
        ("take", "", ("trigger", "b")): Row("give", "b", 0),
        ("give", "a", None): Row("take", "", 0, ("out", "a")),
        ("give", "b", None): Row("take", "", 0, ("out", "b")),
    })
    schedules = {}
    for order in ("AB", "BA"):
        race = Comparison(counts)
        race.edit("add", "C", buffered, ())
        for name in "AB":
            race.edit("add", name, relay, ())
            race.edit("wire", name, "out", "C", "trigger")
            race.edit("offer", name, "in", name.lower())
        for name in order + "CCCC":
            race.step(name)
        schedules[order] = "".join(letter for _, _, letter in race.outside)
        assert schedules[order] == order.lower()
    return {"after moving A's outlet from B to C, consuming C first": run.outside,
            "C's output by order of senders": schedules}


# One finite program for all finite words over {a,b}. Starting on a blank
# tape, after j data receipts it has written exactly the first j letters at
# 0,...,j-1 and is on blank j. The end marker moves left once. Each emit
# step at a letter sends and erases it, then moves left. Thus after k sends
# the head is at n-1-k and the unreported prefix is intact. At k=n it reads
# blank -1 (also for the empty word), signals end and has no further rule.
REVERSE = Program("take", {"take"}, {
    ("take", "", ("in", "a")): Row("take", "a", 1),
    ("take", "", ("in", "b")): Row("take", "b", 1),
    ("take", "", ("in", "end")): Row("emit", "", -1),
    ("emit", "a", None): Row("emit", "", -1, ("out", "a")),
    ("emit", "b", None): Row("emit", "", -1, ("out", "b")),
    ("emit", "", None): Row("done", "", 0, ("out", "end")),
})


def reverse(counts, word):
    run = Comparison(counts)
    run.edit("add", "R", REVERSE, ())
    for letter in (*word, "end"):
        run.edit("offer", "R", "in", letter)
    for _ in range(2 * len(word) + 2):
        run.step("R")
    assert run.outside == [("R", "out", s) for s in (*reversed(word), "end")]
    assert run.live["R"].view() == ("done", {}, ())
    run.step("R")  # blocked at completion
    return [s for _, _, s in run.outside]


def main():
    moves, messages, words = Counter(), Counter(), Counter()
    crossings(moves)
    examples = deliveries(messages)
    selected = {}
    for n in range(9):
        for letters in product("ab", repeat=n):
            word = "".join(letters)
            output = reverse(words, word)
            if word in ("", "a", "aabab"):
                selected[word] = output
    longer = ["b" * 97, "abaabb" * 43]
    for word in longer:
        reverse(words, word)
    print(json.dumps({
        "four moves and writes, zero or two extra blanks at each end": moves,
        "deliveries and edits": messages,
        "observations": examples,
        "reverse": {"all words over a,b through length": 8,
                    "additional lengths": list(map(len, longer)),
                    "selected outputs including terminator": selected,
                    "comparisons": words},
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
