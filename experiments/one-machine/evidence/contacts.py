"""Independent address checks, receiver histories and changes to live deliveries."""
import json
from itertools import combinations, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from scene import Scene, sent, site
from parts import BITS, PAIRS, MODES, USES

D, P = MODES
BOOL = (False, True)
CASES = tuple(product(USES, BOOL, BOOL))
REPLY = ("math", "value", 1)
TERM = ("B", "term", 1)
RETURN = ("field", "return", 1)


def inv(x):
    return "01"[x == "0"]


def expected(x, y, mode):
    if mode == D:
        return "0" if x == y else "1"
    return str(int(x) * int(y))


def through_setting(history, part):
    """All arrivals before and including the part's last commitment."""
    end = max(i for i, e in enumerate(history) if e.part == part and
              e.send and e.send[0] == "set")
    return tuple(e.incoming for e in history[:end+1] if e.part == part and e.incoming)


def check_done(scene, rows, b_first, direction, sites):
    assert site(rows) == direction
    sets = [e.part for e in rows if e.send and e.send[0] == "set"]
    assert sets == (["B", "A"] if b_first else ["A", "B"])
    assert sent(rows, "field", "return") == [sites[int(direction)]]
    g = scene.engine
    assert all(not g.enabled(k) and not g.view(k)[2] for k in g.names)
    assert g.view("B")[0].startswith("ready:")
    assert g.view("A") == scene.earlier
    assert g.view("shutter")[0] == "start" and g.view("field")[0] == "start"
    assert g.view("words")[0] == "start"
    if "math" in g.names:
        assert g.view("math")[0] == "start"


def observed(rows, part, pin):
    return [e.incoming[1] for e in rows if e.part == part and e.incoming and e.incoming[0] == pin]


def verify_read(rows, source, bit, t, inside):
    visits = [e for e in rows if e.part == "B" and
              e.before.split(":")[0] in {"saved", "recent", "original"}]
    one, = visits
    assert one.before.startswith(source + ":")
    if source != "original":
        assert one.symbol == bit
    else:
        q, r, active = one.before.split(":")[1]
        assert active == t and expected(q, r, D) == bit
    if inside:
        assert one.send is None and one.after[-1] == expected(bit, t, P)
    else:
        assert one.send == ("term", bit + "&" + t)
    return one


def histories():
    summary = {}
    for use, inside, reverse in CASES:
        runs = errors = changed = hidden = wrong = 0
        records = {}
        for x, y, first, middle, last in product(BITS, BITS, PAIRS, PAIRS, PAIRS):
            s = Scene(x, y, use, inside, reverse)
            site1 = expected(x, y, D)
            r = first[int(site1)]
            k = expected(y, r, D)
            a = s.act(first, D)
            check_done(s, a, reverse, site1, first)
            assert s.engine.view("B") == ("ready:" + y + r + r, {1: k}, ())
            assert observed(a, "B", "reading") == [r]
            site2 = expected(x, r, D)
            t = middle[int(site2)]
            b = s.act(middle, D)
            check_done(s, b, reverse, site2, middle)
            assert s.engine.view("B") == ("ready:" + y + r + t, {1: k}, ())
            assert observed(b, "B", "reading") == [t]
            target = expected(x, t, P)
            predicted = expected(k, t, P)
            c = s.act(last, P)
            check_done(s, c, reverse, predicted, last)
            verify_read(c, {"early": "saved", "late": "recent",
                            "agreement": "original"}[use], k, t, inside)
            assert s.engine.view("B") == ("ready:" + y + r + last[int(predicted)], {1: k}, ())
            if inside:
                assert "math" not in s.engine.names and not sent(s.events, "B", "term")
            else:
                assert observed(s.events, "math", "term") == [y + "^" + r]*2 + [k + "&" + t]
                assert observed(s.events, "B", "answer") == [k, k, predicted]
            if first == "01":
                assert k == x and predicted == target
            if first == "10":
                assert k != x and (predicted != target) == (t == "1")
                errors += predicted != target
                hidden += predicted != target and last[0] == last[1]
            wrong += predicted != target
            changed += k != x
            if middle == t*2 and last == "01":
                records[x, y, first, t] = (through_setting(s.events, "A"),
                                           through_setting(s.events, "B"), predicted)
            runs += 1
        # Compare *all* collisions for B, including different first sites,
        # and all of A's histories for each x. The final return is too late.
        matches = 0
        for y, p, q, t in product(BITS, PAIRS, PAIRS, BITS):
            if p[int(y)] == q[1-int(y)]:
                assert records["0", y, p, t][1] == records["1", y, q, t][1]
                matches += 1
        for x in BITS:
            assert len({v[0] for w, v in records.items() if w[0] == x}) == 1
        for x, y, t in product(BITS, repeat=3):
            f, g = (records[x, y, p, t][2] for p in ("01", "10"))
            assert (f != g) == (t == "1")
        label = " ".join([use, "inside" if inside else "returned", "BA" if reverse else "AB"])
        summary[label] = dict(three_acts=runs, initial_value_differs=changed,
                              product_misdirections=wrong, reversed_wrong_site=errors,
                              reversed_wrong_site_same_last_reading=hidden, overlap_pairs=matches)
    return summary


