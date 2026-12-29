"""Finite programs for unlabelled pair contacts. No operator reads another's state."""
from functools import lru_cache
import hashlib
from itertools import combinations, product
from pathlib import Path
import sys

HOST = Path(__file__).resolve().parents[2] / "one-machine/evidence"
if hashlib.sha256((HOST / "host.py").read_bytes()).hexdigest() != (
        "d4b2852c46adc0d034d10b7bbdc8efea28d721e95fcbd7b0979b98fd904c9e36"):
    raise RuntimeError("this study uses the preceding, unchanged interpreter")
sys.path.insert(0, str(HOST))
from host import Engine, Program, Row

BITS = ("0", "1")
MASKS = ("-", "0", "1", "?")
OLD = ("first", "second")
LATE = OLD + ("fresh", "ends")
# Neither an old nor the fresh pair shares sites with the comparisons.
SEPARATE = ("UV", "WX", "YZ")


def union(mask, bit):
    return bit if mask in ("-", bit) else "?"


def direction(mask):
    return {"0": "left", "1": "right", "?": "open", "-": "conflict"}[mask]


def apply(returned, law):
    if law not in BITS:
        return direction(law)
    return "left" if returned == law else "right"


def edge(pair):
    if len(pair) != 2 or pair[0] == pair[1]:
        raise ValueError("two different handles are required")
    return "".join(sorted(pair))


class Rules:
    def __init__(self):
        self.rows = {}
        self.recv = set()

    def add(self, state, message, after, output=None):
        if message is not None:
            self.recv.add(state)
        key = (state, "", message)
        if key in self.rows:
            raise ValueError("repeated row")
        self.rows[key] = Row(after, "", 0, output)

    def done(self, first="start"):
        return Program(first, self.recv, self.rows)


def partitions(size, q, prefix=()):
    """Use an existing kind or the next unused one. No special first mark."""
    if size == len(prefix):
        yield prefix
        return
    for i in range(min(q, max(prefix, default=-1) + 2)):
        yield from partitions(size, q, prefix + (i,))


@lru_cache(None)
def alternative(sites, permitted, layout, law, final):
    """One partition under one possible law. Elimination persists between passes."""
    tab = Rules()
    mark = dict(zip(sites, layout, strict=True))
    ac = str(int(mark["A"] != mark["C"]))
    for pair, signal, laws, ends in product(permitted, BITS, MASKS, MASKS):
        data = pair + signal
        expected = law if mark[pair[0]] == mark[pair[1]] else str(1-int(law))
        for state in ("possible", "excluded"):
            keep = state == "possible" and expected == signal
            updated = union(laws, law) + union(ends, ac) if keep else laws + ends
            # Only the sets of possible conventions and AC relations leave the chain.
            tab.add(state, ("in", data + laws + ends), "possible" if keep else "excluded",
                    ("out", updated if final else data + updated))
    return tab.done("possible")


@lru_cache(None)
def source(letters, law):
    """Outside instrument. The agreement signal and marks are kept here."""
    tab = Rules()
    marks = dict(letters)
    for i, j in combinations(sorted(marks), 2):
        actual = law if marks[i] == marks[j] else str(1-int(law))
        tab.add("start", ("aim", i+j), "start", ("return", actual))
    return tab.done()


@lru_cache(None)
def cycle(order):
    """One pending comparison. The order is supplied, not inferred."""
    tab = Rules()
    tab.add("start", ("trigger", "begin"), "old0", ("aim", SEPARATE[0]))
    for index in (0, 1):
        for bit in BITS:
            tab.add(f"old{index}", ("contact", bit), f"again{index}", (OLD[index], bit))
    tab.add("again0", None, "old1", ("aim", SEPARATE[1]))
    tab.add("again1", None, "seen1", ("aim", order[0]))
    for i, pair in enumerate(order, 1):
        for bit in BITS:
            tab.add(f"seen{i}", ("contact", bit), f"wait{i}", ("evidence", pair+bit+"--"))
        for law, ends in product(MASKS, repeat=2):
            msg = ("summary", law+ends)
            if i < len(order):
                tab.add(f"wait{i}", msg, f"seen{i+1}", ("aim", order[i]))
            else:
                tab.add(f"wait{i}", msg, "send:" + law, ("ends", ends))
    for law in MASKS:
        tab.add("send:" + law, None, "again:" + law, ("to1", law))
        tab.add("again:" + law, None, "third:" + law, ("to2", law))
        tab.add("third:" + law, None, "finished", ("to3", law))
    tab.add("finished", ("later", "act"), "wait-fresh", ("aim", SEPARATE[2]))
    for raw in BITS:
        tab.add("wait-fresh", ("contact", raw), "done", ("new", raw))
    return tab.done()


