"""Compile finite local rules for one family of continuing shutter activities.

Each function builds a table before receiving any case values. Only the
interpreter runs it. No truth label or world record enters a local rule.
"""

from functools import lru_cache
from itertools import product

from host import Program, Row

BITS = ("0", "1")
PAIRS = ("00", "01", "10", "11")
MODES = ("different", "both")
USES = ("early", "late", "agreement")


def xor(x, y):
    return "1" if x != y else "0"


def both(x, y):
    return "1" if x == y == "1" else "0"


class Table:
    """A checked constructor for local rules."""
    def __init__(self):
        self.rows = {}
        self.receive = set()

    def row(self, state, incoming, new, send=None, *, see="", put="", move=0):
        if incoming is not None:
            self.receive.add(state)
        key = (state, see, incoming)
        if key in self.rows:
            raise ValueError(f"duplicate case {key!r}")
        self.rows[key] = Row(new, put, move, send)

    def finish(self):
        return Program("start", self.receive, self.rows)


@lru_cache(None)
def first():
    tab = Table()
    for x in BITS:
        held = "hold:" + x
        tab.row("start", ("contact", x), held)
        tab.row(held, ("order", "different"), held, ("set", x))
        tab.row(held, ("order", "both"), held, ("set", "0"))
    return tab.finish()


@lru_cache(None)
def words():
    tab = Table()
    for force in ("do", "quote"):
        tab.row("start", ("word", force), force)
    for mode in MODES:
        tab.row("quote", ("word", mode), "start")
        tab.row("do", ("word", mode), mode, ("one", mode))
        tab.row(mode, None, "start", ("two", mode))
    return tab.finish()


@lru_cache(None)
def shutter():
    tab = Table()
    for pin, other in (("one", "two"), ("two", "one")):
        for a in BITS:
            wait = "await:" + other + ":" + a
            tab.row("start", (pin, a), wait)
            for b in BITS:
                tab.row(wait, (other, b), "start", ("site", xor(a, b)))
    return tab.finish()


@lru_cache(None)
def field():
    tab = Table()
    for pair in PAIRS:
        tab.row("start", ("sites", pair), pair)
        for new in PAIRS:
            tab.row(pair, ("sites", new), new)
        for s in BITS:
            tab.row(pair, ("address", s), "start", ("return", pair[int(s)]))
    return tab.finish()


@lru_cache(None)
def mathematics():
    tab = Table()
    for x, y in product(BITS, repeat=2):
        for symbol, op in (("^", xor), ("&", both)):
            tab.row("start", ("term", x + symbol + y), "start", ("value", op(x, y)))
    return tab.finish()


@lru_cache(None)
def reader(use="early", integrated=False):
    """q is the original setting, r its return, t the current mark.

    On the first return, B writes the early answer at position 0 and goes
    to -1. Each later 'both' stores its new answer at -1. The choice of
    which cell to visit is an actual tape motion. The old operand pair q,r
    is still available in the control. Neither the direction nor A's bit
    is a local input. State names encode finite control, not oracle calls.
    """
    if use not in USES:
        raise ValueError("unknown use")
    tab = Table()
    for q in BITS:
        tab.row("start", ("contact", q), "first:" + q)
        tab.row("first:" + q, ("order", "different"), "initial:" + q, ("set", q))
        for r in BITS:
            old = q + r
            actual = ("reading", r)
            if integrated:
                tab.row("initial:" + q, actual, "ready:" + old + r, put=xor(q, r), move=-1)
            else:
                tab.row("initial:" + q, actual, "save:" + old, ("term", q + "^" + r))
                for e in BITS:
                    tab.row("save:" + old, ("answer", e), "ready:" + old + r, put=e, move=-1)

    for q, r in product(BITS, repeat=2):
        old = q + r
        wait = "listen:" + old
        for t in BITS:
            full = old + t
            ready = "ready:" + full
            tab.row(wait, ("reading", t), ready)
            tab.row(ready, ("order", "different"), wait, ("set", t))
            source = "late:" + full
            if integrated:
                tab.row(ready, ("order", "both"), source)
                later = [(None, xor(q, r))]
            else:
                tab.row(ready, ("order", "both"), source, ("term", q + "^" + r))
                later = [(("answer", b), b) for b in BITS]

            for incoming, late in later:
                if use == "late":
                    tab.row(source, incoming, "recent:" + full, put=late)
                elif use == "early":
                    tab.row(source, incoming, "saved:" + full, put=late, move=1)
                else:
                    # Read the saved cell, then use the original operands on agreement.
                    tab.row(source, incoming, "compare:" + full + late, put=late, move=1)
                    for e in BITS:
                        nxt = ("original:" if e == late else "saved:") + full
                        tab.row("compare:" + full + late, None, nxt,
                                see=e, put=e, move=-1 if e == late else 0)

            sites = {"early": ("saved",), "late": ("recent",),
                     "agreement": ("original", "saved")}[use]
            for site in sites:
                for symbol in BITS:
                    operand = xor(q, r) if site == "original" else symbol
                    direction = -1 if site == "saved" else 0
                    if integrated:
                        new = "inside:" + old + both(operand, t)
                        out = None
                    else:
                        new = "clear:" + old
                        out = ("term", operand + "&" + t)
                    tab.row(site + ":" + full, None, new, out,
                            see=symbol, put=symbol, move=direction)

        # Clear only the late cell. The head is ready there for the next use.
        for l in BITS:
            if integrated:
                for v in BITS:
                    tab.row("inside:" + old + v, None, wait, ("set", v), see=l)
            else:
                tab.row("clear:" + old, None, "result:" + old, see=l)
        if not integrated:
            for value in BITS:
                tab.row("result:" + old, ("answer", value), wait, ("set", value))
    return tab.finish()