def range_check():
    """Any admissible rules for the first two acts must give their required
    directions. Through the third commitment the information is at most x
    on A and y,r,t on B. For each of A's four tables determine whether
    all B's forced settings on each equal record can agree.
    """
    counts = {}
    for size in range(1, 5):
        for family in combinations(PAIRS, size):
            a_rules = []
            for a in PAIRS:
                b = {}
                for x, y, pair, t in product(BITS, BITS, family, BITS):
                    r = pair[int(expected(x, y, D))]
                    need = int(a[int(x)]) ^ (int(x) * int(t))
                    b.setdefault((y, r, t), set()).add(need)
                if all(len(values) == 1 for values in b.values()):
                    a_rules.append(a)
            disjoint = not {p[0] for p in family} & {p[1] for p in family}
            assert bool(a_rules) == disjoint
            counts[" ".join(family)] = a_rules
    return counts


def words_used():
    controls = []
    for x, y, t, extra in product(BITS, BITS, BITS, BOOL):
        cases = {}
        for force, word in product(("do", "quote"), MODES):
            s = Scene(x, y)
            s.act("01", D)
            s.act(t*2, D)
            if extra:
                s.act(t*2, P)
            before = s.engine.view("B")
            rows = s.act("01", word, force)
            assert observed(rows, "words", "word") == [force, word]
            if force == "do":
                target = expected(x, t, word)
                check_done(s, rows, False, target, "01")
                assert observed(rows, "A", "order") == observed(rows, "B", "order") == [word]
                settings = sent(rows, "A", "set") + sent(rows, "B", "set")
                assert settings == ([x, t] if word == D else ["0", target])
                cases[word] = settings
            else:
                assert all(e.part == "words" and e.send is None for e in rows)
                assert s.engine.view("B") == before and s.engine.view("field")[0] == "01"
                # Carry on without resetting the recipient after the quotation.
                check_done(s, s.act("01", word), False, expected(x, t, word), "01")
                cases["quote " + word] = []
        controls.append(dict(x=x, first_mark=y, t=t, position=3+extra, settings=cases))
    return controls


def select(use, x, e, l):
    if use == "late":
        return "recent", l
    if use == "agreement" and e == l:
        return "original", x
    return "saved", e


def cuts():
    summaries = []
    example = {}
    for use, reverse in product(USES, BOOL):
        n = 0
        for x, y, t, cut_e, cut_l, inlet in product(BITS, BITS, BITS, BOOL, BOOL, BOOL):
            s = Scene(x, y, use, reverse=reverse)
            r = expected(x, y, D)
            old = y + "^" + r
            edit = {TERM: inv(y) + "^" + r} if inlet else {REPLY: inv(x)}
            early = s.act("01", D, changes=edit if cut_e else None)
            check_done(s, early, reverse, r, "01")
            e = inv(x) if cut_e else x
            l = inv(x) if cut_l else x
            assert s.engine.view("B") == ("ready:" + y + r + r, {1: e}, ())
            middle = s.act(t*2, D)
            check_done(s, middle, reverse, expected(x, r, D), t*2)
            assert s.engine.view("B") == ("ready:" + y + r + t, {1: e}, ())
            final = s.act("01", P, changes=edit if cut_l else None)
            which, bit = select(use, x, e, l)
            row = verify_read(final, which, bit, t, False)
            target = expected(bit, t, P)
            check_done(s, final, reverse, target, "01")
            altered = inv(y) + "^" + r
            assert observed(s.events, "math", "term") == [
                altered if cut_e and inlet else old,
                altered if cut_l and inlet else old,
                bit + "&" + t]
            assert sent(s.events, "B", "term")[:2] == [old, old]
            assert observed(s.events, "B", "answer") == [e, l, target]
            assert len(s.edits) == int(cut_e) + int(cut_l)
            n += 1
            if (x, y, t, inlet, reverse) == ("1", "0", "1", False, False):
                key = f"{int(cut_e)}{int(cut_l)}"
                example.setdefault(use, {})[key] = dict(used=row.before, head=row.symbol,
                                                         term=row.send[1], site=site(final))
        summaries.append(dict(use=use, reverse=reverse, trials=n))
    assert example["early"]["11"]["site"] != example["agreement"]["11"]["site"]
    return dict(altered_early_late_at_term_or_return=summaries,
                example_x1_y0_t1_reversals_early_then_late=example)


