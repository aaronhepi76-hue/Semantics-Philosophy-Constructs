"""Try the shutter construction. Input is limited to the listed letters."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from parts import BITS, MODES, PAIRS, USES
from scene import Scene, sent, site


def main():
    parser = argparse.ArgumentParser(description="Follow what reaches the second switch.")
    parser.add_argument("--x", choices=BITS, default="1", help="A's old mark")
    parser.add_argument("--y", choices=BITS, default="1", help="B's initial mark")
    parser.add_argument("--use", choices=USES, default="early")
    parser.add_argument("--inside", action="store_true", help="calculate within B")
    parser.add_argument("--b-first", action="store_true", help="give B priority")
    parser.add_argument("--flip", choices=("none", "early", "late", "both"), default="none",
                        help="reverse selected calculation deliveries, leaving operands alone")
    parser.add_argument("steps", metavar="WORD/PAIR", nargs="*",
                        help="different/01, both/10, quote-both/00 etc.")
    args = parser.parse_args()
    if args.inside and args.flip != "none":
        parser.error("the integrated calculation has no return wire to change")
    s = Scene(args.x, args.y, args.use, args.inside, args.b_first)
    print("A registered", args.x, "before the additions. B starts with", args.y)
    print("The first operation assumes that the sites are 01. Only the examiner sees the sites.")
    print()
    print("  instruction         sites   A   B   direction    return   kept    operand used")
    current = args.y
    original = None
    for step in args.steps or ("different/01", "different/11", "both/01"):
        name, _, pair = step.partition("/")
        force = "quote" if name.startswith("quote-") else "do"
        mode = name.removeprefix("quote-")
        if mode not in MODES or pair not in PAIRS:
            parser.error("use different or both with /00, /01, /10 or /11. Add quote- to quote it")
        if force == "do" and mode == "both" and original is None:
            parser.error("the first active word must be different to establish the reference")
        changes = {}
        if force == "do":
            if original is None:
                # Only the examiner computes what a changed first reply would be.
                r = pair[int(args.x != args.y)]
                original = str(int(args.y != r))
                flip = args.flip in ("early", "both")
            else:
                flip = mode == "both" and args.flip in ("late", "both")
            if flip:
                changes["math", "value", 1] = "0" if original == "1" else "1"
        rows = s.act(pair, mode, force, changes=changes)
        kept = s.engine.view("B")[1].get(1, "·")
        if force == "quote":
            print(f"  {name:19} {pair}      ·   ·   ·            ·        {kept}       ·")
            continue
        a, = sent(rows, "A", "set")
        b, = sent(rows, "B", "set")
        new, = sent(rows, "field", "return")
        direction = ("left", "right")[int(site(rows))]
        operand = next((e.before.split(":")[0] for e in rows if e.part == "B" and
                        e.before.startswith(("saved:", "recent:", "original:"))), "·")
        expected = args.x != current if mode == "different" else args.x == current == "1"
        print(f"  {name:19} {pair}      {a}   {b}   {direction:12} {new}        {kept}       {operand}")
        if site(rows) != str(int(expected)):
            print("    The examiner required the other site on this occasion.")
        current = new
    print()
    print("A and B are the settings. Kept is the saved calculation on B's tape.")


if __name__ == "__main__":
    main()
