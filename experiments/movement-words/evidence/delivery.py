"""Transfer from the earlier serialized receiver before selecting row or word."""
from dataclasses import replace
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from recipient import maps, compile_wires
from source import OPEN, Starts, emit, names, one, register, run, separate

TRIO = ("0", "1", "3")
TEST = maps(TRIO, ((0, 2, 2), (2, 0, 1)))


def directions(controls, turn):
    n = len(controls)
    tables = [tuple(max(0, j-1) for j in range(n))]
    if turn:
        tables.append(tuple((j + 1) % n for j in range(n)))
    return maps(controls, tables)


def isolate(n, index):
    return (1,) * (n-1-index) + (0,) * (n-2)


def apply(reader, command_list):
    for command in command_list:
        reader = reader.advance(command)
    return reader.answer()


def one_line():
    cases = []
    for n in range(1, 9):
        controls = TRIO if n == 3 else tuple(map(str, range(n)))
        left, both = (directions(controls, turn) for turn in (False, True))
        simple, complete, streams = {}, {}, set()
        equal_open = 0
        for mask in range(1, 1 << n):
            s = [x for j, x in enumerate(controls) if mask >> j & 1]
            b = one(controls, s, s[0])
            streams.add(separate(b.contacts))
            assert all(not waiting for waiting in b.queues.values())
            assert len(b.samples) == n + 1
            assert set(b.settings) == set(controls)
            assert all(value == n % 2 for value in b.settings.values())
            source, reports = register(b)
            if len(s) > 1:
                assert set(reports) == {OPEN}
                equal_open += 1
            starts = source.hand_over(True)["W"]
            assert starts == Starts(frozenset(s), False)
            simple[mask], complete[mask] = left.deliver(starts), both.deliver(starts)
            assert simple[mask] == left.transmit(mask)
            assert complete[mask] == both.transmit(mask)
            del b, reports, starts, source
            if n >= 3:
                for j in range(n):
                    result = apply(both.receive(complete[mask]), isolate(n, j))
                    if mask == 1 << j:
                        expected = ("fixed", controls[1])
                    else:
                        expected = (("open",) if mask >> j & 1 else ("fixed", controls[0]))
                    assert result == expected
        counts = (len(set(simple.values())), len(set(complete.values())))
        assert len(streams) == 1 and counts == (2*n-1, (1 << n)-1)
        if n >= 3:
            full, no_middle = (1 << n)-1, ((1 << n)-1) ^ 2
            assert simple[full] == simple[no_middle]
            assert complete[full] != complete[no_middle]
        cases.append(dict(starts=n, stream_pairs=len(streams), open_throughout=equal_open,
                          left_only=counts[0], with_turn=counts[1]))
    return cases


def rival():
    open_sets = tuple(m for m in range(1, 8) if m.bit_count() > 1)
    allowed = [tuple(j for j in range(3) if mask >> j & 1) for mask in open_sets]
    witnesses = [(0,), (1, 0), (1, 1, 0)]
    selectors = collisions = 0
    for selector in product(*allowed):
        selectors += 1
        for i, j in combinations(range(4), 2):
            if selector[i] == selector[j]:
                a, b = open_sets[i], open_sets[j]
                differing = (a ^ b).bit_length()-1
                replies = {apply(TEST.receive(TEST.transmit(m)), witnesses[differing])
                           for m in (a, b)}
                assert len(replies) == 2
                collisions += 1
                break
    assert selectors == collisions == 24
    return dict(open_inputs=len(allowed), compatible_selectors=selectors,
                all_have_separating_continuation=collisions)


