"""Check evidence by different calculations. No import of the experiment.
Uses the saved results explicitly. Nothing in here is supplied to a receiver.
"""
from pathlib import Path
from itertools import product,permutations,combinations,accumulate
from collections import Counter,defaultdict
from hashlib import sha256
from statistics import fmean
import json,gzip

ROOT=Path(__file__).resolve().parent
FILES=ROOT/'records'


def read(key):
    return json.loads((FILES/(key+'.json')).read_text())


def series(key):
    with gzip.open(FILES/(key+'.jsonl.gz'),'rt') as data:
        for line in data:
            yield json.loads(line)


def numeric(u,v):
    return (u>v)-(u<v)


def strength(x,hist):
    return ('below','equal','above')[1+numeric(x,fmean(hist))] if hist else 'first'


def last(x,hist):
    return ('fall','level','rise')[1+numeric(x,hist[-1])] if hist else 'first'


def pressure(physical,shape):
    # Find the earlier source at each microphone by looking back in time.
    levels=defaultdict(int)
    for t,(a,b) in physical:
        levels[t,0]+=a
        levels[t,1]+=b
    rows=[]
    for t in range(max(u[0] for u in physical)+11):
        here=[]
        for k in range(2):
            def earlier(h):
                return levels[t-h-5,k]+levels[t-h-7,1-k]
            y=earlier(0)
            if shape=='signed':
                y=2*y-earlier(1)-earlier(2)
            here.append(y)
        if any(here):rows.append([t,*here])
    return rows


def early():
    count=Counter()
    cases=read('clicks')
    rows=iter(series('openings'))
    tests=list(series('probes'))
    assert len(tests)==4096
    for shape in ('short','signed'):
        groups=defaultdict(lambda:defaultdict(set))
        for i,levels in enumerate(product(range(4),repeat=6)):
            row=next(rows)
            pair=[list(levels[j:j+2]) for j in (0,2,4)]
            assert row['shape']==shape and row['levels']==pair
            co=list(zip((18,20,22),pair))
            assert row['input']==pressure(co,shape)
            moment=[sum(((3*(t+u)+1) if shape=='signed' else t+u)*v
                        for t,event in co for v,u in zip(event,delay)) for delay in [(5,7),(7,5)]]
            assert moment==row['moments']
            past=[[],[]]
            prefix=[]
            for t,f in co:
                for k,x in enumerate(f):
                    if x:
                        prefix.append([t+5,k,x,last(x,past[k]),strength(x,past[k])])
                        past[k].append(x)
            assert row['before']==prefix
            assert row['latest']==[r[-1] if r else None for r in past]
            assert row['mean']==[[len(r),sum(r)] for r in past]
            target=tuple(last(2,v) for v in past)
            assert list(target)==row['next_if_both_2']
            for k,name in enumerate(('left_only','right_only')):
                groups[name][tuple((z[0],z[1+k]) for z in row['input'] if z[1+k])].add(target)
            for kind,material in [('both','input'),('two_totals','moments'),
                                  ('last_pair','latest'),('two_means','mean')]:
                groups[kind][repr(row[material])].add(target)
            probe=tests[i]
            assert probe['levels']==pair
            if shape=='short':
                for j,now in enumerate(product(range(4),repeat=2)):
                    expected=[[op(v,h) for v,h in zip(now,past) if v] for op in (last,strength)]
                    assert probe['changes'][j]==expected
                    count['different_histories_and_continuations_per_shape']+=1
            count['earlier_tables_both_shapes']+=1
        for key,g in groups.items():
            summary=cases[shape]['summary']['record_classes'][key]
            assert len(g)==summary['classes']
            assert sum(len(v)>1 for v in g.values())==summary['ambiguous']
        for ref,earlier,shown in [('A',[[3,2],[1,2]],['rise','level']),
                                  ('B',[[2,3],[2,1]],['level','rise'])]:
            z=cases[shape]['named'][ref]
            assert z['input']==pressure([(20,earlier[0]),(22,earlier[1]),(30,[2,2])],shape)
            assert z['reports'][-2:]==[[35,j,2,s,'equal'] for j,s in enumerate(shown)]
            assert z['totals_before'][2]==([214]*2 if shape=='short' else [650]*2)
        for item in cases[shape]['coincidence']:
            assert pressure(item['physical'],shape)==item['heard']['input']
        assert len({repr(c['heard']['input']) for c in cases[shape]['coincidence']})==1
    assert next(rows,None) is None
    return count


