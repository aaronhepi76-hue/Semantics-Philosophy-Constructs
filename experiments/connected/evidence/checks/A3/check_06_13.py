"""A3 r1. Retrospective checks of the stored evidence in 06–13.

Python 3.11+. Supply the original study directory. No study code is run.
Plans 08–17 provide the rules. The examples and counts were known before
these checks. A discrepant input, result, source, missing member of a
finite family or unexplained merge of distinguishable states fails a check.
"""
from collections import Counter
import gzip
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import sys

if not __debug__ or sys.version_info < (3, 11) or len(sys.argv) != 2:
    raise SystemExit("Use python3 -ISB check_06_13.py STUDY_DIRECTORY")
root = Path(sys.argv[1])
records = root / "records"
inventory = (root / "SHA256SUMS").read_bytes()
assert sha256(inventory).hexdigest() == "24b80a2cd9c9ed4d5c57c8ec0064a120ac73c6e82b273f08bd28651d6139c021"
for line in inventory.decode().splitlines():
    digest, name = line.split("  ", 1)
    if name.startswith(("plans/", "records/")):
        assert sha256((root / name).read_bytes()).hexdigest() == digest, name

def read(name):
    return json.loads((records / (name + ".json")).read_bytes())

def stream(name):
    with gzip.open(records / (name + ".jsonl.gz"), "rt") as source:
        for row in source:
            yield json.loads(row)

def bits(n):
    return product((0, 1), repeat=n)

# Derive both tables from registrations, then check their interpretation.
activity = read("06-activity")
known = activity["normal"]["known"]
tables = {act: [v[0] for (op, args), v in known if op == act] for act in "XY"}
assert known == [[[op, [a,b]], [int(a == b if op == "X" else a > b)]]
                 for op in "XY" for a,b in bits(2)]

def six():
    normal = activity["normal"]
    assert normal["known"] == activity["both_given"]["known"]
    assert normal["acts"][:3] == activity["sealed"]["acts"]
    assert len(normal["acts"]) == 9
    registered = []
    for i,((op,links,result),row) in enumerate(zip(normal["acts"][1:],normal["trace"],strict=True),1):
        assert all(0 <= link < i for link in links)
        args = [normal["acts"][link][2] for link in links]
        assert row["sent"] == [op,args] and row["event"] == [op,args,result]
        assert all(a in dict(row["before"]) for a in args)
        registered.append([[op,args],[result]])
    assert sorted(registered) == known
    assert [x[1] for x in activity["missing"]["known"]] == [[0]]
    assert [x[1] for x in activity["halted"]["known"]] == [[0], [0]]
    assert [s[1] for s in activity["conflict"]] == [
        [], [[["X", [0, 0]], [0]]], [[["X", [0, 0]], [0]]], [[["X", [0, 0]], [0, 1]]]]
    family = set()
    for s,x,y,received,blocked,options,effects in stream("06-all"):
        index = (s, tuple(x), tuple(y))
        assert index not in family
        family.add(index)
        narrow = ["".join(str(bit) if i == 3*s else "." for i,bit in enumerate(f)) for f in (x,y)]
        wide = ["".join(map(str, f)) for f in (x,y)]
        unlock = s != x[3*s] or s != y[3*s]
        assert blocked == narrow and received == (wide if unlock else narrow)
        assert options == [2**t.count(".") for t in received] and effects == 8*unlock
    assert family == set(product((0,1), bits(4), bits(4)))
    print("06  512 table pairs with seed. Only an admitted new value opens more acts.")

def old_uses(seed, x, y, latest):
    # Input pairs are listed in order of first availability of their values.
    marks = [seed]
    links = [[]]
    for a,b in product((seed,1-seed), repeat=2):
        for f in (x,y):
            links.append([(max if latest else min)(i for i,v in enumerate(marks) if v == mark)
                          for mark in (a,b)])
            marks.append(f[2*a+b])
    return links, marks

def outputs(links, seed, x, y, changes):
    result = [changes.get(0, seed)]
    for j,(a,b) in enumerate(links[1:], 1):
        result.append(changes.get(j, (x if j%2 else y)[2*result[a] + result[b]]))
    return result

