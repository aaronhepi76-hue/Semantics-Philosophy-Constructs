"""A small clerk. Only the public book, the order and actual readings enter here."""
from collections import deque
from dataclasses import dataclass
from itertools import product
import json
import sys
from pathlib import Path


@dataclass(frozen=True)
class Reach:
    # One set for each distinct reachable set, preserving model boundaries.
    groups: tuple
    paths: dict
    models: int
    fits: dict


def as_opened(book):
    """The inherited way of using a mark. Project opening agreements onto live orders."""
    states = frozenset(book["openings"])
    return Reach((states,), {s: (s, ()) for s in states}, 1, {})


def functions(width, output, language):
    """Enumerate distinct bit functions by their truth tables.
    Narrow: flip by a constant, one input bit or its complement.
    Wide: any binary function of this output's old bit and one input bit.
    """
    if language not in ("narrow", "wide"):
        raise ValueError("unknown language")
    tables = {}
    inputs = tuple(product(range(2), repeat=width))
    for j in range(width):
        for f in product(range(2), repeat=(2 if language == "narrow" else 4)):
            if language == "narrow":
                table = tuple(x[output] ^ f[x[j]] for x in inputs)
            else:
                table = tuple(f[2*x[output] + x[j]] for x in inputs)
            tables.setdefault(table, (j, ''.join(map(str, f))))
    return tables


def validate(book):
    ports, keys, openings = (book[k] for k in ("ports", "keys", "openings"))
    if not (1 <= len(ports) <= 6 and len(set(ports)) == len(ports)
            and 1 <= len(keys) <= 3 and len(set(keys)) == len(keys) and openings):
        raise ValueError("check the list of ports, keys and openings")
    def check(s):
        if len(s) != len(ports) or set(s)-set("01"):
            raise ValueError("invalid row")
    for s in openings:
        check(s)
    for key, s, port, bit in book["entries"]:
        check(s)
        if key not in keys or port not in ports or bit not in (0, 1):
            raise ValueError("invalid record")


def imagine(book, language="narrow", limit=500000, collect=None):
    """Fit each effect and close the openings under every fixed, compatible device.
    Never switch devices between successive actions. Refuse an oversized calculation.
    """
    validate(book)
    ports, keys = book["ports"], book["keys"]
    n = len(ports)
    size = 2**n
    tables = [functions(n, i, language) for i in range(n)]
    choices, fits, count = [], {}, 1
    for key in keys:
        fits[key] = {}
        bits = []
        for i, port in enumerate(ports):
            tests = [(int(row, 2), bit) for op, row, p, bit in book["entries"]
                     if op == key and p == port]
            possible = [t for t in tables[i] if all(t[x] == y for x, y in tests)]
            fits[key][port] = [(ports[j], f) for j, f in (tables[i][t] for t in possible)]
            count *= len(possible)
            bits.append(possible)
        choices.append(bits)
    if count == 0:
        return Reach((), {}, 0, fits)
    if count > limit:
        raise OverflowError("incomplete search, no decision")
    joint = []
    for bits in choices:
        joint.append([tuple(sum(y << (n-i-1) for i, y in enumerate(row))
                            for row in zip(*fs)) for fs in product(*bits)])
    labels = [format(i, f'0{n}b') for i in range(size)]
    starts = {int(s, 2): (s, ()) for s in book["openings"]}
    paths, groups = {}, {}
    for model in product(*joint):
        reached = starts.copy()
        q = deque(starts)
        while q:
            x = q.popleft()
            for op, tr in zip(keys, model):
                y = tr[x]
                if y not in reached:
                    origin, seq = reached[x]
                    reached[y] = origin, seq+(op,)
                    q.append(y)
        group = frozenset(labels[i] for i in reached)
        if collect is not None:
            collect(model, group)
        groups.setdefault(group, None)
        for i, path in reached.items():
            s = labels[i]
            if s not in paths or len(path[1]) < len(paths[s][1]):
                paths[s] = path
    return Reach(tuple(groups), paths, count, fits)


def bind(space, ports, port, bit):
    """The connection used in interpreting one mark. Keep this step open to testing."""
    i = ports.index(port)
    return tuple(frozenset(s for s in group if int(s[i]) == bit) for group in space.groups)


def determined(rows, ports, jobs):
    result = {}
    for j in jobs:
        values = {int(s[ports.index(j)]) for s in rows}
        if len(values) == 1:
            result[j] = next(iter(values))
    return result


def plan(ports, job, proof, draft):
    """Read the represented possibilities. Make a full decision before a reply arrives."""
    groups = tuple(g for g in proof if g)
    if not groups:
        return dict(status="conflict", now={}, ask=None, cases={}, assessment={})
    rows = frozenset().union(*groups)
    jobs = job["claims"]
    now = determined(rows, ports, jobs)
    assessment = {}
    for target, claim in draft.items():
        i = ports.index(target)
        bad = [sorted(s for s in group if int(s[i]) != claim) for group in groups]
        defeats = sum(bool(a) for a in bad)
        kind = ("survives" if defeats == 0 else
                "fails" if defeats == len(bad) else "open")
        assessment[target] = dict(standing=kind,
                                  witness=next((a[0] for a in bad if a), None))
    offers = {}
    if len(now) < len(jobs):
        for port in job["available"]:
            i = ports.index(port)
            branches = {str(b): determined([s for s in rows if int(s[i]) == b], ports, jobs)
                        for b in (0, 1)}
            if all(len(conclusions) == len(jobs) for conclusions in branches.values()):
                offers[port] = branches
    ask = next(iter(offers), None)
    status = "ready" if len(now) == len(jobs) else ("ask" if ask else "withhold")
    return dict(status=status, now=now, ask=ask, cases=offers.get(ask, {}),
                assessment=assessment, alternatives=list(offers))


def docket(book, job, space):
    """Generate a draft from the old practice, then check the closure for this use."""
    ports = book["ports"]
    channel, mark = job["first"]
    if mark not in (0, 1) or any(j not in ports for j in job["claims"]+job["available"]):
        raise ValueError("invalid job")
    if not job["claims"] or len(set(job["claims"])) != len(job["claims"]):
        raise ValueError("list each requested claim exactly once")
    old = bind(as_opened(book), ports, channel, mark)
    draft = determined(old[0], ports, job["claims"])
    proof = bind(space, ports, channel, mark)
    response = plan(ports, job, proof, draft)
    for row in response["assessment"].values():
        witness = row["witness"]
        if witness is not None:
            row["path"] = space.paths[witness]
    return dict(draft=draft, response=response)


def release(response, reply=None):
    if response["ask"] is None:
        if reply is not None:
            raise ValueError("unsolicited answer")
        return response["now"].copy()
    if reply not in (0, 1):
        raise ValueError("a reading is required")
    return response["cases"][str(reply)].copy()


def main():
    req = json.loads(input())
    book = req["book"]
    validate(book)
    if req["mode"] == "review":
        from inquiry import review
        def request(question):
            print(json.dumps(dict(question=question)), flush=True)
            return json.loads(input())
        space = review(book, req["job"], request)
    else:
        space = (as_opened(book) if req["mode"] == "old" else imagine(book, req["mode"]))
    record = docket(book, req["job"], space)
    record.update(models=space.models, distinct_reachable_sets=len(space.groups))
    print(json.dumps(record), flush=True)
    action = record["response"]
    reply = json.loads(input()) if action["ask"] is not None else None
    print(json.dumps(release(action, reply)), flush=True)


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    main()
