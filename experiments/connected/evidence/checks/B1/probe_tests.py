"""Run with python3 -ISB probe_tests.py PATH_TO_WHAT_ADA_CAN_BUILD.

Only the saved table rows are read from that directory. The receiver is the
sibling contexts.py. Senders, checks, and the truth calculation are separate.
"""
from collections import Counter
from functools import cache
from gzip import decompress
from hashlib import sha256
from itertools import product
from json import loads
from math import inf
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise SystemExit("Run with assertions enabled")
infer = run_path(str(Path(__file__).with_name("contexts.py")))["infer"]
bits = (0, 1)


def evaluate(word, rules):
    """Consume a term from the left. A private None marks a malformed word."""
    def node(i):
        c = word[i]
        degree, table = rules[c]
        i += 1
        index = 0
        for _ in range(degree):
            v, i = node(i)
            index = 2 * index + v
        return table[index], i
    try:
        value, stop = node(0)
    except IndexError:
        return None
    return value if stop == len(word) else None


def reply(w, rules, default):
    result = evaluate(w, rules)
    return default if result is None else result


def reachable(rules):
    """For each attainable bit, union the marks in all terms with that bit.
    Induction on height gives completeness. Any one child witness can be
    used with any witnesses for the other required bits, which proves soundness.
    """
    labels = {}
    while True:
        earlier = {v:set(xs) for v,xs in labels.items()}
        for c,(k,outputs) in rules.items():
            for args,b in zip(product(bits,repeat=k),outputs,strict=True):
                if all(v in earlier for v in args):
                    labels.setdefault(b,set()).add(c)
                    for v in args:
                        labels[b].update(earlier[v])
        if labels == earlier:
            return labels


@cache
def candidates(word):
    """A later observer's use of the opening, separate from infer."""
    abc = tuple(dict.fromkeys(word))
    result = []
    for choices in product(range(len(word)),repeat=len(abc)):
        arity = dict(zip(abc,choices))
        pending = 1
        for c in word:
            if not pending:
                break
            pending += arity[c] - 1
        else:
            if pending == 0:
                result.append(arity)
    return result


def check(w,rules,d,visible,stats):
    n = len(w)
    sent, hits = [], set()
    assert evaluate(w,rules) is not None and set(w)==rules.keys()

    def ask(s):
        assert isinstance(s,str) and s and set(s)<=rules.keys()
        assert len(s) <= (n*n if n>1 else 2)
        sent.append(s)
        answer = reply(s,rules,d)
        if answer != d:
            hits.add(s)
        return answer

    obtained = infer(w,ask)
    target = {c:rules[c][0] for c in visible}
    assert obtained==target,(w,rules,d,obtained,target)
    # Limit for 2n-1 right-to-left candidates, in addition to calibration.
    if evaluate(w,rules)!=d:
        assert len(sent)<=2+2*(2*n-1)
    stats["devices"] += 1
    stats["longest act"] = max(stats["longest act"],max(map(len,sent)))
    stats["all visible" if len(obtained)==len(rules) else "some visible" if obtained
          else "none visible"] += 1
    if n<=5:
        remaining = [r for r in candidates(w) if obtained.items()<=r.items()]
        # Test every candidate against just the total child counts on
        # the actual non-default replies. Their internal parses are unused.
        from_counts = [r for r in candidates(w)
                       if all(sum(r[c] for c in s)==len(s)-1 for s in hits)]
        assert remaining and remaining==from_counts
        stats["ambiguous after opening"] += len(remaining)>1
    return sent


def old_study(root):
    buf = (root/"records"/"15-tables.jsonl.gz").read_bytes()
    assert sha256(buf).hexdigest()=="773af857bc28d92f269d7161d4622a9ef75f26f282905c688218ae5cc5e0f2ec"
    seen, stats = set(),Counter()
    for line in decompress(buf).splitlines():
        a,b,leaves,d = loads(line)[:4]
        w = "qr"+"".join(leaves)
        seen.add((w,tuple(a),tuple(b),d))
        rules = {"q":(2,a),"r":(2,b),"u":(0,(0,)),"v":(0,(1,))}
        check(w,rules,d,reachable(rules).get(1-d,set()),stats)
    assert len(seen)==stats["devices"]==3072
    assert stats["ambiguous after opening"]==22
    print("Old family",dict(stats))


def canonical(n, prefix=""):
    """All equality patterns in first-appearance order."""
    if len(prefix)==n:
        yield prefix
        return
    for c in "abcd"[:len(set(prefix))+1]:
        yield from canonical(n,prefix+c)


