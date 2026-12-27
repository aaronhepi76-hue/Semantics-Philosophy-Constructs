"""A separate check of preserved records using standard Python only. Never imports the experiment."""
import csv
import json
import sys
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
TERMS = ("aa", "ab", "ba", "bb")
SOURCES = ("original", "copy")
ROUTES = ("time", "outside", "pair")
EDITS = ("intact", "local_reply", "local_mark", "outside_bit", "time_wire",
         "pair_wire", "disconnect", "delivered_reply", "delivered_mark")
KEYS = ("uv", "vu")


def rows(path, name):
    with (path / name).open(encoding="utf-8", newline="") as fh:
        if name.endswith("csv"):
            return list(csv.DictReader(fh))
        return [json.loads(s) for s in fh]


def bits(a):
    return int(a in ("b", "v"))


def compatible(xs, zs, source):
    """A fixed translation exists iff a column's pattern agrees up to inversion."""
    def fits(i):
        return len({bits(x[i]) ^ bits(z) for x, z in zip(xs, zs, strict=True)}) == 1
    if source == "copy":
        return "pq" if fits(0) else ""
    return "".join(k for i, k in enumerate("pq") if fits(i))


def trace_letter(letters, ending, key):
    i = {"p": "aabb", "q": "abab", "either": "abbb"}[ending][TERMS.index(letters)]
    return i, key[bits(i)]


def verify_contacts(path):
    basic = rows(path, "receptions.jsonl")
    used = rows(path, "comparisons.jsonl")
    rivals = rows(path, "rivals.jsonl")
    domain = set(product(SOURCES, TERMS, TERMS, "pq", KEYS))
    names = ("source", "first", "second", "ending", "key")
    def tag(r):
        return tuple(r[x] for x in names)
    assert len(basic) == len(domain) and set(map(tag, basic)) == domain
    assert len(used) == len(domain) * len(ROUTES) * len(EDITS)
    assert {(tag(r), r["route"], r["edit"]) for r in used} == set(product(domain, ROUTES, EDITS))
    assert {tag(r) for r in rivals} == set(product(["original"], ["aa"], ["ba"], ["p","q","either"], KEYS))
    seen = {}
    for r in basic + used + rivals:
        s, a, b, ending, key = tag(r)
        route, edit = r["route"], r["edit"]
        raw = iter(r["events"])
        def take(name):
            label, *info = next(raw)
            assert label == name, (name, label)
            return info
        def one(x, initial=False):
            shown = x
            if initial and edit == "delivered_mark":
                shown = TERMS[TERMS.index(x) ^ 2]
            assert take("letters") == [shown]
            assert take("assembled") == ["E", "r"]
            ref, suffix = (shown, "p") if s == "copy" else (x, ending)
            out, reply = trace_letter(ref, suffix, key)
            assert take("evaluator") == [*ref, suffix, out]
            if initial and edit == "delivered_reply":
                reply = "vu"[bits(reply)]
            assert take("reply") == [reply]
            return shown, reply
        x, z = one(a, True)
        if route != "receive":
            memory = take("local_memory")
            assert memory == ["ab"[bits(x[0]) ^ (edit == "local_mark")],
                              "uv"[bits(z) ^ (edit == "local_reply")]]
        y, w = one(b)
        if route != "receive":
            parity = bits(x[0]) ^ bits(y[0]) ^ bits(z) ^ bits(w)
            local = parity ^ (edit in ("local_mark", "local_reply"))
            assert take("outside") == [not parity, not (parity ^ (edit == "outside_bit"))]
            detail, = take("operation")
            if route == "time":
                answer = local ^ (edit == "time_wire")
                diff = memory[1] != w
                assert detail == {"mark_changed": memory[0] != y[0], "reply_changed": diff,
                                  "reply_change_used": bool(diff ^ (edit == "time_wire"))}
            elif route == "pair":
                answer = local ^ (edit == "pair_wire")
                first = bits(memory[0]) == bits(memory[1])
                assert detail == {"first_pair": first, "second_pair": bits(y[0]) == bits(w),
                                  "first_pair_used": bool(first ^ (edit == "pair_wire"))}
            else:
                answer = parity ^ (edit == "outside_bit")
                assert detail == {"outside_used": not answer}
            assert take("agreement") == [not answer]
            choice, = take("choose")
            assert choice == ("ab", "ba")[answer]
            last, last_z = one("aa" if edit == "disconnect" else choice)
            seen[tag(r),route,edit] = (choice, last, last_z)
        assert list(raw) == []
    for t in domain:
        assert len({seen[t,k,"intact"] for k in ROUTES}) == 1
        if t[0] == "copy":
            twin = t[:3] + ("p" if t[3] == "q" else "q", t[4])
            assert all(seen[t,k,e] == seen[twin,k,e] for k,e in product(ROUTES, EDITS))
    edits = rows(path, "interventions.csv")
    assert len(edits) == 54
    for r in edits:
        k, e, s = r["route"], r["edit"], r["source"]
        for i, label in enumerate(("changed_choices","changed_presentations","changed_last_replies")):
            assert int(r[label]) == sum(seen[t,k,e][i] != seen[t,k,"intact"][i]
                                        for t in domain if t[0] == s)
    print("Checked raw delivery, assembly, chronology, memory, every intervention and rival.")
    return seen