def infer(ordinary, trials):
    # Identify a source by its complete result column across exposures.
    # Any two columns differ at least on changing the later source alone.
    columns = list(zip(*[[event[2] for event in row] for row in trials]))
    assert len(set(columns)) == len(ordinary)
    return [[columns.index(tuple(row[i][1][j] for row in trials)) for j in range(len(args))]
            for i,(_,args,_) in enumerate(ordinary)]

def seven():
    formed = read("07-formed")
    assert formed["known"] == known
    after = read("07-after")
    single = []
    for log, prior, reply in zip(formed["logs"], read("07-before"), after["results"], strict=True):
        ordinary = log["ordinary"]
        trial = dict(log["exposures"])
        assert set(trial) == set(range(9))
        uses = infer(ordinary, list(trial.values()))
        assert uses == log["recent"] == log["agreement"] == [e[1] for e in reply["actual"]]
        marks = [e[2] for e in ordinary]
        single.append([])
        for i in range(9):
            expected = outputs(uses, 0, tables["X"], tables["Y"], {i:1-marks[i]})
            assert expected == [e[2] for e in trial[i]]
            single[-1].append(expected)
        for pair, (edit, forecast), returned in zip(combinations(range(9),2), prior["changes"],
                                                    reply["replies"], strict=True):
            assert edit == [[i,1-marks[i]] for i in pair]
            assert forecast == returned == outputs(uses, 0, tables["X"], tables["Y"], dict(edit))
    a, b, _ = after["results"]
    assert single[0] == single[1] and a["replies"][0][4] == 1 and b["replies"][0][4] == 0
    assert sum(p != q for p,q in zip(a["replies"], b["replies"])) == 2
    family = set()
    counts = [0,0]
    for s,x,y,early,late,together,alone in stream("07-more"):
        family.add((s,tuple(x),tuple(y)))
        for policy,links in enumerate((early,late)):
            expected,marks = old_uses(s,x,y,policy)
            assert expected == links
        def differ(pair):
            edit = {i:1-marks[i] for i in pair}
            return outputs(early,s,x,y,edit) != outputs(late,s,x,y,edit)
        assert alone == any(differ([i]) for i in range(9))
        assert together == "".join(str(int(differ(pair))) for pair in combinations(range(9),2))
        counts[0] += alone
        counts[1] += "1" in together
    assert family == {(s,x,y) for s,x,y in product((0,1),bits(4),bits(4)) if (x[s*3],y[s*3]) != (s,s)}
    assert counts == [378,378] and len(family) == 384
    print("07  384 complete cases, 27,648 joint evaluations. In the rewired pair, all nine single result sequences agree and two of 36 pairs differ.")

def eight():
    course = read("08-course")
    events = course["activity"]
    assert len(course["fixed"]) == 9 and len(events["actual_return"]["events"]) == 3
    assert events["ordinarily"]["events"] == events["waiting"]["events"]
    assert events["ordinarily"]["ready"][0][0] == 1 and events["waiting"]["ready"][0][0] == 0
    assert events["not_admitted"]["events"] == events["ordinarily"]["events"][:3]
    assert len(events["report_only"]["events"]) == len(events["later"]["events"]) == 9
    early = read("08-early")
    immediate, delayed = early["inputs"]
    assert len(immediate) == 8
    for (s,x,y,act,opening), (p,q,r,act2,opening2) in zip(immediate,delayed,strict=True):
        assert (s,x,y,act) == (p,q,r,act2)
        assert opening == [int(s!=x),int(x!=s or y!=s)] and opening2 == [0,opening[1]]
    for (table,_),cases in zip(early["formed"],early["inputs"],strict=True):
        derived = {(s,x):opening[0] for s,x,y,act,opening in cases}
        assert table == [[["availability",[s,x]],[derived[s,x]]] for s,x in bits(2)]
    observations = read("08-limit")["observed"]
    assert [row for row in observations if row[1] != row[2]] == [[[0,1,1],0,1]]
    for s,x,(live,cut,restore,absent) in read("08-transfer"):
        assert live == restore == ([x,s] if s!=x else []) and cut == [] and absent is None
    counts = Counter()
    for s,x,y,before,after,admitted in stream("08-wide"):
        assert admitted == int(x[3*s]!=s)
        assert before == (3 if s == x[3*s] == y[3*s] else 9)
        assert after == (3 if s == 1-x[3*s] == y[3*s] else 9)
        counts[before,after] += 1
    assert counts == {(3,9):128,(9,3):128,(9,9):256}
    print("08  Fixed acts retain nine occurrences. Reopening from the altered first return retains three. Immediate and deferred admission can have identical acts.")