def triple():
    rows=0
    for name,levels,places,items in series('interval_levels'):
        a,b,c,d,e,f=levels
        assert places==[last(e,[d]),last(f,[c])]
        u,v=((a,c),(b,d)) if name=='H' else ((b,d),(a,c))
        assert items==[[[last(x,[y]),(x-y)*(y-z)<0]]
                       for (z,y),x in ((u,e),(v,f))]
        rows+=1
    assert rows==1458
    return rows


def facts(route):
    return (route[-1][0]-route[-2][0],len(route),sum(x for t,j,x in route),
            sum(2**k for k in set(j for t,j,x in route)))


def all_pasts(signal,drift=1):
    # Keep whole trajectories of source EVENTS, including all earlier sites.
    # Compare by enumerating permitted paths. A supported path starts with
    # a pair if and only if the pair does not continue a longer path.
    listing={}
    observations=[]
    for t,levels in signal:
        for j,x in enumerate(levels):
            if not x:continue
            now=t,j,x
            paths=set()
            messages=[]
            for old,past in listing.items():
                gap=t-old[0]
                if not 1<=gap<=14:continue
                matches=[p for p in past if abs(old[0]-p[-2][0]-gap)<=drift]
                if not matches:
                    paths.add((old,now))
                    continue
                emitted=set()
                for p in matches:
                    paths.add(p+(now,))
                    info=facts(p)
                    if info in emitted:continue
                    emitted.add(info)
                    seen='again' if j in [u[1] for u in p] else 'new'
                    messages.append([gap,len(p),strength(x,[u[2] for u in p]),seen])
            listing[now]=paths
            observations.append([t+5,j,x,sorted(messages)])
    return observations,listing


def paths_ending(listing,at):
    return sorted([list(e[0] for e in p) for now,paths in listing.items()
                   if now[0]==at for p in paths])


def study_paths():
    x=read('lasting')
    m=read('assignment')
    evidence={}
    for shape in ('short','signed'):
        for name,d in x[shape]['core'].items():
            assert pressure(d['source'],shape)==d['pressure']
            predicted,paths=all_pasts(d['source'])
            assert predicted==d['normal']['before']+d['normal']['after']
            evidence[name]={str(t):paths_ending(paths,t) for t in (62,65)}
        for key in ('first','second'):
            q=m[shape]['meeting'][key]
            assert pressure(q['source'],shape)==q['pressure']
            predicted,paths=all_pasts(q['source'])
            assert predicted==[[t,*e] for t,full,*_ in q['outputs'] for e in full]
            assert paths_ending(paths,81)==[[5,14,24,33,43,53,63,72,81],
                                          [8,17,27,36,46,55,63,72,81]]
            evidence['joined']=paths_ending(paths,81)
            assert sorted(map(list,{facts(p) for now,allp in paths.items() if now[0]==72
                                     for p in allp}))==q['before'][1][8][0][2]
    q=read('challenge')['perturbations']
    d=x['short']['core']['both']['source']
    counted=0
    for k in ('insertions','shifts'):
        for event in q[k]:
            for (one,two),report in zip(q['initial'],event['full'],strict=True):
                table={t:tuple(v) for t,v in d}
                for t,edit in [[5,one],[8,two]]+event['changes']:
                    if edit is None:
                        table.pop(t)
                    else:
                        j,z=edit
                        table[t]=(0,z) if j else (z,0)
                predicted,_=all_pasts(sorted(table.items()))
                assert report==[r[-1] for r in predicted[-2:]]
                counted+=1
    variants=0
    for sample in series('assignment_variations'):
        early=[(t,(0,x) if j else (x,0)) for t,(j,x) in zip((5,8),sample['early'])]
        original=m['short']['meeting']['first']['source']
        seq=early+original[2:-1]+[(81,sample['last'])]
        predicted,_=all_pasts(seq)
        assert [p for p in predicted if p[0]==86]==[
            [t,*r] for t,full,*_ in sample['observed'] for r in full]
        variants+=1
    return dict(paths=evidence,disruptions=counted,association_variants=variants)


