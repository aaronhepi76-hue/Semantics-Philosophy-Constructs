"""Try the same acts on different exposures, then change the return path."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from apparatus import Handover
from arrivals import receive
from exposure import deliver, sample, SOURCES


def run(case, change, operation, same):
    queues, cap = sample(case, operation, (10, 10) if same else (10, 20))
    device, stages = receive(deliver(queues), cap)
    marks = ("".join(device.organiser.words[pin]) for pin in "ABC")
    packet = device.transfer()
    rail = Handover.unpack(packet).connect()
    print("A / B / C   ", " / ".join(marks), "   event limit", cap)
    print("Speech      ", *queues["B"])
    print("Expressions ", *queues["C"])
    print("Link        ", device.link.status, device.link.entries,
          "(a delivered partner may be missing)" if device.link.missing else "")
    print("Handover    ", packet)
    for phase in ("out", "back"):
        if phase == "back":
            if change == "write":
                rail.store(2, 19)
            elif change == "bind":
                rail.bind(1)
            elif change == "hold":
                rail.bind(None)
        redirect = 17 if phase == "out" and change == "redirect" else None
        step = rail.move(phase, redirect)
        print(f'{phase:12}', "slot", step["reference"], "value", step["value"],
              "destination", step["destination"], "at", step["position"])
    if case == "copy":
        print("Here C reports twice from one event. The actual entry is 1.")
    if case == "open" and same:
        print("A common value alone would permit", device.value_only())
    print()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(SOURCES))
    parser.add_argument("--change", choices=("none", "write", "bind", "hold", "redirect"),
                        default="none")
    parser.add_argument("--subtract", action="store_true")
    parser.add_argument("--equal", action="store_true")
    args = parser.parse_args()
    for case in ([args.case] if args.case else ["second", "first", "open"]):
        run(case, args.change, -1 if args.subtract else 1, args.equal)
