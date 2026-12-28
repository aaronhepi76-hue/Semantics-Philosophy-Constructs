"""Independent checks. No import of an experimental component.
Use python3 -ISB check.py after extracting the folder.
"""
from collections import Counter,defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
from hashlib import sha256
import gzip,json,sys

if sys.version_info<(3,11) or not __debug__:
    raise SystemExit('Use Python 3.11 or later with assertions enabled.')
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'records'


def read(stem):
    return json.loads((DATA/(stem+'.json')).read_bytes())


def lines(stem):
    with gzip.open(DATA/(stem+'.jsonl.gz')) as stream:
        for line in stream:yield json.loads(line)


def strength():
    rows=list(lines('one'))
    assert len(rows)==729 and len({tuple(z[0]) for z in rows})==729
    possible=defaultdict(set)
    for seq,report,present,counts,_ in rows:
        assert present==sorted(set(seq))
        assert counts==[seq.count(i) for i in (1,2,3)]
        assert report==[2,6,'above' if sum(seq)<12 else 'below' if sum(seq)>12 else 'equal','again']
        for k,key in enumerate([[],present,counts,seq,[]]):
            possible[k,tuple(report),tuple(key)].add(sum(seq)-seq.count(2))
    for seq,report,present,counts,res in rows:
        for k,key in enumerate([[],present,counts,seq,[]]):
            assert res[k]==sorted(possible[k,tuple(report),tuple(key)])
    seen=set()
    bad_time=bad_move=0
    for road,levels,n,r,m,c in lines('two'):
        path=list(map(int,road))
        xs=list(map(int,levels))
        assert path[0]==0 and len(path)==len(xs)==6
        assert all((i-j)%6 in (0,1,5) for i,j in zip(path[1:],path))
        assert set(xs)<={1,2,3}
        seen.add((road,levels))
        fresh=[path[i] not in path[:i] for i in range(1,6)]
        moved=[path[i]!=path[i-1] for i in range(1,6)]
        def value(bits):
            return xs[0]+sum(1 if flag and x==2 else x for flag,x in zip(bits,xs[1:]))
        assert n==value(fresh) and r==value([not z for z in fresh])
        assert m==value(moved) and c==value([1,1,1,0,0])
        bad_time+=c!=n
        bad_move+=m!=n
    assert len(seen)==3**11
    assert (bad_time,bad_move)==(83427,62028)
    v=read('two')['strong']
    assert v[0]['levels']==v[1]['levels']
    assert [z['out']['scales'][2] for z in v]==[13,11]
    print('Verified 729 histories and 177,147 combinations of movement and strength.')


def coverage():
    data=read('paths')
    past=[tuple(map(set,r)) for r in data['representatives']]
    assert len(past)==56
    assert len(data['histories'])==1829
    for routes,ref in data['histories']:
        assert tuple(map(set,routes))==past[ref]
    post=data['continuations']
    seen=set()
    tally=Counter()
    for i,j,display,free in lines('three'):
        seen.add((i,j))
        a,b=past[i]
        future=post[j]
        both=set(future[0]) & set(future[1])
        old=a & b
        neither=set(range(6))-(a|b)
        assert display==''.join('r' if s in old & both else
                               's' if s in neither & both else '.' for s in range(6))
        visits=[Counter(f) for f in future]
        # Given only the "new" pulses, this rival counts each light
        # on its first visit to a previously unvisited place.
        new=[sum(u in v and u not in z for z,v in zip((a,b),visits))
             for u in range(6)]
        if len(both)==6:
            label='full'
            assert all(2-new[q]==int(q in a)+int(q in b) for q in range(6))
        else:
            wrong=any(2-new[q]!=int(q in a)+int(q in b) for q in range(6))
            label='incomplete_wrong' if wrong else 'incomplete_agrees'
        tally[label]+=1
    assert len(seen)==len(post)*len(past)==143416
    assert dict(tally)==read('rival')['groups']
    print('Compared the late output with earlier physical visits in 143,416 continuations.')


