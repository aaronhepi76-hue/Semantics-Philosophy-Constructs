"""Read the saved records. No imports from the new experiments or either worker.
The earlier list calculation is used as an additional check, separately from the other tests.
"""
from itertools import product,combinations
from fractions import Fraction as F
from collections import defaultdict,Counter
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
import json,sys,gzip
if not __debug__:raise SystemExit('Enable assertions.')
here=Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from prior_inputs import check_inputs
check_inputs()
def read(file):return json.loads((here/(file+'.json')).read_bytes())
def wire_samples():
    w=read('wire')
    indexed=defaultdict(dict)
    for p in range(4):
        group=defaultdict(list)
        for name in ('dark','failed','bright','rest'):
            curve=[]
            for t in range(-12+p,16,4):
                if t<0: drive=9 if t<-8 else 0; since=-12
                elif t>=12: drive=9;since=12
                elif name=='rest':drive=0;since=0
                elif t>=4 and name!='failed':drive=9 if name=='bright' else 0;since=4
                else:drive=9;since=0
                curve.append(drive*F(9,10)**(t-since))
            row=w['interpretations']['runs'][str(p)][name]
            assert list(map(str,curve))==row['sampled']
            levels=''.join(str(int(v>=5)) for v in curve)
            # Compare the most recent decisive low with the most recent high.
            pulse=ready=''
            for i,x in enumerate(curve):
                last_high=lambda vs:max([k for k,v in enumerate(vs) if v>=5],default=-2)
                last_low=lambda vs:max([k for k,v in enumerate(vs) if v<=3],default=-1)
                pulse+=str(int(x>=5 and last_low(curve[:i])>last_high(curve[:i])))
                ready+=str(int(last_low(curve[:i+1])>last_high(curve[:i+1])))
            assert levels==row['level'] and pulse==row['pulses'] and ready==row['ready']
            group[levels[-4:]+'/'+pulse[-4:]].append(name)
        for code,lst in group.items():indexed[code][str(p)]=sorted(lst)
    assert indexed==w['interpretations']['by_signature']
    for k in [1,2,3]:
        valid=[]
        for symbols in product(range(k),repeat=4):
            buckets=defaultdict(set)
            for record,phases in indexed.items():
                for p,truth in phases.items():buckets[record,symbols[int(p)]].add(tuple(truth))
            if all(len(v)==1 for v in buckets.values()):valid.append(''.join(map(str,symbols)))
        assert valid==w['interpretations']['valid_fixed_codes'][str(k)]
    for r in w['interruptions']:
        p,time=r['offset'],r['time']
        for name,result in r['trials'].items():
            for variant,record in result.items():
                source={'dark':'failed','failed':'dark'}[name] if variant.startswith('exchange') else name
                ready=w['interpretations']['runs'][str(p)][source]['ready'][3+time//4]=='1'
                assert record['start']==ready
                bits=''
                for v in map(F,record['inputs']):
                    bits+=str(int(ready and v>=5))
                    if v>=5:ready=False
                    if v<=3:ready=True
                assert bits==record['result'] and ready==record['end']
    print('Wire. All sixteen sampled histories, the timing alternatives and the readiness checks agree.')

# Represent a device by a tuple of successor triples. Directly filter all 256 truth tables.
triples=list(product(range(2),repeat=3))
word=lambda t:''.join(map(str,t))
number=lambda s:tuple(map(int,s))
def permitted(column):
    for index in (1,2):
        seen=defaultdict(set)
        for row,out in zip(triples,column):seen[row[0],row[index]].add(out)
        if all(len(v)==1 for v in seen.values()):return True
    return False
columns=[c for c in product(range(2),repeat=8) if permitted(c)]
assert len(columns)==28

def pool(book):
    out=[]
    for column in columns:
        cells={t:[v,None,None] for t,v in zip(triples,column)}
        for op,x,label,v in book['entries']:
            assert op==book['keys'][0]
            cells[number(x)][book['ports'].index(label)]=v
        device=tuple(tuple(cells[t]) for t in triples)
        assert all(None not in t for t in device)
        out.append(device)
    assert len(set(out))==len(out)
    return out

def step(d,t):return d[triples.index(t)]
@lru_cache(None)
def closure(openings,d):
    known=set(map(number,openings))
    while True:
        more={step(d,t) for t in known}
        if more<=known:return frozenset(known)
        known|=more
def answer(q,d,book):
    t=number(q['start'])
    for key in q['keys']:
        assert key==book['keys'][0]
        t=step(d,t)
    return t[book['ports'].index(q['port'])]
def common(rows,book,job):
    assert rows
    result={}
    for label in job['claims']:
        values={s[book['ports'].index(label)] for s in rows}
        if len(values)==1:result[label]=next(iter(values))
    return result
def signature(rows,book,job,draft):
    now=common(rows,book,job)
    standing={k:'survives' if now.get(k)==v else 'fails' for k,v in draft.items()}
    if len(now)<len(job['claims']):
        for label in job['available']:
            i=book['ports'].index(label)
            branches=[[s for s in rows if s[i]==b] for b in (0,1)]
            if not all(branches):continue
            out={str(b):common(t,book,job) for b,t in enumerate(branches)}
            if all(len(z)==len(job['claims']) for z in out.values()):
                return dict(now=now,ask=label,cases=out,standing=standing)
    return dict(now=now,ask=None,cases={},standing=standing)
counts=Counter()
def check(order,book,remaining=None):
    if remaining is None:remaining=pool(book)
    inquiry=order.get('order',order.get('first_packet'))
    head=order.get('before_marker',order.get('before_spare'))
    extra=order.get('received',order.get('spare'))
    starts=tuple(book['openings'])
    readings=frozenset(map(number,starts))
    label,v=inquiry['first']
    first=book['ports'].index(label)
    assert order['examiner_only'][first]==v
    subset=lambda rows:frozenset(t for t in rows if t[first]==v)
    old=common(subset(readings),book,inquiry)
    assert old==head['draft']
    for test in order.get('copy_tests',order.get('tests')):
        q=test.get('proposal',test.get('before_answer'))
        y=test.get('answer',test.get('reply'))
        assert q['before']==len(remaining) and set(q['forecasts'])=={0,1}
        groups=[]
        for d in remaining:
            z=signature(subset(closure(starts,d)),book,inquiry,old)
            groups.append((z,answer(q,d,book)))
        # Both opposed results have the announced uses at the time asked.
        assert q['uses'][0]!=q['uses'][1]
        assert all((use,g) in groups for use,g in zip(q['uses'],q['forecasts']))
        remaining=[d for d in remaining if answer(q,d,book)==y]
        assert 0<len(remaining)<q['before']
        counts['tests']+=1
    groups={closure(starts,d) for d in remaining}
    if head['phase']=='old':groups={readings}
    else:
        assert len(remaining)==head['models'] and len(groups)==head['groups']
    after=[subset(g) for g in groups]
    if head['phase']=='review':
        assert len({json.dumps(signature(g,book,inquiry,old),sort_keys=True) for g in after})==1
    union=set.union(*[set(g) for g in after])
    expected=signature(union,book,inquiry,old)
    actual=head['response']
    assert all(expected[k]==actual[k] for k in ('now','ask','cases'))
    for k,val in old.items():
        ix=book['ports'].index(k)
        disagree=[any(t[ix]!=val for t in g) for g in after]
        wanted='fails' if all(disagree) else ('open' if any(disagree) else 'survives')
        desc=actual['assessment'][k]
        assert desc['standing']==wanted
        if any(disagree):
            witness=number(desc['witness'])
            assert witness in union and witness[ix]!=val
    if extra==None:assert expected['ask']==None and order['issued']==expected['now']
    else:
        assert extra==order['examiner_only'][book['ports'].index(expected['ask'])]
        assert order['issued']==expected['cases'][str(extra)]
    counts['orders']+=1
    return remaining

def orders():
    notes=read('message')
    shared=notes['ordinary']['turn']['book']
    for group in list(notes['ordinary'].values())+[notes['opposite'],notes['duplicate']]:
        for order in group['orders']:check(order,group['book'])
    for key,order in notes['controls'].items():
        if key=='renamed':
            book=json.loads(json.dumps(shared).replace('s4','p').replace('s9','b').replace('s7','n').replace('k0','t'))
        elif key in ('copied','opposite'):book=notes['duplicate' if key=='copied' else 'opposite']['book']
        else:book=shared
        check(order,book)
    for chain in notes['repeated']:
        remain=None
        for order in chain['orders']:remain=check(order,shared,remain)
    rel=read('relation')
    for group in rel['ordinary'].values():
        for order in group:check(order,rel['book'])
    for group in rel['past'].values():
        remain=None
        for order in group['previous']+[group['last']]:remain=check(order,rel['book'],remain)
    print('Clerk. Checked rival forecasts, competing uses, survivors, drafts and issued answers.')
    print('Checked',counts['orders'],'order transcripts and',counts['tests'],'test records, including controls.')

def general():
    d=read('returns')
    examples=[]
    for table in product((0,1),repeat=8):
        dev=tuple((bit,t[1],1-t[2]) for t,bit in zip(triples,table))
        if [word(step(dev,number(x))) for x in ('000','110','101','011')]!=['101','011','000','110']:continue
        examples.append(word(table))
        assert {word(t) for t in closure(('000','110'),dev)}=={'000','101','110','011'}
    assert examples==d['visible_only']['tables']
    assert sum(permitted(number(t)) for t in examples)==1
    first=None
    for k,experiment in d['worlds'].items():
        dev=experiment['machine']
        def at(start,uses):
            i=dev['start'][start]
            for _ in range(uses):i=dev['step'][i]
            return dev['visible'][i]
        for rec in experiment['orders']:
            ex=rec['examiner_only']
            assert ex['then']==at(ex['opening'],ex['uses'])
            if first==None:first=rec['worker']
            w=rec['worker']
            assert w==first and w['issued']=={'s9':0}
            for pair in w['copy_tests']:
                q=pair['proposal']
                assert pair['answer']==int(at(q['start'],len(q['keys']))[0])
            assert w['received']==int(ex['then'][2]) and int(ex['then'][0])==w['order']['first'][1]
        if k=='ordinary':continue
        for n in range(3,3+len(dev['visible'])**2+1):
            x,y=at('000',n),at('110',n)
            assert x[1]!=y[1]
            if k=='seven' or n==3:assert x[::2]==y[::2]
            if k=='six' and n==4:assert x[::2]!=y[::2]
    print('Returns. All visible laws and unobserved positions checked against the actual records.')

def ada():
    sys.path.insert(0,str(here/'earlier/replay'))
    import alternative as alt
    def compare(data,target,s,tried):
        grouped=alt.close(data,'derive')
        terms,opts=alt.choices(data,grouped,target,'')
        opts={k:v for k,v in opts.items() if k not in tried}
        q=min(opts) if opts and len(tried)<6 else None
        assert (s['ask'],s['menu'])==(q,sorted(opts))
        assert sorted(terms)==sorted(s['grounds']) and s['forecast']==alt.decide(terms)
        premise=alt.lend(data,grouped,q)[0] if q!=None else []
        assert sorted(premise)==sorted(s['premises']) and alt.decide(premise)==s['predict']
        assert sorted(map(alt.equivalent,opts.get(q,[])))==sorted(map(alt.equivalent,s['why']))
    d=read('comparisons')
    cols=d['initial']
    rows=alt.initial(cols)
    assert [word(s[:4]+[s[9]]) for s in rows]==d['patterns']+[d['patterns'][0]]*4
    for r in d['trials']:
        data=alt.initial(cols)+[[None]*9+[1]]
        attempted=set()
        for step,*x in r['course']:
            compare(data,2,step,attempted)
            if x:
                attempted.add(step['ask'])
                data[-1][step['ask']]=x[0]
        assert data==r['final_table']
    rev=read('reversal')
    record=rev['case408']
    for reply in record['reply']:
        data=record['rows_before'][:-1]+[reply['current']]
        compare(data,4,reply['after'],{0,1,7})
    assert [sorted(set(t[-1] for t in row['after']['grounds'])) for row in record['cuts']]==[[],[0],[1],[0,1]]
    extended=rev['extension']
    compare(extended['before'],4,extended['ordinary_request'],{0,1})
    compare(extended['next_rows'],4,extended['after'],{0,1,7})
    with gzip.open(here/'earlier/replay/cross-replay.jsonl.gz', 'rb') as records:
        samples = [json.loads(line) for line in records]
    counts=Counter()
    for group in samples:
        counts['steps']+=alt.inspect(group['record'],'derive')
        for opening,moves in group['record'][1]:
            for earlier,later in zip(moves,moves[1:]):
                counts['replies']+=1
                for axis,name in enumerate(('piece','setting')):
                    before={tuple(t) for t in earlier[0]['grounds'] if t[0]==axis}
                    after={tuple(t) for t in later[0]['grounds'] if t[0]==axis}
                    counts[name]+=bool(before)
                    counts['lost_'+name]+=bool(before-after)
    assert dict(counts)=={'steps':222,'replies':174,'piece':149,'setting':127,'lost_piece':29,'lost_setting':0}
    past=read('past')
    for case in past['same']:
        outcomes=[]
        for key,run in case['trials'].items():
            target=int(key)
            assert alt.inspect([case['public'],[[[target,1],run]]],'derive')==len(run)
            facts=alt.initial(case['public'])+[[None]*9+[1]]
            expected={}
            for s,v in run[:-1]:
                facts[-1][s['ask']]=v
                expected[s['ask']]=s['predict']
            assert facts==case['final_rows']
            outcomes.append(expected)
        assert outcomes[0].keys()==outcomes[1].keys()
        assert any({outcomes[0][j],outcomes[1][j]}=={0,1} for j in outcomes[0])
    for e in past['two_rules']:
        assert (len(set(e['possible_R']))==2)==(e['c']==0 and e['initial']!=e['b'])
    print('Ada. The separate list method reproduces the grounds, requests and forecasts, including missing replies.')
    print('Confirmed the two distinct ways of giving no answer and the possible histories of error.')

def previous():
    d=read('clerk_check')
    source=json.loads((here/'earlier/shop/record.json').read_text())
    orders=probes=0
    for name,old in zip(('turn','fill'),source):
        active=d[name]['orders']
        for i,e in enumerate(active['ordinary']['orders']):
            orders+=1;probes+=len(e['tests'])
            assert e['tests']==old['turns'][i]['tests']
            for k in ('omit','reverse'):
                x=active[k]['orders'][i]
                for key in ('job','extra','issued','models','draft'):assert x[key]==e[key]
                assert e['response']['assessment']!=x['response']['assessment']
                for key in ('cases','ask','now','alternatives','status'):
                    assert e['response'][key]==x['response'][key]
                assert [t['received'] for t in x['tests']]==[t['received'] for t in e['tests']]
                for u,v in zip(x['tests'],e['tests']):
                    for key in ('forecasts','keys','port','start','before'):
                        assert u['committed'][key]==v['committed'][key]
    assert (orders,probes)==(14,15)
    print('Earlier orders. The data for all 14 orders and 15 tests agree on the stated effects.')

if __name__=='__main__':
    wire_samples()
    previous()
    orders()
    general()
    ada()