def verify_identification(path, seen):
    both = rows(path,"two.csv")
    assert len(both) == 128
    for r in both:
        x, y, s = r["first"], r["second"], r["source"]
        key = r["key"]
        k = r["ending"] if s == "original" else "p"
        assert r["trace"] == "".join(trace_letter(t,k,key)[1] for t in (x,y))
        possible = compatible((x,y),r["trace"],s)
        assert possible == r["compatible"] and r["ending"] in possible
        assert (len(possible) == 1) == (s == "original" and (x[0]==x[1]) != (y[0]==y[1]))
    # Independent count from the available patterns. Counts are of concrete cases.
    listed = rows(path, "views.csv")
    assert len(listed)==26
    projections = defaultdict(lambda: defaultdict(list))
    for r in both:
        s,x,y,z,e = (r[c] for c in ("source","first","second","trace","ending"))
        dx,dy,dz = int(x[0]!=y[0]),int(x[1]!=y[1]),int(z[0]!=z[1])
        records = dict(one_exposure=(x,z[0]), letters_only=x+y, replies_only=z,
            both_contacts=x+y+z, all_three_changes=4*dx+2*dy+dz,
            first_change_and_reply_change=2*dx+dz, agreement_alone=dx^dz,
            lose_slot_order=(x.count("a"),y.count("a"),z),
            reply_order_unknown=(x,y,z.count("u")), full_ending_exposed=x+e,
            key_known=x+y+z+r["key"])
        for name,signal in records.items():
            projections[s,name][signal].append(e)
        for f in "uv":
            # A change of translation allows either second letter. In the other
            # case, two of four substitute terms emit each possible letter.
            projections[s,"key_may_change"][x+y+z[0]+f].append(e)
            projections[s,"second_reference_may_differ"][x+y+z[0]+f].extend((e,e))
    for r in listed:
        groups = projections.pop((r["source"],r["view"]))
        single = [g for g in groups.values() if min(g)==max(g)]
        check = (sum(map(len,groups.values())),len(groups),len(single),sum(map(len,single)))
        assert tuple(int(r[k]) for k in ("worlds","reports","unique_reports","unique_worlds")) == check, r
    assert not projections
    expanded = rows(path,"three.csv")
    assert len(expanded) == 384
    all_rows = defaultdict(set)
    resolved = defaultdict(int)
    for r in expanded:
        xs = (r["first"],r["second"],r["third"])
        x,y,t = xs
        s, rule, z, ending = r["source"],r["rule"],r["trace"],r["ending"]
        key = next(k for k in KEYS if trace_letter(x, ending if s=="original" else "p", k)[1]==z[0])
        target = (s,x,y,ending,key)
        expected = {"recipient":seen[target,"time","intact"][0], "always_ab":"ab",
                    "change_first":TERMS[TERMS.index(y)^2]}[rule]
        assert t == expected
        assert z == "".join(trace_letter(l,ending if s=="original" else "p",key)[1] for l in xs)
        assert r["compatible"] == compatible(xs,z,s)
        informative = len({u[0]==u[1] for u in xs})==2
        certain = len(r["compatible"])==1
        assert certain == (s=="original" and informative)
        all_rows[s,rule].add((xs,z,certain))
        resolved[s,rule] += certain
    for r in rows(path,"continuations.csv"):
        k = r["source"],r["rule"]
        assert int(r["reports"]) == len(all_rows[k])
        assert int(r["unique_reports"]) == sum(z for _,_,z in all_rows[k])
        assert int(r["unique_worlds"]) == resolved[k]
    # Construct the rival tables without using the generator's loop over possible rules.
    candidates = rows(path,"tables.csv")
    assert Counter(r["seen"] for r in candidates) == {"aa":16,"aa ba":8,"aa ba ab":4,"aa ba ab bb":2}
    for r in candidates:
        table = dict(zip(TERMS,r["outputs_aa_ab_ba_bb"],strict=True))
        assert "".join(r["key"][bits(table[t])] for t in r["seen"].split()) == r["record"]
        assert (r["first_slot_matters"]=="True") == any(table["a"+q]!=table["b"+q] for q in "ab")
        assert (r["second_slot_matters"]=="True") == any(table[q+"a"]!=table[q+"b"] for q in "ab")
    print("Checked which endings fit, all third readings and the expanded rule set.")

