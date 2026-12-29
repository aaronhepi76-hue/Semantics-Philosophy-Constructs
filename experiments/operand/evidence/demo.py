"""An offline comparison of five actual preparations and their uses."""
from pathlib import Path
import argparse
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from apparatus import Run
from channels import BITS, RELATIVE, WIDTH


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--old", default="0001", help="first pair then second pair")
    p.add_argument("--refs", default="10", help="reference for each pair")
    p.add_argument("--pair", type=int, choices=(1, 2), default=1)
    p.add_argument("--gate", choices=tuple(BITS), default="1", help="1 allows the change")
    p.add_argument("--sites", default="01", help="contents of left site then right site")
    p.add_argument("--between", choices=tuple(BITS),
                   help="replace the intermediate value in the two relative preparations")
    p.add_argument("--last", choices=tuple(BITS),
                   help="replace just the bit reaching the final gate in all preparations")
    a = p.parse_args()
    for value, length in [(a.old, 4), (a.refs, 2), (a.sites, 2)]:
        if len(value) != length or set(value) - set(BITS):
            p.error(f"{value!r} should contain exactly {length} bits")
    s = str(a.pair - 1)
    print("Old pairs", a.old[:2], a.old[2:], "   Later use", a.pair, "   Gate", a.gate)
    print("References", *a.refs, "  Sites", *a.sites)
    print("Preparation        Stored      Intermediate   Fetches   Sent   Used   Site    Reading")
    for kind in WIDTH:
        relative = kind in RELATIVE
        change = (s, a.between) if relative and a.between is not None else None
        r = Run(kind, a.old, a.refs if relative else None, a.sites, intermediate=change)
        r.select(s, a.gate, a.last)
        old = next((e.send[1] for e in r.events if e.part == "first"+s and e.send), None)
        intermediate = "-" if old is None else old + " -> " + (a.between or old)
        print(f"{kind:19}{r.prepared:12}{intermediate:15}{len(r.reads):<10}"
              f"{r.answer:7}{r.taken:7}{r.side:8}{r.receipt}")
    print("A difference directs right when the gate is enabled. Otherwise the route is left.")
    print("Intermediate shows the bit sent and the bit read by the next part.")


if __name__ == "__main__":
    main()