def links():
    data=read('four-paths')
    old=read('paths')['representatives']
    seen=set()
    totals=Counter()
    for i,j,names,encoding,words,survivors,mode in lines('four'):
        seen.add((i,j,names,encoding))
        raw='rs' if encoding==0 else 'sr'
        steps=data['continuations'][j]
        expected=[]
        for t in range(len(steps[0])):
            by_place={}
            for path,early in zip(steps,old[i]):
                q=path[t]
                local=names[int(q in path[:t])]
                value=raw[int(q not in (early+path[:t]))]
                by_place[q]=local+value
            expected.append(''.join(by_place[q] for q in sorted(by_place)))
        assert words==expected
        events=[z[k:k+2] for z in words for k in (0,2)]
        choices=sorted(x+y for x in 'ab' for y in 'rs'
                       if all(a!=x or b==y for a,b in events))
        assert choices==survivors and names[1]+raw[0] in choices
        shortcut=any(x==names[1] for x,y in events)
        assert mode==('both' if len(choices)==1 else 'rival_only' if shortcut else 'neither')
        totals[mode]+=1
    assert dict(totals)==data['groups'] and len(seen)==74368
    v=read('four')
    assert v['test']['old']['input']==v['test']['unvisited']['input']
    for k,prep in v['preparation'].items():
        key=prep['released']
        for case,item in v['test'].items():
            row='?'*6
            if key:
                counts=Counter(tuple(t) for frame in item['input'] for t in frame)
                row=''.join(key[0] if counts[j,key[1]]==2 else '.' for j in range(6))
            assert row==v['runs'][k][case]['result']
    print('Checked 74,368 preparations from the paths, every surviving pair and fresh routing.')


def maps():
    plans=read('possibilities')
    groups=defaultdict(set)
    narrowed=defaultdict(set)
    contacts=set()
    for row in lines('five'):
        x,y=row['key']
        q,r=row['first']
        u,v=row['future']
        contacts.add((x,y,q,r,u,v))
        raw='rs' if y=='r' else 'sr'
        local='ab' if x=='b' else 'ba'
        a=(u in (q,1))
        b=(v in (r,4))
        want=(raw[int(not a)],raw[int(not b)])
        assert tuple(row['ordinary'])==tuple(row['independent'])==tuple(row['restored'])==want
        assert row['recent']==[local[int(u==1)],local[int(v==4)]]
        assert row['wired']==[y if u!=1 else want[0],want[1]]
        groups[x,y,u,v].add(want)
        if r-q==3:narrowed[x,y,u,v].add(want)
    assert len(contacts)==324
    for plan in plans:
        x,y=plan['link']
        for (u,v),local,options in plan['prepared']:
            assert set(map(tuple,options))==groups[x,y,u,v]
            assert all({p[j] for p in groups[x,y,u,v]}==
                       {p[j] for p in narrowed[x,y,u,v]} for j in range(2))
        assert sum(len(groups[x,y,u,v]) for u,v in product(range(3),range(3,6)))==25
        assert sum(len(narrowed[x,y,u,v]) for u,v in product(range(3),range(3,6)))==19
    print('Rebuilt the 25 versus 19 possibilities and the intervention on the rival mechanisms.')


def decode():
    # No recurrence formula from the original device. Enumerate every
    # brightness field, including fields with more than two lights.
    all_views=defaultdict(list)
    for x in product(range(4),repeat=6):
        key=tuple(tuple(x[i]+x[(i+1)%6] for i in k) for k in ((0,2,4),(5,1,3)))
        all_views[key].append(tuple(i for i,b in enumerate(x) if b))
    def readview(view,count=2):
        (p,)=all_views[tuple(map(tuple,view))]
        assert len(p)==count
        return p
    return readview


def paths_at(positions,limit=1):
    ways=[(positions[0],)]
    for sites in positions[1:]:
        steps=[]
        for p in ways:
            for q in permutations(sites):
                if all((j-i)%6 in set(d%6 for d in range(-limit,limit+1)) for i,j in zip(p[-1],q)):
                    steps.append(p+(q,))
        ways=steps
    return ways


def marks(history,cut):
    return tuple(int(all(p[k] in [past[k] for past in history[:t]]
                         for k in (0,1))) for t,p in enumerate(history) if t>=cut)


def masks(paths):
    groups=set()
    for h in paths:
        ordered=sorted((p[-1],sum(2**v for v in set(p))) for p in zip(*h))
        groups.add(tuple(z[1] for z in ordered))
    return groups


def probe():
    loc=decode()
    book=read('matched')
    products=[]
    for case in book['cases']:
        prior=[loc(x[0]) for x in case['earlier']]
        extra=[loc(x['views']) for x in case['joined']['trace']]
        assert extra==[(0,1),(0,5)]
        totals=paths_at(prior+extra)
        assert len(totals)==2
        observed=set()
        for path in totals:
            i=path[7].index(2)
            t=tuple(p[i] for p in path)
            assert t[8:]==(1,0)
            a,b=int(1 in t[:8]),int(0 in t[:8])
            assert marks(path,8)==(a,b)
            observed.add((a,b))
        assert observed==set(map(tuple,case['joined']['pairs']))
        assert len(observed)==2
        assert all((a==b)==(case['joined']['use']==['same']) for a,b in observed)
        widened=paths_at(prior+extra,2)
        assert len(widened)==case['wider']['paths']
        assert sum(marks(z,8) not in observed for z in widened)==case['wider']['contrary']
        g=masks(paths_at(prior))
        products.append({(i,j):{(bool(u & (1<<i)),bool(v & (1<<j))) for u,v in g}
                         for i,j in permutations(range(6),2)})
    assert products[0]==products[1]
    assert [v['joined']['use'] for v in book['cases']]==[['different'],['same']]
    assert len(book['distinguish'])==10 and len(book['separate'])==2
    for i in (0,1):
        j=1-i
        first=book['cases'][i]['joined']['trace']
        second=book['cases'][j]['joined']['trace']
        for a,b in zip(first,second):
            assert a['report']==b['report'] and a['state']==b['state']
            assert sorted(a['flags'])==sorted(b['flags'])
        assert first==book['cases'][j]['crossed']['trace']
    print('Decoded the sums without the receiver. Both paths per case give the stated relation.')


