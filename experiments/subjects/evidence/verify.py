"""Cross-check the saved results. No study procedure or Ada worker is imported."""
from pathlib import Path
from itertools import product,combinations
from functools import lru_cache
from hashlib import sha256
from collections import Counter,defaultdict
import json,sys,csv

if not __debug__: raise SystemExit("Run without -O.")
root=Path(__file__).resolve().parent
def read(name):
    return json.loads((root/(name+'.json')).read_text())
case=read('earlier/case640')
pages=case['device']['pages']
observations,reply,use,later,switch,shared,groups=map(read,
    ('observations','reply','use','later','switch','shared','groups'))
world=[[v if v!=None else p['truth'] for v in p['wire']] for p in pages]
assert world==later['first_context']
columns=list(zip(*world))
bits=(0,1)
def lights():
    rows=observations['chain']['rows']
    with (root/'four-claims.csv').open() as f:
        table=list(csv.reader(f))[1:]
    assert len(table)==len(rows)==16
    for line,item,params in zip(table,rows,product(bits,repeat=4)):
        L,B,O,F=params
        R=int(bool(L+B))
        C=O*R
        S=(C+F)%2
        assert list(map(int,line[:8]))==[L,B,O,F,R,C,S,S]
        assert item['truth']==dict(L=L,R=R,C=C,S=S)
        assert item['detector']['output']==C
        assert json.loads(line[8])==item['recorder']['rows']==([[1,[[0,1,0]]]] if S else [])
        for x in bits:
            expected=[] if x==S else [[1 if S else 2,[[0,x,1]]]]
            assert json.loads(line[9+x])==item['further'][str(x)]['written']==expected
    assert len(observations['exchange'])==32
    for v in observations['exchange']:
        inp=v['later_sources'][::-1] if v['exchange'] else v['later_sources']
        assert v['after']['states']==inp
        assert v['before']['states']==v['first_sources']
    for key in ('old_pair','screen'):
        data=observations[key]
        if key=='old_pair':data=data['rows']
        assert len(data)==96
        for r in data:
            lamp=r['lamp']*r.get('open',1)
            B,S,T,G=r['background'],r['sign'],r['offset'],r['added']
            x,y=T+S*(2*lamp+B+G),T+S*B
            expected=int(lamp==1 or G==1)
            if key=='screen':
                assert r['signal']==[x,y] and r['value']==expected
            else:
                assert r['raw']['raw_pair']==[x,y]
                assert r['calibrated_now']['inferred_gain_fault_term']==G
                assert r['report_now']==r['report_with_prior']
                assert r['report_now']['value']==r['recipient']==expected
                assert r['report_fields_read']==['value']
                assert r['calibration_fields_read']==['inferred_polarity']
                assert all(y==(1-expected if k=='other_value' else expected)
                         for k,y in r['recipient_on_copies'].items())
    print("Verified the contact, recording and calibration comparisons.")

# This independent implementation came with Ada-small-replay.
assert sha256((root/'earlier/alternative.py').read_bytes()).hexdigest()==(
 "732e52c55a49a277c909f9009a3add234037aa711a12c83b1ac1c57bb954043d")
sys.path.insert(0,str(root/'earlier'))
from alternative import initial,close,choices,decide,lend,inspect

def decide_at(grid,asked,target,muted=None):
    links=close(grid,'derive')
    if muted:
        for (ax,f),rulelist in links.items():
            rulelist[:]=[(d,g,b) for d,g,b in rulelist if
                (ax,min(d,f),max(d,f),g,b) not in muted]
    grounds,menu=choices(grid,links,target)
    k=min(set(menu)-asked,default=None) if len(asked)<6 else None
    predicted=decide(lend(grid,links,k)[0]) if k!=None else None
    return dict(ask=k,predict=predicted,forecast=decide(grounds),grounds=sorted(grounds))
def eq(a,b):
    assert a['ask']==b['ask']
    assert a['forecast']==b['forecast']
    assert a['grounds']==sorted(b['grounds'])
    if 'predict' in b: assert a['predict']==b['predict']

