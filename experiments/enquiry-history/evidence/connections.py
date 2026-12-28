"""Read a mark in its circumstances. Distinguish an exercise from the use of its result."""
from pathlib import Path
import sys,json,itertools
from collections import defaultdict
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import symbols as terms
import three
from machine import path
from machine.passing import Pass
from machine.itinerary import same_call
from machine.cascade import survivors
from machine.questions import Reader
from sense import Receptor
if not __debug__:raise RuntimeError('Keep assertions enabled')
plan=three.old.clerk.sha(root/'Before-aligning-the-contacts.txt')
assert plan=='021434329ce125b44267965090bf3b0b4b7ef705014c48e90cc12ca751765156'
def observation(k):
    seq=terms.run(k,terms.old)
    points=tuple(j for j,b in seq)
    panel={name:tuple(int(name in item) for item in points)+((0,)*(3-len(points))) for name in 'PMY'}
    hold=Receptor('hold',period=3)
    for p,m in zip(panel['P'],panel['M']):
        result=hold.step(9*int(p and m))
    return dict(order=k,used=terms.answer(k,'settled'),ever={i:max(t) for i,t in panel.items()},
                activity=panel,truth=terms.truth(seq),coincidence=result)
def sort_trials(records,fields):
    def see(x,field):
        if field.startswith('ever'):return x['ever'][field[-1]]
        if field in 'PMY':return x['activity'][field]
        return x[field]
    table=[(x['used'],tuple(see(x,f) for f in fields)) for x in records]
    results=[]
    for i,x in enumerate(records):
        reader=Reader(table)
        q=reader.consider()
        history=[]
        for j in q:
            if reader.state!='waiting':break
            reader.answer({j:table[i][1][j]})
            history.append([fields[j],reader.action])
        results.append([reader.state,reader.action,history])
    return dict(fields=fields,replies=results)
def align():
    items=[observation(k) for k in terms.orders]
    exercises=[sort_trials(items,t) for t in [('P','M'),('P','Y'),('Y','M'),('everP','everM','everY'),
                         ('M','truth'),('P','truth'),('Y','truth'),('coincidence',)]]
    # Simulate an unknown delay of one step in M. No guessed alignment is
    # supplied to the reader. Keep enough space to retain any last pulse.
    late={}
    for x in items:
        for delay in (0,1):
            v=x['activity']
            key=v['P']+(0,), (0,)*delay+v['M']+(0,)*(1-delay)
            late.setdefault(key,[]).append([x['order'],delay,x['used']])
    failures=[(key,w) for key,w in late.items() if len({x[2] for x in w})>1]
    return dict(items=items,reader=exercises,unknown_delay=failures)

# The apparatus combines two old results. No change is made to the old
# membership of P,M,Y, the commands, press or eventual actual order.
class Two(Pass):
    def __init__(self,names,route,cut):
        super().__init__()
        self.names=names
        self.place=0
        self.route=route
        self.cut=cut
        self.exercise=[]
    def apply(self,origin,op,panel,handles):
        if not (origin[0]=='resume' and origin[2]==() and origin[-1]==(True,(2,),(0,))):
            return super().apply(origin,op,panel,handles)
        assert three.short(panel,self.names)=='PYM' and handles==()
        self.place+=1
        way=self.route[self.place-1]
        supplied={}
        # Both are evaluated in the order used for the cross in three.
        for key,part in [('Y',(panel[0],panel[1])),('M',(panel[0],panel[2]))]:
            verdict=op(part,handles)
            assert verdict==('inseparable',(),())
            self.exercise.append((self.place,'P'+key,verdict))
            name=str(self.place)+key
            supplied[key]=('agreement',(),()) if name in self.cut else verdict
        if way in ('Y','M'):return supplied[way]
        if way=='E': # Either surviving result suffices.
            return supplied['Y'] if supplied['Y'][0]=='inseparable' else supplied['M']
        if way=='G': # The group as a whole separately supplies the answer.
            return op(panel,handles)
        raise ValueError(way)
def case(prompt):
    packet=three.old.cases[17][-1]
    names=three.labels(packet)
    ask=packet['dialog'][0][0]
    live,_=survivors(None,ask)
    job=live,tuple(ask['handles']),same_call(live)
    experiments=[]
    both=[''.join(mask) for mask in itertools.product('YM',repeat=3)]
    tests=[(str(i)+w,) for i in range(1,4) for w in 'YM']+[('2M','2Y')]
    for route in [*both,'YEY','YGY']:
        actions=[]
        for cut in [(),*tests]:
            reps=[]
            for rule in prompt.adopted:
                tape=Two(names,route,cut)
                trial=path.direction(rule,job,prompt.library.pages,tape)
                assert tape.place==3
                request=[three.short(e[2][0],names) for e in tape.events if e[0][0]=='request']
                assert request in ([],['XP'])
                present=int(bool(request))
                assert (trial==((), 'undecided'))==bool(present)
                assert (trial==(((),),'blocked'))==(not bool(present))
                reps.append(dict(compared=tape.exercise,earlier_question=present,proposal=trial))
            assert reps[0]==reps[1]==reps[2]
            actions.append(dict(interrupt=cut,**reps[0]))
        assert actions[0]['earlier_question']==1
        experiments.append(dict(route=route,trials=actions))
    assert len({str(t['trials'][0]) for t in experiments})==1
    return experiments
def test(experiments,count,title,include,*,all_routes=False,change=False):
    # The routing alternatives and their implications are the design.
    # The previous recipient makes its own field requests on these rows.
    rows=[];index=[]
    for old in experiments[:count]:
        for test in (experiments[:count] if change else [old]):
            status=old['route'] if all_routes else old['route'][1]
            reports=tuple(test['trials'][i]['earlier_question'] for i in include)
            rows.append((status,reports))
            index.append((old['route'],test['route']))
    details=[]
    names=['+'.join(experiments[0]['trials'][i]['interrupt']) or 'intact' for i in include]
    for j,loc in enumerate(index):
        r=Reader(rows)
        ready=r.consider()
        before=[names[i] for i in ready]
        actual=[]
        for i in ready:
            if r.state!='waiting':break
            v=rows[j][1][i]
            actual.append([names[i],v])
            r.answer({i:v})
        details.append(dict(where=loc,request=before,read=actual,issued=r.action,state=r.state))
    return dict(setting=title,fields=names,table=rows,tests=details)
def main():
    exp=case(three.prepared())
    tasks=[
     test(exp,8,'intact',[0]),test(exp,8,'single cuts',range(7)),
     test(exp,8,'all three internal routes',range(7),all_routes=True),
     test(exp,8,'order can change',range(8),change=True),
     test(exp,10,'possible other sources',range(7)),
     test(exp,10,'joint cut too',range(8))]
    unfaithful=[]
    for x in tasks[1]['tests']:
        k=x['where'][0]
        for old in ('Y','M'):
            if old!=k[1]:unfaithful.append(dict(earlier=old,copy=k,issued=x['issued']))
    print(json.dumps(dict(plan=plan,alignment=align(),exercises=exp,
         questions=tasks,if_trusted_incorrectly=unfaithful),sort_keys=True,separators=(',',':')))
if __name__=='__main__':main()
