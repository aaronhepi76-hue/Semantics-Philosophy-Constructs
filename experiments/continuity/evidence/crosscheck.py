"""After the experiments. Read saved records independently of every receiver.
Build full sequences at the examiner's side only. No values are sent back.
This is a check on my account, not an additional capability of the devices.
"""
from pathlib import Path
from collections import Counter
from itertools import permutations,product
from fractions import Fraction
from hashlib import sha256
import json

if not __debug__:
    raise SystemExit('Run with assertions enabled.')
folder=Path(__file__).resolve().parent
totals=Counter()
def load(name):
    return json.loads((folder/(name+'.json')).read_bytes())


def amount(seq):
    return [len(seq),sum(seq)]


def compare(v,seq):
    if not v:return 'quiet'
    if not seq:return 'first'
    m=Fraction(sum(seq),len(seq))
    return 'above' if v>m else 'below' if v<m else 'equal'


def snapshots(log,release=True):
    stacks=[[] for _ in log[0]['input']]
    for row in log:
        raw=row['input']
        discharged=[v for x,seq in zip(raw,stacks) if not x for v in seq] if release else []
        origins=[(seq or discharged) if x else [] for seq,x in zip(stacks,raw)]
        assert row['before']==list(map(amount,stacks))
        assert row['prior']==list(map(amount,origins))
        assert row['registered']==[compare(x,w) for x,w in zip(raw,origins)]
        stacks=[w+[x] if x else [] for x,w in zip(raw,origins)]
        assert row['after']==list(map(amount,stacks))
        totals['full step records']+=1


def simultaneous():
    cases=load('first')['runs']
    for name,data in cases.items():
        snapshots(data['intact'])
        snapshots(data['without_release'],False)
        snapshots(data['intact'][:4]+[data['both_move']])
        allread=[]
        for t,row in enumerate(data['one_mean']):
            assert amount(allread)==[row['count'],row['total']]
            assert row['registered']==[compare(x,allread) for x in row['input']]
            allread.extend(x for x in row['input'] if x)
        seen=data['edit']
        pred=['above','below'] if name=='first' else ['below','above']
        assert seen['original']==seen['restore']
        assert seen['original']['registered'][1:3]==pred
        assert seen['exchange']['registered'][1:3]==pred[::-1]
        assert len({tuple(p) for p in data['renamings']})==24
    equal=load('equal')
    for group in ('named','other'):
        for record in equal[group].values():
            snapshots(record['original'])
            inputs=[r['input'] for r in record['original']]
            for c in record['edits']:
                view=[];s=[[] for _ in inputs[0]]
                for t,xs in enumerate(inputs,1):
                    pooled=sum([z for z,x in zip(s,xs) if not x],[])
                    prior=[(z or pooled) if x else [] for x,z in zip(xs,s)]
                    changed=[c['substitute'] if (t,j)==(c['step'],c['contact']) else x for j,x in enumerate(xs)]
                    view=[compare(x,h) for x,h in zip(changed,prior)]
                    s=[h+[x] if x else [] for x,h in zip(changed,prior)]
                assert c['after']==list(map(amount,s)) and c['registered']==view
                totals['edits to equal levels']+=1


class History:
    def __init__(self):
        self.rows=[[],[],[],[]]
        self.rest=[]
        self.signs=['quiet']*4

    def put(self,i,x,replace=False):
        if not x:
            if self.rows[i]:
                self.rest=([] if replace else self.rest)+self.rows[i]
                self.rows[i]=[]
        elif not self.rows[i]:
            self.rows[i],self.rest=self.rest,[]
        self.signs[i]=compare(x,self.rows[i])
        if x:self.rows[i].append(x)

    def report(self):
        return [list(map(amount,self.rows)),amount(self.rest)]


