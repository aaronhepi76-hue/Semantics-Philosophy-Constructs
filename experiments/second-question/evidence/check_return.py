"""The reviewer's reconstruction. No study procedures or recipient imported.
The public edition checks the selected source and record files against
their original sums. The historical papers are outside this selection.
"""
from pathlib import Path
from hashlib import sha256
from itertools import product,combinations
from collections import Counter
from math import factorial
import json,gzip

root=Path(__file__).resolve().parent
orig=root/'original'
records=orig/'records'
if not __debug__:raise SystemExit('Use ordinary assertions.')


def doc(name):
    return json.loads((records/(name+'.json')).read_bytes())


def rows(name):
    with gzip.open(records/(name+'.jsonl.gz'),'rt') as f:
        for r in f:
            yield json.loads(r)


def unanimity(items):
    values={item[-1] for item in items}
    return next(iter(values)) if len(values)==1 else None


def consult(past,now,cover):
    # Every past row shares one known pilot with this ordinary current row.
    assert all(v[9]==now[9]==1 for v in past)
    usable=[i for i,row in enumerate(past) if all(x==y or x is None or y is None for x,y in zip(row,now))]
    def substitute(a,b):
        return a!=b and all(r[a]==r[b] or r[a] is None or r[b] is None for r in past)
    def grounds(goal):
        by_row=[[0,i,-1,-1,past[i][goal]] for i in usable if past[i][goal] is not None]
        by_place=[[1,j,-1,-1,v] for j,v in enumerate(now) if v is not None and substitute(goal,j)]
        return by_row+by_place
    votes=grounds(cover)
    menu={}
    for j in range(9):
        if j==cover or now[j] is not None:continue
        why=[]
        if substitute(j,cover):why.append(['donor',1,j,-1,-1])
        # Count each pair once in the order the recorded descriptions use.
        for hi in usable:
            for lo in usable:
                if lo>=hi:continue
                if {past[lo][cover],past[hi][cover]}=={0,1} and {past[lo][j],past[hi][j]}=={0,1}:
                    why.append(['divide',lo,-1,-1,hi,-1,-1])
        if why:menu[j]=why
    requests=sum(v is not None for v in now[:-1])
    ask=min(menu) if menu and requests<6 else None
    basis=grounds(ask) if ask is not None else []
    return dict(ask=ask,menu=sorted(menu),forecast=unanimity(votes),grounds=votes,
                why=menu.get(ask,[]),predict=unanimity(basis),premises=basis)


