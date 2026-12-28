"""Independently verify the seven series 15 files. Only read data."""
import argparse
import ast
import json
from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path


def equal(actual, expected, case):
    if json.dumps(actual, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError(f"mismatch at {case}")


def source_order(root):
    # Check call sites in the reviewed source. This is not a historical timestamp.
    tree = ast.parse((root/'erase.py').read_text(encoding='utf8'))
    units = {n.name:n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
    for name in ('steps','residue','clash','Use'):
        forbidden = {'balanced','opening','convert','later','deposit'}
        if any(isinstance(n,ast.Name) and n.id in forbidden for n in ast.walk(units[name])):
            raise ValueError('examiner reference in '+name)
    def sites(name, names):
        calls = [n for n in ast.walk(units[name]) if isinstance(n,ast.Call)
                 and isinstance(n.func,ast.Name) and n.func.id in names]
        return [ast.literal_eval(n.args[0]) if n.func.id=='deposit' else n.func.id
                for n in sorted(calls,key=lambda x:x.lineno)]
    equal(sites('trial',{'deposit','balanced'}),['15-releases.json','15-inputs.json',
          '15-before.json','balanced','15-after.json'],'panel order')
    equal(sites('controls',{'deposit','Use'}),['Use']*4+['15-controls.json',
          '15-prior.json','Use','Use','15-conflict.json'],'stipulated return order')
    print('source call sites in reviewed order, no direct examiner references in recipient')


def children(w, rules):
    # Never erase the whole. All collision witnesses here have a nonempty meeting point.
    return {w[:i]+w[j:] for i in range(len(w)) for j in range(i+1,len(w)+1)
            if (i or j<len(w)) and w[i:j] in rules}


def collisions(log):
    found = {}
    for e in (0,1):
        rules = {w for w in log if log[w]==e}
        paths = {}
        for w in log:
            reached = {w}
            todo = [w]
            while todo:
                more = children(todo.pop(), rules)-reached
                reached.update(more)
                todo.extend(more)
            paths[w] = reached
        witnesses = [dict(first=u, second=v, through=z)
                     for u,v in combinations_with_replacement(log,2) if log[u]!=log[v]
                     for z in paths[u]&paths[v]]
        if len(witnesses)>1:
            raise ValueError("expected at most one nonempty witness per bit in these cases")
        found[str(e)] = witnesses[0] if witnesses else None
    return found


def residue(w, pair):
    stack = []
    for c in w:
        if stack and stack[-1]+c == pair:
            stack.pop()
        else:
            stack.append(c)
    return ''.join(stack)


def trace(w, log, operation='full'):
    def answer(value, way, r=None, via=None):
        return dict(value=value, way=way, residue=r, via=via)
    if w in log:
        return answer(log[w], 'recorded')
    if operation in ('no_deletion','no_promise','no_first'):
        return answer('?', 'unavailable')
    # For this family only, the unique minority label survives the collision.
    pair, = [s for s in log if list(log.values()).count(log[s])==1]
    r = residue(w,pair)
    if not r:
        return answer(log[pair], 'empty remainder', r)
    if r in log:
        return answer(log[r], 'recorded remainder', r)
    if operation == 'no_attach':
        return answer('?', 'unresolved', r)
    # One-symbol partners cannot restore the length by two-symbol removal.
    partner = pair[::-1]
    equal(log[partner], 1-log[pair], 'partner')
    side = 'left' if r[0]==pair[1] else 'right'
    test = partner+r if side=='left' else r+partner
    equal(residue(test,pair), r, 'attachment')
    return answer(log[partner], 'attachment', r, [partner,side,test])


def grammar():
    # First matching pair encloses i pairs and is followed by n-i-1.
    rows = [{''}]
    for n in range(1,6):
        rows.append({'a'+x+'b'+y for i in range(n)
                     for x in rows[i] for y in rows[n-i-1]})
    return set.union(*rows[1:])


def sharpness(words, yes):
    # All contacts through length six, including singletons represented by repetitions.
    pool = [(0,set()), (1,set(words))]
    swap = str.maketrans('ab','ba')
    pool.append((0,{w for w in words if w.translate(swap) not in yes}))
    for n in range(2,4):
        pool.append((1,{w for w in words if w in yes and len(w)%(2*n)==0}))
    for c,n in product('ab',range(2,7)):
        pool.append((0,{w for w in words if w.count(c)%n}))
    for e,accepted in pool:
        rules = {w for w in words if (w in accepted)==e}
        if not (accepted ^ (set(words)&yes)):
            raise ValueError('not a rival')
        for w in words:
            for child in children(w,rules):
                equal(child in accepted, w in accepted, 'rival deletion')
    checks = 0
    for x,y in combinations_with_replacement(words,2):
        if not any((x in a)==(x in yes) and (y in a)==(y in yes) for _,a in pool):
            raise ValueError((x,y))
        checks += 1
    print('two-contact pairs through length 6 including repetitions',checks,
          'rivals checked on this domain',len(pool))


def main(root):
    def read(tag):
        return json.loads((root/'records'/f'15-{tag}.json').read_text(encoding='utf8'))

    source_order(root)
    words = [''.join(chars) for n in range(1,11) for chars in product('ab', repeat=n)]
    initial = {'a':0,'ab':1,'ba':0}
    nested = ['a'*n+'b'*n for n in (17,41,128,513)]
    extra = nested+['b'*41+'a'*41, 'a'*127+'b'*128, 'ab'*73, 'a'*54+'b'*53]
    inputs = [w for w in words if w not in initial]+extra
    equal(read('inputs'), inputs, 'coverage')
    releases, prior = read('releases'), read('before')
    equal((len(releases),len(prior)),(24,24),'releases')
    splits, ways, expected = 0, Counter(), []
    for name in ('ab','ba'):
        translated = [w.translate(str.maketrans('ab',name)) for w in inputs]
        for w in translated:
            r = residue(w,name)
            for k in range(len(w)+1):
                joined = residue(w[:k],name) + residue(w[k:],name)
                equal(residue(joined,name),r,'cut')
                splits += 1
        for inv,order in product((0,1),permutations(range(3))):
            raw = [(name[0],inv),(name,1-inv),(name[::-1],inv)]
            log = dict(raw[i] for i in order)
            blocked = collisions(log)
            equal([int(k) for k in blocked if not blocked[k]], [1-inv], 'surviving bit')
            idx = len(expected)
            release = dict(mark=name,invert=inv,log=list(log.items()),blocked=blocked,
                           chosen=1-inv,removed=[name],contrary=[w for w in log if w!=name])
            equal(releases[idx],release,('release',idx))
            if set(log).intersection(translated):
                raise ValueError('old input')
            uses = [trace(w,log) for w in translated]
            ways.update(t['way'] for t in uses)
            bits = [t['value'] for t in uses]
            equal(prior[idx],dict(name=name,invert=inv,order=order,bits=bits),('prior',idx))
            expected.append([v^inv for v in bits])
    print('releases',len(expected),'words per release',len(inputs),'longest',max(map(len,inputs)))
    print('independent cuts incl endpoints, both spellings',splits)
    print('reconstructed uses',sum(ways.values()),dict(sorted(ways.items())))

    yes = grammar()
    after = [int(w in yes or w in nested or w=='ab'*73) for w in inputs]
    equal(read('after'),after,'outside answers')
    for i,bits in enumerate(expected):
        equal(bits,after,('unflipped panel',i))
    print('canonical answers',dict(sorted(Counter(after).items())),'all panels agree')

    reduced, reverse = {'ab':1,'ba':0}, {'a':0,'ab':0,'ba':1}
    equal(collisions(reduced),{'0':None,'1':None},'two readings')
    equal([k for k,v in collisions(reverse).items() if v], ['0'], 'exchanged readings')
    operations = ('full','no_deletion','no_attach','no_promise','no_first','reversed','restored')
    controls = []
    for w in ('aabb','bbaa','aa','b','baab','abba','abab','baba','ab','a','ba'):
        row = {'word':w}
        for op in operations:
            log = {'no_first':reduced,'reversed':reverse}.get(op,initial)
            row[op] = trace(w,log,op)
        controls.append(row)
    equal(read('controls'),controls,'controls and traces')
    print('control traces',len(controls)*len(operations),'gaps',
          {op:sum(row[op]['value']=='?' for row in controls) for op in operations})

    def two_maps(w):
        return int(not residue(w,'ab')),int(bool(residue(w,'ba')))
    for w,bit in reduced.items():
        equal(two_maps(w),(bit,bit),'two-map premises')
    forced = {}
    for row in controls:
        if row['no_first']['value']=='?':
            u,v = two_maps(row['word'])
            if u==v:
                forced[row['word']] = u
    equal(forced,{'aabb':1,'bbaa':0,'abab':1,'baba':0},'forced gaps')
    consensus = Counter(u for u,v in map(two_maps,inputs) if u==v)
    print('two-contact agreement among no_first gaps',forced,'among panel by bit',dict(consensus))

    act = nested[0]
    equal(read('prior'),dict(log=list(initial.items()),act=act,before=trace(act,initial)),'fresh prior')
    four = {**initial,act:0}
    blocked = collisions(four)
    equal([bool(v) for v in blocked.values()],[True,True],'both excluded')
    ports = {w:['!',four.get(w,'?')] for w in (act,'ab','aabb')}
    equal(read('conflict'),dict(raw=four,blocked=blocked,ports=ports),'conflict')
    print('fresh conflict',len(act),'marks, both bits excluded, raw record preserved')

    sharpness([w for w in words if len(w)<=6],yes)
    adverse = {'aa':1,'ab':1,'ba':0,'bb':0}
    equal(collisions(adverse),{'0':None,'1':None},'downward test')
    for bit,parent in enumerate(('bbaa','aabb')):
        reduced_words = children(parent,{s for s in adverse if adverse[s]==bit})
        equal(sorted({adverse[w] for w in reduced_words}),[0,1], 'common parent')
    print('additional counterexample aa=ab=1, ba=bb=0, both contradictions missed by downward test')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('STUDY_ROOT',type=Path)
    main(parser.parse_args().STUDY_ROOT)
