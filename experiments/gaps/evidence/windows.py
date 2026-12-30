"""Same earlier contrast, identical contact counts, altered intervals.
The subsequent use at 3 depends on a local pulse from 1.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contacts import F, blank, send, d, on, q, run, emit, twin, weighted


def x(s):
    return q(s,1,2)-q(s,1,3)


def past(a):
    assert a in (1,2)
    return run(blank(3),['12' if a==2 else '', '12', ''])


def end(before,opportunities=2):
    # Additional forced 23s are identical between histories and miss row 1.
    s=run(before,['23']*opportunities)
    trial=send(s,'13')
    send1=send(trial,'','1')
    assert x(s)==x(before) and x(trial)==x(s)-1 and d(trial,1)==x(trial)/2
    assert on(send1,1)==int(d(trial,1)>0)
    assert trial.loads==send1.loads
    receiver=send(send1,'2','3')
    present=on(send1,1)
    drive=(q(send1,2,3)-q(send1,1,3))/2
    assert d(send1,3)==drive*present
    assert q(receiver,2,3)==q(send1,2,3)+on(receiver,3)
    # Replace the delivery with a matched forced mask. No previous loads change.
    for bit in (0,1):
        delivery=send(send1,'1' if bit else '')
        assert delivery.loads==send1.loads
        z=send(delivery,'2','3')
        assert on(z,3)==int(bit and drive>0)
        if bit==present:
            assert delivery==send1 and z==receiver
    return [x(trial),d(trial,1),present,d(send1,3),on(receiver,3)],send1,receiver


def pair(before,other,allow=True):
    a=end(before)
    b=end(other)
    assert a[1].loads[2]==b[1].loads[2]
    assert a[0][2]==a[0][4] and b[0][2]==b[0][4]
    if allow:
        assert end(before,1)[0][4]==end(other,1)[0][4]==0
        assert end(before,1)[0][2]==a[0][2] and end(other,1)[0][2]==b[0][2]
    return [a[0],b[0]]


def inside():
    C=F(1,4)
    readings=[]
    for k in range(16,65):
        w=F(k,64)
        ops=weighted(C,[(w,['12'])])
        a,b=[twin(past(i),ops) for i in (1,2)]
        expected=[C*i+w-1 for i in (1,2)]
        records=pair(a,b)
        assert [r[0] for r in records]==expected
        assert [r[-1] for r in records]==[int(w>F(3,4)),int(w>F(1,2))]
        for i,s in enumerate((a,b),1):
            assert run(past(i),[C/w,'12',w])==s
            trial=ops+['23','23','13',('','1'),('2','3')]
            assert twin(past(i),trial)==end(s)[2]
        readings.append([w,C/w,*records])
    assert len([row for row in readings if row[2][-1]!=row[3][-1]])==16
    return readings


def ordered():
    out=[]
    for u,v in ((F(3,4),F(2,3)),(F(2,3),F(3,4))):
        ops=[F(1,5),'13','',u,'12','12','',v]
        history=[twin(past(i),ops) for i in (1,2)]
        records=pair(*history,allow=False)
        expected=[F(i,10)-F(1,2)+2*v-1 for i in (1,2)]
        assert [r[0] for r in records]==expected
        assert [r[4] for r in records]==[int(u<v),1]
        for i in (1,2):
            assert twin(past(i),ops+['23','23','13',('','1'),('2','3')])==end(history[i-1])[2]
        out.append([u,v,*records])
    return out


def remaining():
    out=[]
    for c in (F(1,2),F(2,3),F(3,4),F(1)):
        a,b=[twin(past(i),[F(1,4),'12','',c]) for i in (1,2)]
        records=pair(a,b)
        alternative=[]
        for i,s in enumerate((a,b),1):
            z=send(send(s,'13'),'2')
            assert d(z,1)==-(c*(1+F(i,4))-1)/2
            alternative.append(on(send(z,'','1'),1))
        if c==F(2,3):
            assert [r[2] for r in records]==[0,0] and alternative==[1,0]
        if c==F(3,4):
            assert [r[2] for r in records]==[0,1] and alternative==[1,0]
        out.append([c,*records,alternative])
    return out


def original():
    inputs=[['12','12',''],['13','13','']]
    values=[]
    for c in (F(1,4),F(1,2),F(3,4),F(1)):
        cuts=[]
        for i,h in enumerate(inputs):
            s=run(blank(3),h+[c])
            just=send(s,'3')
            first=send(s,'13')
            lost=send(first,'','1')
            assert lost.loads==first.loads
            again=run(lost,['12','12','13'])
            assert x(again)==x(s)
            cuts.append([on(send(z,'','1'),1) for z in [just,first,again]])
        assert cuts==[[1,int(2*c>1),1],[0,0,0]]
        values.append([c,*cuts])
    return values


def report():
    # A forced cue and a single optional site never write.
    def answer(s):
        return [on(run(s,[k,('','1')]),1) for k in ['2','3']]
    rows=[]
    for n in range(12):
        read=[]
        for i in (1,2):
            s=run(past(i),[F(1,4)])
            for k in range(n):
                s=run(s,['12' if k%2 else '13',F(3,4)])
            assert x(s)*4**n-F(i*3**n,4)==int(x(s)*4**n-F(i*3**n,4))
            assert sum(answer(s))==1
            read.append([x(s),answer(s)])
        rows.append([n,*read])
    return rows


if __name__=='__main__':
    emit({'receipt':['x after 13','drive at 1','1 sent','drive at 3','3 wrote with 2'],
          'inside_columns':['remaining weight','first factor','one 12','two 12s'],
          'inside':inside(),'ordered_columns':['first factor','second factor','one 12','two 12s'],
          'orders':ordered(),'further_gap_columns':['additional factor','one 12','two 12s','cue 2 alone'],
          'further_gap':remaining(),'two_uses_order':['direct cue','after 13','after adding 12 twice then 13'],
          'comparison_12_vs_13':original(),'two_cue_report':report()})
