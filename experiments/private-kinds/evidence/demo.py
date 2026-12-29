"""Compare an operation, a missing sample and a change of returned data."""
from argparse import ArgumentParser
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from movement import run
from feedback import check
from kinds import possible
from probes import show


def trial(title, **settings):
    r = run(**settings)
    print(title)
    print("  Incoming digits  ", *(step["external"][2] for step in r["arithmetic"]))
    print("  Composed terms   ", *(step["term"] for step in r["arithmetic"]))
    print("  Received results ", *(step["received"][-1] for step in r["arithmetic"]))
    print("  Possible partners", r["result"] if r["result"] else "conflict")
    print("  Positions, sign, amount and entry ", r["sent"])
    print("  Out, back        ", *r["destinations"])
    print("  Examiner's true position in the physical record",
          r["examiner"]["physical_partner"])
    print()


def omissions():
    r = check("first")
    for label, key in [("Sample skipped", "second_not_sampled"), ("Message lost", "second_lost")]:
        print(label)
        print("  Digits  ", *[event["external"][2] for event in r[key]])
        print("  Received", *[event["received"][-1] for event in r[key]])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--down", action="store_true")
    parser.add_argument("--standalone", action="store_true", help="Only the mathematical inputs")
    parser.add_argument("--records", nargs=3, metavar=("A", "B", "C"))
    parser.add_argument("--cap", type=int, default=7)
    parser.add_argument("--word", type=int, default=3, help="one-based position in B")
    args = parser.parse_args()
    if args.records:
        if not 1 <= args.word <= len(args.records[1]):
            parser.error("the designated word is outside B")
        outcome = possible(args.records, args.cap, 1, args.word-1, 0)
        print("A positions", show(outcome) if outcome else "conflict")
    elif args.standalone:
        omissions()
    else:
        direction = "down" if args.down else "up"
        trial("First order", direction=direction)
        trial("Second order", direction=direction, case="second")
        trial("Substitute two returns on the first source", direction=direction,
              changes={4: 1, 6: 2})
        trial("Same kinds, changed private amount", direction=direction,
              changes={1: 4})
        trial("Hold composition at +0", direction=direction, connected=False)
        omissions()
