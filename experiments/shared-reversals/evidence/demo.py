"""Try a first delivery with different starting dates for sensing."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from receiver import start, direction
from compare import detach, parse


def describe(result):
    if result is None:
        return "conflict"
    output = []
    for k, sites in sorted(result.items()):
        match direction(result, k):
            case ("fixed", p):
                output.append(f"{k[1]} uses {p}")
            case ("open",):
                names = sorted(p for p in sites if p is not None)
                if None in sites:
                    names.append("an unoperated site")
                output.append(f"{k[1]} stays open ({' or '.join(names)})")
    return ", ".join(output) or "no readings"


def run(earlier, later, d, free):
    first, rest = parse(earlier), parse(later)
    law = "free" if free else "common"
    print("Earlier ", earlier)
    print("Later   ", later)
    for kind, caption in ((law, "Sampling since reset"), ("install-" + law, "Installed now")):
        old = detach(start(d, kind).after(first))
        if kind != law:
            old = old.install()
        print(f"  {caption:<21} {describe(old.after(rest).possibilities())}")
    print()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--earlier", action="append", help="old lines X and Y. May repeat.")
    parser.add_argument("--later", default="Z0 P X1 Q Z1", help="Z and V belong to other parts")
    parser.add_argument("--free", action="store_true", help="allow independent inversions")
    parser.add_argument("--allowance", type=int, default=0, help="hidden reversals in total")
    args = parser.parse_args()
    for word in args.earlier or ("X0 P", "P X0"):
        run(word, args.later, args.allowance, args.free)