def wire_example():
    outputs = []
    for selected in (TRIO, TRIO[:2]):
        bench = one(TRIO, selected, "0")
        source, replies = register(bench)
        assert set(replies) == {OPEN}
        packet = TEST.deliver(source.hand_over(True)["W"])
        actual = TEST.receive(packet)
        before = apply(actual, (1, 1, 0))
        other_source, _ = register(bench)
        control = TEST.receive(TEST.deliver(other_source.hand_over(True)["W"]))
        source.receive("read", "W", 0)
        assert source.address("W").kind == "conflict"
        assert other_source.address("W") == OPEN
        assert apply(actual, (1, 1, 0)) == before == apply(control, (1, 1, 0))
        outputs.append((tuple(bench.contacts), tuple(bench.samples), packet, actual))
    (history0, samples0, p, left), (history1, samples1, q, right) = outputs
    assert samples0 == samples1 and separate(history0) == separate(history1)
    earlier = []
    for k in range(3):
        for word in product(range(2), repeat=k):
            assert apply(left, word) == apply(right, word)
            earlier.append(dict(word="".join("ab"[d] for d in word), reply=apply(left, word)))
    wiring = []
    regions = (3, 5, 6, 4)
    chain = [left, right]
    for stage in range(4):
        a, b = chain
        source_index = TEST.regions.index(regions[stage])
        different = [i for i in range(len(a.bits)) if a.bits[i] != b.bits[i]]
        assert set(different) == ({source_index} if stage < 3 else {source_index, TEST.regions.index(6)})
        assert a.bits[source_index] is False and b.bits[source_index] is True
        region = [x for j, x in enumerate(TRIO) if regions[stage] >> j & 1]
        wiring.append(dict(stage=stage, test=region, changed_tests=len(different), full=a.bits[source_index],
                           omitted=b.bits[source_index], replies=[a.answer(), b.answer()]))
        if stage == 3:
            break
        command = (1, 1, 0)[stage]
        destination_index = TEST.regions.index(regions[stage+1])
        assert a.instructions[command][destination_index] == source_index

        if stage == 2:
            data = list(a.bits)
            data[source_index] = b.bits[source_index]
            altered = replace(a, bits=tuple(data))
            assert altered == b and altered.answer() == a.answer() == ("open",)
            control = [a.advance(1).answer(), altered.advance(1).answer()]
            assert control == [("open",)] * 2
            lesion = [device.advance(0).answer() for device in (a, altered, a)]
            assert lesion == [("open",), ("fixed", "3"), ("open",)]
            split = copy_destinations(a)
        chain = [r.advance(command) for r in chain]
    interchange = [apply(TEST.receive(value), (1, 1, 0)) for value in (p, q, p)]
    assert interchange == lesion
    return dict(controls=TRIO, true_driver="0", all_starts=history0, missing_last=history1,
                samples_both=samples0, shorter=earlier, bba=wiring,
                source_changed_after_transfer="conflict", interchange=interchange,
                intermediate_alteration=lesion, unaffected_b=control, split=split)


def copy_destinations(reader):
    # Redirect one receiving wire for a single step, then restore all the
    # original wires before reading or continuing. This is a hardware change.
    valid = {TEST.signature(i) for i in range(8)}
    changed = {}
    for mask in (4, 6):
        row = list(reader.instructions[0])
        target = TEST.regions.index(mask)
        assert row[target] == TEST.regions.index(6)
        row[target] = TEST.regions.index(7)
        modified = replace(reader, instructions=(tuple(row), reader.instructions[1]))
        after = replace(modified.advance(0), instructions=reader.instructions)
        assert after.bits not in valid
        changed[str(mask)] = [after.answer(), after.advance(0).answer()]
    assert changed["4"] == [("fixed", "3"), ("open",)]
    assert changed["6"] == changed["4"][::-1]
    assert reader.advance(0).answer() == reader.advance(0).advance(0).answer() == ("open",)
    return dict(unattainable=True, to_site_3=changed["4"], to_pair_13=changed["6"])


def transfer_limits():
    good = TEST.transmit(7)
    other = maps(("0", "1", "2"), ((0, 2, 2), (2, 0, 1)))
    left = directions(TRIO, False)
    endpoint = Starts(frozenset(("0", "3")), False)
    full = Starts(frozenset(TRIO), False)
    assert left.deliver(endpoint) == left.deliver(full)
    single = maps(("0",), ((0,),))
    bool_contract = replace(single.transmit(1), contract=(("0",), ((True,),), ("0",)))
    checks = {
        "boolean_for_integer": lambda: single.receive(bool_contract),
        "elsewhere": lambda: TEST.deliver(Starts(frozenset(TRIO), True)),
        "none": lambda: TEST.deliver(None),
        "unknown": lambda: TEST.deliver(Starts(frozenset("Z"), False)),
        "empty": lambda: TEST.deliver(Starts(frozenset(), False)),
        "changed_inventory": lambda: other.receive(good),
        "changed_rules": lambda: TEST.receive(left.deliver(endpoint)),
        "truncated": lambda: TEST.receive(replace(good, bits=good.bits[:-1])),
        "unknown_command": lambda: TEST.receive(good).advance(2),
    }
    rejected = {}
    for reason, operation in checks.items():
        try:
            operation()
        except ValueError as exc:
            rejected[reason] = str(exc)
        else:
            raise AssertionError(reason)
    false_packet = TEST.deliver(Starts(frozenset(TRIO[:2]), False))
    assert false_packet == TEST.transmit(3)
    altered = [apply(TEST.receive(value), (1, 1, 0)) for value in (good, false_packet)]
    assert altered == [("open",), ("fixed", "3")]
    new = directions(TRIO, True)
    selected = [apply(new.receive(new.deliver(s)), isolate(3, 1)) for s in (full, endpoint)]
    assert selected == [("open",), ("fixed", "0")]
    return dict(rejected=rejected, silently_omitted=altered, old_left_transfer_equal=True,
                with_new_rotation=selected)


