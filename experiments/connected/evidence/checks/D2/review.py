"""D2 r1. Read only the saved records and models, independent of study code."""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import gzip
import json
import sys

assert __debug__ and sys.version_info >= (3, 11)
root = Path(sys.argv[1])
base = root / 'records'
earlier = root / 'earlier' / 'What-Ada-can-build'
old = earlier / 'records'


def load(path):
    return json.loads(path.read_bytes())


def stream(path):
    with gzip.open(path, 'rt') as handle:
        for line in handle:
            yield json.loads(line)


def digits(row):
    return ''.join(str(n) for n in row)


@lru_cache(None)
def tree(w, key):
    """An ordered tree for the entire word, or None. Read recursively."""
    arity = dict(key)
    cursor = iter(w)
    def visit():
        try:
            t = next(cursor)
        except StopIteration:
            raise ValueError
        return t, tuple(visit() for _ in range(arity[t]))
    try:
        result = visit()
    except ValueError:
        return None
    return result if next(cursor, None) is None else None


def parse(w, counts):
    return tree(w, tuple(sorted(counts.items())))


@lru_cache(None)
def forms(w, cap):
    keys = tuple(dict.fromkeys(w))
    out = []
    for row in product(range(cap+1), repeat=len(keys)):
        a = dict(zip(keys, row))
        if parse(w, a):
            out.append(a)
    return out


def boundaries(w, a):
    tr = parse(w, a)
    def write(node, ends):
        offset = len(ends)
        ends.append(None)
        for child in node[1]:
            write(child, ends)
        ends[offset] = len(ends)
        return ends
    return write(tr, [])


def substitute(w, a):
    """Rebuild each tree with one node replaced by the final mark."""
    tr = parse(w, a)
    def alter(node, target):
        if node is target:
            return w[-1]
        return node[0]+''.join(alter(c, target) for c in node[1])
    def walk(node):
        yield alter(tr, node)
        for child in node[1]:
            yield from walk(child)
    return list(walk(tr))


def cell(node, assigned):
    value = 0
    for child in node[1]:
        value = 2*value + assigned[cell(child, assigned)]
    return node[0], value


def tables(mapping):
    return {(x, j): val for x, bits in mapping.items() for j, val in enumerate(bits)}


def reply(s, arities, table, d):
    node = parse(s, arities)
    return d if node is None else table[cell(node, table)]


def fit(words, a, d):
    """Solve deterministic truth table constraints over every earlier reading.
    A missing inner entry branches, and an unassigned top entry is forced.
    Each yielded map denotes all completions of its unassigned entries.
    """
    pending = []
    for s, value in sorted(words.items(), key=lambda p: len(p[0])):
        node = parse(s, a)
        if node is None:
            if value != d:
                return
        else:
            pending.append((node, value))
    def solve(pos, assigned):
        for i in range(pos, len(pending)):
            node, value = pending[i]
            try:
                output = cell(node, assigned)
            except KeyError as need:
                for bit in (0, 1):
                    yield from solve(i, {**assigned, need.args[0]:bit})
                return
            if assigned.setdefault(output, value) != value:
                return
        yield assigned
    yield from solve(0, {})


def cap():
    saved = load(base/'03-cap.json')
    assert saved['old_examiner_accepted']
    before = forms('pqa',2)
    assert before == saved['before']['forms'] == saved['full_bound']['forms']
    assert forms('pqa',1) == saved['after']['forms'] == [dict(p=1,q=1,a=0)]
    assert all([v == int(s=='a') for _,s,v in saved['contacts']])
    assert saved['contacts'][1] == ['last','a',1]
    assert saved['contacts'][saved['after']['first']['a']] == ['head','a',1]
    seen = set()
    for w, rules, d, choices in saved['further']:
        a = {x:int(x != 'a') for x in w}
        assert choices == [a] == forms(w,1)
        assert a == {x:k for x,(k,_) in rules.items()}
        assert d in (0,1)
        assert all(len(t)==2**k and set(t)<={0,1} for k,t in rules.values())
        seen.add((w, json.dumps(rules, sort_keys=True), d))
    assert len(seen)==len(saved['further'])==160
    print('03 cap distinct cases',sorted(Counter(w for w, _, _ in seen).items()),
          'a seen at index 1 and first bound at index',saved['after']['first']['a'])