six()
seven()
eight()

def number(vector):
    return sum(v << i for i,v in enumerate(vector))

def patterns(inputs, rows, path=None):
    # Pack columns by occasion. X is agreement, Y is first and not second.
    mask = (1 << len(inputs))-1
    columns = [number(x) for x in zip(*inputs)]
    computed, basis, levels = [], [], []
    for vector,op,args in rows:
        if op == "given" or op == "port":
            value = 0 if op == "given" else columns[args[0]]
            basis.append(value)
            depth = 0
        else:
            a,b = args
            assert 0 <= min(args) <= max(args) < len(computed)
            value = mask ^ (computed[a] ^ computed[b]) if op == "X" else computed[a] & ~computed[b]
            depth = max(levels[a], levels[b])+1
        assert number(vector) == value and len(vector) == len(inputs) and op in ("given","port","X","Y")
        computed.append(value)
        levels.append(depth)
    assert set(basis) == {0,*columns} and set(computed) == set(range(mask+1)) and len(rows) == mask+1
    if path:
        have, checked = set(basis), set()
        for op,a,b,dest,new in stream(path):
            assert computed[a] in have and computed[b] in have
            assert (op,a,b) not in checked
            checked.add((op,a,b))
            value = mask ^ (computed[a] ^ computed[b]) if op == "X" else computed[a] & ~computed[b]
            assert value == computed[dest] and new == (value not in have)
            if new:
                assert rows[dest][1:] == [op,[a,b]]
            have.add(value)
        assert len(checked) == 2*len(rows)**2 and len(have) == len(rows)
    return levels

def nine():
    total = Counter()
    family = set()
    for x,y,status,size,actual in stream("09-families"):
        family.add((tuple(x),tuple(y)))
        # Independent closure as a set of 4-bit functions. The basis is
        # given even where a table is absent. Such a table stays absent.
        reachable = {(0,0,0,0),(0,0,1,1),(0,1,0,1)}
        if x[0] or y[0]:
            while True:
                more = {tuple(f[2*u+v] for u,v in zip(a,b))
                        for f in (x,y) for a,b in product(reachable,repeat=2)}
                if more <= reachable:
                    break
                reachable.update(more)
            assert status == "closed" and size == len(reachable)
        else:
            assert status == "missing table" and size == 0
        assert set(map(tuple,actual)) == reachable
        total[str(size) if size else status] += 1
    assert total == read("09-counts") and sum(total.values()) == len(family) == 256
    for row in read("09-formed"):
        n = row["arity"]
        assignments = {"current":[[0]*n], "together":[[0]*n,[1]*n], "independent":list(map(list,bits(n)))}
        assert row["inputs"] == assignments[row["scope"]]
        path = "09-uses" if len(row["inputs"]) == 8 else None
        assert row["appearance"] == patterns(row["inputs"],row["rows"],path)
        assert row["applications"] == 2*len(row["rows"])**2
    print("09  Of 256 pairs at opening zero, 64 lack tables, 52 close short of 16, 140 attain 16. At three positions, one current assignment yields 2 patterns, tied inputs 4 and free inputs 256.")

def display(name,a,b,d):
    if name == "latch":
        a,b = a*d,b*d
    return {"free":[a,b,d], "tied":[a,b,a], "difference":[a,b,a^b], "opposite":[a,b,1^a^b],
            "direct":[a,b,a^b,d], "conditional":[a,b,a^b^d,d], "latch":[a,b,a^b]}[name]

def trace(name,way):
    state = [0,0,0]
    history = [display(name,*state)]
    for contact,mark in way:
        state[contact] = mark
        history.append(display(name,*state))
    return history

