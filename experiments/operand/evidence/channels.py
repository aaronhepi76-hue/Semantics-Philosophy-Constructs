"""Fixed local programs. A record is prepared before either later input arrives."""
from functools import cache
import hashlib
from itertools import product
from pathlib import Path
import sys

HOST = Path(__file__).resolve().parents[2] / "one-machine/evidence"
if hashlib.sha256((HOST / "host.py").read_bytes()).hexdigest() != (
        "d4b2852c46adc0d034d10b7bbdc8efea28d721e95fcbd7b0979b98fd904c9e36"):
    raise RuntimeError("expected the original interpreter")
sys.path.insert(0, str(HOST))
from host import Engine, Program, Row

BITS = "01"
RELATIVE = ("compare-first", "reference-first")
WIDTH = {"single": 1, "originals": 2, "address": 3, **dict.fromkeys(RELATIVE, 2)}


def flip(x):
    return "10"[int(x)]


def diff(x, y):
    return str(int(x) ^ int(y))


def cells(kind):
    return tuple("store" + i + str(j) for i in BITS for j in range(WIDTH[kind]))


class Table:
    def __init__(self):
        self.rows = {}
        self.want = set()

    def insert(self, before, incoming, after, send=None):
        key = before, "", incoming
        assert key not in self.rows
        self.rows[key] = Row(after, "", 0, send)
        if incoming is not None:
            self.want.add(before)

    def program(self):
        return Program("start", self.want, self.rows)


@cache
def distribute(count, reverse_second=False):
    """Duplicate a bit in a fixed order. One outlet can have an inverter."""
    t = Table()
    for x in BITS:
        for i in range(count):
            before = "start" if i == 0 else f"pass{i}/" + x
            after = "done" if i+1 == count else f"pass{i+1}/" + x
            send = flip(x) if i == 1 and reverse_second else x
            t.insert(before, ("bit", x) if i == 0 else None, after, (str(i), send))
    return t.program()


@cache
def driver(index):
    t = Table()
    for x in BITS:
        t.insert("start", ("x", x), "active" if x == index else "inactive")
    for y in BITS:
        t.insert("active", ("y", y), "done", ("setting", y))
        t.insert("inactive", ("y", y), "done", ("setting", "idle"))
    return t.program()


@cache
def combine(operation):
    """Read two named ports once, in either order. No global inspection."""
    t = Table()
    alphabet = tuple(BITS) + (("idle",) if operation == "drivers" else ())
    for port, value in product(BITS, alphabet):
        hold = port + "/" + value
        t.insert("start", (port, value), hold)
        for next_value in alphabet:
            a, b = (value, next_value) if port == "0" else (next_value, value)
            if operation == "drivers":
                if (a == "idle") == (b == "idle"):
                    continue
                result = a if b == "idle" else flip(b)
            else:
                assert operation == "xor"
                result = diff(a, b)
            t.insert(hold, (flip(port), next_value), "done", ("out", result))
    return t.program()


@cache
def store():
    t = Table()
    for x in BITS:
        full = "full/" + x
        t.insert("start", ("put", x), full)
        t.insert(full, ("pull", "read"), "spent", ("output", x))
        # Only the examiner can replace a sealed entry. No program is wired here.
        for b in BITS:
            t.insert(full, ("replace", b), "full/" + b)
    return t.program()


@cache
def reader(mode):
    """One fresh selector. The final line carries one unmasked bit in all cases."""
    t = Table()
    for s in BITS:
        t.insert("start", ("choose", s), "first/" + s, (s + "0", "read"))
        for b in BITS:
            incoming = (s + "0", b)
            if mode == "single":
                t.insert("first/" + s, incoming, "done", ("answer", b))
                continue
            pos = s + ("2" if mode == "address" and b == "1" else "1")
            hold = "second/" + s + b
            t.insert("first/" + s, incoming, hold, (pos, "read"))
            for y in BITS:
                d = y if mode == "address" else diff(b, y)
                t.insert(hold, (pos, y), "done", ("answer", d))
    return t.program()


@cache
def valve():
    t = Table()
    for on in BITS:
        t.insert("start", ("contact", on), "arm/" + on)
        for b in BITS:
            side = "right" if on == b == "1" else "left"
            t.insert("arm/" + on, ("test", b), "done", ("aim", side))
    return t.program()


@cache
def sites(contents):
    t = Table()
    for i, side in enumerate(("left", "right")):
        t.insert("start", ("aim", side), side, ("contact", contents[i]))
    return t.program()


def downstream(g, kind, contents):
    # The later reader for both relative programs and the originals is identical.
    mode = "two" if WIDTH[kind] == 2 else kind
    g.add("reader", reader(mode))
    g.add("valve", valve())
    g.add("sites", sites(contents))
    g.wire("reader", "answer", "valve", "test")
    g.wire("valve", "aim", "sites", "aim")
    for c in cells(kind):
        g.add(c, store())
        g.wire("reader", c[-2:], c, "pull")
        g.wire(c, "output", "reader", c[-2:])


def sources(g, kind):
    """Fixed installation. No values of inputs, settings, cues or sites here."""
    for i in BITS:
        cell = "store" + i
        a, b = "first" + i, "second" + i
        if kind == "single":
            g.add(b, combine("drivers"))
            g.wire(b, "out", cell + "0", "put")
            for j in BITS:
                g.add(a+j, driver(j))
                g.wire(a+j, "setting", b, j)
            targets = {x: [(a+j, x) for j in BITS] for x in "xy"}
        elif kind in RELATIVE:
            g.add(a, combine("xor"))
            g.add(b, combine("xor"))
            g.wire(a, "out", b, "0")
            g.wire(b, "out", cell + "1", "put")
            old_first = kind == "compare-first"
            targets = {"x": [(a, "0")],
                       "y": [(a if old_first else b, "1")],
                       "r": [(cell + "0", "put"), (b if old_first else a, "1")]}
        else:
            targets = {"x": [(cell+"0", "put")], "y": [(cell+"1", "put")]}
            if kind == "address":
                targets["y"].append((cell+"2", "put"))
        for x, paths in targets.items():
            g.add(x+i, distribute(len(paths), kind == "address" and x == "y"))
            for j, (who, pin) in enumerate(paths):
                g.wire(x+i, str(j), who, pin)