def compare():
    assert inspect(case['record'],'derive')==56
    sums=Counter()
    for copy_P in (False,True):
        grid=initial(case['device']['public'])
        ix=ic=0
        for j,p in enumerate(pages,1):
            grid.append([None]*9+[p['bare']])
            asked=set()
            while True:
                m=decide_at(grid,asked,p['focus'])
                if copy_P:
                    z=later['calls'][ic]
                    assert (z['piece'],z['after'])==(j,ix)
                    eq(m,z)
                ic+=1
                k=m['ask']
                if k==None:break
                assert p['wire'][k]!=None and grid[-1][k]==None
                asked.add(k)
                truth=p['wire'][k]
                if not copy_P:
                    z=reply['all_replies']['request_rows'][ix]
                    assert (j,k,grid[-1],truth)==(z['piece'],z['pending'],z['earlier_row'],z['original'])
                    assert later['ordinary_reply_sequence'][ix]==[j,k,truth]
                    vals=[q for q in p['wire'] if q!=None]
                    sums['requests']+=1
                    sums['delivered']+=len(vals)
                    sums['both_values_at_visible_sources']+=int(set(vals)==set(bits))
                    sums['other_source_same_bit']+=vals.count(truth)-1
                    sums['other_source_other_bit']+=vals.count(1-truth)
                    results={}
                    for outcome in z['after']:
                        value=outcome['value']
                        grid[-1][k]=value
                        assert outcome['row']==grid[-1]
                        d=decide_at(grid,asked,p['focus'])
                        eq(d,dict(outcome,forecast=outcome['main']))
                        results[value]=d
                    sums['grounds_change_on_flipping']+=int(results[1]['grounds']!=results[0]['grounds'])
                    sums['main_answer_changes_on_flipping']+=int(results[1]['forecast']!=results[0]['forecast'])
                    if (j,k)==(3,1):
                        assert m['predict']==m['forecast']==1
                        for lab,v in [('own',0),('from_P',1),('from_Q',0),('absent',None)]:
                            b=reply['piece_three']['branches'][lab]
                            assert b['answer']==v
                            eq(results[v],b['next'])
                            assert b['current_row'][1]==v
                        for result in use['agreement']['comparisons']:
                            pending=result['pending']
                            grid[-1][1]=grid[-1][2]=None
                            grid[-1][pending]=0
                            assert grid[-1]==result['after']
                            for lab,mute in [('neither',[]),('R_only',[1]),('Q_only',[2]),('both',[1,2])]:
                                muted={(1,d,7,-1,-1) for d in mute}
                                eq(decide_at(grid,{0,result['tried_address']},7,muted),result['uses'][lab])
                        grid[-1][1]=grid[-1][2]=None
                value=1 if copy_P and (j,k)==(3,1) else truth
                grid[-1][k]=value
                if copy_P:
                    z=later['replies'][ix]
                    assert (j,k,grid[-1],value)==(z['piece'],z['setting'],z['row'],z['value'])
                    assert z['at_R']==(1 if ix>=13 else None)
                    assert later['ordinary_reply_sequence'][ix][:2]==[j,k]
                ix+=1
        assert ix==48 and ic==56
    assert sums==reply['all_replies']['counts']
    for label,row in use['history'].items():
        grid=initial(case['device']['public'])
        for j,records in enumerate(row['history']):
            p=pages[j]
            grid.append([None]*9+[p['bare']])
            tried=set()
            for k,v in records:
                assert decide_at(grid,tried,p['focus'])['ask']==k
                grid[-1][k]=v
                tried.add(k)
            assert decide_at(grid,tried,p['focus'])['ask']==None
        grid.append([None]*9+[pages[6]['bare']])
        answer=decide_at(grid,set(),pages[6]['focus'])
        eq(answer,row['first']['request'])
        if label=='base':
            alt=decide_at(grid,set(),pages[6]['focus'],{(1,1,5,18,1)})
            eq(alt,use['piece_seven']['one_term_suppressed']['request'])
    print("Verified the worker's requests, forecasts and uses with the earlier list method.")

# Count assignments by extending a partial match. No permutations of the nine
# sources are generated. The answer for each source at R is kept separate.
settings=tuple(range(9))
facts=[(x['piece'],x['setting'],x['value']) for x in later['replies']]
@lru_cache(maxsize=16000)
def extend(options):
    if not options: return 1
    if not options[0]: return 0
    return sum(extend(tuple(sorted((tuple(n for n in group if n!=c)
                for group in options[1:]),key=lambda r:(len(r),r))))
                for c in options[0])