def single_exceptions():
    # Selected from the widened runs afterwards. Hold even the last
    # assignments and the companion's complete coverage fixed.
    loc=decode()
    witness=[('0043212210','4554321005'),('4543221210','1054332005')]
    for case,(track,other) in zip(read('matched')['cases'],witness,strict=True):
        displays=[loc(x[0]) for x in case['earlier']]
        displays.extend(loc(x['views']) for x in case['joined']['trace'])
        step=tuple(zip(map(int,track),map(int,other)))
        assert [tuple(sorted(p)) for p in step]==displays
        assert track[-3:]=='210' and other[-3:]=='005'
        assert set(other[:8])==set('012345')
        jumps=[(i,min((a-b)%6,(b-a)%6)) for road in zip(*step)
               for i,(a,b) in enumerate(zip(road,road[1:]),1)
               if (a-b)%6 not in (0,1,5)]
        assert len(jumps)==1 and jumps[0][0]<8 and jumps[0][1]==2
        assert list(marks(step,8)) not in case['joined']['pairs']
    print('Each contrary path in the note needs only one earlier move of two places.')


def binary_uses():
    pairs=tuple(product((0,1),repeat=2))
    families=[tuple(p for p,b in zip(pairs,mask) if b)
              for mask in product((0,1),repeat=4) if any(mask)]
    projections=Counter(tuple(frozenset(x) for x in zip(*family)) for family in families)
    assert len(families)==15 and len(projections)==9
    assert projections[frozenset((0,1)),frozenset((0,1))]==7
    runs=read('matched')
    for code in product((0,1),repeat=4):
        table=dict(zip(pairs,code))
        label=''.join(map(str,code))
        possibilities=[{table[tuple(p)] for p in case['joined']['pairs']}
                       for case in runs['cases']]
        for case,values in zip(runs['cases'],possibilities):
            assert sorted(values)==case['binary'][label]
        a,b=possibilities
        assert (a!=b)==(label in runs['distinguish'])
        assert a.isdisjoint(b)==(label in runs['separate'])
    assert set(runs['separate'])=={'0110','1001'}
    print('Checked all 15 nonempty pair sets and all 16 yes or no uses of a pair.')


def joint_closure():
    # Keep pairs of sets of past contacts, even though the other search
    # saves only separate lists at the two positions. Follow movements of
    # each actual row, then collect all witnesses for each new display.
    book=read('scope')[0]
    for b in (1,2,3):
        bit={i:1 if i==0 else 2 if i==b else 0 for i in range(6)}
        frontier={(i,j,frozenset([(bit[i],bit[j])])) for i,j in combinations(range(6),2)}
        allrows=set(frontier)
        edges={}
        for i,j in combinations(range(6),2):
            e=defaultdict(set)
            for a,z in product((-1,0,1),repeat=2):
                u,v=(i+a)%6,(j+z)%6
                if u!=v:e[min(u,v),max(u,v)].add(int(u>v))
            edges[i,j]=e
        while frontier:
            more=set()
            for i,j,k in frontier:
                for (u,v),orders in edges[i,j].items():
                    family=frozenset((h[x]|bit[u],h[1-x]|bit[v]) for h in k for x in orders)
                    new=u,v,family
                    if new not in allrows:more.add(new)
            allrows.update(more)
            frontier=more
        plain={(i,j,frozenset(x for x,y in families),frozenset(y for x,y in families))
               for i,j,families in allrows}
        observed={(q,tuple(sorted(t))) for i,j,a,c in plain for q,t in ((i,a),(j,c))}
        assert all(k!=(0,1,2) for q,k in observed)
        if b==1:
            assert book['complete'] and len(plain)==609==book['examined']
            assert observed=={(q,tuple(k)) for q,k in book['seen']}
        print('For places 0 and %d, exhausted %d joint records and %d separate records.'%
              (b,len(allrows),len(plain)))


