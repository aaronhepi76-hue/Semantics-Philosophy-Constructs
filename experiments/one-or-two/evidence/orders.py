"""Outside tests 1, 2 and the direction controls in 4 of agenda/one-or-two.md.

Run python3 -ISB orders.py. No receiver consults this enumeration.
"""

from collections import Counter
from itertools import combinations, pairwise, product
import json
from math import factorial


ONE = ("L", "X", "Y", "R", "N")
TWO = ("L", "X1", "Y1", "X2", "Y2", "R")
REQUIREMENTS = ("shared", "closing", "succession")


def wire(pair):
    return "-".join(pair)


def local_orders(sites, primary, joined):
    """Interleave the four local events on every wire. Include isolated rises."""
    rise = {x: "+" + x for x in sites}
    for use, ((_, x), (y, _)) in zip(joined, pairwise(primary)):
        if use:
            rise[x] = rise[y] = "+" + x + "=" + y
    needs = {event: set() for event in rise.values()}
    for src, dst in primary:
        pulse = wire((src, dst))
        needs["!" + pulse] = {rise[src]}
        needs[">" + pulse] = {"!" + pulse}
        needs[rise[dst]].add(">" + pulse)

    def extend(done, events):
        if len(done) == len(needs):
            yield events
            return
        for event, prior in needs.items():
            if event not in done and prior <= done:
                yield from extend(done | {event}, events + (event,))

    yield from extend(set(), ())


def facts(primary, events, rank):
    """Test actual moments. A long use has to hold in one and the same history."""
    singles = []
    for left, right in pairwise(primary):
        x, y = left[1], right[0]
        singles.append((rank[x] == rank[y], rank[x] <= rank[y],
                        events.index(">" + wire(left)) < events.index("!" + wire(right))))
    if len(singles) == 1:
        return singles[0] + (rank["L"] < rank["R"],)
    return tuple(value for a, b in zip(*singles) for value in (a, b, a and b))


def reference(sites, primary):
    """One bit per explicit rise order. Keep both outcomes of each question.

    Extra reports distinguish rise orders only. A report from s through d
    requires s earlier than d. If so, insert its two actions just after s
    rises, preserving all the primary events. Delivery can wait until later.
    """
    width = 4 if sites == ONE else 9
    yes, no = [0] * width, [0] * width
    earlier = dict.fromkeys(((x, y) for x in sites for y in sites if x != y), 0)
    bits, samples, counts = {}, {}, Counter()
    for joined in product((False, True), repeat=len(primary) - 1):
        key = "".join(str(int(j)) for j in joined)
        for events in local_orders(sites, primary, joined):
            counts[key] += 1
            rises = tuple(e[1:] for e in events if e.startswith("+"))
            rank = {x: i for i, group in enumerate(rises) for x in group.split("=")}
            if rises not in bits:
                bits[rises] = 1 << len(bits)
                for x, y in earlier:
                    if rank[x] < rank[y]:
                        earlier[x, y] |= bits[rises]
            bit = bits[rises]
            answers = facts(primary, events, rank)
            for i, answer in enumerate(answers):
                (yes if answer else no)[i] |= bit
            samples.setdefault((bit, answers), events)

    # Independent lists of four actions per wire when no pair shares a rise.
    n = len(sites) + 2 * len(primary)
    assert counts["0" * (len(primary) - 1)] == factorial(n) // (24 ** len(primary))
    full = (1 << len(bits)) - 1
    assert all(y | n == full for y, n in zip(yes, no))
    return full, earlier, yes, no, samples, counts


def paths(sites, reports):
    """Use only reported arrows in the proposed criteria."""
    reach = {x: set() for x in sites}
    for x, y in reports:
        reach[x].add(y)
    for via in sites:
        for destinations in reach.values():
            if via in destinations:
                destinations.update(reach[via])
    return reach


def one_prediction(reach):
    xy, yx = "Y" in reach["X"], "X" in reach["Y"]
    lr, rl = "R" in reach["L"], "L" in reach["R"]
    possible = (not (xy or yx), not yx, not rl, not rl)
    forced = (False, xy, xy, lr)
    return possible, forced


