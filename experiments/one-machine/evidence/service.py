"""Finite checks of continuing-access.md, before the construction.

The examiner supplies the worlds, available operations, delivery variants,
exact replies and service graphs. A discrepancy between either pair of
calculations, or with a stated prediction, would reopen the corresponding
claim. These are possibilities of use, not histories of the tape programs.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import product
import json

BITS = (0, 1)
PAIRS = tuple(product(BITS, repeat=2))
TESTS = tuple(product(BITS, repeat=4))  # in order 00, 01, 10, 11
MODES = ("ordinary", "reported absence", "silence", "possible refusal")


# A registration changes the available operations. Keep the original world
# beside the remaining condition, including anything destroyed by inspection.
def delivery(value, mode):
    if mode == "possible refusal":
        return (value, "refused")  # contact made, reading may be withheld
    if value == 0 and mode == "silence":
        return (None,)            # no clock and no return, not a registration
    if value == 0 and mode == "reported absence":
        return ("empty",)
    return (value,)


def inspections(problem, worlds, mode, choices=BITS):
    """Construct every reachable nonempty set and every total operation."""
    def operations(world, condition):
        if condition == "done":
            return {}
        if problem == "screen":
            i, j = world
            return {test: (delivery(test[2*i+j], mode), "done") for test in TESTS}
        x, y0, y1 = world[:3]
        ys = (y0, y1)
        if problem == "erase":
            if condition == "start":
                return {i: (delivery(x, mode), ("sealed", 1-i)) for i in BITS}
            phase, remaining = condition
            if phase == "sealed":
                return {"directive": ((world[3],), ("open", remaining))}
            return {remaining: ((ys[remaining],), "done")}
        # Either order. Choosing a y consumes the other y. Only the x
        # contact is subject to the delivery variation in these two problems.
        available = {}
        if condition != "need y":
            after = "need y" if condition == "start" else "done"
            available["x"] = (delivery(x, mode), after)
        if condition != "need x":
            after = "need x" if condition == "start" else "done"
            for i in choices:
                available[i] = ((ys[i],), after)
        return available

    root = frozenset((w, "start") for w in worlds)
    todo = [root]
    graph = {}
    while todo:
        here = todo.pop()
        if here in graph:
            continue
        graph[here] = {}
        rows = [(w, operations(w, c)) for w, c in here]
        for action in set.intersection(*(set(row) for w, row in rows)):
            groups = defaultdict(set)
            for w, row in rows:
                replies, after = row[action]
                for reply in replies:
                    groups[reply].add((w, after))
            if None not in groups:
                edges = {r: frozenset(g) for r, g in groups.items()}
                graph[here][action] = edges
                todo.extend(edges.values())
    return root, graph


def mark(problem, worlds, target, root, graph):
    """Iterate up from a common final act, retaining all possible first acts."""
    required = dict(zip(worlds, target, strict=True))

    def final(condition):
        # The screen may be skipped for a constant. Erasure requires a
        # contact and directive. A still sealed mark need not then be read.
        return (condition == "done" or problem == "screen" or
                (problem == "erase" and condition[0] == "open"))

    ranks = {s: 0 for s in graph if all(final(c) for w, c in s)
             and len({required[w] for w, c in s}) == 1}

    def possible(s):
        return {a for a, edges in graph[s].items() if all(t in ranks for t in edges.values())}

    for rank in range(1, len(graph)+1):
        additions = {s: rank for s in graph if s not in ranks and possible(s)}
        if not additions:
            break
        ranks.update(additions)
    first = possible(root)
    if ranks.get(root) == 0:
        first.add("answer")
    return first, ranks.get(root), possible


# Independent forward enumeration. A code specifies the first contact and
# any continuation choices, then a complete answer table on its possible
# records. No sets of retained circumstances are used. An ignored last
# mark is represented by an answer table constant in that argument.
def records(bit, mode):
    if mode == "silence" and not bit:
        return (None,)
    if mode == "possible refusal":
        return (bit, 2)
    # In reported absence, code 0 denotes the explicit empty indication.
    return (bit,)


def enumerate_answers(codes, alphabet):
    outputs = defaultdict(set)
    count = 0
    for first, histories in codes:
        # Count only assignments on reachable records, including a lone
        # registration for a constant test. Count blocked attempts too.
        keys = sorted(set().union(*histories) - {None})
        for answers in product(alphabet, repeat=len(keys)):
            count += 1
            table = dict(zip(keys, answers, strict=True))
            if any(None in row for row in histories):
                continue
            result = tuple(table[row[0]] for row in histories)
            if all(table[h] == value for row, value in zip(histories, result) for h in row):
                outputs[result].add(first)
    return outputs, count


def screen(mode):
    root, graph = inspections("screen", PAIRS, mode)
    result = {}
    for length in (1, 2):
        # Each fixed script, even granted in advance. A pair of stored
        # replies can be delivered in order. A single fixed impossible
        # script suffices to rule out a guarantee as requests arrive.
        codes = [("answer", [(0,)]*4)]
        for test in TESTS:
            codes.append((test, [records(value, mode) for value in test]))
        direct, count = enumerate_answers(codes, BITS if length == 1 else PAIRS)
        targets = TESTS if length == 1 else tuple(tuple(zip(f, g)) for f in TESTS for g in TESTS)
        for target in targets:
            first, _, _ = mark("screen", PAIRS, target, root, graph)
            assert first == direct.get(target, set()), (mode, target, first, direct.get(target))
            limit = 1 if mode in ("silence", "possible refusal") else 2
            assert bool(first) == (len(set(target)) <= limit)
        label = "one request" if length == 1 else "ordered pair known in advance"
        result[label] = dict(scripts=len(targets), procedures=count, possible=len(direct))
        if length == 2:
            assert PAIRS not in direct
            result["report first mark then second"] = PAIRS in direct
    return result


def erasures(mode):
    results = {}
    for timing, indices in (("early 0", (0,)), ("early 1", (1,)), ("late", BITS)):
        worlds = tuple(product(BITS, BITS, BITS, indices))
        target = tuple(w[1+w[3]] for w in worlds)
        root, graph = inspections("erase", worlds, mode)
        first, rank, _ = mark("erase", worlds, target, root, graph)
        codes = []
        for i in BITS:
            histories = [tuple(None if r is None else (r, d, b if i == 0 else a)
                               for r in records(x, mode)) for x, a, b, d in worlds]
            codes.append((i, histories))
        direct, count = enumerate_answers(codes, BITS)
        expected = {1-indices[0]} if timing != "late" and mode != "silence" else set()
        assert first == direct.get(target, set()) == expected, (mode, timing, first)
        results[timing] = dict(procedures=count, first_contacts=sorted(first), rank=rank)
    return results


def adaptive(mode):
    worlds = tuple(product(BITS, repeat=3))
    target = tuple((a, b)[x] for x, a, b in worlds)
    result = {}
    for name, choices in (("free", BITS), ("fixed 0", (0,)), ("fixed 1", (1,))):
        root, graph = inspections("adaptive", worlds, mode, choices)
        first, rank, possible = mark("adaptive", worlds, target, root, graph)
        # Taking y first fixes its index. Taking x first allows one index
        # per actual registration. The chosen index is known from the rule.
        codes = []
        for i in choices:
            codes.append((i, [tuple(None if r is None else (w[1+i], r)
                                    for r in records(w[0], mode)) for w in worlds]))
        signals = sorted({r for x in BITS for r in records(x, mode) if r is not None})
        for indices in product(choices, repeat=len(signals)):
            follow = dict(zip(signals, indices, strict=True))
            codes.append((("x", indices), [tuple(None if r is None else (r, w[1+follow[r]])
                                                  for r in records(w[0], mode)) for w in worlds]))
        direct, count = enumerate_answers(codes, BITS)
        expected = {"x"} if name == "free" and mode in ("ordinary", "reported absence") else set()
        assert first == expected, (mode, name, first)
        schedules = first - {"x"}
        row = dict(procedures=count, first=sorted(first), rank=rank)
        if "x" in first:
            continuations = graph[root]["x"]
            replies = ("empty", 1) if mode == "reported absence" else (0, 1)
            schedules.update(("x", ys) for ys in product(*(possible(continuations[r])
                                                            for r in replies)))
            row["next y by registration"] = {
                str(r): sorted(possible(t)) for r, t in continuations.items()}
            assert schedules == {("x", (0, 1))}
        assert schedules == direct.get(target, set()), (mode, name, schedules)
        result[name] = row
    return result


# A demand starts a pending node. All edges out of pending nodes are
# admitted choices of execution. End records a completed use or preparation.
@dataclass(frozen=True)
class End:
    state: object
    acceptable: bool = True


def terminating(graph, retained):
    """Every path must finish acceptably in retained. No fairness premise."""
    good = {End(s) for s in retained}
    while True:
        more = {p for p, exits in graph.items() if exits and set(exits) <= good}
        if more <= good:
            return good
        good.update(more)


def full_runs(demands, graph, entries, uses):
    """Unroll all paths. A repeated pending vertex witnesses possible
    divergence. Reset the path only at a successful service boundary.
    """
    def visit(p, left, path):
        if isinstance(p, End):
            if not p.acceptable:
                yield False
            elif not left or not demands[p.state]:
                yield True
            else:
                for demand in demands[p.state]:
                    yield from visit(demand, left-1, ())
        elif p in path or not graph[p]:
            yield False
        else:
            for q in graph[p]:
                yield from visit(q, left, path+(p,))

    # Exhaust even the siblings of a failed path. Empty preparation fails.
    return {outcome for p in entries for outcome in visit(p, uses, ())} == {True}


def descent(demands, graph, preparations=None):
    """Compare every W through N+1 with independently followed continuations."""
    retained = set(demands)
    layers, prepared = [], []
    for n in range(len(demands)+2):
        direct = {s for s in demands if full_runs(demands, graph, (End(s),), n)}
        assert retained == direct, (n, graph, retained, direct)
        layers.append(sorted(retained))
        good = terminating(graph, retained)
        accepted = []
        for name, entries in (preparations or {}).items():
            passes = bool(entries) and set(entries) <= good
            assert passes == full_runs(demands, graph, entries, n), (n, name, graph)
            if passes:
                accepted.append(name)
        prepared.append(sorted(accepted))
        following = {s for s, requests in demands.items() if set(requests) <= good}
        assert following <= retained
        retained = following
    assert layers[-2] == layers[-1]
    return layers, prepared


def supplies():
    # Either inspect without consuming or spend one. A promised spend
    # remains a demand even with empty stock.
    examples = {}
    for k in range(7):
        demands = {s: (("inspect", s), ("spend", s)) for s in range(k+1)}
        graph = {}
        for s in demands:
            graph["inspect", s] = (End(s),)
            graph["spend", s] = (End(s-1),) if s else ()
        layers, _ = descent(demands, graph)
        assert layers == [list(range(n, k+1)) for n in range(k+3)]
        fail = next(n for n, layer in enumerate(layers) if k not in layer)
        assert fail == k+1
        examples[k] = fail
        if k == 3:
            sample = layers
    reuse, _ = descent({1: ("inspect", "spend")}, {"inspect": (End(1),), "spend": (End(1),)})
    assert all(layer == [1] for layer in reuse)
    return dict(first_failed_use_by_starting_stock=examples, W_at_capacity_3=sample, reusable_W=reuse)


def two_states():
    # Two boundary states and two pending nodes. Each pending node has
    # any subset of the five possible exits, including the empty subset.
    exits = (End(0), End(1), End(0, False), "a", "b")
    menus = [tuple(e for e, take in zip(exits, mask) if take)
             for mask in product(BITS, repeat=len(exits))]
    levels = Counter()
    for a, b in product(menus, repeat=2):
        layers, _ = descent({0: ("a",), 1: ("b",)}, {"a": a, "b": b})
        levels[tuple(map(len, layers))] += 1
    assert sum(levels.values()) == 1024
    return {" ".join(map(str, k)): v for k, v in sorted(levels.items())}


def completion():
    ok = End("ready")
    graph = {"serve": (ok,), "blocked": (), "refuse": (End("ready", False),),
             "cycle": (ok, "again"), "again": ("cycle",),
             "can block": (ok, "blocked"), "can refuse": (ok, "refuse")}
    # Check the very same branches in preparation and in a promised use.
    preparations = {p: (p,) for p in graph}
    preparations["no runs"] = ()
    preparations["two good starts"] = ("serve", ok)
    _, accepted = descent({"ready": ("serve",)}, graph, preparations)
    assert all(names == ["serve", "two good starts"] for names in accepted)
    service = {}
    for p in graph:
        layers, _ = descent({"ready": ("serve", p)}, graph)
        service[p] = bool(layers[-1])
        assert service[p] == (p == "serve")
    vacuous, _ = descent({"ready": ()}, {})
    assert all(layer == ["ready"] for layer in vacuous)
    return dict(promised_use=service, preparations=list(preparations),
                all_preparation_runs_acceptable=accepted[-1], no_demand=bool(vacuous[-1]))


def common_rule():
    # Exactly two available fixed rules. The demand in either hidden
    # state is identical to the recipient. Only the examiner sees the bit.
    demands = {"start": ("split",), "0": ("ask0",), "1": ("ask1",)}
    preps = {"start": (End("start"),), "either hidden bit": ("split",),
             "only 0": (End("0"),), "only 1": (End("1"),)}
    results = {}
    for label, replies in (("always 0", (0, 0)), ("always 1", (1, 1)),
                           ("observer sees bit", (0, 1))):
        graph = {"split": (End("0"), End("1"))}
        for i, reply in enumerate(replies):
            graph["ask"+str(i)] = (End(str(i), reply == i),)
        layers, accepted = descent(demands, graph, preps)
        if replies[0] == replies[1]:
            b = str(replies[0])
            assert layers[1] == [b, "start"] and layers[2] == [b]
            assert accepted[-1] == ["only "+b]
        else:
            assert layers[-1] == sorted(demands) and accepted[-1] == sorted(preps)
        results[label] = dict(W=layers, continuing_preparations=accepted[-1])
    return results


def main():
    inspections_checked = {mode: dict(screen=screen(mode), erasures=erasures(mode),
                                      indexed_y=adaptive(mode)) for mode in MODES}
    service = dict(supplies=supplies(), graphs_by_sizes_of_W0_through_W3=two_states(),
                   completion=completion(), common_rule=common_rule())
    print(json.dumps(dict(inspections=inspections_checked, service=service),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