def small():
    for n in range(1,5):
        stats = Counter()
        for w in canonical(n):
            for arities in candidates(w):
                options = (product(bits,repeat=2**k) for k in arities.values())
                for tables in product(*options):
                    rules = {c:(arities[c],table) for c,table in zip(arities,tables)}
                    colors = reachable(rules)
                    for d in bits:
                        check(w,rules,d,colors.get(1-d,set()),stats)
        print("Fresh, n =",n,dict(stats))


def interval_controls():
    # An interval whose total change is -1 can finish too soon.
    w = "axaxx"
    rules = {"a":(2,(1,1,1,1)),"x":(0,(1,))}
    def passes(j):
        surround = lambda s:w[:1]+s+w[j:]
        return any(reply(s,rules,0) for s in (surround(w),surround(surround(w))))
    passing = [j for j in range(2,len(w)+1) if passes(j)]
    assert passing==[2,4]
    assert evaluate(w[1:2],rules)==1 and evaluate(w[1:4],rules) is None
    check(w,rules,0,set("ax"),Counter())
    print("Late pass",w,"at offset 1, ends",passing,"valid x, malformed xax")

    # Here the second test at a true leaf is necessary for this receiver.
    w = "ax"
    rules = {"a":(1,(1,0)),"x":(0,(0,))}
    sent = check(w,rules,0,set(w),Counter())
    assert "aax" in sent and "aaax" in sent
    assert [reply("a"*j+"x",rules,0) for j in (1,2,3)]==[1,0,1]
    print("Second substitution needed",sent)

    # Third output. Reuse a unary context by hand, outside infer's contract.
    ternary = (0,2,0)
    sequence = [1]
    for _ in range(3):
        sequence.append(ternary[sequence[-1]])
    assert sequence==[1,2,0,0]
    print("Third value control, x, ax, aax, aaax",sequence)


def lower_rules(k,big,small):
    return {big:(k,(1,)+(0,)*(2**k-1)),small:(k-1,(0,)*(2**(k-1))),"x":(0,(1,))}


def shortest(rules):
    """Least lengths by result and root, via repeated improvement by height."""
    cost = [inf,inf]
    by_root = {}
    while True:
        before = cost.copy()
        for c,(k,outputs) in rules.items():
            for args,b in zip(product(bits,repeat=k),outputs,strict=True):
                value = 1 + sum(before[x] for x in args)
                cost[b] = min(cost[b],value)
                by_root[c,b] = min(by_root.get((c,b),inf),value)
        if before==cost:
            return min(by_root.get((c,1),inf) for c in rules if c!="x")


def lower_bound():
    for k in range(2,11):
        w = "ab"+"x"*(2*k-2)
        left,right = lower_rules(k,"a","b"),lower_rules(k,"b","a")
        assert evaluate(w,left)==evaluate(w,right)==0
        length = 1+k*k
        assert shortest(left)==shortest(right)==length
        for rules,other,large,small in ((left,right,"a","b"),(right,left,"b","a")):
            witness = large+(small+"x"*(k-1))*k
            assert len(witness)==length and reply(witness,rules,0)==1
            assert reply(witness,other,0)==0
            if k<=6:
                attempts = check(w,rules,0,set(w),Counter())
                assert any(reply(s,rules,0)!=reply(s,other,0) for s in attempts)
        if k<=3:
            tried = 0
            for m in range(1,length):
                for word in product("abx",repeat=m):
                    assert reply(word,left,0)==reply(word,right,0)
                    tried += 1
            print("Shorter words checked directly, k =",k,tried)
    print("Least separating length 1+k² confirmed for k = 2..10. Receiver tested through 6.")


def unavailable():
    w = "ab"+"x"*6
    rules = lower_rules(4,"a","b")
    class OutsideRange(Exception):
        pass

    def short(s):
        if len(s)>16:
            raise OutsideRange(s)
        return reply(s,rules,0)

    try:
        infer(w,short)
    except OutsideRange as exc:
        print("Insufficient range 16. First unavailable act length",len(exc.args[0]))
    else:
        raise AssertionError("Receiver claimed to finish without access")

    try:
        infer(w,lambda s: None if s==w else reply(s,rules,0))
    except ValueError as exc:
        print("Missing opening reading.",str(exc))
    else:
        raise AssertionError("Receiver treated a gap as a delivered bit")
    assert infer(w,lambda s: reply(s,rules,0))=={"a":4,"b":3,"x":0}
    hidden = infer(w,lambda s: reply(s,rules,0) if len(s)<=16 else 0)
    assert hidden=={"x":0}
    print("Outside the grant, quietly replacing long replies with zero leaves",hidden)


if __name__=="__main__":
    old_study(Path(sys.argv[1]))
    small()
    print("For n through 5, positive counts plus legal openings gave exactly the same vectors.")
    interval_controls()
    lower_bound()
    unavailable()
    print("Checks passed.")
