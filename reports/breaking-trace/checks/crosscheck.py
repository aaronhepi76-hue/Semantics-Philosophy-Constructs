"""Independent finite checks of the arguments about Trace. No implementation is imported."""
from pathlib import Path
from itertools import product, permutations, combinations
import json

here=Path(__file__).resolve().parent
seen=json.loads((here/'results.json').read_bytes())


def divisions(places):
    """Set partitions by inserting one new place. One ordering per partition."""
    if not places:
        yield ()
        return
    head=places[0]
    for p in divisions(places[1:]):
        yield ((head,),)+p
        for i,row in enumerate(p):
            yield p[:i]+((head,)+row,)+p[i+1:]


def case_eight():
    rows=[s.split('|') for s in (here/'eight.txt').read_text().splitlines()[1:]]
    names=sorted({r[1] for r in rows})
    result=[]
    counts=[]
    def groups(xs):
        return sorted(' '.join(sorted(row)) for row in xs if row)
    for drop,observed in enumerate(seen['eight']):
        table=rows[drop:]
        def works(block):
            # A single late field must determine the answer on the entire group.
            part=[r for r in table if r[1] in block]
            return any(all(a[k]!=b[k] or a[-1]==b[-1] for a,b in combinations(part,2))
                       for k in [2,3,4])
        cost=[]
        for mask in range(64):
            subset=[name for j,name in enumerate(names) if (1<<j)&mask]
            valid=[p for p in divisions(subset) if all(works(b) for b in p)]
            cost.append(min(map(len,valid)))
        assert cost==observed['counts']
        counts.append(cost)
        optimum=sorted(groups(p) for p in valid if len(p)==cost[63])
        assert len(optimum)==4
        assert sum(works(p) for p in combinations(names,2))==15
        assert groups([p.split() for p in observed['end']]) in optimum
        slots=[set(row.split()) for row in observed['start']]
        assert all(works(b) for b in slots)
        blocked=all(not works(slots[j]|{x}) for i,s in enumerate(slots)
                    for x in s for j in range(3) if i!=j)
        assert blocked==(drop==0)
        assert observed['capacity']==(4 if blocked else 3)
        # The three original messages already need three slots.
        # A legal first move with three slots is impossible on the full table.
        # Verify the exhibited routes after providing the indicated capacity.
        slots+=[set() for _ in range(observed['capacity']-3)]
        steps=[groups(slots)]
        for x,i,j in observed['moves']:
            slots[i-1].remove(x)
            slots[j-1].add(x)
            assert all(works(b) for b in slots)
            steps.append(groups(slots))
        assert steps[-1]==observed['end']
        result.append(dict(removed=drop,optimal=optimum,steps=steps))
    assert result[0]['optimal']==result[1]['optimal']
    diffs=[i for i in range(64) if counts[0][i]!=counts[1][i]]
    assert diffs==[13] and [cost[13] for cost in counts]==[2,1]
    assert observed['start']==seen['eight'][0]['start'] and observed['restored']
    return result


def small_repair():
    records=[('A','left',0),('B','right',1),('C','right',0),('C','centre',1),
             ('D','left',1),('D','centre',0)]
    good={}
    for record in seen['repair']:
        omit=record['omit']
        rows=[r for i,r in enumerate(records,1) if str(i) not in omit]
        def allowed(group):
            return all(a[1]!=b[1] or a[2]==b[2] for a,b in combinations(rows,2)
                       if a[0] in group and b[0] in group)
        failures=[' '.join(g) for g in combinations('ABCD',2) if not allowed(g)]
        assert failures==record['minimalFailures']
        labels=sorted(''.join(g) for k in range(5) for g in combinations('ABCD',k) if allowed(g))
        good[omit or 'full']=labels
        assert record['minimum']==min(len(p) for p in divisions('ABCD') if all(map(allowed,p)))
    assert set(good['46'])-set(good['full'])=={'CD'}
    assert good['46']==good['4']==good['6']
    return good


