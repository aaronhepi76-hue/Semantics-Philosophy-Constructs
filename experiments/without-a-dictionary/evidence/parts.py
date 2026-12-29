"""Small three-place study. A shared alphabet of indices, local meanings."""
from functools import cache
from itertools import permutations, product
from pathlib import Path
import hashlib
import sys

HOST = Path(__file__).resolve().parents[2] / "one-machine/evidence"
if hashlib.sha256((HOST / "host.py").read_bytes()).hexdigest() != (
        "d4b2852c46adc0d034d10b7bbdc8efea28d721e95fcbd7b0979b98fd904c9e36"):
    raise RuntimeError("expected the preceding interpreter")
sys.path.insert(0, str(HOST))
try:
    from host import Engine, Program, Row
finally:
    sys.path.pop(0)

D = "012"       # Only a local index within its presentation
ORDERS = tuple(map("".join, permutations(D)))
MASKS = tuple(map("".join, product("01", repeat=len(ORDERS))))
ZERO = MASKS[0]


class Table:
    """The arguments are data. Only one row can apply at a time."""
    def __init__(self):
        self.rows = {}
        self.receive = set()

    def add(self, before, incoming, after, send=None):
        key = before, "", incoming
        if incoming is not None:
            self.receive.add(before)
        assert key not in self.rows
        self.rows[key] = Row(after, "", 0, send)

    def program(self, start="start"):
        return Program(start, self.receive, self.rows)