def parity(rows, forecast):
    first = [1^a^b for a,b,*_ in rows]
    second = [a^b^c for a,b,c,*_ in rows]
    assert forecast["first"] == first and forecast["second"] == second
    return [[row,v,w] for row,v,w in zip(rows,first,second)]

def ten():
    prior = read("10-before")
    delivered = read("10-return")
    for name,d in prior.items():
        assert d["resets"] == len(d["trials"]) == 1+6*len(d["ways"])
        assert d["calls"] == sum(len(path) for path,_ in d["trials"])
        expected = {tuple(map(tuple,way+[list(action)])) for way in d["ways"] for action in product(range(3),range(2))}
        assert {tuple(map(tuple,path)) for path,_ in d["trials"]} == expected | {()}
        for path,history in d["trials"]:
            assert history == trace(name,path)
        assert d["rows"] == [trace(name,w)[-1] for w in d["ways"]]
        assert set(map(tuple,d["rows"])) == {tuple(h[-1]) for _,h in d["trials"]}
        assert sorted(map(tuple,d["full_set"])) == sorted({tuple(display(name,*s)) for s in bits(3)})
        assert (sorted(d["rows"]) != d["full_set"]) == (name == "latch")
        for subset, counts in d["pairs"]:
            assert Counter(tuple(row[i] for i in subset) for row in d["rows"]) == {tuple(k):n for k,n in counts}
        patterns(d["rows"],d["formed"],"10-"+name)
        assert delivered[name] == parity(d["rows"],d["forecast"])
        assert [d["formed"][i][0] for i in d["forecast"]["ids"][-2:]] == [d["forecast"][k] for k in ("first","second")]
    assert prior["direct"]["pairs"] == prior["conditional"]["pairs"]
    assert prior["difference"]["pairs"] == prior["opposite"]["pairs"]
    assert set(map(tuple,prior["difference"]["rows"])).isdisjoint(map(tuple, prior["opposite"]["rows"]))
    swaps = read("10-exchange")
    for rows,forecast in swaps.values():
        parity(rows,forecast)
    assert swaps["same"] == swaps["restore"] and swaps["exchange"] == swaps["other"]
    assert swaps["exchange"][0] == [[a,b,c^d,d] for a,b,c,d in swaps["same"][0]]
    for name,order,rename,items in stream("10-reordered"):
        assert sorted(row for row,_ in items) == sorted(prior[name]["rows"])
        assert all(trace(name,[[rename[i],v] for i,v in way])[-1] == row for row,way in items)
    print("10  All seven trace sets checked. Equal pair counts conceal different joint displays. The second X gives zero on direct, d on conditional. The latch reaches one display by this rule although four are possible.")

nine()
ten()

def traversal(table, acts):
    here = 0
    trace = [[0,table[0][0]]]
    for op in acts:
        here = table[here][1][op]
        trace.append([here,table[here][0]])
    return trace

def distinguishable(table, i, j):
    # Search pairs of states for a continuation with unequal displays.
    seen, queue = set(), [(i,j)]
    for a,b in queue:
        if (a,b) in seen:
            continue
        seen.add((a,b))
        if table[a][0] != table[b][0]:
            return True
        queue.extend(zip(table[a][1],table[b][1]))
    return False