def two_prediction(reach):
    c1, c2 = "X1" not in reach["Y1"], "X2" not in reach["Y2"]
    s1, s2 = c1 and "Y1" not in reach["X1"], c2 and "Y2" not in reach["X2"]
    p1, p2 = "L" not in reach["X2"], "Y1" not in reach["R"]
    return (s1, s2, s1 and s2 and "X1" not in reach["Y2"],
            c1, c2, c1 and c2 and "X1" not in reach["Y2"],
            p1, p2, p1 and p2 and "L" not in reach["R"])


def check_actions(events, ports, allow_drop=False):
    """Validate the named physical actions, then deliver via the given wiring."""
    up, travelling, ready = set(), set(), set()
    for event in events:
        action, name = event[0], event[1:]
        if action == "+":
            sites = name.split("=")
            assert up.isdisjoint(sites)
            up.update(sites)
        elif action == "-":
            assert allow_drop and name == "X=Y" and {"X", "Y"} <= up
            up.difference_update(("X", "Y"))
            allow_drop = False
        elif action == "!":
            assert name.split("-")[0] in up and name not in travelling | ready
            travelling.add(name)
        elif action == ">":
            assert name.split("-")[1] not in up
            travelling.remove(name)
            ready.add(name)
        else:
            raise ValueError(event)
    assert not travelling and ready == set(ports)
    return [ports[pulse] for pulse in ports]


def witness(events, primary, extra):
    """Insert the additional pulses and check all the physical actions locally."""
    complete = []
    for event in events:
        complete.append(event)
        if event.startswith("+"):
            for pair in extra:
                if pair[0] in event[1:].split("="):
                    complete.extend(("!" + wire(pair), ">" + wire(pair)))
    check_actions(complete, {wire(pair): wire(pair) for pair in primary + extra})
    return " ".join(complete)


def examples(sites, primary, extra, samples, mask):
    """One realisation per combination of answers, including order reversals."""
    result = {}
    for (bit, answers), events in samples.items():
        if bit & mask:
            key = "".join(str(int(v)) for v in answers)
            if key not in result:
                result[key] = witness(events, primary, extra)
    return result


def compare(sites, selected):
    primary = tuple(zip(sites[::2], sites[1::2]))
    free = [e for e in combinations(sites, 2) if e not in primary]
    full, earlier, yes, no, samples, counts = reference(sites, primary)
    one = sites == ONE
    names = REQUIREMENTS + (("L_before_R",) if one else ())
    rows = ("impossible", "optional", "forced") if one else ()
    totals = {key: Counter(dict.fromkeys(rows, 0)) for key in names}
    consistent, examples_by_extra = 0, {}

    for choices in product((0, 1, 2), repeat=len(free)):
        extra = tuple(e if d == 1 else e[::-1] for e, d in zip(free, choices) if d)
        admitted = full
        for edge in extra:
            admitted &= earlier[edge]
        reach = paths(sites, primary + extra)
        acyclic = all(v not in reach[v] for v in sites)
        if acyclic != bool(admitted):
            raise AssertionError((primary, extra, "consistency", acyclic, admitted))
        if not admitted:
            continue
        consistent += 1
        possible = tuple(bool(bits & admitted) for bits in yes)
        if one:
            forced = tuple(not (bits & admitted) for bits in no)
            test = possible, forced
            prediction = one_prediction(reach)
            for name, p, f in zip(names, possible, forced):
                totals[name]["forced" if f else "optional" if p else "impossible"] += 1
        else:
            test = possible
            prediction = two_prediction(reach)
            for i, name in enumerate(names):
                a, b, both = possible[3*i:3*i+3]
                totals[name][f"{int(a)}{int(b)}{int(both)}"] += 1
        if test != prediction:
            raise AssertionError((primary, extra, "orders", test, "paths", prediction))
        if len(extra) <= 2:
            key = " ".join(sorted(map(wire, extra))) or "none"
            if key in selected:
                examples_by_extra[key] = examples(sites, primary, extra, samples, admitted)

    assert examples_by_extra.keys() == selected
    assert all(row.total() == consistent for row in totals.values())
    return {
        "sites": sites, "primary": list(map(wire, primary)),
        "primary_event_orders_by_joined_pairs": counts,
        "distinct_rise_orders_including_joins": full.bit_count(),
        "backgrounds": 3 ** len(free), "consistent": consistent,
        "inconsistent": 3 ** len(free) - consistent,
        "comparisons_on_consistent_backgrounds": consistent * (8 if one else 9),
        "disagreements": 0, "by_requirement": totals,
        "witnesses_by_extra_reports_then_history_bits": examples_by_extra,
    }