def later_checks():
    loc=decode()
    book=read('counting')
    groups=set()
    logs=set()
    for row in book['examples']:
        places=[loc(p[0]) for p in row['earlier']]+[loc(x['views']) for x in row['joined']['trace']]
        assert places==list(map(tuple,row['past']+book['road']))
        assert len(places)==11
        full=paths_at(places)
        assert sorted(full)==sorted(tuple(map(tuple,z['places'])) for z in row['whole'])
        pairs=frozenset(marks(path,9) for path in full)
        assert pairs==frozenset(map(tuple,row['joined']['pairs']))
        for path in full:
            slot=path[8].index(2)
            visited=[q[slot] for q in path]
            assert visited[-3:]==[2,1,0]
            assert {2,3,4,5}<=set(visited[:9])
            assert {p[1-slot] for p in path[:9]}==set(range(6))
        assert all(set(q)=={0,1} for q in zip(*pairs))
        groups.add(pairs)
        logs.add(json.dumps([row['earlier'][-1][1]]+[[x['report'],x['state']] for x in row['joined']['trace']]))
    assert len(logs)==1 and len(groups)==6
    assert {frozenset(v) for v in combinations(list(product((0,1),repeat=2)),3)}-groups=={frozenset([(0,0),(1,0),(0,1)])}
    assert all(((1,1) in s)==any(x==y for x,y in s) for s in groups)
    print('All six different pair sets have the same ordinary reports and the same two later memories.')
    def each(places,whole,pairs,strict):
        # Vary the assignments going backwards from the final three places.
        branches=[(places[-1],)]
        for q in places[-2::-1]:
            branches=[(prev,)+route for route in branches for prev in permutations(q)
                      if all((x-y)%6 in (0,1,5) for x,y in zip(prev,route[0]))]
        normalized=set()
        possible=set()
        actual=set()
        for branch in branches:
            reorder=sorted(range(3),key=lambda k:branch[0][k])
            normalized.add(tuple(tuple(q[k] for k in reorder) for q in branch))
            track=list(zip(*branch))
            focus=branch[-3].index(2)
            assert track[focus][-2:]==(1,0)
            seen=tuple(tuple(int(path[t] in path[:t]) for t in (-2,-1)) for path in track)
            possible.add(seen[focus])
            actual.add(tuple(int(all(row)) for row in zip(*seen)))
            if strict:assert all(x==(1,1) for j,x in enumerate(seen) if j!=focus)
        assert normalized=={tuple(map(tuple,b['path'])) for b in whole}
        assert actual==set(map(tuple,pairs))
        if strict:assert actual==possible
        return possible
    example=read('scope')[1]
    for variant in ('first','strong'):
        row=example[variant]
        places=[loc(t[0],3) for t in row['earlier']+row['trace']]
        assert places==list(map(tuple,row['past']+row['road']))
        assert each(places,row['whole'],row['pairs'],variant=='strong')=={(0,0),(0,1),(1,0)}
    for record in read('partner')['trials']:
        a,b=record['cases']
        for c in (a,b):
            places=[loc(p[0],3) for p in c['prior']]+[loc(e['view'],3) for e in c['extra']]
            assert places==list(map(tuple,c['past']+read('partner')['road']))
            results=each(places,c['whole'],c['pairs'],True)
            assert len(results)==3
            assert {(x==y) for x,y in results}=={True,False}
            assert ((1,1) in results)==c['two_repeats']==c['extra'][1]['continuous']
        assert a['two_repeats']!=b['two_repeats']
        assert a['prior'][-1][1]==b['prior'][-1][1]
        assert len(a['prior'][-1][2][1])==len(b['prior'][-1][2][1])
        assert [x['report'] for x in a['extra']]==[x['report'] for x in b['extra']]
        assert a['extra'][0]['state']!=b['extra'][0]['state']
    print('Traced three lights backwards through every displayed example, including every companion.')


def census():
    count=0
    lost=0
    for past,states,before,was,loose in lines('last-pasts'):
        positions=[tuple(z) for z in past]
        history=paths_at(positions)
        assert set(map(tuple,states))==masks(history)
        grown=paths_at(positions+[(0,4),(1,4),(2,4)])
        outcomes=[marks(h,7) for h in grown]
        assert bool(was)==any(all(r) for r in outcomes)
        assert bool(loose)==all(any(r) for r in zip(*outcomes))
        count+=1
        lost+=was!=loose
    assert (count,lost)==(2640,58)
    print('Checked all 2,640 selected states and last reports by enumerating paths.')


def checksums():
    f=ROOT/'SHA256SUMS'
    if f.exists():
        for line in f.read_text().splitlines():
            digest,file=line.split('  ',1)
            assert sha256((ROOT/file).read_bytes()).hexdigest()==digest,file
    print('Independent record checks complete.')


if __name__=='__main__':
    probe()
    single_exceptions()
    binary_uses()
    joint_closure()
    later_checks()
    census()
    strength()
    coverage()
    links()
    maps()
    checksums()