def eleven():
    counts, seen = {str(k):Counter() for k in (1,2,3)}, set()
    for (marks,edges,model), (pairs,(word,made,actual)) in zip(stream("11-constructed"),stream("11-all"), strict=True):
        n = len(marks)
        assert set(marks) <= {0,1} and len(edges) == n
        assert all(len(edge) == 2 and set(edge) <= set(range(n)) for edge in edges)
        key = (tuple(marks),tuple(map(tuple,edges)))
        assert key not in seen
        seen.add(key)
        counts[str(n)][str(len(model))] += 1
        # Establish equivalence for every future word, including loops.
        frontier = [(0,0)]
        reached = set()
        for s,t in frontier:
            if (s,t) in reached:
                continue
            reached.add((s,t))
            assert marks[s] == model[t][0]
            frontier.extend(zip(edges[s],model[t][1],strict=True))
        assert reached == set(map(tuple,pairs))
        assert len({s for s,t in reached}) == len(reached)
        assert {t for s,t in reached} == set(range(len(model)))
        assert all(distinguishable(model,i,j) for i,j in combinations(range(len(model)),2))
        assert made == traversal(model,word) and actual == [v for i,v in made]
    assert len(seen) == sum(2**n * n**(2*n) for n in (1,2,3)) == 5898 and counts == read("11-counts")

    data = read("11-made")
    for k,source,uses in (("a",stream("11-switch-traces"),stream("11-switch-used")),
                          ("b",data["trials"],read("11-used"))):
        m = data[k]
        table = m["table"]
        assert len(table) == (8 if k == "a" else 3)
        assert all(distinguishable(table,i,j) for i,j in combinations(range(len(table)),2))
        for prefix,identifier in m["groups"]:
            assert traversal(table,map(m["acts"].index,prefix))[-1][0] == identifier
        for word,actual in source:
            assert actual == [v for i,v in traversal(table,map(m["acts"].index,word))]
            if k == "a":
                assert actual == trace("latch",word)
        for word,predicted,actual in uses:
            assert predicted == traversal(table,map(m["acts"].index,word))
            assert actual == [v for i,v in predicted]
            if k == "a":
                assert actual == trace("latch",word)
    assert data["restored"] == data["b"]
    differences = []
    for word,live,cut,restore in data["future"]:
        assert live == restore == traversal(data["b"]["table"],word)
        assert cut == traversal(data["cut"]["table"],word)
        differences.append([v for i,v in live] != [v for i,v in cut])
    assert any(differences) and not all(differences)
    for length,size,model,word,actual,guessed in read("11-delayed"):
        assert word == [0]*length+[1] and actual[:-1] == guessed[:-1] and actual[-1] != guessed[-1]
        assert guessed == [v for i,v in traversal(model[1]["table"],word)]
    choices = Counter()
    for rounds,policy,responses,possible in read("11-resources"):
        for i,row in enumerate(responses):
            assert row[0] == (i == policy[0])
            if rounds == 2:
                assert row[1] == (i == policy[1+row[0]])
        assert possible == (len(set(map(tuple,responses)))==3)
        choices[rounds] += possible
    assert choices[1] == 0 and choices[2] == 18
    print("11  All 5,898 devices agree with their reachable, pairwise distinguishable tables for every continuation. Eight classes in the latch example, three for the two-act example. Delayed preparations show the finite-depth limit.")

eleven()

def changes_to_links(base, action):
    links = [pair.copy() for pair in base]
    if action is not None:
        event,pos,old,new = action
        assert links[event][pos] == old
        links[event][pos] = new
    return links

def replacements(arguments, ordinary):
    return [[i,k,old,new] for i,pair in enumerate(arguments) for k,old in enumerate(pair)
            for new in range(i) if new!=old and ordinary[new] == ordinary[old]]

