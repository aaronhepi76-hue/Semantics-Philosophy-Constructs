"""Publish once, then handle one directive at a time on the sealed stores."""
from functools import cache
from itertools import product

from parts import D, MASKS, ORDERS, Table

SITES = tuple(map("".join, product("01", repeat=len(D))))


def _project(mask, word):
    sites = {order[int(word)] for order, bit in zip(ORDERS, mask) if bit == "1"}
    return "".join("1" if site in sites else "0" for site in D)


@cache
def _publisher():
    t = Table()
    for mask in MASKS:
        state, incoming = "start", ("mask", mask)
        for word in D:
            after = word + mask
            t.add(state, incoming, after, (word, _project(mask, word)))
            state, incoming = after, None
        t.add(state, None, "done", ("joint", mask))
    return t.program()


@cache
def _cell():
    t = Table()
    for sites in SITES:
        t.add("empty", ("put", sites), sites)
    for state in ("empty", *SITES):
        t.add(state, ("get", "read"), state, ("value", state))
    return t.program("empty")


@cache
def _joint():
    """A point restricts just this read. The original relation survives."""
    t = Table()
    for mask in MASKS:
        t.add("empty", ("put", mask), mask)
    for word, site in product(D, repeat=2):
        given = ("given", word + site)
        t.add("empty", given, "empty", ("subset", "empty"))
        for mask in MASKS:
            subset = "".join(bit if order[int(word)] == site else "0"
                             for order, bit in zip(ORDERS, mask))
            t.add(mask, given, mask, ("subset", subset))
    return t.program("empty")


def _address(sites):
    if sites == "empty":
        return "empty"
    if "1" not in sites:
        return "conflict"
    if sites.count("1") > 1:
        return "open"
    return D[sites.index("1")]


def _look(t, state, incoming, sites):
    address = _address(sites)
    outlet = "aim" if address in D else "status"
    t.add(state, incoming, "start", (outlet, address))


@cache
def _service():
    t = Table()
    for word in D:
        t.add("start", ("look", word), "look", (word, "read"))
    for sites in ("empty", *SITES):
        _look(t, "look", ("value", sites), sites)

    # Request both settings in order, stopping at the first unusable one.
    # Only the first site reaches the motor. Retain the second for comparison.
    for first, second in product(D, repeat=2):
        t.add("start", ("check", first + second), "first" + second, (first, "read"))
    for digit in D:
        for sites in ("empty", *SITES):
            value, address = ("value", sites), _address(sites)
            if address in D:
                t.add("first" + digit, value, "second" + address, (digit, "read"))
                t.add("second" + digit, value, "expect" + address, ("probe", digit))
            else:
                for stage in ("first", "second"):
                    t.add(stage + digit, value, "start", ("status", address))
        for actual in D:
            answer = "yes" if actual == digit else "no"
            t.add("expect" + digit, ("reply", actual), "start", ("match", answer))

    # Each command gives an anchor word, a physical place and a target word.
    for target in D:
        state = "point" + target
        for word, site in product(D, repeat=2):
            t.add("start", ("point", word + site + target), state, ("given", word + site))
        _look(t, state, ("subset", "empty"), "empty")
        for mask in MASKS:
            _look(t, state, ("subset", mask), _project(mask, target))
    return t.program()


def install(g, colours):
    """Wire the readers to keep and motor. Only expose has the site colours."""
    if len(colours) != len(D) or any(bit not in ("0", "1") for bit in colours):
        raise ValueError("expected one bit per physical site")
    expose = Table()
    for site, bit in zip(D, colours):
        expose.add("start", ("aim", site), "start", ("contact", bit))
    g.add("expose", expose.program())
    g.add("publish", _publisher())
    g.add("service", _service())
    g.add("joint", _joint())
    g.wire("keep", "result", "publish", "mask")
    for word in D:
        cell = "cell" + word
        g.add(cell, _cell())
        g.wire("publish", word, cell, "put")
        g.wire("service", word, cell, "get")
        g.wire(cell, "value", "service", "value")
    g.wire("publish", "joint", "joint", "put")
    g.wire("service", "given", "joint", "given")
    g.wire("joint", "subset", "service", "subset")
    g.wire("service", "aim", "expose", "aim")
    g.wire("service", "probe", "motor", "probe")
    g.wire("motor", "reply", "service", "reply")