def options(history):
    lists=[[] for k in settings]
    for p,k,b in history:lists[k].append((p,b))
    return [tuple(c for c,seq in enumerate(columns)
             if all(seq[p-1]==b for p,b in conditions)) for conditions in lists]
def count(opts):
    return extend(tuple(sorted(opts,key=lambda r:(len(r),r))))
def both(history):
    opt=options(history)
    return [count([g if k!=1 else tuple(c for c in g if columns[c][2]==x)
                    for k,g in enumerate(opt)]) for x in bits]
def faults(history):
    # Weight an assignment by how many delivered values it fails to match.
    # Dynamic counts per set of already chosen sources and total errors.
    tally={(frozenset(),0,None):1}
    for k in settings:
        bad=[sum(b!=col[p-1] for p,j,b in history if j==k) for col in columns]
        new=Counter()
        for (used,n,value),ways in tally.items():
            for c in settings:
                if c in used or n+bad[c]>2: continue
                z=columns[c][2] if k==1 else value
                new[used|{c},n+bad[c],z]+=ways
        tally=new
    return [[tally[frozenset(settings),n,v] for v in bits] for n in range(3)]

def alternatives():
    assert len(groups['rows'])==48
    for name,ex in groups['witnesses'].items():
        alloc=ex['map']
        assert sorted(alloc)==list(settings) and name==''.join(map(str,alloc))
        assert [i for i,(p,k,b) in enumerate(facts,1)
                if b!=columns[alloc[k]][p-1]]==ex['mismatches']
    for t,r in enumerate(groups['rows'],1):
        seq=facts[:t]
        assert r['after']==t
        for mode in ('one','two','piece','setting'):
            for v,answer in r[mode].items():
                w=groups['witnesses'][answer['witness']]
                assert columns[w['map'][1]][2]==int(v)
                assert [z for z in w['mismatches'] if z<=t]==answer['mismatches']
        costs=faults(seq)
        full=both(seq)
        assert costs[0]==full
        assert [r['two'].get(str(v),{}).get('ways',0) for v in bits]==[
              sum(c[v] for c in costs) for v in bits]
        ways_by_fault={0:sum(full)} if any(full) else {}
        for mode,units,ix in [('piece',range(1,9),0),('setting',settings,1),('one',range(1,t+1),-1)]:
            expected=[{},{}]
            for key in units:
                valid=[e for n,e in enumerate(seq,1) if (n if ix<0 else e[ix])!=key]
                reduced=both(valid)
                for v in bits:
                    add=reduced[v]-full[v]
                    assert add>=0
                    if add: expected[v][key]=add
                if mode=='one' and sum(reduced)>sum(full):
                    ways_by_fault[key]=sum(reduced)-sum(full)
            for v in bits:
                num=sum(expected[v].values())+full[v]
                a=r[mode].get(str(v))
                assert num==(a['ways'] if a else 0)
                if mode=='one':assert num==costs[0][v]+costs[1][v]
                if a:
                    assert sorted(expected[v])==a['possible_locations']
                    assert bool(full[v])==a['no_mismatch']
        if t>=14:
            x=later['panels'][t-14]
            assert x['after']==t
            other=seq[:13]+seq[14:]
            assert x['counts_by_possible_R']==both(other)
            assert sorted({columns[c][2] for c in options(other)[1]})==x['reuse_allowed']
            assert x['per_piece_totals_only']==[0,1]
            assert ways_by_fault=={w['arrival']:w['ways'] for w in x['at_most_one_bad_arrival']}
    assert groups['ordinary_R_on_piece_three_first_forced_low']=={
          m:next((x['after'] for x in groups['rows'] if '1' not in x[m]),None)
             for m in ['piece','setting','one','two']}==dict(one=22,piece=22,setting=24,two=None)
    print("Verified every prefix for one reply, two replies, one piece and one setting.")

