"""Read the two delayed-P cases in settling.json without running the old reader.

The file stores completed pulse files separately from the names in each
consumed batch. Join them only after checking the stopping point. The view
shows delivered inputs for one fixed question. Later memory is outside scope.
"""

from copy import deepcopy
from itertools import combinations, pairwise, permutations


SOURCE = "experiments/enquiry-history/evidence/settling.json"
PLAN = "99b2197503ab47c361f67989023fe96710baa0b0d80177b0a670ccd8d53f1f19"
PORTS = "PMY"
ACTUAL = ("PMY", True)  # Comparison order and delay, distinct from the request.
ORDERS = ["".join(order) for order in permutations(PORTS)]


def _check(value, expected, path):
    """Compare JSON exactly, including the difference between false and 0."""
    if type(value) is type(expected):
        if isinstance(value, dict) and value.keys() == expected.keys():
            for key in expected:
                _check(value[key], expected[key], f"{path}.{key}")
            return
        if isinstance(value, list) and len(value) == len(expected):
            for i, item in enumerate(expected):
                _check(value[i], item, f"{path}[{i}]")
            return
        if not isinstance(value, (list, dict)) and value == expected:
            return
    raise ValueError(f"settling.json differs at {path}")


def _records(items, path):
    if not isinstance(items, list) or not all(isinstance(x, dict) for x in items):
        raise ValueError(f"Expected records at {path}")
    return enumerate(items)


def _select(items, path, **conditions):
    matches = [(i, row) for i, row in _records(items, path)
               if all(row.get(k) == v for k, v in conditions.items())]
    if len(matches) != 1:
        raise ValueError(f"Expected one record in {path} matching {conditions!r}")
    i, row = matches[0]
    for key, value in conditions.items():
        _check(row[key], value, f"{path}[{i}].{key}")
    return row, f"{path}[{i}]"


def _pairs(order):
    # On 011 only P differs. A second comparison occurs only if P is last.
    first = "".join(port for port in PORTS if port in order[:2])
    return [first] if "P" in first else [first, "P" + order[0]]


def _pulse_file(periods):
    # One initially low socket. The first change counts preceding quiet
    # steps as its old age. Later ages are gaps between successive changes.
    edges = []
    last = 0
    for step, (old, new) in enumerate(pairwise("0" + periods), 1):
        if old != new:
            gap = step - last
            age = step - 1 if last == 0 else gap
            edges.append([gap, [[0, int(new), age]]])
            last = step
    return [edges, len(periods) - last]


def _completed(items):
    worlds = [[order, late] for order in ORDERS for late in (False, True)]
    _check([row.get("world") for _, row in _records(items, "completed")],
           worlds, "completed worlds")
    reports = {}
    for i, (order, late) in enumerate(worlds):
        fields = {}
        for port in PORTS:
            bits = "".join("1" if port in pair else "0" for pair in _pairs(order))
            periods = ("0" + bits if late and port == "P" else bits).ljust(3, "0")
            fields[port] = dict(periods=periods, received=_pulse_file(periods))
        saved = items[i].get("fields")
        _check(saved, fields, f"completed[{i}].fields")
        reports[order, late] = {port: saved[port]["received"] for port in PORTS}
    return reports, worlds.index(list(ACTUAL))


def _request(rows):
    # Keep every port in a minimal set of differences between two rows
    # demanding different answers (earlier/filing/machine/questions.py).
    clauses = {frozenset(p for p in PORTS if left[p] != right[p])
               for (a, left), (b, right) in combinations(rows, 2) if a != b}
    minimal = [c for c in clauses if not any(other < c for other in clauses)]
    return "".join(p for p in PORTS if any(p in c for c in minimal))


def _schedules(ports):
    """Choose a nonempty first batch in request order, then partition the rest."""
    if not ports:
        yield ()
    for size in range(1, len(ports) + 1):
        for first in combinations(ports, size):
            rest = "".join(p for p in ports if p not in first)
            for tail in _schedules(rest):
                yield ("".join(first), *tail)


def _check_way(way, path, remaining, rows, actual, request):
    offered = way.get("offered")
    if (not isinstance(offered, list) or not all(isinstance(b, str) for b in offered)
            or tuple(offered) not in remaining):
        raise ValueError(f"Invalid or repeated schedule at {path}.offered")
    remaining.remove(tuple(offered))

    # Recompute each prefix from the entire supplied table, using encoded
    # values. No saved survivor, pending flag or final answer guides stopping.
    used = []
    seen = set()
    for batch in offered:
        seen.update(batch)
        live = [i for i, (_, values) in enumerate(rows)
                if all(values[p] == actual[p] for p in seen)]
        labels = {rows[i][0] for i in live}
        pending = "".join(p for p in request if p not in seen)
        answer = next(iter(labels)) if len(labels) == 1 else None
        if not live:
            state = "contradiction"
        elif answer is not None:
            state = "settled"
        else:
            state = "waiting" if pending else "open"
        after = dict(state=state, answer=answer, remain=live, pending=pending)
        used.append([batch, after])
        if state != "waiting":
            break
    _check(way, dict(offered=offered, used=used, end=used[-1][1]), path)


def batches(data, question):
    """Return checked arrivals in archive order for one fixed reader table."""
    if not isinstance(data, dict) or question not in ("settled", "first"):
        raise ValueError("Expected settling.json and question 'settled' or 'first'")
    _check(data.get("plan"), PLAN, "plan")
    reports, actual_index = _completed(data.get("completed"))
    experiment, here = _select(data.get("experiments"), "experiments",
                               fields=PORTS, delay_admitted=False, question=question)
    _check(experiment.get("possibilities"), [[order, False] for order in ORDERS],
           here + ".possibilities")
    position = 0 if question == "first" else -1
    rows = [(_pairs(order)[position], reports[order, late])
            for order, late in experiment["possibilities"]]
    request = _request(rows)
    case, here = _select(experiment.get("cases"), here + ".cases", actual=list(ACTUAL))
    _check(case.get("correct"), _pairs(ACTUAL[0])[position], here + ".correct")
    _check(case.get("request"), request, here + ".request")
    actual = reports[ACTUAL]
    remaining = set(_schedules(request))
    result = []
    for i, way in _records(case.get("ways"), here + ".ways"):
        path = f"{here}.ways[{i}]"
        _check_way(way, path, remaining, rows, actual, request)
        taken = [[[p, deepcopy(actual[p])] for p in batch] for batch, _ in way["used"]]
        arrivals = [pair for batch in taken for pair in batch]
        end = way["end"]
        result.append({
            "id": f"way-{i}",
            "source": f"{SOURCE}#{path} + completed[{actual_index}].fields",
            "arrivals": arrivals,
            "view": {"batches": deepcopy(taken)},
            "answers": {"all_read": [{p for p, _ in arrivals} == set(request)],
                        "stopped": [end["state"]], "answer": [end["answer"] or "none"]},
            "context": {"offered": way["offered"].copy(), "request": request,
                        "pending": end["pending"]},
        })
    if remaining:
        raise ValueError(f"Missing schedules at {here}.ways: {sorted(remaining)!r}")
    return result