@lru_cache(None)
def old_reader():
    tab = Rules()
    for raw in BITS:
        tab.add("start", ("old", raw), "keep:" + raw)
        tab.add("keep:" + raw, ("cue", "use"), "pending:" + raw)
        for law in MASKS:
            act = apply(raw, law)
            tab.add("keep:" + raw, ("law", law), "ready:" + act)
            tab.add("pending:" + raw, ("law", law), "done", ("move", act))
    for state in MASKS:
        act = direction(state)
        tab.add("ready:" + act, ("cue", "use"), "done", ("move", act))
    return tab.done()


@lru_cache(None)
def new_reader():
    tab = Rules()
    tab.add("start", ("cue", "use"), "pending")
    for law in MASKS:
        tab.add("start", ("law", law), "ready:" + law)
        tab.add("ready:" + law, ("cue", "use"), "waiting:" + law, ("trigger", "act"))
        tab.add("pending", ("law", law), "waiting:" + law, ("trigger", "act"))
        for raw in BITS:
            tab.add("waiting:" + law, ("new", raw), "done", ("move", apply(raw, law)))
    return tab.done()


@lru_cache(None)
def endpoint_reader():
    tab = Rules()
    for v in MASKS:
        act = direction(v)
        tab.add("start", ("relation", v), act)
        tab.add(act, ("cue", "use"), "done", ("move", act))
    return tab.done()


@lru_cache(None)
def cue():
    tab = Rules()
    for value in LATE:
        tab.add("start", ("directive", value), "done", (value, "use"))
    return tab.done()


@lru_cache(None)
def look(bits):
    """Separate physical exposure. Only a direction reaches the contents."""
    tab = Rules()
    for i, side in enumerate(("left", "right")):
        tab.add("start", ("move", side), side, ("contact", bits[i]))
    for state in ("open", "conflict"):
        tab.add("start", ("move", state), state, ("status", state))
    return tab.done()


def outside(values, mismatches):
    """Three disjoint pairs with independently specified relations."""
    marks = dict(values)
    if set(SEPARATE[0] + SEPARATE[1] + SEPARATE[2]) & set(marks):
        raise ValueError("overlapping terminals")
    for pair, mismatch in zip(SEPARATE, mismatches, strict=True):
        marks[pair[0]], marks[pair[1]] = 0, int(mismatch)
    return tuple(sorted(marks.items()))


def install(g, order, q):
    """No outside mark or signal convention occurs among these arguments."""
    permitted = tuple(sorted(set(order)))
    sites = tuple(sorted(set("".join(permitted))))
    assert {"A", "C"} <= set(sites)
    g.add("cycle", cycle(order))
    g.wire("cycle", "aim", "meter", "aim")
    g.wire("meter", "return", "cycle", "contact")
    g.add("directive", cue())
    for i, who in enumerate(OLD):
        g.add(who, old_reader())
        g.wire("cycle", who, who, "old")
        g.wire("cycle", "to" + str(i+1), who, "law")
    g.add("fresh", new_reader())
    g.wire("cycle", "to3", "fresh", "law")
    g.wire("cycle", "new", "fresh", "new")
    g.wire("fresh", "trigger", "cycle", "later")
    g.add("ends", endpoint_reader())
    g.wire("cycle", "ends", "ends", "relation")
    for who in LATE:
        g.wire("directive", who, who, "cue")
        g.wire(who, "move", "look", "move")

    # Each alternative has identical ports, one incoming and one outgoing.
    cases = tuple(product(partitions(len(sites), q), BITS))
    previous = "cycle", "evidence"
    names = {}
    for i, (layout, law) in enumerate(cases):
        here = f"case{i}"
        names[here] = layout, law
        g.add(here, alternative(sites, permitted, layout, law, i+1 == len(cases)))
        g.wire(*previous, here, "in")
        previous = (here, "out")
    g.wire(*previous, "cycle", "summary")
    return names