def one_reader():
    words=sorted(set(''.join(p) for p in permutations('PPQQ')))
    wanted=lambda w: int(w[0]==w[1])
    def draw(rule,w):
        s=0
        for mark in w:
            s=rule[mark][s]
        return s
    for w in words:
        assert draw({'P':[1,0,0],'Q':[2,0,1]},w)==wanted(w)
    # Even distinct operations at A and B, C and D cannot do it on two
    # states. By renaming, state 0 is the initial one. No output convention
    # can make the answers correct if opposite cases coincide.
    named=list(permutations('ABCD'))
    def common(w):return int(set(w[:2]) in ({'A','B'},{'C','D'}))
    count=0
    for ops in product(list(product([0,1],repeat=2)),repeat=4):
        rule=dict(zip('ABCD',ops))
        outputs=[{draw(rule,w) for w in named if common(w)==goal} for goal in (0,1)]
        assert outputs[0] & outputs[1]
        count+=1
    for t,row in enumerate(seen['cuts']):
        one=all(w[t:]!=v[t:] or wanted(w)==wanted(v) for w,v in combinations(words,2))
        assert row['minimum']==(1 if one else 2)
        assert all(any(w[:t] in g.split() or (not t and g=='empty') for g in row['example']) for w in words)
    assert seen['staged']['first']==1 and seen['staged']['second']==2
    same=lambda groups: any('PPQ' in g and 'PQQ' in g for g in groups)
    assert not same(seen['staged']['independent']) and same(seen['staged']['sequential'])
    return count


def both_uses():
    """All maps on six later conditions, identifying only output renamings.
    Enumerate labelled assignments, unlike the reader's partition search."""
    names=['A1','A2','B1','B2','C1','C2']
    raw=[(2,),(0,2),(0,),(1,),(0,),(0,)]
    rows=[(j,x,signal) for j,X in enumerate(raw) for x in X for signal in range(2)]
    original=(0,0,1,1,2,2)
    def word(blocks):
        code={}
        labels={}
        for i in range(6):
            part=next(t for t in blocks if i in t)
            code[i]=labels.setdefault(part,str(len(labels)))
        return ''.join(code.values())
    def legal(code):
        # Each pair of rows requiring different answers forbids the fields
        # on which the two agree. A group needs at least one surviving field
        # per use, selected before that field's value is known.
        forbidden=[set(),set()]
        def line(i,x,z):
            return (names[i][0],names[i][1],code[2*x+z]),(i,int(x>0 and not z))
        for a,b in combinations(rows,2):
            ca,ra=line(*a)
            cb,rb=line(*b)
            edge=(1<<a[0])|(1<<b[0])
            for u in [0,1]:
                if ra[u]!=rb[u]:
                    forbidden[u].update((edge,f) for f in range(3) if ca[f]==cb[f])
        return [all(len({f for e,f in lost if e&g==e})<3 for lost in forbidden)
                for g in range(64)]
    def classify(code):
        good=legal(code)
        def fits(assign,k):
            sets=[0]*k
            for i,label in enumerate(assign):
                sets[label]|=1<<i
            return all(good[s] for s in sets)
        if not all(good[1<<i] for i in range(6)):
            return 'no'
        goal=next(k for k in range(1,7) if any(fits(a,k) for a in product(range(k),repeat=6)))
        if not fits(original,3):
            return 'no-start-'+str(goal)
        for k in range(3,7):
            reached={original}
            pending=[original]
            while pending:
                a=pending.pop()
                if len(set(a))==goal:
                    return str(k)+'-'+str(goal)
                for i in range(6):
                    for t in range(k):
                        dest=a[:i]+(t,)+a[i+1:]
                        if dest not in reached and fits(dest,k):
                            pending.append(dest)
                            reached.add(dest)
        raise AssertionError(code)
    result={word(d):classify(word(d)) for d in divisions(range(6))}
    assert len(result)==203 and result==seen['bySignal']
    assert sorted(w for w,v in result.items() if v=='3-2')==['001234','012345']
    counts={}
    for n in range(1,7):
        vals=[v for w,v in result.items() if len(set(w))==n]
        counts[n]={v:vals.count(v) for v in sorted(set(vals))}
    return counts


