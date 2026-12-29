"""A finite, uniform join on partial maps. No actual data enter the compiler."""
from functools import cache
from itertools import product
from parts import D, MASKS, ORDERS, ZERO, Table

HOLE = "-"
BAD = "!"
MAPS = tuple(map("".join, product(D + HOLE, repeat=len(D)))) + (BAD,)
BLANK = HOLE * len(D)


def combine(left, right):
    """The two lists now have the same coordinate system."""
    if BAD in (left, right):
        return BAD
    out = []
    for a, b in zip(left, right, strict=True):
        if a != b and HOLE not in (a, b):
            return BAD
        out.append(b if a == HOLE else a)
    return "".join(out)


def transport(table, places):
    """Send both ends of every reported arrow to the proposed positions."""
    if table == BAD:
        return BAD
    out = [HOLE] * len(D)
    for i, v in enumerate(table):
        if v != HOLE:
            out[int(places[i])] = places[int(v)]
    return "".join(out)


@cache
def local(mode):
    """Same edge collection on each side. A request can start after collection."""
    t = Table()
    for m in MAPS:
        for x, y in product(D, repeat=2):
            one = [HOLE] * len(D)
            one[int(x)] = y
            t.add(m, ("edge", x+y), combine(m, one))
        if mode == "P":
            for w in MAPS:
                t.add(m, ("other", w), m, ("joined", combine(m, w)))
        for p in ORDERS:
            mapped = transport(m, p)
            if mode == "W":
                t.add(m, ("try", p), m + "/" + p, ("chosen", p))
                t.add(m + "/" + p, None, m, ("send", mapped))
            if mode == "M":
                t.add(m, ("try", p), m, ("send", mapped))
    return t.program(BLANK)


@cache
def enumerate_places():
    """Depth-first enumeration by extending a prefix and trying unused places.

    The generator has no access to observed arrows. Each branch, including
    impossible placements, is offered to the merger. Both generators use
    the very same local transition table. A stop restores the empty prefix.
    """
    t = Table()
    t.add("start", ("next", "+"), "grow/")
    prefixes = sorted({p[:j] for p in ORDERS for j in range(len(D)+1)})
    for prefix in prefixes:
        if len(prefix) == len(D):
            t.add("grow/"+prefix, None, "given/"+prefix, ("try", prefix))
            t.add("given/"+prefix, ("next", "+"), "back/"+prefix)
        else:
            first = next(x for x in D if x not in prefix)
            t.add("grow/"+prefix, None, "grow/"+prefix+first)
        if prefix:
            rest, last = prefix[:-1], prefix[-1]
            new = next((x for x in D if x > last and x not in rest), None)
            t.add("back/"+prefix, None,
                  "grow/"+rest+new if new is not None else "back/"+rest)
        else:
            t.add("back/", None, "start", ("stop", "+"))
    return t.program()


@cache
def test_numbers():
    """For the current word placement, accumulate possible number placements."""
    t = Table()
    for pw in MAPS:
        t.add("start", ("first", pw), pw + "/0", ("next", "+"))
        for yes in "01":
            before = pw + "/" + yes
            for m in MAPS:
                ok = combine(pw, m) != BAD
                t.add(before, ("also", m), pw + "/" + ("1" if ok else yes), ("next", "+"))
            t.add(before, ("stop", "+"), "start", ("survives", yes))
    return t.program()


@cache
def pending():
    t = Table()
    for p in ORDERS:
        t.add("start", ("word", p), p)
        t.add(p, ("answer", "0"), "start", ("option", "skip"))
        t.add(p, ("answer", "1"), "start", ("option", p))
    return t.program()


@cache
def collect():
    """The capacity for six places in a set is supplied. It starts empty."""
    t = Table()
    for mask in MASKS:
        for i, p in enumerate(ORDERS):
            t.add(mask, ("option", p), mask[:i]+"1"+mask[i+1:], ("next", "+"))
        t.add(mask, ("option", "skip"), mask, ("next", "+"))
        t.add(mask, ("stop", "+"), "done", ("result", mask))
    return t.program(ZERO)


def install(g):
    for v in "PWM":
        g.add(v, local(v))
    for k in ("words", "numbers"):
        g.add(k, enumerate_places())
    g.add("test", test_numbers())
    g.add("pending", pending())
    g.add("keep", collect())
    for arc in (
        ("words", "try", "W", "try"), ("words", "stop", "keep", "stop"),
        ("W", "chosen", "pending", "word"), ("W", "send", "P", "other"),
        ("P", "joined", "test", "first"), ("test", "next", "numbers", "next"),
        ("numbers", "try", "M", "try"), ("numbers", "stop", "test", "stop"),
        ("M", "send", "test", "also"), ("test", "survives", "pending", "answer"),
        ("pending", "option", "keep", "option"), ("keep", "next", "words", "next")
    ):
        g.wire(*arc)