def returns(which):
    prefix = f"12-{which}-"
    rec = read(prefix+"record")
    f = read(prefix+"further")
    raw = rec["original"]
    assert raw == read("07-formed")["logs"][0]["ordinary"]
    links = infer(raw,[events for i,v,events in rec["exposures"]])
    assert links == [pair for op,pair in rec["links"]]
    plain = [event[-1] for event in raw]
    assert links == old_uses(0,tables["X"],tables["Y"],which=="Latest")[0]
    for i,v,events in rec["exposures"]:
        assert v != plain[i] and [e[2] for e in events] == outputs(links,0,tables["X"],tables["Y"],{i:v})
    first = replacements(links,plain)
    assert first == rec["first"] and len(first)==16
    second = [[idx,0,donor,new] for idx,(event,pos,old,donor) in enumerate(first)
              for new in range(event) if new!=donor and plain[new]==plain[donor]]
    assert second == rec["second"] and len(second)==40
    offers = first+[first[i][:3]+[new] for i,_,_,new in second]
    assert offers == rec["offers"]
    parents = [None]*len(first) + [first[i] for i,_,_,_ in second]
    edits = [dict(change) for change in rec["changes"]]
    assert {tuple(sorted(change)) for change in edits} == {pair for i in range(10) for pair in combinations(range(9),i)}
    assert all(v!=plain[i] for edit in edits for i,v in edit.items())
    def evaluate(offer, edit):
        return outputs(changes_to_links(links,offer),0,tables["X"],tables["Y"],edit)
    original = [evaluate(None,edit) for edit in edits]
    assert original == rec["usual"]
    absent = [0,0]
    by_offer = {}
    for idx,(action,prepared,applied,report) in enumerate(zip(offers,stream(prefix+"prepared"),
            stream(prefix+"used"),f["returns"],strict=True)):
        change,expected,deltas = prepared
        command,used,cut,live,restore = applied
        assert change == command == action == report[0]
        assert used == changes_to_links(links,action)
        assert cut == restore == original and live == expected == [evaluate(action,e) for e in edits]
        assert deltas == [[j for j,(a,b) in enumerate(zip(old,new)) if a!=b] for old,new in zip(original,live)]
        ids = [i for i,row in enumerate(deltas) if row]
        assert report[1:] == [min((len(edits[i]) for i in ids), default=None),len(ids)]
        if idx < 16:
            by_offer[tuple(action)] = live
            absent[0] += int(not ids)
        else:
            parent = parents[idx]
            comparison = [i for i,(a,b) in enumerate(zip(by_offer[tuple(parent)],live)) if a!=b]
            assert f["second"][idx-16] == [second[idx-16],parent,action,comparison]
            absent[1] += int(not comparison)
    assert absent == ([1,1] if which=="Expressions" else [0,0])
    print(f"12  {which} checked all 512 settings per offer. Inert against their own baselines, first {absent[0]} of 16, second {absent[1]} of 40.")

    # In 13 a second-stage change must be compared with its specific parent.
    # Each digit in a setting is free, fixed at zero, or fixed at one.
    settings = [{i:v for i,v in enumerate(row) if v is not None} for row in product((None,0,1),repeat=9)]
    catalogue = {}
    def lookup(action):
        key = None if action is None or action[-2]==action[-1] else tuple(action)
        if key not in catalogue:
            local = changes_to_links(links,action)
            catalogue[key] = [number(outputs(local,0,tables["X"],tables["Y"],e)) for e in settings]
        return catalogue[key]
    prefix = f"13-{which}-"
    for idx,(action,parent,prepared,enacted) in enumerate(zip(offers,parents,stream(prefix+"prepared"),
                                                       stream(prefix+"enacted"),strict=True)):
        command,count,example,packed = prepared
        assert command == action == enacted[0] and packed == enacted[1]
        before = lookup(parent)
        after = lookup(action)
        assert packed == "".join(f"{v:03x}" for v in after)
        ids = [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]
        assert len(ids) == count and ids
        ordinal,edits,lhs,rhs = example
        assert ids[0] == ordinal and settings[ordinal] == dict(edits)
        assert lhs == evaluate(parent,dict(edits)) and rhs == evaluate(action,dict(edits))
        if action == [8,0,1,6] and idx < 16:
            assert edits == [[1,0],[6,1]] and count == 729
    print(f"13  {which} checked all 19,683 settings per offer. Each of 16 substitutions and 40 revisions can change a result relative to its own baseline.")

for kind in ("Expressions","Latest"):
    returns(kind)

local_cases = set()
for rule,place,other,observations,possible in stream("13-local"):
    local_cases.add((tuple(rule),place,other))
    # A role matters somewhere iff one pair differing there has unequal results.
    assert possible == any(rule[i] != rule[i ^ (2 >> place)] for i in range(4))
    assert possible == any(a != b for row,a,b in observations)
    for values,old,new in observations:
        args = [values[other],values[other]]
        args[place] = values[0]
        assert old == rule[2*args[0]+args[1]]
        args[place] = values[1]
        assert new == rule[2*args[0]+args[1]]
assert local_cases == set(product(bits(4),range(2),range(3)))
print("13  All 96 local cases agree with dependence on the changed argument, including shared sources.")
print("A3 r1 passed.")