def fixed_ends():
    """Fix L before R by a third report. Even the rise order is unchanged."""
    primary = (("L", "X"), ("Y", "R"))
    cases = {}
    for events in local_orders(ONE, primary, (False,)):
        if [e[1:] for e in events if e.startswith("+")] != list("LYNXR"):
            continue
        if events.index(">L-X") < events.index("!Y-R"):
            relation = "incoming_passes_before_outgoing_release"
        elif events.index(">Y-R") < events.index("!L-X"):
            relation = "outgoing_passes_before_incoming_release"
        else:
            relation = "overlap"
        cases.setdefault(relation, witness(events, primary, (("L", "R"),)))
    assert len(cases) == 3
    return cases


def alternatives(one):
    """The source of a direction record is outside the recipient."""
    cases = {
        "ordinary": "+L !L-X >L-X +X=Y !Y-R >Y-R +R",
        "two_under_common_control": "+L !L-X >L-X +X=Y !Y-R >Y-R +R",
        "separate": "+L !L-X >L-X +X +Y !Y-R >Y-R +R",
        "split_with_return": "+Y !Y-R >Y-R +R !R-L >R-L +L !L-X >L-X +X",
        "drop_with_return": "+X=Y !Y-R >Y-R +R !R-L >R-L +L -X=Y !L-X >L-X +X=Y",
        "reversed_inlet_with_return": "+X=Y !Y-R >Y-R +R !R-L >R-L !X-L >X-L +L",
    }
    output = {}
    for name, actions in cases.items():
        returns = name.endswith("_with_return")
        first = "X-L" if name == "reversed_inlet_with_return" else "L-X"
        ports = {first: "L-X", "Y-R": "Y-R"}
        if returns:
            ports["R-L"] = "R-L"
        delivered = check_actions(actions.split(), ports, name == "drop_with_return")
        assert delivered == ["L-X", "Y-R"] + (["R-L"] if returns else [])
        output[name] = {"actions": actions, "directions_delivered": delivered}
    matches = one["witnesses_by_extra_reports_then_history_bits"]
    assert "1111" in matches["none"] and "0111" in matches["none"]
    assert set(matches["R-L"]) == {"0000"}
    return output


def main():
    one = compare(ONE, {"none", "L-R", "N-Y X-N", "N-X Y-N", "R-L"})
    two = compare(TWO, {"Y2-X1", "R-L", "X2-L"})
    print(json.dumps({
        "plan": "agenda/one-or-two.md revision 3 at a708c31",
        "key": "+ rise, = same change, - drop, ! release, > passage. A-B goes from A through B.",
        "one_history_bits": "shared, closing, succession, L before R in this history",
        "two_history_bits": "shared, closing, succession, each in order [1,1] [2,2] [1,2]",
        "two_count_bits": "possible separately on [1,1] [2,2] [1,2] in the same background",
        "one": one, "two": two,
        "fixed_ends_with_L_to_R": fixed_ends(),
        "matched_direction_records": alternatives(one),
        "scope": [
            "Every free unordered pair has one direction or neither. All primary reports are present.",
            "Only proposed pairs may share rises. Other rises and all pulse events are distinct.",
            "Extra pulses can be inserted between rises. Delivery can be delayed arbitrarily.",
            "The matched records compare directions alone. The common control supplies the same change.",
            "Drop and reversed wiring are separate exceptions to persistence and faithful inlets.",
            "No receiver operations, deadlines, repeated reports or longer chains tested here.",
        ],
    }, indent=2))


if __name__ == "__main__":
    main()
