"""Plan 24. Source and receiver are distinct. Direct replacement of a
return and removal of information about that replacement are separate."""
from itertools import product,permutations
from collections import Counter
from record import record
from expressions import TABLES
from boundaries import Raw
from passage import organise_input,FurtherContact

TEST=tuple('qruvv')
OPERATIONS={'q':(2,(0,0,0,0)),'r':(2,(0,1,0,0))}
FIRST=Raw(OPERATIONS)


def deliver(packet,device,mode='free',held=0,other=None):
    r=FurtherContact(packet)
    before=r.use()
    for seq in r.moves:
        # No natural result enters a held delivery.
        if mode in ('cut','short'):continue
        if mode in ('held','unannounced','misconnected','release'):
            value=held
        elif mode=='gap':value=None
        elif mode=='separate':value=other(seq)
        else:value=device(seq)
        connection={'held':'held','unannounced':None,'missing path':None,
                    'separate':'elsewhere','release':'held'}.get(mode,'free')
        r.receive(seq,value,connection,permit=mode!='gated')
    path=r.state()
    if mode=='release':
        for seq in r.moves:r.receive(seq,device(seq),'free')
    return dict(before=before,first=path,final=r.state())


def full(save):
    prepared=[]
    settings=[]
    for x,y,end,e in product(TABLES,TABLES,product('uv',repeat=3),(0,1)):
        if len(set(end))==1:continue
        word=tuple('qr')+end
        source=Raw({'q':(2,x),'r':(2,y)},e)
        plan=organise_input(word,source)
        prepared.append(plan)
        settings.append((x,y,e))
    record('19-plans.jsonl.gz',prepared,save=save)
    counts=Counter()
    outputs=[]
    for plan,(x,y,e) in zip(prepared,settings):
        source=Raw({'q':(2,x),'r':(2,y)},e)
        later=deliver(plan,source)
        sizes=len(plan['initial']),len(later['before']),len(later['final'][2])
        forms=[a for a,relations in later['final'][2]]
        assert (2,2,0,0) in forms
        counts['contact' if sizes[2]<sizes[1] else 'open' if sizes[2]>1
               else 'before' if sizes[0]>1 else 'initial']+=1
        outputs.append((x,y,e,later))
    assert len(outputs)==3072
    record('19-return.jsonl.gz',outputs,save=save)
    record('19-counts.json',dict(counts),save=save)
    return counts


def settings(save):
    book=organise_input(TEST,FIRST)
    almost=organise_input(TEST,FIRST,limit=2)
    larger=organise_input(TEST,FIRST,limit=None)
    assert book['attempts']==(tuple('rrv'),) and not almost['attempts']
    flipped=Raw(OPERATIONS,error=0,reverse=True)
    independent=Raw({'q':OPERATIONS['q'],'r':(2,(1,)*4)},error=1)
    # Hold all retransmissions of one distinct earlier word at its
    # actual value. Only its participation changes.
    missing=Raw(OPERATIONS,blank=(tuple('rv'),))
    earlier=organise_input(TEST,missing)
    gates=[(seq,FIRST(seq),'held' if seq==tuple('rv') else 'free')
           for seq,v in book['earlier']]
    assert all(v==out for (_,v),(k,out,status) in zip(book['earlier'],gates))
    renamed=[]
    for names,reverse in product(permutations('2134'),(False,True)):
        m=dict(zip('qruv',names))
        inv={v:x for x,v in m.items()}
        def contact(w):return FIRST(tuple(inv[t] for t in w))^int(reverse)
        p=organise_input(tuple(m[t] for t in TEST),contact)
        assert p['attempts']==(tuple(m[t] for t in 'rrv'),)
        renamed.append((names,reverse,p))
    record('19-actions.json',dict(main=book,short=almost,free=larger,
          earlier=earlier,granted=gates),save=save)
    record('19-renamed-prior.jsonl.gz',renamed,save=save)
    modes=('free','held','gap','cut','gated','misconnected','missing path',
           'unannounced','release','separate')
    states={m:deliver(book,FIRST,m,other=independent) for m in modes}
    states.update(short=deliver(almost,FIRST,'short'),broad=deliver(larger,FIRST),
                  early=deliver(earlier,FIRST),held_one=deliver(book,FIRST,'held',1),
                  false_sharing=deliver(book,independent),inverse=deliver(book,flipped))
    def final(m):return states[m]['final']
    assert all(len(final(m)[2])==2 for m in (
        'held','gap','cut','gated','missing path','unannounced','separate','short','held_one'))
    assert final('free')==final('misconnected')
    assert final('unannounced')==final('missing path')
    assert final('free')[2]==final('release')[2]==final('broad')[2]
    assert final('held')==states['release']['first']
    assert len(final('free')[2])==1
    assert final('false_sharing')==final('inverse')
    renamed_after=[]
    for names,reverse,p in renamed:
        inv=dict(zip(names,'qruv'))
        source=lambda w:FIRST(tuple(inv[t] for t in w))^int(reverse)
        direct=deliver(p,source)
        forced=deliver(p,source,'held',int(reverse))
        assert len(direct['final'][2])==1 and len(forced['final'][2])==2
        renamed_after.append((names,reverse,direct,forced))
    record('19-conditions.json',states,save=save)
    record('19-renamed-after.jsonl.gz',renamed_after,save=save)
    return {n:(len(r['before']),len(r['final'][0]),len(r['final'][2])) for n,r in states.items()}


def run(save=False):
    return settings(save),full(save)