def evaluate(initial,jobs):
    table=[[v//(2**i)%2 for v in initial] for i in range(8)]
    decisions=[]
    for job in jobs:
        c,pilot=job['job']
        now=[None]*9+[pilot]
        for j,v in job['replies']:
            outcome=consult(table,now,c)
            assert outcome['ask']==j and type(v)==int and v in (0,1)
            decisions.append(outcome)
            now[j]=v
        end=consult(table,now,c)
        assert end['ask'] is None and end['forecast']==job['forecast']
        decisions.append(end)
        table.append(now)
    return decisions


def protocol():
    total=Counter()
    for sess in rows('channel'):
        acts=evaluate(sess['initial'],sess['exchanges'])
        data=''.join(json.dumps(x,separators=(',',':'),sort_keys=True)+'\n' for x in acts)
        assert sha256(data.encode()).hexdigest()==sess['decisions_digest']
        total['sessions']+=1
        total['decisions']+=len(acts)
        total['jobs']+=len(sess['exchanges'])
        total['reply_bits']+=sum(x['ask'] is not None for x in acts)
    assert total==doc('channel')==dict(sessions=168,jobs=864,reply_bits=1208,decisions=2072)
    return total


def verify_extra():
    cases=json.loads((root/'timed_comparison.json').read_text())
    assert cases['plan']==sha256((root/'Before-the-comparison.txt').read_bytes()).hexdigest()
    count=decisions=0
    for trial in cases['cases']:
        frames=trial['real_xyz']
        opposed=trial['source_relation']=='opposite'
        early,late=trial['sample']
        assert all(bool(x!=y)==opposed for x,y,z in frames)
        first,second=frames[1+early][0],frames[1+late][1]
        assert trial['hear']==[first,second]
        a,b,c=trial['job_log']
        assert [q['cover'] for q in (a,b,c)]==[1,2,1]
        expected=[[[0,frames[0][0]],[2,frames[0][2]]],[[0,first],[1,second]],
                  [[0,frames[3][0]],[2,frames[3][2]]]]
        jobs=[dict(job=[q['cover'],1],replies=replies,forecast=q['answer']) for q,replies in zip((a,b,c),expected)]
        direct=evaluate(trial['opening'],jobs)
        assert direct==[{k:v for k,v in row.items() if k!='reply'} for q in (a,b,c) for row in q['steps']]
        assert trial['permission_at_end']==(first==second)
        assert trial['outside_Y']==frames[3][1]
        # List possible votes for Y at the last comparison. No opening
        # row can agree with opposite current values at X and Z.
        x,z=frames[3][0],frames[3][2]
        for changed in trial['on_copies']:
            marks={z}
            if changed['allow_copy']:marks.add(x)
            if changed['retain_middle_vote'] and x==first:marks.add(second)
            assert changed['answer']==(z if len(marks)==1 else None)
        decisions+=len(direct);count+=1
    assert count==32
    return dict(conditions=count,decisions=decisions)



def verify_filing():
    # The current X and Z can remove entire opening rows. The old Y in
    # question contributes if and only if the X in its own row matches.
    saved=json.loads((root/'move_one_entry.json').read_bytes())
    assert saved['plan']==sha256((root/'Before-moving-one-entry.txt').read_bytes()).hexdigest()
    totals=Counter()
    for case in saved['cases']:
        v=case['y']
        assert case['source_word']==[[0,0],[1,v],[0,1]]
        first={ (2,3):0, (3,2):1 }[tuple(case['original_covers'])]
        totals['histories']+=1
        for rowkey,probeskey,pairkey,i in [('before','original','link_before',first),
                                            ('after','changed','link_after',1-first)]:
            rows=[[j,v if i==j else None]+[None]*7+[1] for j in (0,1)]
            assert rows==case[rowkey] and case[pairkey]==(v==i)
            past=[[a,a,a,t]+[0]*5+[1] for a,t in product((0,1),repeat=2)]*2+rows
            for run in case[probeskey]:
                x,z=run['present']
                now=[None]*9+[1]
                for step in run['states']:
                    d=consult(past,now,1)
                    assert d=={k:y for k,y in step.items() if k!='reply'}
                    if d['ask'] is not None:
                        j=d['ask']
                        now[j]={0:x,2:z}[j]
                        assert now[j]==step['reply']
                    totals['decisions']+=1
                assert d['ask'] is None and d['forecast']==run['final']
                totals['probes']+=1
                for cut in run['edits']:
                    grounds=[]
                    if x==z:
                        grounds.extend([0,j,-1,-1,x] for j in range(8) if past[j][0]==x)
                    if cut['allow_precedent'] and x==i:grounds.append([0,8+i,-1,-1,v])
                    if cut['allow_copy']:grounds.append([1,0,-1,-1,x])
                    grounds.append([1,2,-1,-1,z])
                    assert grounds==cut['grounds'] and unanimity(grounds)==cut['final']
                    totals['changes_on_copies']+=1
    assert totals==dict(histories=4,probes=32,decisions=96,changes_on_copies=128)
    return totals


def selection():
    counts=Counter()
    for row in rows('selected'):
        counts['first_opportunities']+=1
        if row['unit']!=row['second']:continue
        counts['affected_second']+=1
        actual=row['actual']
        avail=[]
        for s in row['forks']:
            off,on=s['conditions']
            done=[]
            for trial in (off,on):
                k=trial['ordinary'][2]
                assert k[0][0]==row['first']
                readings={a[0]:a[3] for a in k if a[0]!=None}
                assert all(trial['bits'][j]==v for j,v in readings.items())
                did=row['second'] in readings
                assert did==trial['can_and_did']
                done.append(did)
            assert done[0]==done[1]
            avail.append(int(done[1]))
            if s['switch']!=actual:continue
            conflict=on['bits'][row['first']]!=on['bits'][row['second']]
            counts['all_differences']+=conflict
            counts['completed']+=done[1]
            counts['observed_differences']+=conflict and done[1]
        counts['available_'+str(avail[0])+str(avail[1])]+=1
    assert counts==dict(first_opportunities=861,affected_second=428,completed=44,
                       observed_differences=38,all_differences=215,available_00=353,
                       available_10=58,available_01=2,available_11=15)
    return counts


def permissions():
    total=Counter()
    for r in rows('full_joint'):
        direct='1' not in r['mismatch']
        assert r['link_present']==direct
        # Probe order 00,01,10,11. Every Z remains a direct donor.
        expected=[]
        for copy,prior in product((True,False),repeat=2):
            outcomes=''
            for x,z in product((0,1),repeat=2):
                votes={z}
                if copy:votes.add(x)
                if prior:
                    for a,m in zip(r['xs'],r['mismatch']):
                        if x==int(a):votes.add((int(a)+int(m))%2)
                outcomes+=str(z) if len(votes)==1 else '-'
            name=('direct' if copy else 'withdrawn')+('_rows' if prior else '_no_work_rows')
            assert r['views'][name]==outcomes
            if prior and copy==direct:assert r['answer']==outcomes
        total['schedules']+=1
        if not direct:
            total['withdrawn']+=1
            total['unchanged_by_permission_on_four_probes']+=(r['answer']==r['views']['direct_rows'])
    assert tuple(total.values())==(256,254,208)
    return total


def eligibility():
    total=Counter()
    for r in rows('witnesses'):
        x,y=r['direct']
        both=r['common']
        truth=[not y and r['y_count']==both,not x and r['x_count']==both]
        assert truth==r['blocked']
        total['attempts']+=1
        total['both_orders_blocked']+=all(truth)
    assert total['attempts']==3553 and total['both_orders_blocked']==2007
    # Count blocks again without solving a new job. For each of the
    # two rival answers, choose its subset of 9 possible contact pairs.
    # Compare allowed joint pairs across the two answer classes.
    cells=list(product((None,0,1),repeat=2))
    choices=range(512)
    opposite=lambda x,y:x is not None and y is not None and x!=y
    mx=[];my=[]
    for a in cells:
        mx.append(sum(1<<j for j,b in enumerate(cells) if opposite(a[0],b[0])))
        my.append(sum(1<<j for j,b in enumerate(cells) if opposite(a[1],b[1])))
    for left in choices:
        selected=[i for i in range(9) if left>>i&1]
        one=two=different=0
        for i in selected:
            one|=mx[i];two|=my[i];different|=(mx[i]^my[i])
        for right in choices:
            total['including_independent_permissions']+=4
            total['both_initially_available']+=(1+bool(one&right))*(1+bool(two&right))
            total['impossible_formal']+=bool(one&right) and not (different&right)
    assert total['including_independent_permissions']==1048576 and total['both_initially_available']==994372
    assert total['impossible_formal']==280
    return total


def time_check():
    totals=Counter()
    for r in rows('alignment'):
        a,b=r['early'];u,v=r['late']
        stable=(a==b)==(u==v)
        for i,j in product((0,1),repeat=2):
            state=r['state'][str(i)+str(j)]
            measured=[(a,u)[i],(b,v)[j]]
            assert measured==state['seen']
            assert state['direct']==(measured[0]==measured[1])
        wrong=(a==v)!=(u==v)
        totals['histories']+=1;totals['wrong_if_projected']+=wrong
        totals['stable']+=stable;totals['wrong_despite_stable']+=stable and wrong
    assert tuple(totals.values())==(16,8,8,4)
    for t in rows('transport'):
        (a,_),(u,v)=t['physical']
        assert t['ordinary_link'] and t['heard']==[a,v]
        for name,x in [('assume_hold',a),('assume_flip',1-a),('change_witness',u)]:
            assert t['conditions'][name]['extra_cell']==x
            assert t['conditions'][name]['direct']==(x==v)
    for d in doc('codes')['signals']:
        n=d['size']
        expected={''.join(''.join(v) for v in seq) for seq in product(permutations_of(n),repeat=n)}
        assert set(d['valid'])==expected and len(expected)==factorial(n)**n
        assert len(d['symmetric'])==(2 if n==2 else 0)
        totals['distinct_codes_'+str(n)]=len(expected)
    return totals


def permutations_of(n):
    from itertools import permutations
    return list(permutations('012'[:n]))


def main():
    supplied = {}
    for line in (orig/'Selected-SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ', 1)
        assert name not in supplied
        supplied[name] = digest
    actual = {}
    for folder, prefix in [('source', 'prior/source/'), ('records', 'records/')]:
        for item in (orig/folder).iterdir():
            if item.is_file():
                actual[prefix + item.name] = sha256(item.read_bytes()).hexdigest()
    assert len(supplied) == 16 and actual == supplied, 'A selected study file is missing or changed'
    print(json.dumps(dict(protocol=protocol(),eligibility=eligibility(),sampling=selection(),
                         permissions=permissions(),timing=time_check(),our_combination=verify_extra(),
                         filing=verify_filing()),
                     sort_keys=True,indent=1))


if __name__=='__main__':main()