def verify_histories(path):
    # Independently specify the visible end states. Characters stand for occupied or free.
    states = {"moved":["10","00","01"], "assigned":["10","01"], "gap":["10","00","01"],
              "lamps":["10","01"], "second_token":["10","10","11"], "copied_right":["10","11"],
              "turn":["10","01"], "verse":["10","11"],"quoted":["10","10"]}
    scene = rows(path,"scenes.jsonl")
    assert {r["name"]:["".join(str(int(b)) for b in v["ends"]) for v in r["frames"]]
            for r in scene} == states
    for r in scene:
        if r["name"] in ("moved","second_token"):
            pts = [s["positions"] for s in r["frames"]]
            assert pts == ([[0],[1],[2]] if r["name"]=="moved" else [[0,0],[0,1],[0,2]])
    prior = {"none":[], "moved":["moved"], "assigned":["assigned"],
         "lamps":["lamps"], "second_token":["second_token"], "copied_right":["copied_right"],
         "direct_turn":["turn"], "direct_verse":["verse"], "conflict":["moved","copied_right"],
         "conflict_back":["copied_right","moved"],"gap":["gap"]}
    trials = rows(path,"histories.jsonl")
    extensions = rows(path,"intervals.jsonl")
    literals = rows(path,"literal.jsonl")
    assert (len(trials),len(extensions),len(literals)) == (2880,288,8)
    keys = ("history","memory","order","prior_code","later_code","names","blocked","span")
    def key(r):
        return tuple(r[k] for k in keys)
    paired = defaultdict(dict)
    for r in trials + extensions + literals:
        h,kind,order,u,v,names,blocked,span = key(r)
        who,other = names
        target = r["target"]
        entries = iter(r["events"])
        def take(tag):
            label,*payload=next(entries)
            assert label==tag
            return payload
        pairs = []
        for i,origin in enumerate(prior[h]):
            shows, = take("prior_readings")
            letters, addresses = (u,"hk") if i==0 else ("de","wx")
            assert len(shows)==len(states[origin])
            for z,(state,report) in enumerate(zip(states[origin],shows,strict=True)):
                assert dict(report)=={addresses[m]:letters[int(state[m])] for m in (0,1)}
                assert "".join(p[0] for p in report)==(addresses if z==0 else addresses[::-1])
            indices = {"whole":[(0,len(shows)-1)], "successive":[(0,1),(1,2)],
                       "every":[(0,1),(0,2),(1,2)]}[span]
            for start,end in indices:
                j,k,latest = take("remember")
                assert (j,k)==(start,end)
                pairs.append((shows[j], shows[k]))
        book, = take("available")
        assert book==({} if blocked or not pairs else latest)
        if blocked:
            pairs = []
        before, = take("before")
        first, = take("one_later")
        assert dict(before)=={who:v[1],other:v[0]}
        assert (before[0][0]==who)==(order=="usual")
        assert first==[other,v[int(target!="quoted")]]
        code, options = take("consult")
        assert options == book.get(code,[])
        address, mark = take("card")[0]
        assert address==who
        # Predict by enumerating the observations compatible with each earlier record.
        possible = set()
        for a,b in pairs:
            if kind=="contacts":
                delta = {p:(dict(a)[p]!=q) for p,q in b}
                for old_role,new_role in (("h","k"),("k","h"),("w","x"),("x","w")):
                    if old_role not in delta:
                        continue
                    if delta[old_role] == (first[1]!=dict(before)[other]):
                        possible.add(v[int(not delta[new_role])])
            else:
                source = "".join(q for p,q in a+b)
                prefix = "".join(q for p,q in [*before,first])
                if kind=="literal":
                    if source[:3]==prefix:
                        possible.add(source[3])
                else:
                    # All possible bijections, instead of a normalized prefix.
                    for dest in [v,v[::-1]]:
                        correspondence = dict(zip(sorted(set(source)),dest,strict=True))
                        if "".join(correspondence[m] for m in source[:3])==prefix:
                            possible.add(correspondence[source[3]])
        assert mark==(next(iter(possible)) if len(possible)==1 else None)
        assert r["prepared"]=={v[0]:"different",v[1]:"same",None:"blank"}[mark]
        person, result = take("last")[0]
        assert person==who and result==v[int(target!="turn")]
        assert r["seen"]==("different" if target=="turn" else "same")
        assert list(entries)==[]
        if not r["literal_repeat"]:
            k = key(r)+(r["extension"],)
            assert target not in paired[k]
            paired[k][target] = r
    assert len(paired)==1056
    for triple in paired.values():
        turn,verse=triple["turn"],triple["verse"]
        assert turn["events"][:-1]==verse["events"][:-1]
        assert turn["events"][-1]!=verse["events"][-1]
    assert {r["prepared"] for r in trials if r["blocked"]}=={"blank"}
    for r in extensions:
        if r["target"]!="quoted":
            assert r["prepared"]=={"whole":"different","successive":"same","every":"blank"}[r["span"]]
    short=rows(path,"history_index.csv")
    assert len(short)==400
    assert short==[{k:str(v) for k,v in r.items() if k!="events"}
                   for r in trials+extensions+literals
                   if (r["prior_code"],r["names"])==("mn","QR") and r["later_code"]!="vu"]
    print("Checked all earlier episodes, all later cards and 1,056 matched turn/verse pairs.")