def project(travel,levels):
    frames=[]
    for p,amp in zip(travel,levels,strict=True):
        levels_at=dict(zip(sorted(p),amp))
        a,b,c,d,e,f=[levels_at.get(i,0) for i in range(6)]
        frames.append([[a+b,c+d,e+f],[a+f,b+c,d+e]])
    return frames


def physical(travel,amp,extra=False):
    res=[]
    for k in range(2):
        prev=[p[k] for p in travel[:-1]]
        u=travel[-1][k]
        vals=[a[int(p[k]>p[1-k])] for p,a in zip(travel,amp,strict=True)]
        need=[u,len(prev),strength(vals[-1],vals[:-1]),'again' if u in prev else 'new']
        if extra:
            need+=[(u+3)%6 in prev,vals[-1] in vals[:-1]]
        res.append(need)
    return sorted(res)


def space():
    # Independent enumeration by neighbours of ordered states.
    sites=list(permutations(range(6),2))
    edges={p:[w for w in sites if all(abs(a-b) not in (2,3,4) for a,b in zip(w,p))]
           for p in sites}
    routes={(p,q,r,s) for p in combinations(range(6),2)
            for q in edges[p] for r in edges[q] for s in edges[r]}
    unused=set(routes)
    seen=set()
    endgroups=[]
    actual=Counter()
    for item in series('motion'):
        views=item['views']
        key=repr(views)
        assert key not in seen
        seen.add(key)
        allrows=set()
        for p in item['possible']:
            route=tuple(map(tuple,p))
            unused.remove(route)
            levels=((1,3),(2,2),(2,2),(2,2))
            assert project(route,levels)==views
            allrows.add(repr(physical(route,levels)))
            if route[0]==(0,3) and sorted(route[-1])==[0,3]:
                endgroups.append((route,views))
        assert allrows==set(map(repr,item['observations']))
        actual['different_reports']+=len(allrows)>1
    assert not unused
    actual.update(routes=len(routes),observed_histories=len(seen),endpoint_paths=len(endgroups))
    assert len(endgroups)==53
    direct=((0,3),(1,4),(2,5),(3,0))
    full=project(direct,((1,3),(2,2),(2,2),(2,2)))
    for selector in ((0,),(1,),(0,1)):
        group=[p for p,v in endgroups if all(x[j]==y[j] for x,y in zip(v,full) for j in selector)]
        if len(selector)==1:
            assert len(group)==2 and {p[-1] for p in group}=={(0,3),(3,0)}
        else: assert group==[direct]
    for levels,by_case in series('motion_levels'):
        samples=[[( (0,3), )*4],[direct],[
            ((0,3),(1,2),(1,2),(0,3)),((0,3),(1,2),(2,1),(3,0))]]
        for possible,answers in zip(samples,by_case,strict=True):
            assert {repr(physical(p,levels)) for p in possible}==set(map(repr,answers))
        actual['level_histories']+=1
    for sample in series('late_views'):
        path={'stay':[(0,3)]*6,'turn':list(direct)+[(3,0)]*2,
              'back':[(0,3),(1,4)]+[(0,3)]*4}[sample['prefix']]
        assert tuple(sample['last']) in edges[path[-1]]
        path=path+[tuple(sample['last'])]
        assert [physical(path,[(2,2)]*6+[sample['levels']],True)]==sample['extra']
        actual['additional']+=1
    z=read('access')['missing']
    assert z['first']['prior']==z['second']['prior']
    for k,earlier in zip(('first','second'),z['earlier']):
        levels=[([a,2] if u<v else [2,a])
                for a,(u,v) in zip(earlier+[2],z['route'],strict=True)]
        assert z[k]['views']==project(z['route'],levels)
        assert z[k]['additional']==[physical(z['route'],levels,True)]
    return actual


def main():
    if not __debug__:raise SystemExit('Keep assertions enabled.')
    z=next((ROOT/'plans').glob('10-*.txt'))
    out=dict(plan=sha256(z.read_bytes()).hexdigest(),early=early(),interval=triple(),
             continuation=study_paths(),circle=space())
    print(json.dumps(out,sort_keys=True,indent=1))


if __name__=='__main__':
    main()
