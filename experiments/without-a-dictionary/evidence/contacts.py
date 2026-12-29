"""Finite contact rules. Each requester keeps just one pending source.

The edge codes use the order of each local alphabet independently. The
movement law and the arithmetic setting occur only in the two instruments.
"""
from functools import cache

from parts import D, Table

WORDS = "WXZ"
NUMBERS = "456"


@cache
def sense():
    t = Table()
    for i in D:
        wait = "await:" + i
        t.add("start", ("start", i), wait, ("move", i))
        for j in D:
            t.add(wait, ("answer", j), "start", ("edge", i + j))
    return t.program()


@cache
def motor(physical):
    t = Table()
    for i, destination in zip(D, physical):
        t.add("start", ("move", i), "start", ("result", destination))
        t.add("start", ("probe", i), "start", ("reply", destination))
    return t.program()


@cache
def utterance():
    t = Table()
    for i, source in zip(D, WORDS):
        t.add("start", ("token", source), "from:" + i)
        t.add("from:" + i, ("token", "to"), "to:" + i)
        for j, target in zip(D, WORDS):
            t.add("to:" + i, ("token", target), "start", ("edge", i + j))
    return t.program()


@cache
def calculate():
    """Compose F(n) one symbol at a time. Accept any local result."""
    t = Table()
    for i, n in zip(D, NUMBERS):
        t.add("start", ("start", n), "open:" + n, ("term", "F"))
        t.add("open:" + n, None, "write:" + n, ("term", "("))
        t.add("write:" + n, None, "close:" + n, ("term", n))
        t.add("close:" + n, None, "await:" + n, ("term", ")"))
        for j, result in zip(D, NUMBERS):
            t.add("await:" + n, ("answer", result), "start", ("edge", i + j))
    return t.program()


@cache
def structure():
    """Pass the operand read from the received expression only on closure."""
    t = Table()
    t.add("start", ("term", "F"), "operator")
    t.add("operator", ("term", "("), "argument")
    for n in NUMBERS:
        t.add("argument", ("term", n), "close:" + n)
        t.add("close:" + n, ("term", ")"), "start", ("operand", n))
    return t.program()


@cache
def evaluator(k):
    t = Table()
    for n in NUMBERS:
        t.add("start", ("operand", n), "add:" + n)
        t.add("add:" + n, None, "clamp:" + str(int(n) + k))
    for total in range(4, 8):
        result = str(min(6, max(5, total)))
        t.add("clamp:" + str(total), None, "start", ("result", result))
    return t.program()


def install(g, physical, k):
    if type(physical) is not str or len(physical) != len(D) or set(physical) - set(D):
        raise ValueError("expected a successor for each physical place")
    if type(k) is not int or k not in (0, 1):
        raise ValueError("expected arithmetic setting 0 or 1")
    g.add("sense", sense())
    g.add("motor", motor(physical))
    g.add("utterance", utterance())
    g.add("calculate", calculate())
    g.add("structure", structure())
    g.add("evaluator", evaluator(k))

    g.wire("sense", "move", "motor", "move")
    g.wire("motor", "result", "sense", "answer")
    g.wire("calculate", "term", "structure", "term")
    g.wire("structure", "operand", "evaluator", "operand")
    g.wire("evaluator", "result", "calculate", "answer")
    for source, collector in (("sense", "P"), ("utterance", "W"), ("calculate", "M")):
        g.wire(source, "edge", collector, "edge")
