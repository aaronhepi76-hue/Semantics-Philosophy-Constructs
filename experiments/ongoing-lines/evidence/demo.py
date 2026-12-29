"""Continue one record, or compare the two complete examples by default."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from contacts import A, B, parse, events_text
from table import begin


def show(state):
    if state.K is None:
        print("   Conflict")
        return
    print("   K =", state.K, "   required sites", " ".join(state.required) or "none")
    if state.free:
        print("   Operations at other sites", " ".join(f"{j}={c}" for j, c in state.free))
    for i, value, entries in state.lines:
        source = state.answer(i)[-1]
        cells = "   ".join(f"{j or 'elsewhere'} {s if s is not None else 'omitted'}"
                           for j, s in entries)
        mark = value if value is not None else "omitted"
        print(f"   {i} last {mark}    reserves  {cells}    direction  {source}")


def demo(records, continuation, d, alarm):
    for events in records:
        print("After", events_text(events))
        live = begin(d, alarm).after(events)
        show(live)
        for event in continuation:
            print("Then", events_text((event,)))
            live = live.take(event)
            show(live)
        print()


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--record", help="e.g. 'W0 P W1'")
    p.add_argument("--then", default="P X1", help="extra contacts")
    p.add_argument("--allowance", type=int, default=1)
    p.add_argument("--truthful", action="store_true",
                   help="require directions on compatible records only")
    a = p.parse_args()
    histories = (A, B) if a.record is None else (parse(a.record),)
    demo(histories, parse(a.then), a.allowance, not a.truthful)