def verify_movement(path):
    codes = {"carry":"100","independent":"111","presence":"101","replacement":"100"}
    actions = ("allow","remove","hold")
    raw = rows(path,"movement.jsonl")
    assert len(raw)==12
    for r in raw:
        m,a,x = r["mechanism"],r["intervention"],r["frames"]
        outcome = codes[m][actions.index(a)]
        assert [v["end_contacts"] for v in x] == ["10","00","00","0"+outcome]
        assert [v["extra_middle_reading"] for v in x]==[0,1,int(a!="remove"),int(a=="hold")]
        assert x[0]["examiner"]==["one",None,None]
        assert x[-1]["examiner"][2]==(None if outcome=="0" else "one" if m=="carry" else "two")
    cases=rows(path,"movement_tests.csv")
    assert len(cases)==56
    for r in cases:
        tests=[actions.index(t) for t in r["tests"].split()]
        signature=lambda m:tuple(codes[m][i] for i in tests)
        assert r["compatible"].split()==[m for m in codes if signature(m)==signature(r["actual"])]
    print("Checked all movements and all 56 comparisons with and without middle occupancy.")


def verify(path):
    if not __debug__:
        raise RuntimeError("Run without -O to enable checks.")
    seen=verify_contacts(path)
    verify_identification(path,seen)
    verify_histories(path)
    verify_movement(path)


if __name__ == "__main__":
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"records")
