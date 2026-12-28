"""A1 r1. Offline check of saved series 15–19. Run with python3 -ISB check.py STUDY.
Only JSON and data digests are read. No study module is loaded. Python 3.11+.
"""
import gzip
import json
import sys
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import product
from pathlib import Path

if not __debug__:
    raise SystemExit("Checks need assertions enabled")
root = Path(sys.argv[1])
digest = "24b80a2cd9c9ed4d5c57c8ec0064a120ac73c6e82b273f08bd28651d6139c021"
inventory = (root / "SHA256SUMS").read_bytes()
assert sha256(inventory).hexdigest() == digest
files = {path: key for key, path in (line.split(maxsplit=1) for line in inventory.decode().splitlines())}
consumed = set()


def data(name):
    path = "records/" + name
    buf = (root / path).read_bytes()
    assert sha256(buf).hexdigest() == files[path]
    consumed.add(name)
    return buf


def rows(name):
    return map(json.loads, gzip.decompress(data(name + ".jsonl.gz")).splitlines())


def saved(name):
    return json.loads(data(name + ".json"))


text = "".join
bits = (0, 1)
binary = (2, 2, 0, 0)
tables = list(product(bits, repeat=4))
letters = ["".join(t) for t in product("uv", repeat=3) if len(set(t)) == 2]


@cache
def trees(size):
    """Construct each ordered rooted tree by cutting its children into blocks.
    Flatten to child counts in preorder. No arity list or trial result needed.
    """
    if size == 1:
        return [(0,)]
    out = []
    for divisions in product(bits, repeat=size - 2):
        edges = [0] + [i for i, d in enumerate(divisions, 1) if d] + [size - 1]
        pieces = [trees(b - a) for a, b in zip(edges, edges[1:])]
        for children in product(*pieces):
            out.append((len(children),) + sum(children, ()))
    return out


@cache
def parse(abc, form, word):
    """Reduce right to left. Return each subtree's exclusive end or None."""
    arity = dict(zip(abc, form))
    ends = [None] * len(word)
    stack = []
    for i in reversed(range(len(word))):
        k = arity[word[i]]
        if len(stack) < k:
            return None
        end = i + 1
        for _ in range(k):
            end = stack.pop()
        stack.append(end)
        ends[i] = end
    return tuple(ends) if len(stack) == 1 else None


@cache
def shapes(word):
    abc = text(dict.fromkeys(word))
    forms = {}
    for tree in trees(len(word)):
        if any(len({k for x, k in zip(word, tree) if x == c}) > 1 for c in abc):
            continue
        form = tuple(tree[word.index(c)] for c in abc)
        ends = parse(abc, form, word)
        assert ends and form not in forms
        forms[form] = ends
    return abc, forms


def children(w, ends):
    i = 1
    while i < len(w):
        yield w[i:ends[i]]
        i = ends[i]


def response(w, rules, default):
    """Direct actual evaluation from the right. Each table is in binary order."""
    vals = []
    for c in reversed(w):
        t = rules[c]
        k = len(t).bit_length() - 1
        if len(vals) < k:
            return default
        j = 0
        for _ in range(k):
            j = j * 2 + vals.pop()
        vals.append(t[j])
    return vals[0] if len(vals) == 1 else default


@cache
def probes(w):
    abc, forms = shapes(w)
    spans = [(i, j) for i in range(5) for j in range(i+1, 6)]
    alone = [w[i:j-1] for i, j in spans]
    inside = [(w[:i]+c+w[j:])[:-1] for i, j in spans for c in abc]
    repeat = [c+w[-1]*j for c in abc for j in range(4)]
    prefixes = alone + inside + repeat
    words = list(dict.fromkeys(pre+c for pre in prefixes for c in abc))
    # Any observed change requires at least one of the tried words to be a term.
    admitted = {s: {i for i,p in enumerate(prefixes) if
                    any(parse(abc,s,p+c) for c in abc)} for s in forms}
    return spans, prefixes, words, admitted


