"""Fresh grouped deletion, cancellation and forced-only controls. See plan/GROUPS.md."""
from collections import Counter
from itertools import combinations
import json
from after_refusal import propose, proceed, device, require
from one_list import long_input


def grouped(on, contact, log=None):
    """Given refusal on 'on', a passing empty set and persistent refusal."""
    current = tuple(on)
    tests = 0

    def divide(group):
        nonlocal current, tests
        if len(group) < 2:
            return
        middle = len(group)//2
        for part in (group[:middle],group[middle:]):
            absent = set(part)
            attempt = tuple(i for i in current if i not in absent)
            item = dict(omit=part,remaining=len(attempt))
            if log is not None:
                log.append(item)
            reply = contact(attempt)
            require(reply in (0,1), "contact reply")
            item["refusal"] = int(reply)
            tests += 1
            if reply:
                current = attempt
            else:
                divide(part)

    divide(current)
    return current, tests


def test_case(on, wiring, log=None):
    contact = device(wiring)
    require(contact(on) and not contact(()), 'initial conditions')
    found, tests = grouped(on, contact, log)
    require(found in wiring, "missing group")
    require(contact(found) and all(not contact(found[:j]+found[j+1:]) for j in range(len(found))),
            "nonminimal result")
    bound = 2 * len(found) * (len(on)-1).bit_length()
    require(tests <= bound, 'bound broken')
    return found, tests, bound


def check_every_small():
    counts = {}
    for k in range(2,6):
        controls = tuple(range(k))
        pair_space = tuple(combinations(controls,2))
        triples = tuple(combinations(controls,3))
        counts[k] = c = Counter()
        for code in range(1<<len(pair_space)):
            pairs = tuple(p for j,p in enumerate(pair_space) if code & (1<<j))
            admissible = [t for t in triples if not any(a in t and b in t for a,b in pairs)]
            for extra in [None]+admissible:
                wiring = pairs + ((extra,) if extra else ())
                if not wiring:
                    continue
                c["wirings"] += 1
                call = device(wiring)
                for mask in range(1<<k):
                    on = tuple(j for j in controls if mask & (1<<j))
                    if call(on):
                        found, n, bound = test_case(on, wiring)
                        c["refusing_starts"] += 1
                        c["found_triple"] += len(found) == 3
                        c["more_tests_than_singles"] += n > len(on)
                        c["same_tests_as_singles"] += n == len(on)
                        c["fewer_tests_than_singles"] += n < len(on)
                        c["max_diagnostic_contacts"] = max(c["max_diagnostic_contacts"],n)
        expected_wires = (1<<len(pair_space))-1 + (len(triples)*(1<<(len(pair_space)-3)) if triples else 0)
        require(c['wirings']==expected_wires, 'wiring count')
    return counts


def check_long():
    k, reports = long_input(498)
    on = propose(k,reports,())
    require(on == tuple(range(1000)), 'changed first proposal')
    trace = []
    found, n, bound = test_case(on, ((0,1),), trace)
    require(propose(k, reports, (found,)) is None, 'final exclusion')
    # Rewire the same apparatus and relabel the control addresses to preserve the chain.
    out=[]
    for pair in [(0,1),(0,999),(281,694),(998,999),(499,500)]:
        permutation = list(pair) + [j for j in range(k) if j not in pair]
        def address(a):
            return 2*permutation[a//2] + (a%2)
        changed = tuple((address(a),address(b),v) for a,b,v in reports)
        # Hold the all-on starting proposal fixed under this relabelling.
        fixed = tuple((i,1) for i in on)
        require(propose(k, changed, (), fixed) == on, 'relabeled proposal')
        g, m, cap = test_case(on, (pair,))
        require(propose(k, changed, (g,)) is None, 'relabeled exclusion')
        out.append(dict(pair=g, proposals=1, diagnostics=m, diagnostic_bound=cap))
    # Ranges below are always slices of the original natural order. No labels hidden.
    compact=[]
    for r in trace:
        omit=r['omit']
        require(tuple(range(omit[0],omit[-1]+1)) == omit, 'unexpected interval')
        compact.append(dict(first_omitted=omit[0],last_omitted=omit[-1],
                            size_after_deletion=r['remaining'],refused=r['refusal']))
    return dict(initial='all 1000',pair=found,proposals=1,diagnostics=n,diagnostic_bound=bound,
                transcript=compact,relabelled=out)


def forced_only():
    readings = ((1,3,1),(1,5,1),(3,5,1))
    wiring = tuple(combinations(range(3),2))
    forced = tuple(i for i in range(3) if propose(3,readings,(),((i,0),)) is None)
    require(forced == () and device(wiring)(forced) == 0, 'empty passes')
    require(propose(3,readings,()) is not None and propose(3,readings,wiring) is None, 'no completion')
    result = proceed(3,readings,device(wiring))
    require(result[:2] == (True,False), 'no working block')
    return dict(forced=forced,refusal_on_forced_only=0,feasible_control_set=propose(3,readings,()),
                possible_final_values=[0],discovered=result[2])


def cancellation():
    from ada_colab import predicted_bits, flag
    inputs = ((1,1,1),(3,3,1),(4,6,1))
    _, settings = predicted_bits(4, inputs, (), True)
    settings = [tuple(i for i,v in enumerate(s) if flag(v,7)) for s in settings]
    require(settings == [(0,1),(0,1,3)], 'preference changed')
    def cancels(on):
        return int(0 in on and 1 in on and 2 not in on)
    traces = []
    for s in settings:
        trace=[]
        inferred=proceed(4, inputs, cancels, force_first=s, log=trace)
        require(inferred[:2] == (True,False), 'expected wrong exclusion')
        traces.append(trace)
    good=(0,1,2)
    require(not cancels(good) and propose(4,inputs,(),tuple((i,int(i in good)) for i in range(4))) == good,
            'counterexample')
    return dict(two_failed_starts=settings,wrong_exclusions=traces,passing_alternative=good)


if __name__ == '__main__':
    save = dict(long=check_long(),small=check_every_small(),
                forced_only=forced_only(), cancellation=cancellation())
    print(json.dumps(save,indent=2))
