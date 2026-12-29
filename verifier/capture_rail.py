"""Observe two installations at 1ec40b8 with python3 -ISB verifier/capture_rail.py.

Only the received packet enters Rail. The observer, offers, routes and case
names belong to the examiner. A view is Engine.view (control, relative tape,
pending inbox), not a list of the letters already consumed or of the wires.
"""

import sys

if not (sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode):
    raise SystemExit("Run with python3 -ISB verifier/capture_rail.py")

from hashlib import sha256
import json
from pathlib import Path
from types import ModuleType


STUDIES = Path(__file__).resolve().parents[1] / "experiments"


def checked(path, digest):
    data = (STUDIES / path).read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"Unexpected study version in {path}")
    return data


def load():
    # Check all three inputs before executing either module. Compile the very
    # bytes checked, bypassing bytecode caches and study-directory imports.
    host = checked("one-machine/evidence/host.py",
                   "d4b2852c46adc0d034d10b7bbdc8efea28d721e95fcbd7b0979b98fd904c9e36")
    wider = checked("private-inlets/evidence/wider.py",
                    "95e1448a6d9260974dd71a7a55d263a4fde5584ea68f118e8e54ac7bc787857d")
    saved = checked("private-inlets/evidence/movement.json",
                    "d27d45225e4d5085fb0f6a9bccdc90ceffaa49e8e6cee1e0fa3d756f8a131937")
    if "host" in sys.modules or "wider" in sys.modules:
        raise RuntimeError("Start a fresh interpreter without study imports")
    for name, source in (("host", host), ("wider", wider)):
        module = sys.modules[name] = ModuleType(name)
        exec(compile(source, name + ".py", "exec"), vars(module))
    return sys.modules["host"], sys.modules["wider"], json.loads(saved)


def capture(host, wider, case):
    initial, queues = {}, {}
    offers, events, scheduled, performed = [], [], [], []
    add = host.Engine.add.__code__
    offer = host.Engine.offer.__code__
    step = host.Engine.step.__code__

    def check_inboxes(engine):
        if engine.names != tuple(initial):
            raise RuntimeError("Part missing from installation record")
        for name, pending in queues.items():
            if engine.view(name)[2] != tuple(pending):
                raise RuntimeError(f"Unaccounted inbox change at {name}")

    def check_cut(engine):
        check_inboxes(engine)
        if not events or scheduled != events or len(performed) != len(events):
            raise RuntimeError("Schedule, engine events and performed rows diverged")

    def observe(frame, kind, result):
        # Observe original returns, without replacing any class or method.
        if kind != "return":
            return
        code = frame.f_code
        if code is wider.Rail._step.__code__:
            scheduled.append(result)
        elif code is host._Part.perform.__code__:
            performed.append(frame.f_locals["self"])
        elif code in (add, offer, step):
            local = frame.f_locals
            engine, who = local["self"], local["who"]
            if code is add:
                initial[who] = engine.view(who)
                queues[who] = []
            elif code is offer:
                pin, letter = local["pin"], local["letter"]
                offers.append(dict(after_steps=len(events), part=who, pin=pin, letter=letter))
                queues[who].append((pin, letter))
            else:
                if result is None or result.part != who:
                    raise RuntimeError(f"Missing step at {who}")
                if len(performed) != len(events) + 1 or performed[-1] is not engine._parts[who]:
                    raise RuntimeError(f"Missing or extra performed row at {who}")
                events.append(result)  # Include even steps with neither input nor output.
                if result.incoming is not None:
                    if not queues[who] or queues[who].pop(0) != result.incoming:
                        raise RuntimeError(f"Unaccounted consumption at {who}")
                if result.to is not None:
                    dst, pin = result.to
                    queues[dst].append((pin, result.send[1]))
            check_inboxes(engine)

    positions, sign, total, reference = case["rail_receives"]
    if sys.getprofile() is not None:
        raise RuntimeError("The observer requires an unused profile hook")
    sys.setprofile(observe)
    try:
        rail = wider.Rail(tuple(positions), sign, total, reference)
        engine = rail._engine
        check_cut(engine)
        # Take detached snapshots before the first release is even offered.
        installation = dict(initial=initial.copy(), offers=offers.copy(),
                            events=[vars(event) for event in events],
                            views={name: engine.view(name) for name in engine.names})
        use = dict(before=None, first=rail.move("out"), between=None, last=rail.move("back"))
        check_cut(engine)
    finally:
        sys.setprofile(None)

    if json.dumps(use, sort_keys=True) != json.dumps(case["use"], sort_keys=True):
        raise RuntimeError("Release logs differ from movement.json")
    return installation


if __name__ == "__main__":
    host, wider, saved = load()
    runs = {name: capture(host, wider, saved[name]) for name in ("first", "second")}
    print(json.dumps(runs, indent=2, sort_keys=True))