def first(w, old, row):
    abc, forms = shapes(w)
    spans, prefixes, words, admitted = probes(w)
    assert list(old) == words
    changed = {i for i,p in enumerate(prefixes) if len({old[p+c] for c in abc}) > 1}
    assert row[-1] == text("1" if i in changed else "0" for i in range(len(prefixes)))
    for j, end in enumerate([0,15,75,91]):
        possible = {s: e for s,e in forms.items() if changed.intersection(range(end)) <= admitted[s]}
        assert len(possible) == row[6][j], (w, j, possible, row[6])
    assert [[list(s),list(possible[s])] for s in sorted(possible)] == row[7]
    low = [max(j for k,(a,j) in enumerate(spans) if a == i and k in changed) for i in range(5)]
    assert row[4] == ("incomplete" if low[0] != 5 else
                      "correct" if tuple(low) == forms[binary] else "wrong")
    terminals = {w[-1]}
    while True:
        high = [5]*5
        for k,(i,j) in enumerate(spans):
            if any(15+4*k+abc.index(c) in changed for c in terminals):
                high[i] = min(high[i], j)
        more = {w[i] for i in range(5) if low[i] == high[i] == i+1} - terminals
        if not more:
            break
        terminals |= more
    assert row[5] == [list(p) for p in zip(low,high)], (w, row[5], low, high)
    assert all(a <= n <= b for a,b,n in zip(low,high,forms[binary]))
    return possible


