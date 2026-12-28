"""What survives from the way two earlier jobs were divided?
The assignment intervention is entirely the examiner's, on copies.
"""
from pathlib import Path
import sys,json
from itertools import product
from hashlib import sha256
from copy import deepcopy
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'original/source'))
from candidate import Ada,PLAIN
from wire import Contacts
if not __debug__:raise SystemExit('Use ordinary assertions.')
plan=sha256((root/'Before-moving-one-entry.txt').read_bytes()).hexdigest()
assert plan=='f0ecc2bb64bb1c5407d5ab39759e109acc7f77156f25460c024957dcd455fdff'
XY=(1,0,1)
X,Y,Z,T=range(4)
opening=[204,204,204,170,0,0,0,0,0,255]


def plain(v):
    return json.loads(json.dumps(v))


def earlier(v,branch,ref):
    # Recreate both first histories including the investigator's ordering.
    b=Ada(opening,'both')
    f=Contacts(10)
    for i in range(8):f.frame([((value>>i)&1,0) for value in opening])
    contacts=[]
    log=[]
    sampled=[]
    for k,selected in enumerate((([X,Y],[X]),([X],[Y,X]))[branch]):
        cover=((Z,T),(T,Z))[branch][k]
        b.start(cover,1)
        current=f.frame([(z,0) for z in [k,v,v,0]+[0]*5+[1]])
        steps=[]
        for j in selected:
            q=b.consider()
            assert j in q['menu'] and q['ask'] is not None
            chosen=current[j][-1][1]
            q.update(chosen_by_examiner=j,reply=chosen,reasons_for_choice=b.agenda(*b.borrow(cover))[j])
            steps.append(q)
            contacts.append([j,chosen])
            sampled.append(current[j])
            b.pend=j
            b.tried|=1<<j
            b.hear(chosen)
        assert not b.consider()['menu']
        steps.append(b.act())
        log.append(steps)
    assert plain(log)==ref['log'] and contacts==ref['contact_word']
    assert plain(sampled)==ref['selected_physical']
    assert (XY in b.links)==ref['link']
    return b


def cells(b):
    return [[b.read(0,i,j) for j in range(10)] for i in (8,9)]


def transfer(original):
    b=deepcopy(original)
    vals=[b.read(0,i,Y) for i in (8,9)]
    assert vals.count(None)==1
    for i,v in zip((8,9),reversed(vals)):
        for axis,row,col in ((0,i,Y),(1,Y,i)):
            b.known[axis][row]&=~(1<<col)
            b.light[axis][row]&=~(1<<col)
            if v is not None:
                b.known[axis][row]|=1<<col
                b.light[axis][row]|=v<<col
    b.build()
    for i in (8,9):
        for j in range(10):
            assert b.read(0,i,j)==b.read(1,j,i)
            assert b.read(0,i,j)==original.read(0,17-i if j==Y else i,j)
    return b


def next_job(history):
    b=deepcopy(history)
    b.start(Y,1)
    return b


def tests(current):
    out=[]
    for direct,old_vote in product((False,True),repeat=2):
        b=deepcopy(current)
        if direct:b.links[XY]=(PLAIN,)
        else:b.links.pop(XY,None)
        if not old_vote:b.mute=frozenset((0,i,b.r,-1,-1) for i in (8,9))
        r=b.consider()
        assert r['ask']==None and r['menu']==[]
        out.append(dict(allow_copy=direct,allow_precedent=old_vote,
                        final=r['forecast'],grounds=r['grounds']))
    return out


def probe(b,x,z):
    a=deepcopy(b)
    steps=[]
    for j,value in ((X,x),(Z,z)):
        d=a.act()
        assert d['ask']==j
        a.hear(value)
        steps.append(dict(**d,reply=value))
    options=tests(a)
    end=a.act()
    assert end['ask']==None
    return dict(present=[x,z],states=plain(steps+[end]),final=end['forecast'],edits=options)


def run():
    refs=json.loads((root/'original/records/binding.json').read_text())['split']
    cases=[]
    for v,group in enumerate(refs):
        pair=[earlier(v,i,ref) for i,ref in enumerate(group)]
        for branch,current in enumerate(pair):
            moved=transfer(current)
            restored=transfer(moved)
            assert vars(current)==vars(restored)
            first,other=next_job(current),next_job(pair[1-branch])
            fresh=next_job(moved)
            assert vars(fresh)==vars(other)
            left=[probe(first,x,z) for x,z in product((0,1),repeat=2)]
            right=[probe(fresh,x,z) for x,z in product((0,1),repeat=2)]
            for idx,rows in ((branch,left),(1-branch,right)):
                for newer,stored in zip(rows,group[idx]['probes']):
                    assert newer['states']==stored['states'] and newer['final']==stored['final']
                    assert newer['final']==stored['cuts'][('direct' if v==idx else 'withdrawn')+'_rows']['answer']
                assert rows[1]['final']==(None if v==idx else 1)
                assert [r['final'] for r in rows[1]['edits']]==[1,None if (idx==0 and v==0) else 1,None,None]
            assert [probe(next_job(restored),x,z) for x,z in product((0,1),repeat=2)]==left
            cases.append(dict(y=v,original_covers=group[branch]['cover_order'],source_word=group[branch]['contact_word'],
                            before=cells(current),after=cells(moved),link_before=XY in current.links,
                            link_after=XY in moved.links,identical_to_opposite_at_next_opening=True,
                            attributes_compared=sorted(vars(fresh)),restored=True,original=left,changed=right))
    return cases


if __name__=='__main__':
    print(json.dumps(dict(plan=plan,cases=run()),sort_keys=True,indent=1))
