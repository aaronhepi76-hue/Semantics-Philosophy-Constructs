"""Compare complete histories on the same unlabelled receiver."""
from pathlib import Path
import argparse
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from run import Run
from arrangement import LATE

SCENES = {
    # Outside settings are not part of a participant's input.
    "two": (2, "AB BC CA", "010", "1"),
    "three": (3, "AB BC CA", "010", "1"),
    "path": (3, "AB BC CD", "0122", "1"),
    "even": (2, "AB BC", "011", "0"),
    "open": (3, "AB BC CA", "000", "0"),
    "one": (3, "AE AF AB BC CD DA", "012000", "1"),
    "zero": (3, "AB BC CD AE AF DA", "012200", "0"),
}


def main():
    p = argparse.ArgumentParser(description="The detector sends only unlabelled bits.")
    p.add_argument("scene", choices=tuple(SCENES), nargs="?", default="three")
    p.add_argument("--select", choices=LATE, default="first")
    p.add_argument("--hold", action="store_true", help="delay the first reader's convention")
    p.add_argument("--other", action="store_true", help="reverse the law on all comparisons")
    args = p.parse_args()
    q, diagram, actual, law = SCENES[args.scene]
    if args.other:
        law = str(1-int(law))
    marks = dict(zip("ABCDEF"[:len(actual)], map(int, actual)))
    # Set raw letters on the independent pairs to 0, 1 and 0 in all cases.
    # For a fixed letter the hidden relation must change if the law changes.
    separate = "".join(str(int(v) ^ int(law)) for v in "010")
    s = Run(diagram.split(), q, marks, law, separate, hold="first" if args.hold else None)
    print("Earlier returns were 0 and 1. There are at most", q, "kinds of mark.")
    print("  Compared    Returned    Agreement signal     Relation of A and C")
    meaning = {"0": "0", "1": "1", "-": "conflict", "?": "open"}
    ends = {"0": "same", "1": "different", "-": "conflict", "?": "open"}
    for pair, bit, (meaning_set, ac) in zip(s.order, s.word(), s.steps):
        print(f"  {pair:12}{bit:12}{meaning[meaning_set]:21}{ends[ac]}")
    print("First reader before selection", s.before["first"][0])
    print("Later directive", args.select)
    route = s.select(args.select)
    print("Exposure", "waiting" if route == "start" else route)
    if s.held:
        print("Exposure after resuming", s.release())
    print("Detector outcome", *s.result())
    print("Outside check only. The original signal for agreement was", law)


if __name__ == "__main__":
    main()
