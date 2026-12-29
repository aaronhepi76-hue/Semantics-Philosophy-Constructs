"""Inspect one run without a saved result or a list of correct answers."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from switches import CUTS, Inlet, example, send
from later import Sum, Binding, Actuator, parse, terrain


def spell(result):
    return result.site or result.kind


def trial(case, allowance, merge, coarse, steps, hidden, new):
    b = example(case, extra=case == "conflict", outside=hidden)
    print("Operation order    P Q R R Q P")
    print("Reported changes   X and Y after operations", *CUTS[case], "then W after 6")
    print("Unreported reversals allowed by this receiver  ", allowance)
    inlet = Inlet(allowance)
    print()
    print("Operation or delivery        X        Y        W")
    for e in b.contacts:
        send(inlet, e)
        event = "Reverse " + e[1] if e[0] == "move" else e[1] + (" high" if e[2] else " low")
        print(f"{event:25}", *(f"{spell(inlet.receiver.address(w)):8}" for w in "XYW"))
    starts = inlet.receiver.hand_over(True)["W"]
    print("\nPossible W sites   ", *sorted(starts.known),
          "or another site" if starts.elsewhere else "" if starts.known else "none")
    record = inlet.receiver.hand_over(include_starts=not coarse)
    del inlet

    phrase = "W steps " + " + ".join(["1"] * steps) + " to " + new
    moves = terrain(merge)
    print("Movement paths     ", "    ".join(" → ".join(
        (p, moves.next[p], moves.next[moves.next[p]])) for p in "PQR"))
    print("Early transfer     ", "directions and statuses" if coarse else "possible starts")
    print("New report         ", phrase)
    writer = Binding(record)
    writer.apply(parse(phrase, Sum()), moves)
    actuator = Actuator(writer.delivery())
    del writer, record
    print("Address for", new, "   ", spell(actuator.address(new)))
    field = {p: "lit" if p in "AJ" else "dark" for p in "ABCJKLD"}
    reply = actuator.look(new, field)
    print("Contact             ", reply if type(reply) is str else "none")
    print("\nOutside record only")
    print("W's driver          ", b.drivers["W"])
    print("Unreported switches ", ", ".join(b.hidden) or "none")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--case", choices=tuple(CUTS), default="first")
    p.add_argument("--allow", type=int, choices=(0, 1), default=0)
    p.add_argument("--converge", action="store_true", help="all second steps reach D")
    p.add_argument("--status-only", action="store_true", help="omit possible starts")
    p.add_argument("--steps", type=int, choices=(1, 2), default=2)
    p.add_argument("--unseen", action="store_true",
                   help="one actual unreported change at an unseen site on the first history")
    p.add_argument("--name", default="Dax", help="one new local name")
    a = p.parse_args()
    if not a.name.isidentifier() or a.name in ("X", "Y", "W"):
        p.error("choose a fresh, single name")
    if a.unseen and a.case != "first":
        p.error("--unseen applies to the first case")
    trial(a.case, a.allow, a.converge, a.status_only, a.steps, a.unseen, a.name)
