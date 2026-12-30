"""Compare the counting receiver with independently generated hidden histories."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from counted import Counted
from stream import Stream
from worlds import records, signals, table

EARLY = tuple(range(0, 16, 2))
TICKS = (17, 18, 21, 22, 25, 26, 29, 30)


def layouts():
    for record in records():
        choices = [(s,) if len(s) == 2 else ("..",) if not s else (s+".", "."+s)
                   for s in record]
        for index, layout in enumerate(product(*choices)):
            yield record, index == 0, {t: int(v) for t, v in zip(TICKS, "".join(layout))
                                       if v != "."}


def run(signal, deliveries):
    # Only ticks, early marks with independent stored bits and anonymous reports.
    early = {t: (int(s), i % 2) for i, (t, s) in enumerate(zip(EARLY, signal))}
    device = Stream((15, 18), "covered")
    for t in range(31):
        device.tick(early.get(t), deliveries.get(t))
    pulse = device.pulse()
    return device, pulse


def exhaustive():
    counts = Counter()
    first_locations = Counter()
    variants = list(layouts())
    assert len(variants) == 9**4
    for signal in signals():
        reference = table(signal)
        counts["signal_strings"] += 1
        for r, primary, deliveries in variants:
            expected = reference.get(r)
            device, pulse = run(signal, deliveries)
            unit = device.unit
            assert unit.result() == expected, (signal, r, deliveries, unit.result(), expected)
            counts["all_timed_inputs"] += 1
            if primary:
                counts["canonical_inputs"] += 1
                counts["feasible" if expected else "conflict"] += 1
            if expected is None:
                assert not device.bank.reads and all(p is None for p in pulse)
                assert not any(unit.enabled)
                continue
            places, values = expected
            required = tuple(x.bit_length()-1 if x.bit_count() == 1 else None for x in places)
            assert tuple(unit.installed) == required
            actual = tuple(None if i is None else (i % 2) == v
                           for i, v in zip(required, deliveries.values(), strict=True))
            assert pulse == actual
            assert device.bank.reads == [(i, i % 2) for i in required if i is not None]
            if primary:
                counts["located_receipts"] += len(device.bank.reads)
                counts["open_receipts"] += len(places) - len(device.bank.reads)
                if unit.copies:
                    first_locations[unit.copies[0][0] + 1] += 1
                    counts["records_with_individual_address"] += 1
                elif any(x != 3 for x in values):
                    counts["value_settled_without_any_individual_address"] += 1
    assert counts["canonical_inputs"] == 70 * 7**4
    assert counts["all_timed_inputs"] == 70 * 9**4
    return dict(counts), {str(k): v for k, v in sorted(first_locations.items())}


def thresholds():
    # Within each h the kinds differ only by permuting equivalent pairs
    # and reversing place order inside mixed pairs. Any unobserved pair can
    # stay silent. Compare the earliest proposal with a separate flow test.
    from pools import solve
    checks = []
    for m in range(1, 13):
        for h in range(m+1):
            r = 2*(m-h)
            signal = "00"*h + "11"*h + "01"*r
            device = Counted(signal)
            contacts = []
            if 0 < h < m:
                full = min(m, 2*h)
                for j in range(full):
                    contacts.append((j//2, 0))
                for j in range(m-full):
                    contacts.extend([(2*h+j, 0)] * 2)
                contacts.append((2*h+m-full, 0))
                target = 1 + max(m, r)
                assert len(contacts) == target
            else:
                target = None
                contacts = [(j, v) for j in range(2*m) for v in (0, 1)]
            returns = []
            for j, v in contacts:
                device.add(2*j, 2*j+1, v)
                returns.append((3 << (2*j), v))
                assert not device.conflict
                if target is None or len(returns) < target:
                    assert not device.copies
            expected = solve(signal, {"0": m, "1": m}, tuple(returns))
            assert device.result() == expected
            if target:
                assert device.installed[-1] == 2*contacts[-1][0]+1
                assert device.copies[0][0] + 1 == target
            checks.append([m, h, target])
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    totals, first = exhaustive()
    print(json.dumps({
        "counts": totals,
        "scope": "All statistics except all_timed_inputs count the canonical timings only.",
        "canonical_records_by_first_location_receipt": first,
        "bound_examples_m_h_first_release_or_no_release": thresholds(),
    }, indent=2))