def separate():
    all_cases=load('deliveries')['all_orders']
    separate=opposite=both=0
    for case in all_cases:
        raw=History()
        for row in case['trace']:
            j=row['contact']
            raw.put(j,row['strength'])
            assert row['notice']==raw.signs[j] and row['after']==raw.report()
            totals['single deliveries']+=1
        distinct=sorted(raw.rows[1:3])==[[1,1,3,2],[2,3,2]]
        assert distinct==case['separate']
        unlike=set(raw.signs[1:3])=={'above','below'}
        separate+=distinct
        opposite+=unlike
        both+=distinct and unlike
    assert (len(all_cases),separate,opposite,both)==(24,4,16,4)
    fine=load('finer')
    for (full,compact),target in zip(fine['at_last_two'],['above','equal']):
        assert compare(Fraction(5,2),[3,2,2] if target=='above' else [3,2])==target
        assert full[0][2]==([3,7] if target=='above' else [2,5])
    # Generate all small live amounts from actual strings of levels.
    possible={amount_key for length in range(9) for seq in product((1,2,3),repeat=length)
              for amount_key in [(length,sum(seq),seq.count(3)-seq.count(1),any(v>1 for v in seq),any(v<3 for v in seq))]}
    groups=Counter(r[2:] for r in possible)
    assert len(possible)==len(set(r[:2] for r in possible))==81
    assert sum(q*(q-1)//2 for q in groups.values())==fine['pair_tests']['requires finer']==140


def field(log,kind,replace=False):
    h=[History(),History()]
    pending=[[None,None] for _ in range(4)]
    regs=None
    for row in log:
        q,j,x=row['delivery' if kind=='common' else 'delivered']
        if kind=='qualities':
            h[q].put(j,x)
        else:
            pending[j][q]=x
            if None not in pending[j]:
                for i,item in enumerate(h):item.put(j,pending[j][i],replace)
                pending[j]=[None,None]
        regs=[t.report() for t in h]
        views=[t.signs[:] for t in h]
        both=[a==b=='below' for a,b in zip(*views)]
        if kind=='common':
            assert regs==row['register'] and pending==row['held']
            assert row['output']['below']==[[i for i in (1,2) if r[i]=='below'] for r in views]
            assert row['output']['both']==[i for i in (1,2) if both[i]]
        if kind=='qualities':
            assert [regs,views,both]==[row['state'],row['current'],row['joint']]
        if kind in ('twice','sources'):
            if 'reception' in row:assert row['reception']==[[regs,views,both],pending]
        totals[kind+' deliveries']+=1
    return [[regs,views,both],pending]


def joint():
    q=load('qualities')
    for row in q['examples'].values():field(row['log'],'qualities')
    assert q['orders']=={'aligned':8,'crossed':8,'not separate':560}
    common=load('common')
    for subset in common['examples'].values():
        for row in subset:field(row['trace'],'common',row['policy']=='replace')
    # Classify histories from the ranks of the four completed pairs.
    events=list(product(range(2),range(4)))
    summary={mode:Counter() for mode in ('combine','replace')}
    cross=Counter()
    for p in permutations(events):
        order=sorted(range(4),key=lambda j:max(p.index((i,j)) for i in (0,1)))
        a,b=[''.join(str(j) for i,j in p if i==q) for q in (0,1)]
        typ=''.join('e' if j in (0,3) else 's' for j in order)
        for mode in ('combine','replace'):
            if typ=='eses':outcome='low to lower' if (order[0]==0)==(order[1]==1) else 'low to higher'
            elif typ in ('eess','sees') and mode=='combine':outcome='merged'
            elif typ=='ssee':outcome='neither'
            else:outcome='one only'
            summary[mode][outcome]+=1
            if mode=='combine' and a=='0132' and b=='3102':cross[outcome]+=1
    assert summary==common['endpoints'] and cross==common['fixed_streams']
    totals['rank order checks']=sum(cross.values())
    totals['all joint orders']=sum(summary['replace'].values())
    for key,row in load('twice')['selected'].items():
        for t in ('ordinary','double beginning'):
            state=field(row[t]['trace'],'twice')
            assert state==row[t]['state']
        for entry in row['edits']:
            changed=entry['changed_at']
            pos=3 if ((changed in (0,1))==(key=='across')) else 0
            assert entry['affected']==[pos]
            for g in entry['now']:
                for i in (0,1):
                    changed_here=g['pitch']==pos and i in entry['aspects']
                    prior=4+((1 if changed in (1,3) else -1) if changed_here else 0)
                    assert g['quantities'][i]==[3,prior+2]
                    assert g['qualities'][i]==compare(2,[prior-2,2])
            totals['prior changes in twice']+=1
    for row in load('sources')['runs']:
        common_input=[dict(delivered=r) for r in row['common_input']]
        assert field(common_input,'sources')==row['common_registration']
        for case in row['cases']:
            for change in case['effects']:
                path=case['source_from_low'][:]
                if change['control']:path=[3-i for i in path]
                real=[]
                for k,pitch in enumerate(path):
                    fresh=[dict(delivered=list(r['delivered'])) for r in common_input]
                    index=next(n for n,v in enumerate(fresh) if v['delivered'][0:2]==[change['quality'],pitch] and
                               v['delivered'][2]>0 and ((n<4) if k==0 else (4<=n<12) if k==1 else n>=12))
                    fresh[index]['delivered'][2]=1 if k==2 else 2
                    s=field(fresh,'sources')
                    where=[i for i,x in enumerate(s[0][1][change['quality']]) if x in ('above','below')]
                    assert len(where)==1
                    real+=where
                    totals['individual source interventions']+=1
                assert real==change['reached'] and change['all_agree']==(len(set(real))==1)
                assert change['expected']==path[2]


def turn_rows(log):
    whole=[[],[],[],[]]
    waiting=[]
    def compact(seq):
        if not seq:return None,None
        last=seq[-1]
        if len(seq)==1:return [last,'first'],[last,None]
        old=seq[-2]
        return [last,'rise' if old<last else 'fall' if old>last else 'level'],[last,old]
    for row in log:
        i,x=row['delivery']
        if x:
            if not whole[i]:whole[i],waiting=waiting,[]
            whole[i].append(x)
        elif whole[i]:waiting,whole[i]=whole[i],[]
        historyA,historyB=compact(waiting)
        aa,bb,registered=[],[],[]
        for seq in whole:
            if not seq:
                aa.append(None);bb.append(None);registered.append(None)
                continue
            a,b=compact(seq)
            turn=len(seq)>2 and (seq[-3]-seq[-2])*(seq[-1]-seq[-2])>0
            aa.append(a+[turn]);bb.append(b+[a[-1],turn])
            registered.append([a[-1],turn])
        assert [aa,historyA]==row['A'] and [bb,historyB]==row['B'] and registered==row['now']
        totals['turn or ending deliveries']+=1


def direction():
    turn=load('turn')
    for data in turn['cases']:
        turn_rows(data['steps'])
        turn_rows(data['exchanged_input'])
        normal=0 if data['ends_first']==1 else 3
        for copy in data['copies']:
            p=[normal]
            if copy['device']=='A':
                if copy['change']=='exchange':p=[3-normal]
                elif copy['change']=='clear':p=[]
            assert p==copy['reversed_at']
            assert [j for j,r in enumerate(copy['final'][0]) if r and r[-1]]==p
            totals['interventions and controls in turn']+=1
    for raw in turn['fixed_mean']:turn_rows(raw['steps'])
    for data in load('ending')['schedules']:
        a,b=data['ordinary'],data['initial_one']
        turn_rows(a);turn_rows(b)
        assert (a[-2]['A']==b[-2]['A'])==(a[-2]['B']==b[-2]['B'])==(data['where']=='lost')
        assert (a[-2]['now']==b[-2]['now'])==(data['where']!='first')
        assert (a[-1]['now'][2]!=b[-1]['now'][2])==(data['where']=='second')


def main():
    plans={sha256(p.read_bytes()).hexdigest() for p in folder.glob('Before-*.txt')}
    assert len(plans)==10
    assert {load(p.stem)['plan'] for p in folder.glob('*.json') if p.name!='crosscheck.json'}==plans
    simultaneous()
    separate()
    joint()
    direction()
    print(json.dumps(dict(verified=totals,prior_notes=len(plans)),indent=1,sort_keys=True))


if __name__=='__main__':
    main()
