"""F1 r1. Audit saved evidence with Python >=3.11. No study modules or live channels."""
from collections import Counter
import gzip
import hashlib
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Run without -O")
if len(sys.argv) != 2:
    raise SystemExit("usage: python3 check.py STUDY_DIRECTORY")
root = Path(sys.argv[1])
records = root / "records"
alphabet = "pqa"
exception = "pq" * 6 + "a"


def load(key):
    path = records / (key + ".jsonl.gz")
    if path.is_file():
        return [json.loads(line) for line in gzip.decompress(path.read_bytes()).splitlines()]
    return json.loads((records / (key + ".json")).read_text())


def rename(word, name, inverse=False):
    src, dst = (name, alphabet) if inverse else (alphabet, name)
    return word.translate(str.maketrans(src, dst))


def truth(w, late=False):
    return int(w == "pq" * (len(w) // 2) + "a" and not (late and w == exception))


def ledger(key, late=False):
    pairs = load(key)
    bits = dict(pairs)
    assert len(pairs) == len(bits)
    assert all(w and set(w) <= set(alphabet) and type(v) is int and v == truth(w, late)
               for w, v in pairs)
    return bits


def image(w, k=None):
    """Endpoint pair with shortest completed pair count, capped at k+1."""
    edge = {"p": "ST", "q": "TS", "a": "SF"}
    path = [edge[c] for c in w]
    if any(a[1] != b[0] for a, b in zip(path, path[1:])):
        return "--", None
    endpoints = path[0][0] + path[-1][1]
    count = w.count("q") + (endpoints[1] == "T")
    return endpoints, None if k is None else min(count, k + 1)


def ref(table, word):
    data = iter(word)
    i = table["input"][next(data)]
    for c in data:
        i = table["join"][i][table["input"][c]]
    return i


def apply(table, word):
    return table["out"][ref(table, word)]


def certify(table, reps, name, polarity, k=None):
    """Check the supplied representatives name all mathematical classes and every product."""
    def label(w):
        return image(rename(w, name, True), k)
    mins = dict(SS=1, ST=1, SF=0, TS=1, TT=2, TF=1)
    domain = {("--", None)}
    for pair, lo in mins.items():
        domain.update((pair, j) for j in ([None] if k is None else [*range(lo, k+1), k+1]))
    keys = list(map(label, reps))
    assert set(keys) == domain and len(keys) == len(domain)
    assert [ref(table, x) for x in reps] == list(range(len(keys)))
    assert all(keys[table["input"][c]] == label(c) for c in name)
    for i, a in enumerate(reps):
        assert table["out"][i] == (int(keys[i][0] == "SF" and (k is None or keys[i][1] != k)) ^ polarity)
        for j, b in enumerate(reps):
            assert keys[table["join"][i][j]] == label(a+b)
    return Counter(p for p, _ in keys)


def first_split(pieces, cols, rows, leaders):
    """Compare each piece with its equal-row leader, in the prescribed priority."""
    for u, t, prepend in product(pieces, pieces, (True, False)):
        v = leaders[rows[u]]
        if u == v:
            continue
        left, right = (t, "") if prepend else ("", t)
        x, y = (left+s+right for s in [u, v])
        if rows[x] != rows[y]:
            j = next(j for j in range(len(cols)) if rows[x][j] != rows[y][j])
            l, r = cols[j]
            return dict(equal=[u, v], with_partner=[x, y], formerly=cols[j],
                        new_field=[l+left, right+r], receipts=[l+x+r, l+y+r],
                        replies=[rows[x][j], rows[y][j]])


def verify(events, name, reverse, evidence):
    """Verify one fixed event certificate. Derive each stage's demands from its earlier history."""
    letters = list(name[::-1] if reverse else name)
    pieces = letters.copy()
    cols = [["", ""]]
    seen = {}
    ready = None
    previous = None
    for e in events:
        kind = e["event"]
        if kind == "contact":
            w = e["word"]
            assert ready and w not in seen and e["admitted"]
            assert e["derived"] == apply(ready, w) != evidence[w] == e["actual"]
            seen[w] = evidence[w]
            stretches = (w[i:i+n] for n in range(1, len(w)+1) for i in range(len(w)+1-n))
            pieces = list(dict.fromkeys([*pieces, *stretches]))
            ready = None
            continue
        assert ready is None and cols == e["fields"]
        words = dict.fromkeys([*pieces, *(a+b for a in pieces for b in pieces)])
        demands = [l+x+r for x in words for l, r in cols]
        seen.update((w, evidence[w]) for w in demands)
        assert len(seen) == e["contacts"]
        rows = {x: tuple(seen[l+x+r] for l, r in cols) for x in words}
        leaders = {rows[w]: w for w in reversed(pieces)}
        reps = [w for w in pieces if leaders[rows[w]] == w]
        n = len(reps)
        assert reps == e["reps"] and n == e["count"]
        if previous is not None:
            assert n >= previous["count"] + int(previous["event"] == "split")
        previous = e
        split = first_split(pieces, cols, rows, leaders)
        if split:
            assert kind == "split" and all(e[key] == val for key, val in split.items())
            assert e["new_field"] not in cols
            assert [seen[w] for w in e["receipts"]] == e["replies"]
            cols.append(e["new_field"])
            continue
        # No "new" or "old contact" stages claimed in these records.
        idx = {rows[x]: i for i, x in enumerate(reps)}
        number = {s: idx[rows[s]] for s in words}
        op = [[number[x+y] for y in reps] for x in reps]
        assert all(op[number[x]][number[y]] == number[x+y] for x, y in product(pieces, repeat=2))
        witness = next(([reps[i], reps[j], reps[h]] for i, j, h in product(range(n), repeat=3)
                        if op[op[i][j]][h] != op[i][op[j][h]]), None)
        if witness:
            assert kind == "association" and e["parts"] == witness
            a, b, c = witness
            pieces = list(dict.fromkeys([*pieces, a+b, b+c]))
        else:
            assert kind == "stable"
            ready = dict(input={x: number[x] for x in letters}, out=[seen[x] for x in reps], join=op)
            assert ready == e["table"] and all(apply(ready, w) == bit for w, bit in seen.items())
    assert ready
    return seen, pieces, cols, ready


def witness_time(stable, bits, last_pair, at):
    """Earliest direct pairwise evidence for these eventual representatives, counted post hoc."""
    position = {w: i for i, w in enumerate(bits, 1)}
    positive = [w for w in bits if bits[w] == 1]
    full, restricted = {}, {}
    for x, y in combinations(stable["reps"], 2):
        times = []
        for w in positive:
            for a, b in ((x, y), (y, x)):
                start = w.find(a)
                while start != -1:
                    # Every ordinary distinguishing pair has a positive member.
                    other = w[:start] + b + w[start+len(a):]
                    if bits.get(other) == 0:
                        times.append(max(position[w], position[other]))
                    start = w.find(a, start+1)
        full[x, y] = min(times)
        restricted[x, y] = min(max(position[l+x+r], position[l+y+r]) for l, r in stable["fields"]
                               if bits[l+x+r] != bits[l+y+r])
        assert full[x, y] <= restricted[x, y]
    for evidence in (full, restricted):
        assert max(evidence.values()) == at
        assert [pair for pair in evidence if evidence[pair] == at] == [last_pair]
    print(len(full), "eventual representative pairs distinguishable by", at, "last pair", last_pair)


def opening():
    early = ledger("08-contacts")
    assert len(early) == sum(3**n for n in range(1, 9)) and max(map(len, early)) == 8
    direct = ledger("10-arrivals")
    assert all(early[w] == direct[w] for w in early.keys() & direct.keys())
    bank = early | direct
    print(f"Old stock {len(early)} complete through length 8. Forward ledger {len(direct)}. Union {len(bank)}.")
    before, formed = load("10-before"), load("10-formed")
    labels = [("".join(order), d, r) for order in permutations(alphabet) for d, r in product(range(2), repeat=2)]
    runs = {}
    for key, pre, post in zip(labels, before, formed, strict=True):
        name, d, rev = key
        for item in (pre, post):
            assert (item["name"], item["inverted"], item["reverse"]) == key
        events = post["events"]
        assert events[:1] == pre["events"] and events[0]["count"] == 2
        assert events[1]["word"] == name and pre["carried"] == events[1]["derived"]
        assert post["stored"] == dict(events[1], admitted=False)
        assert post["restored"] is True
        bits = {rename(w, name): v ^ d for w, v in bank.items()}
        seen, pieces, cols, table = verify(events, name, rev, bits)
        assert list(seen.items())[:12] == list(map(tuple, pre["attempts"]))
        assert list(seen)[12] == name and list(seen)[13] == post["next_unavailable"]
        assert len(seen) == post["contacts"] and max(map(len, seen)) == post["longest"]
        missing = next(w for w in seen if rename(w, name, True) not in early)
        assert post["from_earlier"] == [False, missing]
        assert (pieces, cols, table) == (post["pieces"], post["fields"], post["table"])
        certify(table, events[-1]["reps"], name, d)
        if name == alphabet and not d:
            if not rev:
                assert list(seen.items()) == list(direct.items())
                witness_time(events[-1], direct, ("q", "pp"), 111)
            print("Reversed" if rev else "Forward", "required", len(seen), "longest", post["longest"],
                  "first unavailable", post["next_unavailable"], "first outside stock", missing,
                  "at", list(seen).index(missing)+1, "outside stock count", len(seen.keys()-early.keys()))
            print("  Split receipt positions (reconstructed for reverse)",
                  [[list(seen).index(w)+1 for w in e["receipts"]] for e in events if e["event"] == "split"])
        runs[key] = (post, seen)
    print("Verified 24 saved initial and final tables, with 49 products per final table.")
    return runs, direct


def interventions(runs):
    before, after = load("11-before"), load("11-after")
    assert len(before) == len(after) == 27 * len(runs)
    i = 0
    for (name, d, reverse), (post, seen) in runs.items():
        table = post["table"]
        def code(w):
            return ref(table, rename(w, name))
        l, r = code("pqpqp"), code("pqpqa")
        q, dead = code("q"), code("qqp")
        assert code("qpq") == q != dead
        op, out = table["join"], table["out"]
        def route(m, edit=False, left=True):
            def mul(u, v):
                return op[u][dead if edit and (u, v) == (l, q) else v]
            return out[mul(mul(l, m), r) if left else mul(l, mul(m, r))]
        changes = [set() for _ in range(4)]
        for chars in product(alphabet, repeat=3):
            middle = "".join(chars)
            w = "pqpqp" + middle + "pqpqa"
            raw = rename(w, name)
            assert len(raw) == 13 and raw not in seen
            m = code(middle)
            other = {"qqp": q, "qpq": dead}.get(middle, m)
            swapped = {dead: q, q: dead}.get(m, m)
            plain = route(m)
            assert route(m, left=False) == plain == apply(table, raw)
            values = [route(other), route(swapped), route(m, True), route(m, True, False)]
            assert before[i] == [name, d, reverse, middle, l, m, r, plain, *values, plain]
            for group, first, second in zip(changes, values, [plain, plain, plain, values[2]], strict=True):
                if first != second:
                    group.add(middle)
            assert after[i] == [i, raw, [truth(w) ^ d, truth(w) ^ d, truth(w, True) ^ d]]
            assert after[i][2][:2] == [plain, plain]
            i += 1
        assert changes[0] == {"qpq", "qqp"} and changes[2] == changes[3] == {"qpq"}
        assert len(changes[1]) == 25 and not changes[1].intersection({"pqp", "pqa"})
    print(i, "saved transfer forecasts and responses. In each panel of 27 the effect counts are 2, 25, 1, 1.")
    print("Only qpq disagrees with late. Only pqp and pqa are unaffected by the middle-class exchange.")


def later(post, direct):
    prior, check = load("11-prior"), load("11-check")
    events = load("11-later")
    readings = ledger("11-readings", late=True)
    assert list(readings.items())[:len(direct)] == list(direct.items())
    assert prior["table"] == post["table"] and prior["contact_count"] == len(direct)
    assert events[:len(post["events"])] == post["events"]
    tail = events[len(post["events"]):]
    assert tail[0]["word"] == exception
    seen, pieces, cols, table = verify(events, alphabet, False, readings)
    assert list(seen.items()) == list(readings.items())
    counts = certify(table, events[-1]["reps"], alphabet, 0, 6)
    assert check["needed"] == sum(counts.values()) == 43 and check["difference"] is None
    panel = ["pq"*k+"a" for k in range(9)] + ["p", "q", "pp", "qa", "pa"]
    assert prior["predictions"] == {w: apply(post["table"], w) for w in panel}
    assert check["changed"] == {w: apply(table, w) for w in panel}
    assert check["changed"] == check["actual"] == {w: readings[w] for w in panel}
    assert [w for w in panel if prior["predictions"][w] != check["actual"][w]] == [exception]
    positions = {w: j for j, w in enumerate(readings, 1)}
    t = "pq" * 3
    assert ref(prior["table"], "a") == ref(prior["table"], t+"a")
    assert [positions[w] for w in ["a", t+"a", t+t+"a"]] == [3, 82, 219]
    assert readings["a"] == readings[t+"a"] != readings[t+t+"a"]
    witness_time(events[-1], readings, ("a", "pq"*7+"a"), 3115)
    assert 3115 < tail[1]["contacts"]
    print("Late totals", len(seen), "longest", max(map(len, seen)), "additional after exception", len(seen)-len(direct)-1)
    print("After seven", dict(Counter(e["event"] for e in tail)), "final pieces", len(pieces), "fields", len(cols))
    print("First new split at", tail[1]["contacts"], "using receipts", [positions[w] for w in tail[1]["receipts"]])
    print("Verified 43 classes and 1849 products. Counts by endpoint", dict(sorted(counts.items())))
    print("Receipt positions for all 14 panel words", [positions[w] for w in panel])
    print("Panel words absent at seven", sum(w not in direct for w in panel), "absent at 43", sum(w not in seen for w in panel))


if __name__ == "__main__":
    for item in ["10-conflict", "11-return"]:
        plan = root / "plans" / item
        wanted = plan.with_suffix(".sha256").read_text().split()[0]
        assert hashlib.sha256(plan.with_suffix(".txt").read_bytes()).hexdigest() == wanted
    data, receipts = opening()
    interventions(data)
    later(data[alphabet, 0, 0][0], receipts)
    print("F1 r1 passed. Reverse order is reconstructed. No fresh 43-class withholding is shown.")
