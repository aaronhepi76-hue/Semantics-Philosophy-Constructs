"""Compare four histories on common contacts. No conditional schedule selection."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from activity import (INITIAL, WORDS, F, READS, change, contact, d, label,
                      blank, exclude, read)
from bench import emit, q, total
from period import certify

COLUMNS = ('', 'A', 'B', 'AB')
EDGES = ('AB', 'AC', 'AS', 'BC', 'BS', 'CS')
LONG = 'C S?B C C?B C S?A C C?S B C?A S C?A C B?A AS S?B AB BC'.split()
OTHER = 'C C?B C S?A BC AC?S SAB A S?B A AB?S'.split()
SCHEDULES = {
    'ordinary': WORDS['same'],
    'joint': LONG,
    'short': OTHER,
}
CHANGES = {
    'C at 8': {8:'C'},
    'C at 14': {14:'C?A'},
    'C at 8 and 14': {8:'C',14:'C?A'},
    'S at 7': {7:'S'},
    'C at 9': {9:'C'},
    'S at 7 and C at 9': {7:'S',9:'C'},
}
for key,updates in CHANGES.items():
    SCHEDULES[key]=[updates.get(j,w) for j,w in enumerate(LONG,1)]
# Twice the predicted signed numbers. Used only after running contacts.
PREDICTIONS = {
    2: [-1,-1,1,1], 4: [-1,-1,3,3], 6: [-1,1,-1,1],
    8: [-4,0,0,2], 10: [-1,3,-1,0], 12: [2,-4,2,-3],
    14: [-5,-1,-5,3], 16: [1,1,1,-1],
}
SMALL = {6:[-2,6,-4,3],9:[0,0,4,1],11:[1,-8,5,-3]}
BLOCKS = 12


def values(s):
    return [q(s,*edge) for edge in EDGES]


def trio(s):
    return [d(s,'B','C'),d(s,'B','A'),d(s,'A','C')]


def walk(receipt, word, low=False, edits=None, cuts=None):
    cuts=cuts or {}
    edits=edits or {}
    s=blank(4)
    for j,w in enumerate(INITIAL['same'],1):
        if j==5 and low:
            w='S?'+receipt if receipt else 'S'
        arrival=('S',exclude('AB',receipt)) if j==5 and not low else None
        s=contact(s,w,arrival).after
    assert set(label(s))==set('S'+receipt)
    start=s
    f={}
    for t in range(1,BLOCKS+1):
        for j,w in enumerate(word if t==1 else WORDS['same'],1):
            frame=contact(s,w,cuts.get((t,j)),edits.get((t,j)))
            f[t,j]=frame
            s=frame.after
    return start,f


def current(f):
    return f[1,max(j for t,j in f if t==1)].after


def rows(f,t):
    return [[j,i,x,v.reply(i)] for (u,j),v in f.items()
            if u==t for i,x in v.values.items()]


def summary(f):
    out=certify('same',f,start=2,blocks=BLOCKS)
    s=current(f)
    return dict(q=values(s),last=label(s),triple=trio(s),
                totals=[total(s,i) for i in 'ABCS'],
                first=rows(f,1),later=[rows(f,t) for t in range(2,7)],
                period=[out['starts'],out['period']],increases=out['increases'])


def compare(receipt):
    standard=SCHEDULES['ordinary']
    i=int('A' in receipt)
    j=int('B' in receipt)
    index=COLUMNS.index(receipt)
    start,base=walk(receipt,standard)
    boundary=current(base)
    tests={}
    data={}
    for name,word in SCHEDULES.items():
        same,f=walk(receipt,word)
        low,v=walk(receipt,word,True)
        assert start==same==low and f==v
        final=current(f)
        if name in ('ordinary','joint','short'):
            t={'ordinary':0,'joint':i*j,'short':F(i,2)}[name]
            gains=[q(final,*e)-q(start,*e) for e in EDGES]
            assert gains==[1+t,1-t,1+i,1+j,1+j-t,t]
            assert all(total(final,k)==total(boundary,k) for k in 'ABCS')
            assert (final.loads==boundary.loads)==(t==0)
            assert (f[2,1].after==base[2,1].after)==(t==0)
            x,z,a=trio(final)
            assert x==F(-1,2) and a==F(4*i-1,2)+3*t
            for r in range(2,BLOCKS+1):
                b,u=x>0,a>0
                g=z+b+F(1,2)
                assert [n[2] for n in rows(f,r)]==[x,a,g]
                follow=j if name=='ordinary' else j*(1-i)
                assert [n[3] for n in rows(f,r)]==[follow*(r%2),i,follow]
                x,z,a=x-2*b+(g>0),z+b+(g>0),a+u
            expected={'ordinary':{},'joint':PREDICTIONS,'short':SMALL}[name]
            for step,nums in expected.items():
                assert list(f[1,step].values.values())==[F(nums[index],2)]
        tests[name]=f
        data[name]=summary(f)
    g=tests['joint']
    assert current(g).pulses!=boundary.pulses
    for name in CHANGES:
        f=tests[name]
        c='C at 14'==name or 'C at 9'==name
        # Only CS can be left over for these two single changes.
        if c or name in ('S at 7 and C at 9','C at 8 and 14'):
            expected=change(boundary,{'CS':int(c)*i*j})
            assert current(f).loads==expected.loads
            for t in range(2,BLOCKS+1):
                assert rows(f,t)==rows(base,t)
            if not c:
                assert f[2,1].after==base[2,1].after
        else:
            assert name in ('S at 7','C at 8')
            assert current(f).loads==change(current(g),{'CS':-i*j}).loads
            for t in range(2,BLOCKS+1):
                assert rows(f,t)==rows(g,t)
        if word14:=CHANGES[name].get(14):
            assert word14=='C?A' and f[1,14].reply('A')==g[1,14].reply('A')==i*j
        if 9 in CHANGES[name]:
            assert f[1,10].values['A']==F(4*i-1,2)
        if 7 in CHANGES[name]:
            assert f[1,8].values['S']==0
    return data, tests


def replacement(word, k, contact_spec):
    return word[:k-1]+[contact_spec]+word[k:]


def probe(s, words):
    result=[]
    for w in words:
        frame=contact(s,w)
        result.append([w,label(frame.after),frame.values])
        s=frame.after
    return result


def controls():
    tests={}
    for tag,step,edge,source,dest in [('S',8,'CS','C','S'),('A',14,'AB','C','A')]:
        for typ in ('keep','no pulse','no increase','restore'):
            cut={(1,step):(source,dest)} if typ=='no pulse' else {}
            edits={(1,step):{edge:-1}} if typ in ('no increase','restore') else {}
            if typ=='restore':
                edits[1,step+1]={edge:1}
            _,f=walk('AB',LONG,cuts=cut,edits=edits)
            tests[tag+' '+typ]=f
        before=tests[tag+' keep']
        missed=tests[tag+' no pulse']
        cancel=tests[tag+' no increase']
        restore=tests[tag+' restore']
        assert before[1,step].after.pulses==cancel[1,step].after.pulses
        assert missed[1,step].after.pulses!=cancel[1,step].after.pulses
        assert missed[1,step].after.loads==cancel[1,step].after.loads
        assert missed[1,step+1].after==cancel[1,step+1].after
        assert restore[1,step+1].after==before[1,step+1].after
        if step==8:
            assert all(before[k].values==cancel[k].values for k in before)
        else:
            assert before[1,16].values['B']==F(-1,2)
            assert cancel[1,16].values['B']==F(1,2)

    _,tests['both gains']=walk('AB',replacement(LONG,16,'SB'))
    _,tests['neither gain']=walk('AB',replacement(LONG,16,'S'),edits={(1,14):{'AB':-1}})
    for key,x,z,a,first in (('A no increase',-1,2,7,3),('both gains',1,-2,9,2),
                             ('neither gain',-3,0,7,4)):
        f=tests[key]
        assert trio(current(f))==[F(v,2) for v in (x,z,a)]
        assert next(t for t in range(2,BLOCKS+1) if f[t,2].reply('B'))==first
        assert f[2,8].reply('B')==1

    beyond=[]
    for kind,s,b in [('keep',-1,F(1,2)),('no increase',1,0)]:
        past=tests['S '+kind][1,8].after
        p=probe(past,['AC?S','?B'])
        assert [p[0][2]['S'],p[1][2]['B']]==[s,b]
        beyond.append(p)
    return {k:summary(f) for k,f in tests.items()},beyond


def examine():
    main={}
    probes={}
    for key in COLUMNS:
        record,logs=compare(key)
        main[key or 'none']=record
        if key=='A':
            for word,expected in ((['BC','A','?B'],[F(1,2),-1]),
                                  (['A','?C'],[F(-1,2),1]),
                                  (['B','?A'],[F(3,2),0])):
                p=[probe(current(logs[n]),word) for n in ('joint','short')]
                assert [a[-1][2][word[-1][-1]] for a in p]==expected
                probes[' '.join(word)]=p
    diag,changed=controls()
    return dict(edges=EDGES,totals='ABCS',triple='x,z,a at entry to round two',
                read='position, recipient, signed numerator, response',
                period='first certified round and length in rounds',
                opportunities=SCHEDULES,cases=main,both_reached=diag,
                probes_joint_then_short=probes,
                changed_continuation_CS_then_cancelled=changed)


if __name__=='__main__':
    emit(examine())