def other_changes():
    count = 0
    for x, y, t, use, reverse in product(BITS, BITS, BITS, USES, BOOL):
        s = Scene(x, y, use, reverse=reverse)
        r = expected(x, y, D)
        e = s.act("01", D, changes={RETURN: inv(r)})
        assert sent(e, "field", "return") == [r] and observed(e, "B", "reading") == [inv(r)]
        assert s.engine.view("B")[1] == {1: inv(x)}
        check_done(s, s.act(t*2, D), reverse, expected(x, inv(r), D), t*2)
        check_done(s, s.act("01", P), reverse, expected(inv(x), t, P), "01")
        for forced in ("term", "reply", "unaltered"):
            s = Scene(x, y, use, reverse=reverse)
            s.act("01", D)
            s.act(t*2, D)
            target = expected(x, t, P)
            edits = {"term": {("B", "term", 2): "1&" + inv(target)},
                     "reply": {("math", "value", 2): inv(target)}, "unaltered": {}}[forced]
            c = s.act("01", P, changes=edits)
            result = inv(target) if edits else target
            check_done(s, c, reverse, result, "01")
            assert observed(c, "B", "answer") == [x, result]
            assert sent(c, "B", "term")[-1] == x + "&" + t
            assert observed(c, "math", "term")[-1] == (
                "1&" + inv(target) if forced == "term" else x + "&" + t)
            count += 1
        count += 1
    return count


def interruption():
    count = 0
    worked = []
    for x, y, t, use, reverse, where in product(BITS, BITS, BITS, USES, BOOL, (1, 2)):
        s = Scene(x, y, use, reverse=reverse)
        s.act("01", D)
        s.act(t*2, D)
        prefix = s.act("01", P, hold=("math", "value", where))
        pending = s.pending()
        assert s.held == ("B", "answer", x if where == 1 else expected(x, t, P))
        assert pending["shutter"][0] == "await:two:0"
        assert pending["B"][0].startswith("late:" if where == 1 else "result:")
        assert all(not pending[name][2] for name in pending)
        assert sent(prefix, "A", "set") == ["0"]
        assert not sent(prefix, "B", "set") and not sent(prefix, "shutter", "site")
        held = s.held
        suffix = s.release()
        # A is allowed to finish before release even if B has scheduling priority.
        check_done(s, prefix + suffix, False, expected(x, t, P), "01")
        assert not sent(suffix, "A", "set")
        if (x, y, t, use, reverse) == ("1", "0", "0", "early", True):
            worked.append(dict(held=held, before=pending, after=s.pending(), site=site(suffix)))
        count += 1
    return dict(releases=count, x1_y0_t0=worked)


def further():
    # Every word of three further orders, with new site pairs at each step.
    trials = 0
    for use, inside, reverse in CASES:
        for x, y in product(BITS, repeat=2):
            for modes in product(MODES, repeat=3):
                for fields in product(PAIRS, repeat=3):
                    s = Scene(x, y, use, inside, reverse)
                    current = expected(x, y, D)
                    check_done(s, s.act("01", D), reverse, current, "01")
                    for mode, pair in zip(modes, fields):
                        result = expected(x, current, mode)
                        check_done(s, s.act(pair, mode), reverse, result, pair)
                        current = pair[int(result)]
                    assert s.engine.view("B")[1] == {1: x}
                    trials += 1
    return trials


def concrete():
    # x is high, B starts high. The calibrated reading 0 will stand for
    # a high x here. The next low or high can replace that reading.
    data = []
    for first in PAIRS:
        for t in BITS:
            s = Scene("1", "1")
            views = []
            for pair, mode in [(first, D), (t*2, D), ("01", P)]:
                rows = s.act(pair, mode)
                views.append(dict(pair=pair, mode=mode, a=sent(rows, "A", "set")[0],
                                  b=sent(rows, "B", "set")[0], address=site(rows),
                                  returned=sent(rows, "field", "return")[0],
                                  B=s.engine.view("B")))
            data.append(dict(first=first, t=t, acts=views, rows=s.record()))
    return data


if __name__ == "__main__":
    print(json.dumps(dict(three_acts=histories(), initial_ranges=range_check(),
                          words=words_used(), controls=cuts(),
                          first_or_product_changes_with_controls=other_changes(),
                          interruptions=interruption(), four_acts=further(),
                          examples_x1_y1=concrete()), indent=2, sort_keys=True))
