"""Repeat the previously issued orders and vary what the comparison reads on copies."""
from pathlib import Path
from hashlib import sha256
from copy import copy,deepcopy
from contextlib import contextmanager
from collections import Counter
import json,sys
if not __debug__: raise SystemExit('Enable assertions.')
here=Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from prior_inputs import check_inputs
check_inputs()
shop=here/'earlier/shop'
assert sha256((here/'Before-the-clerk.txt').read_bytes()).hexdigest()=='198c0b24a87e3c2ee2834142063a172bcf95103f510fcd1feaf6f9093cfd886e'
for name,digest in {'clerk.py':'05f231138b9bef42b91536688eda951ab01ff5b47f3133f9f9ff96dd06dae1e3',
  'inquiry.py':'20d4602e947d32f24d8e394a670cc110eab5848ccb56f15df01ccf9342c5fe9e',
  'shop.py':'121f0f3d2b549bf0661f532b1db015285a0296e7f83bab7f76fdfbd278eabe85',
  'demo.py':'3e1d317beb1c893f2c824362086818a810a5aaad151094bbd2875b0f447fe285',
  'worker.py':'69c98e63997c6a4e918838576f0e25f835e5472b228a2cd80cb849e10e9b4289',
  'record.json':'36323d207ca8ff40117ff67e7c7e8d15375a848dc712715c2cba19e7995840e5'}.items():
    assert sha256((shop/name).read_bytes()).hexdigest()==digest
sys.path.insert(0,str(shop))
import inquiry,clerk,demo
from shop import book,device,read,WATER,ARM,DRY,order,PORTS
from inquiry import Review,combine
from clerk import as_opened,imagine,docket,release,bind
def plain(o):return json.loads(json.dumps(o))
ordinary=clerk.plan
def signature(rec):return {k:v for k,v in rec.items() if k!='assessment'}
@contextmanager
def alter(mode,counts,distinguish=None):
    assert clerk.plan is ordinary and inquiry.plan is ordinary
    def comparison(ports,job,proof,draft):
        if mode=='omit':used={}
        elif mode=='reverse':used={k:1-v for k,v in draft.items()}
        else:used=draft
        response=ordinary(ports,job,proof,used)
        if len(proof)==1 and proof[0]:
            for key,value in used.items():
                assert response['assessment'][key]['standing']==(
                    'survives' if response['now'].get(key)==value else 'fails')
            counts['single_group_calls']+=1
        if distinguish is not None:
            # A deliberate new distinction supplied only in this positive control.
            # It is connected at the per-group comparison inside Review.decide.
            assert len(proof)==1
            response['assessment'][WATER]['standing']=(
                'fails' if distinguish in proof[0] else 'survives')
        return response
    try:
        inquiry.plan=comparison
        if distinguish is None:clerk.plan=comparison
        yield
    finally:
        inquiry.plan=clerk.plan=ordinary

def provider(kind,requests):
    def ask(q):
        s=q['start']
        for key in q['keys']:s=device(s,key,kind)
        bit=read(s,q['port'])
        requests.append(dict(committed=plain(q),received=bit))
        return bit
    return ask
def facts(request):
    return {k:v for k,v in request['committed'].items() if k!='uses'}|{'answer':request['received']}
def repeat(kind,mode,base,saved):
    cnt=Counter()
    review=copy(base)
    # Review replaces, never mutates, the pool list.
    before={}
    result=[]
    with alter(mode,cnt):
        for j,(state,job) in enumerate(demo.days(kind),1):
            requests=[]
            if j==1:space=as_opened(base.book)
            elif j==2:space=imagine(base.book,'narrow')
            else:
                space=review.decide(job,provider(kind,requests),retain=True)
                before[j]=copy(review)
            result_record=plain(docket(base.book,job,space))
            r=result_record['response']
            extra=read(state,r['ask']) if r['ask'] else None
            issued=release(r,extra)
            old=saved[j-1]
            assert [facts(x) for x in requests]==[facts(x) for x in old['tests']]
            assert job==old['job'] and extra==old.get('reading')
            assert result_record['draft']==old['before_reading']['draft']
            assert signature(r)==signature(old['before_reading']['response'])
            assert issued==old['issued']
            if mode=='ordinary':
                assert requests==old['tests'] and r==old['before_reading']['response']
            cnt['requests']+=len(requests)
            cnt['changed_descriptions_of_test']+=sum(u!=v for u,v in zip(requests,old['tests']))
            cnt['changed_written_assessments']+=int(r!=old['before_reading']['response'])
            result.append(dict(day=j,job=job,tests=requests,models=space.models,**result_record,
                                    extra=extra,issued=issued))
    return dict(counts=dict(cnt),orders=result),before

def force(base,stages,kind):
    # Try the real surviving groups before trying a pair from the original pool.
    for j in [3,4,5,6,7,0]:
        original=stages[j] if j else base
        job=demo.days(kind)[max(j,3)-1][1]
        mark=job['first'][1]
        examples={}
        for model,g in original.pool:
            match=frozenset(s for s in g if int(s[0])==mark)
            if not match:continue
            safe=ordinary(PORTS,job,[match],{ARM:mark,WATER:mark})
            look=json.dumps(signature(safe),sort_keys=True)
            if look in examples:
                previous,pm,pg=examples[look]
                if previous!=match:
                    pair=[(pm,pg),(model,g)]
                    witness=sorted(previous ^ match)[0]
                    break
            else:examples[look]=(match,model,g)
        else:continue
        part=copy(original)
        part.pool=original.pool if j else pair
        probes=[]
        for term in [None,witness]:
            requests=[]
            with alter('ordinary',Counter(),term):
                space=part.decide(job,provider(kind,requests),retain=False)
            probes.append(dict(tests=requests,remaining=space.models))
        assert len(probes[0]['tests'])==0 and probes[1]['tests']
        return dict(pool_after_day=j,extra_distinction=witness,orders=probes,
            explanation='The extra distinction was inserted by the examiner.')
    raise AssertionError('no eligible pair')

def controls(base,kind):
    draft=order(1)
    live=base.space
    cases={}
    for name,space in [('openings',as_opened(base.book)),('all_live',live)]:
        d=docket(base.book,draft,space)
        cases[name]=d
    assert cases['openings']['draft']==cases['all_live']['draft']
    assert cases['openings']['response']['now']=={ARM:1,WATER:1}
    assert cases['all_live']['response']['now']=={ARM:1}
    selected=imagine(base.book,'narrow')
    d=docket(base.book,draft,selected)
    assert d['response']['ask']==DRY
    b=deepcopy(d['response'])
    b['cases']['0'][WATER]^=1
    assert release(b,0)!=release(d['response'],0) and release(b,1)==release(d['response'],1)
    return dict(frames=cases,correct_branch=release(d['response'],0),
                changed_branch=release(b,0),unchanged_branch=release(b,1))

def study():
    recorded=json.loads((shop/'record.json').read_text())
    replay=demo.cases()
    assert replay==recorded
    data={}
    for kind,record in zip(('turn','fill'),recorded):
        base=Review(book(kind))
        results={}
        for mode in ('ordinary','omit','reverse'):
            v,old=repeat(kind,mode,base,record['turns'])
            if mode=='ordinary':stages=old
            assert all(stages[j].pool==old[j].pool for j in old)
            results[mode]=v
        data[kind]=dict(orders=results,positive=force(base,stages,kind),
                        changes=controls(base,kind),retained_pools_equal=True)
    return data
if __name__=='__main__':
    print(json.dumps(study(),sort_keys=True,indent=2))
