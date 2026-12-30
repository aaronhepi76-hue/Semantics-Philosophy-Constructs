"""Finite full-period certificates for unbounded repetition of the supplied words."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from activity import (d, F, HELD, PROBE, READS, RECEIPT, WORDS, change, delta,
                      ends, label, line, read, trace)
from bench import emit

BLOCKS=21
NAMES={'AB':'both','A':'only A','B':'only B','':'neither','absent':'no sending'}


def candidate(shape,log,first,size,blocks):
    """A period closes if every prescribed sign is preserved by its total gain."""
    words=WORDS[shape]
    assert '?' not in words[0]
    s=log[first,1].before
    y=ends(log,first+size-1,shape)
    change_over_period=delta(s,y)
    # Prefix interventions are over. Each repeat must use the same block.
    rows=[]
    for t in range(first,first+size):
        for j,w in enumerate(words,1):
            frame=log[t,j]
            if frame.action!=w or frame.actual!=frame.after:
                return
            row=[]
            for i in w.partition('?')[2]:
                ordinary=d(frame.before,i)
                if frame.values[i]!=ordinary:
                    return
                moved=change(frame.before,change_over_period)
                slope=d(moved,i)-ordinary
                bit=frame.reply(i)
                if bit!=(ordinary>0) or (slope<0 if bit else slope>0):
                    return
                row.append([i,frame.arrival[i],ordinary,bit,slope])
            rows.append([t-first,j,label(frame.actual),row])
    # Consequence tested at all later recorded steps, not an assumption.
    for t in range(first+size,blocks+1):
        rep,offset=divmod(t-first,size)
        gain={e:v*rep for e,v in change_over_period.items()}
        for j,w in enumerate(words,1):
            f=log[first+offset,j]
            g=log[t,j]
            assert g.action==w and g.after==change(f.after,gain)
            assert g.before.loads==change(f.before,gain).loads
            if j>1:
                assert g.before.pulses==f.before.pulses
    return {'starts':first,'period':size,'increases':change_over_period,'frames':rows}


def certify(shape,log,start=1,blocks=BLOCKS,maxlen=3):
    # Start after the last imposed intervention. The main experiment with
    # five sites still has the local interception in the first block.
    for first in range(start,blocks):
        for size in range(1,min((blocks-first+1)//2,maxlen)+1):
            ex=candidate(shape,log,first,size,blocks)
            if ex:
                return ex
    raise AssertionError(('no period',shape,start))


def numerator_prediction(shape,case,log):
    a='A' in case
    b='B' in case
    if shape=='same':
        x=F(1,2) if b else F(-1,2)
        z=F(-1) if a and b else F(1,2) if b else F(-1,2)
        y=F(1,2) if a else F(-1,2)
        for t in range(1,BLOCKS+1):
            h=x>0
            g=z+h+F(1,2)
            assert [read(log,t,k)[0] for k in READS[shape]]==[x,y,g]
            x,z,y=x-2*h+(g>0),z+h+(g>0),y+(y>0)
    elif shape=='number':
        plus=((1,2,0,6,5,3),(2,3,1,3,2,0),(0,-1,-5,1,0,2))
        minus=(-1,-2,-6,0,-3,-1)
        for t in range(1,BLOCKS+1):
            choice=plus[(t-1)%3] if a else minus
            nums=[F(v,2) for v in choice]+[F(2*t-1 if b else -1,2)]
            assert [read(log,t,k)[0] for k in READS[shape]]==nums
    else:
        # Before its first read S has only SC, or nothing. A and B
        # join at the first receipt only, with C as the common partner.
        positive=case!='absent'
        ts=qs=int(positive)
        sd=0
        z=0 if (a or b) else -1 if positive else -2
        b2=2*int(b)
        b3=-1 if (a and b) else -3 if b else -2
        for t in range(1,BLOCKS+1):
            gate=z>0
            values=[ts-4*sd,4*int(a and t==1),2*int(b and t==1),
                    t*int(a),z,b3 if gate else b2]
            assert (values[0]>0)==(t==1 and positive)
            hit=values[-1]>0
            ts+=int(a)+1
            qs+=F(gate,2)
            sd+=F(1,2) if gate else 1
            last=(1+int(hit))*ts-4*qs
            values.append(last)
            assert [read(log,t,k)[0] for k in READS[shape]]==values,(case,t,values)
            ts+=int(last>0)
            sd+=int(last>0)
            z=z-int(gate)+int(hit)
            b2+=2*int(hit)
            b3-=int(hit)


def examine(shape,case):
    f=trace(shape,case,BLOCKS)
    y=trace(shape,case,BLOCKS,method='low')
    assert all(v.after==y[k].after for k,v in f.items())
    numerator_prediction(shape,case,f)
    start=2 if shape=='change' else 1
    proof=certify(shape,f,start)
    key=PROBE[shape]
    companion=HELD[shape]
    pattern='110' if shape=='number' else '10'
    first=line(f,key,BLOCKS)
    second=line(f,companion,BLOCKS)
    assert first==((pattern*BLOCKS)[:BLOCKS] if key[1] in case else '0'*BLOCKS)
    assert second==str(int(companion[1] in case))*BLOCKS
    sample=[[read(f,t,k)[0] for k in READS[shape]] for t in range(1,13)]
    return dict(first=first,companion=second,numerators=sample,certificate=proof)


if __name__=='__main__':
    outcomes={shape:{NAMES[k]:examine(shape,k) for k in NAMES} for shape in WORDS}
    emit(dict(blocks=BLOCKS,positions=READS,words=WORDS,probe=PROBE,companion=HELD,
              frames='offset block, step, pulse set, intermediate records',
              intermediate='site, incoming, initial numerator, pulse, change per period',
              cases=outcomes))