def revisions():
    possible = {TEST.transmit(mask) for mask in range(8)}
    rejected = 0
    for bits in product((False, True), repeat=len(TEST.regions)):
        value = replace(TEST.transmit(7), bits=bits)
        try:
            TEST.receive(value)
        except ValueError:
            assert value not in possible
            rejected += 1
        else:
            assert value in possible
    assert rejected == 248
    partial = compile_wires(TRIO, ((0, 1, 2),))
    filters = compile_wires(TRIO, ((1, 0, 0), (0, 2, 0), (0, 0, 4)))
    counts = [len({w.signature(m) for m in range(1, 8)}) for w in (partial, filters)]
    assert counts == [6, 7]
    eight = directions(tuple(map(str, range(8))), True)
    stages = [len({eight.signature(m, h) for m in range(1, 256)}) for h in range(14)]
    assert stages[4] == 19 and stages[12:] == [223, 255]
    assert eight.signature(255, 12) == eight.signature(254, 12)
    assert [apply(eight.receive(eight.transmit(m)), isolate(8, 0)) for m in (255, 254)] == [
        ("open",), ("fixed", "0")]
    changed = maps(tuple("012E"), ((0, 3, 1, 3), (0, 0, 1, 1)))
    ordinary = set(changed.signature(m) for m in range(1, 8))
    chosen = changed.receive(changed.transmit(6)).advance(0)
    assert chosen == changed.receive(changed.transmit(10))   # {1,E}
    assert chosen.answer() == ("open",) and chosen.advance(0).answer() == ("fixed", "E")
    assert chosen.bits not in ordinary and len(ordinary) == 7
    seen = set()
    todo = [changed.receive(changed.transmit(m)) for m in range(1, 8)]
    while todo:
        state = todo.pop()
        if state.bits not in seen:
            seen.add(state.bits)
            todo.extend(state.advance(a) for a in (0, 1))
    assert len(seen) == 9
    turns = maps(tuple("012"), ((1, 2, 0), (2, 0, 1)), ("yes", "no", "no"))
    target = len({turns.signature(m, 1) for m in range(1, 8)})
    assert target == 7
    return dict(extra_is_target=len(seen), target_after_opposite_turns=target,
                accepted_patterns=len(possible), rejected_patterns=rejected,
                partial_movement=counts[0], filters=counts[1], turn_and_left_by_depth=stages)


def collection(m):
    lines, arms = names(m)
    controls = arms + ["spare"]
    optional = tuple(permutations(range(m), 2))
    n = m + 1
    plain, turn = (directions(controls, use) for use in (False, True))
    pairs, from_one, from_all, codes, physical = set(), set(), set(), set(), set()
    for bits in product((0, 1), repeat=len(optional)):
        kept = {pair for pair, yes in zip(optional, bits) if yes}
        bench = emit(m, kept)
        pairs.add(separate(bench.contacts))
        physical.add((tuple(bench.samples), tuple(bench.drivers.items())))
        starts = run(bench.contacts).hand_over(True)
        original = tuple(plain.deliver(starts[line]) for line in lines)
        batch = tuple(turn.deliver(starts[line]) for line in lines)
        del starts, bench
        from_one.add(batch[0])
        from_all.add(batch)
        codes.add(original)
        for value in original:
            state = plain.receive(value)
            assert [apply(state, (0,) * k) for k in range(n+1)] == (
                [("open",)] * m + [("fixed", controls[0])] * 2)
        responses = []
        # One immutable transmission per history. Compare possible continuations.
        for i, j in optional:
            value = apply(turn.receive(batch[i]), isolate(n, j))
            assert value == (("open",) if (i, j) in kept else ("fixed", controls[0]))
            responses.append(int(value == ("open",)))
        assert tuple(responses) == bits
    assert len(pairs) == len(physical) == len(codes) == 1
    assert len(from_all) == 2 ** len(optional) and len(from_one) == 2 ** (m-1)
    return dict(lines=m, distinct_stream_pairs=len(pairs), physical_records=len(physical),
                left_only=len(codes), rotation_and_left=len(from_all),
                told_row_first=len(from_one), different_continuations=len(optional)*len(from_all))


if __name__ == "__main__":
    print(json.dumps(dict(single=one_line(), three=wire_example(), rival=rival(),
                          access=transfer_limits(), followup=revisions(), batch=[collection(m) for m in (2, 3)]),
                     indent=2))
