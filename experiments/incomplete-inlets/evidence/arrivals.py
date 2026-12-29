"""Vary arrival order, keeping the actual event history and samples fixed."""
from collections import Counter
from dataclasses import asdict
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from apparatus import Apparatus, Handover, integrated
from exposure import deliver, orders, sample


def receive(deliveries, cap):
    device = Apparatus(cap)
    stages = tuple(device.deliver(*e) for e in deliveries)
    return device, stages


def route(queues, cap, order):
    deliveries = deliver(queues, order)
    device, stages = receive(deliveries, cap)
    assert device.ready()
    handover = Handover.unpack(device.transfer())
    terminal = handover.connect()
    positions = tuple(terminal.move(phase)["destination"] for phase in ("out", "back"))
    assert integrated(deliveries, cap) == positions
    return stages, handover, positions


def compare(case):
    queues, cap = sample(case)
    rank = 1 if case == "first" else 2
    first_settled, some_before, seen = Counter(), 0, set()
    for order in orders():
        stages, packet, positions = route(queues, cap, order)
        assert packet.reference == rank
        assert positions == (rank*10 + 7, rank*10)
        assert all(x.status != "conflict" for x in stages)
        assert stages[-1].reference == rank
        onset = next(i for i, x in enumerate(stages) if x.reference is not None)
        assert all(x.reference == rank for x in stages[onset:])
        first_settled[onset+1] += 1
        some_before += any(x.status == "open" and x.entries and not x.missing
                           for x in stages[:onset])
        seen.add(order)
    assert len(seen) == sum(first_settled.values()) == 1680
    return dict(rank=rank, deliveries_total=len(seen), first_fixed=dict(first_settled),
                some_partner_before_fixed=some_before, destinations=positions)


def contrast():
    queues, cap = sample("second")
    rows = []
    for order in ("AAABBBCCC", "AAABBCCBC", "AAABBCCCB"):
        stages, packet, positions = route(queues, cap, order)
        rows.append(dict(order=order, stages=list(map(asdict, stages)),
                         packet=asdict(packet), destinations=positions))
    for row in rows[1:]:
        progress = row["stages"]
        assert progress[6] == {"status": "open", "entries": (1, 2), "missing": True}
        assert progress[7]["missing"] is False
    assert rows[1]["stages"][7]["entries"] == (1, 2)
    assert rows[2]["stages"][7]["entries"] == (2,)
    return rows


if __name__ == "__main__":
    print(json.dumps(dict(contrast=contrast(), all_orders={case: compare(case)
                    for case in ("first", "second")}), indent=2, sort_keys=True))