def swapped():
    assert len(switch['unnamed_columns'])==31
    for t,rec in enumerate(switch['unnamed_columns'],18):
        assert rec['after']==t
        for label in ('A','B'):
            a=rec['accounts'][label]
            switches=[]; ways=0; patterns=set(); usual=set(); local=set()
            for c in ([()] if label=='A' else combinations(settings,2)):
                def slot(k):
                    return c[1-c.index(k)] if k in c else k
                conditions=[]
                for i,(p,k,v) in enumerate(facts[:t],1):
                    s=k if p!=3 else slot(k)
                    conditions.append((p,s,1-v if label=='A' and i==14 else v))
                n=count(options(conditions))
                if not n: continue
                ways+=n;switches.append(list(c))
                usual.update(x for x,num in enumerate(both(conditions)) if num)
                local.update(x for x in bits if count(options(conditions+[(3,slot(1),x)])))
                for extra in product(bits,repeat=3):
                    more=[(3,slot(6+i),v) for i,v in enumerate(extra)]
                    if count(options(conditions+more)):patterns.add(''.join(map(str,extra)))
            assert (ways,switches)==(a['ways'],a['switches'])
            assert sorted(usual)==a['usual_R'] and sorted(local)==a['socket_R']
            assert sorted(patterns)==a['extra_patterns']
            for name,poss in a['side_marks'].items():
                assert sorted({int(any(x[int(p)-6]=='1' for p in name)) for x in patterns})==poss
        l,r=(rec['accounts'][key]['side_marks'] for key in ('A','B'))
        assert sorted(rec['distinguishing_side_reports'])==sorted(k for k in l if not set(l[k])&set(r[k]))
    print("Verified the temporary exchanges, including the proposed extra contacts.")

def contacts():
    # Generate the reports from the possible lamp states and erasures rather
    # than reason back from whether two partial traces have ever disagreed.
    all_pairs=[(i,j) for i in (0,1) for j in (2,3)]
    allowed=defaultdict(set)
    for i,j in all_pairs:
        layout=[0,1,2,2]
        layout[j]=i
        for lamps in product("01",repeat=3):
            perfect=[lamps[q] for q in layout]
            for keep in product(bits,repeat=4):
                allowed[''.join(x if z else '?' for x,z in zip(perfect,keep))].add((i,j))
    def names(allowed):
        return sorted("abcd"[i]+"abcd"[j] for i,j in allowed)
    def possible(frames):
        return set.intersection(*(allowed[frame] for frame in frames))
    def guessed(frames):
        seq=[''.join(col) for col in zip(*frames)]
        candidates={(i,j) for i,j in all_pairs if seq[i]==seq[j] and set(seq[i])==set('01')}
        low=tuple(i for i,r in enumerate(seq) if set(r)-{'?'}=={'0'})
        if low in all_pairs: candidates.add(low)
        return names(candidates)[0] if len(candidates)==1 else None
    for info in shared['named'].values():
        hist=info['earlier']
        assert names(possible(hist))==info['possible_pairs']
        assert guessed(hist)==info['paired']
        if info['paired']:
            layout=sum(info['retained_map'],[])
            for k in info['present'].values():
                val=k['inputs']
                expected=[list(x) for x in product(bits,repeat=3) if
                          all(c=='?' or x[h]==int(c) for h,c in zip(layout,val))]
                assert sorted(k['possible'])==expected
    counts=Counter()
    sub=Counter()
    patterns=map(''.join,product('01?',repeat=4))
    for row in product(patterns,repeat=2):
        solutions=possible(row)
        choose=guessed(row)
        assert not choose or choose in names(solutions)
        suffix='_selected' if choose else '_no_pair'
        kind=['impossible','forced','open'][min(2,len(solutions))]
        counts[kind+suffix]+=1
        if kind=='forced':
            i,j=next(iter(solutions))
            if all('?' in (frame[i],frame[j]) for frame in row):
                sub['no_joint_reading'+suffix]+=1
            if '?' not in ''.join(row):sub['complete'+suffix]+=1
    assert counts==shared['two_step']['classes']
    assert sub==shared['two_step']['subgroups_of_forced']
    assert sum(counts.values())==shared['two_step']['all_patterns']==6561
    print("Verified the possible pairings by generating all three-lamp arrangements.")

if __name__=='__main__':
    lights()
    compare()
    alternatives()
    swapped()
    contacts()
