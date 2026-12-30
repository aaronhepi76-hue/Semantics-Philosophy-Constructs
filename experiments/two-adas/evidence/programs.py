"""Compile the fixed rules into data for the earlier table interpreter.

R holds the only bit that survives a completed, drained boundary.
D has taken a peer letter before the outside triple.
E and T send an old level. W waits for the peer. C commits.
The interpreter receives no instructions from the examiner between rows.
"""
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
HOST = HERE.parents[1] / "one-machine" / "evidence"
HOST_HASH = "d4b2852c46adc0d034d10b7bbdc8efea28d721e95fcbd7b0979b98fd904c9e36"
if sha256((HOST / "host.py").read_bytes()).hexdigest() != HOST_HASH:
    raise RuntimeError("expected one-machine/evidence/host.py from the specified study")

sys.path[:0] = [str(HERE), str(HOST)]
from host import BLANK, Engine, Program, Row
from receivers import TABLES

NAMES = "AB"
OTHER = {"A": "B", "B": "A"}
OUTSIDE = tuple("".join(t) for t in product("01", repeat=3))


def compile_rule(rule):
    receive, rows = set(), {}

    def add(before, incoming, after, send=None):
        key = before, BLANK, incoming
        assert key not in rows
        rows[key] = Row(after, BLANK, 0, send)
        if incoming is not None:
            receive.add(before)

    for s in "01":
        for x in "01":
            add("E"+s+x, None, "W"+s+x, ("share", s))
            for m in "01":
                args = s+x+m
                add("W"+s+x, ("peer", m), "C"+args)
                add("T"+args, None, "C"+args, ("share", s))
                add("C"+args, None, "R"+rule[int(m+s+x, 2)])
        for m in "01":
            add("R"+s, ("peer", m), "D"+s+m)
        for triple in OUTSIDE:
            x = triple[0]
            level = ("pulse", triple[1+int(s)])
            add("R"+s, ("out", triple), "E"+s+x, level)
            for m in "01":
                add("D"+s+m, ("out", triple), "T"+s+x+m, level)
    return Program("R0", frozenset(receive), rows)


TABLE_PROGRAMS = {job: dict(zip(NAMES, map(compile_rule, pair), strict=True))
                  for job, pair in TABLES.items()}


def fresh(job, connected=True, names=NAMES):
    host = Engine()
    for who in names:
        host.add(who, TABLE_PROGRAMS[job][who], tape=(BLANK,))
    if connected:
        for who in names:
            host.wire(who, "share", OTHER[who], "peer")
    return host


def finished(host):
    """Only for use at drained boundaries. No contact still in progress."""
    bits = ""
    for who in host.names:
        control, tape, inbox = host.view(who)
        assert control in ("R0", "R1") and not tape and not inbox
        bits += control[1]
    return bits


def take(host, who):
    event = host.step(who)
    assert event is not None and event.symbol == BLANK
    return event