def crossed():
    ready = list(stream(base/'04-prepared.jsonl.gz'))
    results = iter(stream(base/'04-crossed.jsonl.gz'))
    assert {(w,d,b) for w,d,b,_ in ready} == set(product(
        (''.join(s) for s in permutations('ghz')), (0,1), (True, False)))
    distribution, probes = Counter(), Counter()
    for w, d, bright, pair in ready:
        g,h,z = w
        legal = [dict(zip(w, ranks)) for ranks in ((2,0,0),(1,1,0))]
        assert len(pair)==2
        if not bright:
            assert pair[0]==pair[1]
        for index, record in enumerate(pair):
            law = legal[index]
            assert record['w']==w and record['default']==d
            data = tables({g:[d^int(bright)]*(2**law[g]), h:[d]*(2**law[h]), z:[1-d]})
            log = record['log']
            assert all(reply(s,law,data,d)==val for _,s,val in log)
            sightings = [(i,stage) for i,(stage,s,val) in enumerate(log) if s==g+z]
            assert sightings and all(log[i][-1]==record['old_bit'] for i,_ in sightings)
            probes[bright,index,tuple(sightings)] += 1
            assert record['old_bit']==(d ^ (bright and index))
            assert record['forms'] == ([law] if bright else forms(w,2))
            assert record['end_rows']==[boundaries(w,a) for a in record['forms']]
            if not bright and index:
                continue
            r=next(results)
            assert r['w']==w and r['default']==d
            if not bright:
                assert r['available']==[substitute(w,a) for a in forms(w,2)]
                assert r['limits']=='no decision'
                distribution['open'] += 1
                continue
            assert index==r['unary']
            actual=r['actual']
            assert set(actual)=={'same','end','bit','both','restored'}
            for change, actions in actual.items():
                e = index ^ (change in {'end','both'})
                b = index ^ (change in {'bit','both'})
                assert actions['by_end']==substitute(w,legal[e])
                assert actions['by_bit']==substitute(w,legal[b])
                distribution[change] += 1
            assert reply(actual['same']['by_end'][1],law,data,d)==r['middle_value']==1-d
    assert len(ready)==24 and next(results,None) is None
    print('04 crossed',dict(distribution),'logged gz occurrences',dict(probes))


def matched():
    prior = load(base/'05-before.json')
    uses = load(base/'05-use.json')
    w='qruvv'
    a,b = [dict(zip('qruv',s)) for s in ((2,2,0,0),(1,2,1,0))]
    laws=[a,b]
    assert prior['old']['forms']==[b,a]
    assert prior['old']['fixed']==prior['untrusted']['fixed']=={'r':2,'v':0}
    assert prior['untrusted']['forms'] is None
    assert prior['alternative_opening']['forms']==[a]
    assert parse('qruuv',a) and not parse('qruuv',b)
    first_occurrences=[]
    for index, law in enumerate(laws):
        def truth(changed):
            return tables(dict(q=[0]*(2**law['q']),u=[0]*(2**law['u']),
                               r=[0,1,0,0] if changed else [0,0,0,1],v=[1]))
        stable=truth(False)
        for key in ['readings','untrusted_readings']:
            assert all(reply(s,law,stable,0)==v for _,s,v in prior[key])
        for s,vals in prior['extra'].items():
            assert reply(s,law,stable,0)==vals[index]==0
        altered=uses['changed'][index]
        assert all(reply(s,law,truth(True),0)==v for _,s,v in altered['log'])
        assert altered['result']['forms']==[law]
        row = next(i for i,(_,s,y) in enumerate(altered['log']) if s=='ruv')
        assert altered['log'][row][2]==altered['ruv']==1-index
        first_occurrences.append(row)
    assert [s['whole'] for s in prior['prepared']]==[[],['qvu'],['qvu','uqv'],['uqv'],[],['qvu']]
    state = [b,a]
    counts=[]
    for stage, acts in zip(prior['prepared'],uses['outputs'],strict=True):
        grant=stage['whole']
        accepted=[f for f in [b,a] if all(parse(s,f) for s in grant)]
        state=[f for f in state if f in accepted]
        equal=[f for f in [b,a] if all(sum(f[x] for x in s)==len(s)-1 for s in grant)]
        expected=dict(full=accepted,counts=equal,deletion=state)
        assert len(equal)==2 and all(stage[k]==v for k,v in expected.items())
        assert acts=={k:[substitute(w,f) for f in v] for k,v in expected.items()}
        counts.append(tuple(map(len,expected.values())))
    print('05 matched cardinalities full/counts/deletion',counts)
    print('05 matched replacement outputs',substitute(w,a),substitute(w,b))
    print('05 changed ruv first indices',first_occurrences,'values 1, 0')