def interference():
    """Use set intersections of all possible replies. No solver or chosen example."""
    names=('A1','A2','B1','B2','C1','C2')
    x={'A1':{2},'A2':{0,2},'B1':{0},'B2':{1},'C1':{0},'C2':{0}}
    def ok(group,condition):
        if condition=='two':
            return len({(s[0],s[1]) for s in group})==len(group)
        if any(len({s[i] for s in group})==len(group) for i in range(2)):
            return True
        if condition!='protected':
            # W is unavailable, or the common reply zero is always possible.
            return False
        return all(x[a].isdisjoint(x[b]) for a,b in combinations(group,2))
    comparisons=[]
    for row in seen['contact']:
        c=row['condition']
        data=json.loads((here.parent/'questions'/('contact-'+c+'.json')).read_bytes())
        records=[s.split('\t') for s in data['source'].splitlines()[1:]]
        assert len(records)==row['rows']==14
        for phase in ('a','b'):
            wanted=sorted((s,i) for s in names for i in x[s])
            if phase=='b' and c!='protected':
                wanted=[(s,0) for s,i in wanted]
            actual=[]
            for label,s,p,r,w,old,a in records:
                assert p==s[1] and r==old==s[0] and a=='abcdef'[names.index(s)]
                if label[-1]==phase:
                    actual.append((s,int(w)))
            assert sorted(actual)==wanted
        carry=data['question']['carry']
        assert carry['budget']==(2 if c=='two' else 1)
        assert carry['after']==(['f2','f3'] if c=='unused' else ['f2','f3','f4'])
        assert not data['question']['skip']
        for mask in range(64):
            g=[s for j,s in enumerate(names) if mask&(1<<j)]
            # For a nonempty group at most two messages always suffice by the digit.
            assert row['counts'][mask]==(0 if not g else 1 if ok(g,c) else 2)
        if c=='two':
            assert (row['minimum'],row['capacity'])==(1,3)
        else:
            twin=seen['eight'][int(c=='protected')]
            for k in ('counts','capacity','minimum','start','end','moves'):
                assert row[k]==twin[k]
        comparisons.append([c,len(records),row['counts'].count(1),row['capacity'],row['minimum']])
    assert seen['selections']==[''.join(s) for s in product('ABC','DEF','GHI')]
    return comparisons


def fixed_endpoint():
    # Same final assignments in the three and four slot proofs.
    initial=[{'A1','A2'},{'B1','B2'},{'C1','C2'},set()]
    goal=[{'A2','B1','C1'},{'A1','B2','C2'},set(),set()]
    def usual(g):
        return len(g)<3 or len(set(s[0] for s in g))==len(g)
    paths=[]
    for pulse in (False,True):
        slots=[set(s) for s in initial]
        moves=[('A1',2 if pulse else 4),('B1',1)]
        if not pulse:
            moves.append(('A1',2))
        moves.extend([('C1',1),('C2',2)])
        for i,(x,d) in enumerate(moves):
            next(g for g in slots if x in g).remove(x)
            slots[d-1].add(x)
            if pulse and i==0:
                assert slots[1]=={'A1','B1','B2'}
            else:
                assert all(map(usual,slots))
        assert slots==goal
        paths.append(moves)
    return paths


def overlapping():
    r=seen['overlap']
    out=[]
    assert r['rows']==144
    for axis in (0,1):
        early=r['types']
        bad={frozenset(e) for e in r['failures'][axis]}
        sets=[frozenset(s) for n in range(10) for s in combinations(range(9),n)]
        yes=[s for s in sets if len({early[i][axis] for i in s})<3]
        assert all((s in yes)==(not any(e<=s for e in bad)) for s in sets)
        largest=[s for s in yes if not any(s<t for t in yes)]
        assert len(bad)==27 and all(len(s)==3 for s in bad)
        assert len(yes)==169 and len(largest)==3
        assert {sum(bool(e&f) for f in bad if e!=f) for e in bad}=={18}
        out.append(dict(failure_minimal=len(bad),success_maximal=len(largest),
                        working_nonempty=len(yes)-1,other_failures_met=18))
    return out


if __name__=='__main__':
    print(json.dumps(dict(eight=case_eight(),repair=small_repair(),
                          two_state_maps_checked=one_reader(),overlap=overlapping(),
                          contacts=interference(),same_end=fixed_endpoint(),
                          all_codes=both_uses()),indent=2))