class Fits:
    """One bit per complete assignment to the nonconstant marks' table cells.
    Singletons fix constants. The first mark needs children, so its singleton
    fixes the error bit. Column j alternates runs of 2**j zeros and ones.
    """
    def __init__(self, abc, form, old):
        self.abc = abc
        self.form = form
        count = sum(2**k for k in form if k)
        size = 1 << count
        assert size <= 65536
        self.all = (1 << size) - 1
        self.bad = self.all * old[abc[0]]
        masks = iter((self.all // ((1 << (1 << j)) + 1)) << (1 << j) for j in range(count))
        self.cols = {c: tuple(next(masks) for _ in range(2**k)) if k else (self.all*old[c],)
                     for c,k in zip(abc,form)}
        self.seen = {}
        self.remaining = self.all
        for w,v in old.items():
            possible = self.column(w)
            self.remaining &= possible if v else ~possible
            if not self.remaining:
                break

    def column(self, w):
        if w not in self.seen:
            ends = parse(self.abc,self.form,w)
            if ends is None:
                return self.bad
            cells = self.cols[w[0]]
            for part in children(w, ends):
                switch = self.column(part)
                h = len(cells)//2
                cells = tuple((a & ~switch) | (b & switch) for a,b in zip(cells[:h],cells[h:]))
            self.seen[w] = cells[0]
        return self.seen[w]


def main():
    assert len(trees(5)) == 14
    summary = Counter()
    fitnums = Counter()
    ambiguous = {}
    cases = product(tables, tables, letters, bits)
    for n,(case,row,plan,after) in enumerate(zip(cases,rows("15-tables"),rows("19-plans"),
                                                  rows("19-return"),strict=True)):
        q,r,tail,default = case
        w = "qr" + tail
        abc, forms = shapes(w)
        actual = {"q":q,"r":r,"u":(0,),"v":(1,)}
        assert row[:4] == [list(q), list(r), list(tail), default]
        assert after[:3] == [list(q),list(r),default]
        assert text(plan["opening"]) == w
        old = {text(k):v for k,v in plan["earlier"]}
        assert len(old) == len(plan["earlier"])
        assert all(response(k,actual,default) == v for k,v in old.items())
        short = first(w,old,row)
        assert row[7] == plan["initial"]
        summary[row[4]] += 1
        summary["joined bounds"] += all(x == y for x,y in row[5])
        for j in (2,3):
            summary["single " + str(j)] += row[6][j] == 1
        # All forms excluded by a positive probe are impossible by the common error rule.
        fits = {s:sol for s in short if (sol := Fits(abc,s,old)).remaining}
        assert binary in fits
        fitnums[len(fits)] += 1
        assert set(fits) == {tuple(s) for s,e,routes in plan["uses"]}
        if len(short)==1:
            assert not plan["attempts"] and not plan["uses"][0][2]
            unchanged = uses(w,[binary])
            assert after[3]["before"]==unchanged
            assert after[3]["first"]==after[3]["final"]==[[],[],unchanged]
        if len(short)>1:
            ambiguous[n] = (w, old, actual, default, short, fits, plan, after[3])
    print("15",dict(summary))
    print("Fitting shape counts across all old words",dict(fitnums))
    print("Cases left by positive probes",len(ambiguous))
    assert summary == saved("15-summary")
    print("Earlier fit details. Each digit is the arity of the mark in that column.")
    for i,(w,old,actual,d,short,fits,plan,res) in ambiguous.items():
        if len(fits)>1:
            print(i,w,shapes(w)[0]," ".join(
                f"{text(map(str,s))}={fits[s].remaining.bit_count()}" for s in sorted(fits)))
    print("All other cases admit only 2200. The numbers count table assignments.")

    check_history(ambiguous)
    check_uses(ambiguous)
    check_controls(ambiguous)
    print("Checked",len(consumed),"record files against",digest)
    print("All comparisons passed. Counts and qualifications are described in the note.")


def simple(abc,form,old):
    # Compare the returns at every directly observed argument tuple.
    groups = defaultdict(set)
    for w,v in old.items():
        ends = parse(abc,form,w)
        if not ends:
            groups[None].add(v)
        elif all(k in old for k in children(w,ends)):
            groups[w[0],tuple(old[k] for k in children(w,ends))].add(v)
    return all(len(values)==1 for values in groups.values())


def language(abc,form,rules,d):
    # Construct productions for the non-default language and check there are
    # no possible productions with even one default-valued child.
    base, paired = [], []
    for c,k in zip(abc,form):
        assert len(rules[c]) == 2**k
        accepting = [x for x,v in zip(product(bits,repeat=k),rules[c]) if v != d]
        if accepting:
            assert k in (0,2) and accepting == [(1-d,)*k]
            (base if k == 0 else paired).append(c)
    return [sorted(base),sorted(paired)]


def check_history(cases):
    added = {i:(s,ops,d,label,report) for i,s,ops,d,label,report in rows("16-wider")}
    samples = dict(rows("17-four"))
    proofs = dict(saved("17-induction"))
    assert added.keys() == cases.keys()
    counts, types = Counter(), Counter()
    for i,(w,old,actual,d,short,fits,plan,res) in cases.items():
        abc,forms = shapes(w)
        shape,ops,err,label,report = added[i]
        assert tuple(shape) == binary and err == report["bad"] == d
        assert all(tuple(ops[k][1])==actual[k] for k in "qr")
        assert text(report["opening"]) == w
        later = {text(k):v for k,v in report["later"]}
        assert len(later) == len(report["later"]) and not old.keys() & later.keys()
        assert all(response(k,actual,d)==v for k,v in later.items())
        direct = {s for s in short if simple(abc,s,old)}
        assert report["stages"][1] == ["combine",len(old),0,list(map(list,sorted(direct)))]
        assert set(fits) <= direct
        stage = "combine" if len(direct)==1 else "open" if i in proofs else "three"
        assert stage == label
        counts[stage] += 1
        if stage=="combine":
            continue
        if stage=="three":
            other, = direct - {binary}
            assert other == (2,1,1,0)
            tested, matches = set(), 0
            for model,bad,first_old,first_later in samples[i]:
                assert tuple(model[c][0] for c in abc)==other
                rules = {c:tuple(model[c][1]) for c in abc}
                assert rules[abc[-1]] == (old[abc[-1]],)
                assert bad in bits and all(len(rules[c])==2**k and set(rules[c])<=set(bits)
                                           for c,k in zip(abc,other))
                tested.add((tuple(rules[c] for c in abc),bad))
                for obs,err in ((old,first_old),(later,first_later)):
                    clash = next(([list(k),v,p] for k,v in obs.items()
                                  if (p:=response(k,rules,bad))!=v),None)
                    assert err == clash
                if first_old is None:
                    matches += 1
                    assert first_later and text(first_later[0])=="rr"+w[-1]
            assert len(tested)==len(samples[i])==512
            assert matches==(fits[other].remaining.bit_count() if other in fits else 0)
            print("17 case",i,"earlier fits among 512 rival settings",matches)
        else:
            doc = proofs[i]
            assert doc["constant"] == d and text(doc["input"]) == w
            grammar = language(abc,binary,actual,d)
            assert grammar == doc["certificate"] and len(grammar[0])==1
            types["base and pairing" if grammar[1] else "base only"] += 1
            checked = set()
            for s,model,ports in doc["alternatives"]:
                s = tuple(s)
                assert s == tuple(model[c][0] for c in abc)
                assert [p[0] for p in ports] == list(forms[s])
                rules = {c:tuple(model[c][1]) for c in abc}
                assert language(abc,s,rules,d) == grammar
                assert all(response(k,rules,d)==v for k,v in (old|later).items())
                # A first difference in subtree end yields a valid shorter
                # fragment in just one shape when a completion signal is added.
                checked.add(s)
            assert len(checked)==len(doc["alternatives"])>1 and checked==fits.keys()
            assert len({forms[s] for s in checked}) == len(checked)
    assert counts == saved("16-counts")
    assert counts["three"]==len(samples) and counts["open"]==len(proofs)
    print("16 recorded stages",dict(counts))
    print("17 matching languages",dict(types))


def validate_events(abc,s,old,events):
    """Check the saved derivation locally. No input beyond the previous words."""
    for i,(key,v,kind,refs) in enumerate(events):
        assert all(0 <= j < i for j in refs)
        links = [events[j] for j in refs]
        if kind=="arrived":
            assert not refs and key[0]=="text" and old[text(key[1])]==v
            continue
        root,a = links[0][:2]
        assert v==a
        if kind=="incomplete":
            assert key==["bad"] and root[0]=="text" and not parse(abc,s,text(root[1]))
            continue
        assert kind in ("composed","table")
        term,call = (key,root) if kind=="composed" else (root,key)
        assert term[0]=="text"
        word = text(term[1])
        ends = parse(abc,s,word)
        assert ends and [x[0] for x in links[1:]]==[["text",list(t)] for t in children(word,ends)]
        assert call==["use",word[0],[x[1] for x in links[1:]]]


def routes(abc,s,old,events):
    # Compare EVERY saved route to an independent list using complete portions.
    known = {text(key[1]):(j,v) for j,(key,v,kind,refs) in enumerate(events) if key[0]=="text"}
    active = {w:ends for w in old if (ends:=parse(abc,s,w))}
    for w,ends in active.items():
        for j in range(1,len(w)):
            part = w[j:ends[j]]
            if part not in known:
                continue
            for repl in active:
                if old[repl] != known[part][1]:
                    continue
                new = w[:j]+repl+w[ends[j]:]
                if new not in old:
                    yield [list(new),old[w],list(w),j,list(part),list(repl),
                           [known[k][0] for k in (w,part,repl)]]


def uses(w,forms):
    ends = shapes(w)[1]
    return [[list(s),[list(w[:j]+w[-1]+w[end:]) for j,end in enumerate(ends[s])]]
            for s in sorted(forms)]


def check_uses(cases):
    summary = Counter()
    full = {(i,tuple(s)):(events,edits) for i,s,events,edits in rows("18-binding")}
    before = {i:(states,words) for i,states,words in rows("18-before")}
    observed = {i:(shape,returns,conflicts,final) for i,shape,returns,conflicts,final in rows("18-actual")}
    assert before.keys()==observed.keys()==cases.keys()
    totals = Counter()
    for i,(w,old,actual,d,short,fits,plan,res) in cases.items():
        abc,forms = shapes(w)
        states,words = before[i]
        shape,returns,conflicts,final = observed[i]
        assert tuple(shape)==binary
        assert {tuple(s) for s,clash,count in states}==short.keys()
        assert {tuple(s) for s,clash,count in states if clash is None}==fits.keys()
        wide, narrow, expected, retained = {}, {}, [], []
        for s,clash,count in states:
            s = tuple(s)
            if clash is not None:
                assert count==0
                continue
            events,edits = full.pop((i,s))
            validate_events(abc,s,old,events)
            assert len(edits)==count and list(routes(abc,s,old,events))==edits
            short_edits, strikes = [], 0
            for a,v,outer,at,part,donor,links in edits:
                k = text(a)
                assert k not in old
                # Independent check across all surviving assignments.
                mask = fits[s].column(k) & fits[s].remaining
                assert mask == v*fits[s].remaining
                wide[k] = response(k,actual,d)
                strikes += wide[k]!=v
                if len(k)<=3:
                    narrow[k] = wide[k]
                    short_edits.append([a,v,outer,at,part,donor])
                totals["routes"] += 1
                totals["using a composed part"] += events[links[1]][2]=="composed"
            expected.append([list(s),list(forms[s]),short_edits])
            if i in (52,3043) and s!=binary:
                witness = list("rr"+w[-1])
                idx, = [j for j,e in enumerate(events) if e[0]==["text",witness]]
                assert events[idx][2]=="composed" and events[idx][1]==1-d
                specific, = [e for e in edits if e[0]==witness]
                assert all(events[t][2]=="arrived" for t in specific[-1])
                print("18 case",i,"conditional event",idx,events[idx],
                      "substitution from events",specific[-1],"conflicting routes",strikes)

            assert [n for z,n,ex in conflicts if tuple(z)==s]==[strikes]
            if not strikes:
                retained.append(list(s))
        assert words==list(map(list,wide))
        assert returns==[[list(k),v] for k,v in wide.items()] and final==retained
        assert plan["uses"]==expected and plan["attempts"]==list(map(list,narrow))
        assert res["before"]==uses(w,fits)
        assert res["first"]==res["final"]
        acts,clashes,remaining = res["final"]
        assert acts==[[list(k),v,"free"] for k,v in narrow.items()]
        assert remaining==uses(w,map(tuple,retained))
        label = "old" if len(fits)==1 else "new" if len(retained)==1 else "unsettled"
        summary[label] += 1
        if label=="new":
            assert all(text(k) in old for j in (1,2) for k in product(abc,repeat=j))
            assert list(narrow)==["rr"+w[-1]]
            print("18–19 case",i,"unique offers",len(wide),"short",narrow,
                  "short prediction",expected[0][2],"adverse results",clashes)
    assert not full
    assert summary == saved("18-counts")
    assert saved("19-counts")==dict(initial=3072-len(cases),before=summary["old"],
                                     contact=summary["new"],open=summary["unsettled"])
    print("18 substitutions",dict(totals))
    print("18–19 on the 94 cases",dict(summary))


def check_controls(cases):
    w,old,actual,d,short,fits,plan,res = cases[52]
    actions = saved("19-actions")
    controls = saved("19-conditions")
    assert actions["main"]==plan and controls["free"]==res
    assert not actions["short"]["attempts"] and len(actions["free"]["attempts"])==426
    assert {text(k):v for k,v in actions["earlier"]["earlier"]}=={k:v for k,v in old.items() if k!="rv"}
    assert not actions["earlier"]["attempts"]
    assert [(text(k),v) for k,v,path in actions["granted"] if path=="held"]==[("rv",0)]
    assert controls["release"]["first"]==controls["held"]["final"]
    assert controls["misconnected"]["final"]==controls["free"]["final"]
    for mode,c in controls.items():
        changed = mode in ("free","misconnected","release","broad")
        assert c["final"][2]==uses(w,[binary] if changed else fits)
    assert controls["inverse"]==controls["false_sharing"]
    delivered = controls["inverse"]["final"][0]
    assert delivered==[[list("rrv"),1,"free"]]
    assert fits[binary].column("rrv") & fits[binary].remaining == 0
    print("19 control limit. A free 1 on rrv retains both by the recorded procedure.")
    print("Under an unchanged shared law it would exclude the binary form.")
    seen = set()
    for (abc,inv,p),(names,flip,direct,held) in zip(rows("19-renamed-prior"),
                                                       rows("19-renamed-after"),strict=True):
        code = dict(zip("qruv",abc))
        assert abc==names and inv==flip and sorted(abc)==list("1234")
        assert p["attempts"]==[[code[c] for c in "rrv"]]
        assert p["earlier"]==[[[code[c] for c in k],v^inv] for k,v in old.items()]
        assert len(held["final"][2])==2 and len(direct["final"][2])==1
        assert tuple(direct["final"][2][0][0])==binary
        seen.add((text(abc),inv))
    assert len(seen)==48
    print("19 recodings and polarity conditions",len(seen))


if __name__ == "__main__":
    main()