def control52(models, counted, old_choice):
    comparison=load(base/'06-rrv.json')
    expected=load(old/'19-conditions.json')
    literal=[]
    for a,partial in models:
        free=[(x,j) for x,n in a.items() for j in range(2**n) if (x,j) not in partial]
        for bits in product((0,1),repeat=len(free)):
            mapping={**partial,**dict(zip(free,bits))}
            literal.append([[a[t] for t in 'qruv'],[[mapping[x,j] for j in range(2**a[x])]
                                                  for x in 'qruv'],reply('rrv',a,mapping,0)])
    assert sorted(literal)==sorted(comparison['matches']) and len(literal)==9
    print('06 case 52 counts/old',counted,old_choice,
          'compatible maps',dict(Counter((digits(a),v) for a,_,v in literal)))
    for condition, row in comparison['comparison'].items():
        occ,clash,ops=expected[condition]['final']
        assert occ==[[list('rrv'),row['bit'],'free']]
        assert row['used']==sorted(a for a,_ in ops)
        assert row['fixed_shared_law']==[list(a) for a in sorted(
            {tuple(a) for a,_,v in literal if v==row['bit']})]
        assert (row['used']==row['fixed_shared_law'])==(condition=='free')
        print('06 case 52',condition,row)


def earlier_records():
    prior=zip(stream(old/'19-plans.jsonl.gz'),stream(old/'19-return.jsonl.gz'),
              stream(base/'01-earlier.jsonl.gz'),stream(base/'06-old-availability.jsonl.gz'),strict=True)
    split=Counter()
    unique=Counter()
    relations=Counter()
    change=[]
    examples={}
    beyond=[]
    combined=0
    for i,(p,(x,y,d,result),new,(idx,expected)) in enumerate(prior):
        w=''.join(p['opening'])
        alphabet=tuple(dict.fromkeys(w))
        assert idx==i==new['i'] and w==new['w']
        words={''.join(s):v for s,v in p['earlier']}
        assert words[w[0]]==d and len(words)==len(p['earlier'])
        assert len(set(alphabet))==4
        actual = {'q':2,'r':2,'u':0,'v':0}
        law = tables(dict(q=x, r=y,u=[0],v=[1]))
        assert all(reply(s,actual,law,d)==v for s,v in words.items())
        marked=[s for s,v in words.items() if v!=d]
        ends=defaultdict(set)
        for word,v in words.items():
            ends[word[:-1]].add(v)
        changes=[prefix for prefix,values in ends.items() if len(values)>1]
        def label(a):
            return digits(a[t] for t in alphabet)
        all_shapes=forms(w,4)
        by_count=sorted(label(a) for a in all_shapes if all(
                         sum(a[t] for t in s)==len(s)-1 for s in marked))
        initial=sorted(label(a) for a in all_shapes if all(
                        parse(prefix+w[-1],a) for prefix in changes))
        assert initial==sorted(digits(r) for r,_ in p['initial'])
        models=[(a,t) for a in all_shapes for t in fit(words,a,d)]
        full=sorted(set(label(a) for a,t in models))
        assert full==sorted(digits(r) for r,_,_ in p['uses'])
        assert set(full)<=set(initial) and set(full)<=set(by_count)
        # Both truth values occur as leaves. One nondefault output with a
        # default child makes all marks exposable. Otherwise only nondefault
        # roots and the nondefault leaf can appear.
        use_default=any(b!=d and d in divmod(j,2) for vector in (x,y) for j,b in enumerate(vector))
        visible={t:v for t,v in actual.items() if use_default or
                 any(law[t,j]!=d for j in range(2**v))}
        assert new['result']['fixed']==visible
        later=sorted(label(a) for a in all_shapes if visible.items()<=a.items())
        assert sorted(label(a) for a in new['result']['forms'])==later
        assert sorted(digits(row) for row,_ in result['final'][2])==later
        assert set(later)<=set(full)
        if len(later)<len(full):
            change.append(i)
        if i==52:
            control52(models,by_count,initial)
        if i in (12,16,48,52):
            examples[i]=(x,y,d,w,later)
        if i==48:
            assert by_count==initial==['1110','2200'] and full==['2200']
            fragment={s:words[s] for s in ('uv','uuv','ruv','ruuv')}
            assert list(fragment.values())==[0,0,1,0]
            print('06 case 48 fragment',fragment)
        separate=dict(count=by_count,old=initial,fit=full,later=later)
        assert separate==expected
        split[tuple(len(c)==1 for c in separate.values())]+=1
        unique.update(k for k,v in separate.items() if len(v)==1)
        c,o,f=map(set,(by_count,initial,full))
        relations[c<o,o<c,c==o,f==c&o]+=1
        combined += len(c&o)==1
        if f < c & o:
            beyond.append(i)
    assert sum(split.values())==3072 and change==[52,3043]
    assert examples[12][:3]==examples[16][:3]
    assert examples[48][:3]==examples[52][:3]
    assert combined==3044 and beyond==[48,244,1507,3047]
    assert split=={tuple(r[t] for t in ['count','old','fit','later']):r['cases']
                   for r in load(base/'06-split.json')}
    print('06 opening comparisons',examples)
    print('06 count and early intersection unique',combined,'strictly reduced by exact fit',beyond)
    print('06 unique',dict(unique),'later reductions',change)
    print('06 count/old/fit/later uniqueness split',dict(sorted(split.items())))
    print('06 count<old, old<count, equal, full=intersection',dict(sorted(relations.items())))


if __name__=='__main__':
    print('Python',sys.version.split()[0])
    for path in ['plans/04-correction.txt','plans/05-used.txt','receiver.py','correction.py',
                 'outside.py','uses.py','earlier_contacts.py','earlier/What-Ada-can-build/SHA256SUMS']:
        print(path,sha256((root/path).read_bytes()).hexdigest())
    inventory=(earlier/'SHA256SUMS').read_bytes()
    assert sha256(inventory).hexdigest()=='24b80a2cd9c9ed4d5c57c8ec0064a120ac73c6e82b273f08bd28651d6139c021'
    for name in ('19-plans.jsonl.gz','19-return.jsonl.gz','19-conditions.json'):
        digest=sha256((old/name).read_bytes()).hexdigest()
        assert f'{digest}  records/{name}' in inventory.decode().splitlines()
        print('Prior inventory confirmed',name,digest)
    for pattern in ('01-earlier.jsonl.gz','03-cap.json','04-*','05-*','06-*'):
        for path in sorted(base.glob(pattern)):
            print(path.name,sha256(path.read_bytes()).hexdigest())
    cap()
    crossed()
    matched()
    earlier_records()
    print('D2 r1 checks passed')
