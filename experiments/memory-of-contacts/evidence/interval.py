"""Ordinary receipt at l or h and controls on visibility and participation."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bench import emit
from blocks import one, begin, q, put, active, send, scaled, who, twelve


def picture(n,k):
    return '15' if k==n+1 else '13'


def verified(s, site, pic, c, w, *, arm='h', cut=False, before=None, omit=False):
    """Always compute pulses from field.step. Counts check the prediction only."""
    edge='6'+site
    z = one(s,pic,recipient=site,arm=arm,cut=cut,before=before,omit=omit)
    g = active(z.second,'j')
    presented = active(z.seen,'j')
    assert who(z.second)==('6j' if g else '6')
    assert presented==int(g and not cut and before is not True)
    w += int(site==arm)
    assert q(z.seen,edge)==5+c and q(z.seen,site+'j')==0
    value = scaled(z.seen,site)
    predicted = (1+presented)*(45+int(site=='h')+w+c)-12*(5+c)
    pulse = active(z.receipt,site)
    assert value==predicted and pulse==(value>0)
    assert q(z.receipt,edge)==5+c+pulse
    result=c+pulse*int(not omit)
    assert q(z.end,edge)==5+result
    # Undo only the accumulated receipt increases on this matched copy.
    other = one(put(s,edge,5),pic,arm=arm)
    assert all(a.pulses==b.pulses for a,b in zip(z.upstream(),other.upstream(),strict=True))
    assert put(z.end,edge,5)==other.end
    if arm=='l':
        standard = one(s,pic)
        assert standard.pulses()==z.pulses()
        assert twelve(standard.group,'j')==twelve(z.group,'j')
    return z,result,w,(g,presented,value,pulse)


def fixed_recipient(n):
    s=begin()
    start=2*n+1
    c=w=0
    lines=[]
    for k in range(1,start+7):
        z,c,w,read=verified(s,'l',picture(n,k),c,w)
        assert read[0] == int(k>=start)
        assert read[3] == int(start<=k<start+3)
        if k>=start:
            lines.append(list(read)+[c])
        s=z.end
    assert w==0 and c==3
    return lines


def cut_l(which):
    s=begin()
    c=w=0
    reads={}
    for k in range(1,6):
        pic=picture(0,k)
        if k==which:
            z,_,_,ordinary=verified(s,'l',pic,c,w)
            hidden,_,_,cut=verified(s,'l',pic,c,w,cut=True)
            omitted,_,_,omit=verified(s,'l',pic,c,w,omit=True)
            assert hidden.second==z.second and hidden.seen.loads==z.second.loads
            assert cut[3]==0 and ordinary[3]==omit[3]==1
            assert hidden.end==omitted.end and z.receipt.pulses==omitted.receipt.pulses
            assert put(hidden.end,'6l',q(hidden.end,'6l')+1)==z.end
            assert send(hidden.second,'6','l')==z.receipt
            reads['at_intervention']=[ordinary,cut,omit]
            for key,state,nd in [('normal',z.end,c+1),('cut',hidden.end,c),
                                 ('omit',omitted.end,c)]:
                stream=[]
                for t in range(k+1,6):
                    trial,nd,_,entry=verified(state,'l',picture(0,t),nd,0)
                    state=trial.end
                    stream.append(entry)
                assert stream[3-k][3] == int(key!='normal')
                reads[key+'_subsequent']=stream
            return reads
        nxt,c,w,_=verified(s,'l',pic,c,w)
        s=nxt.end
    raise AssertionError(which)


def against_parity():
    # A level counter and the absolute age. g is the only fresh signal.
    classes={}; samples={}
    for n in range(12):
        mode=0
        c=w=0
        s=begin()
        later=[]
        for k in range(1,35):
            z,c,w,entry=verified(s,'l',picture(n,k),c,w)
            g=entry[0]
            p=int(g and mode<2)
            assert p==entry[3]
            if p:
                mode=2 if mode==1 and k%2 else 1
            assert mode==[0,1,1,2][c]
            if k==4 and n in (0,1,2):
                classes[n]=[c,mode]
            if k>4:
                later.append(p)
            s=z.end
        if n in classes:
            samples[n]=sum(later)
    assert [samples[n] for n in (2,1,0)]==[3,1,0]
    return {'age_four_by_n_count_and_mode':classes,'later_successes':samples}


def receiver(n,total, skip=(), hide=(), ordinary_order=False, gap=0):
    """The list starts with the read in block one.
    'skip' gives 134l instead of 134h. 'hide' withholds an input only at h.
    """
    s=begin()
    c=w=0
    log=[]
    for k in range(1,total+1):
        pic=picture(n,k)
        before=k in hide if ordinary_order else None
        cut=k in hide and not ordinary_order
        arm='l' if k in skip else 'h'
        for _ in range(gap):
            s=send(s)
        step,c,w,info=verified(s,'h',pic,c,w,arm=arm,cut=cut,before=before)
        assert info[0]==int(k>=2*n+1)
        log.append([*info,c,w])
        s=step.end
    return log,s


def small():
    table={}
    for n in (1,2):
        onset=2*n+1
        series,ordinary = receiver(n,onset+5)
        assert series[onset-2][4]==0
        six=series[onset-1:]
        assert [r[2] for r in six]==[32+2*onset-8*t for t in range(6)]
        table[n]=six
        for gap in (1,2,6):
            assert receiver(n,onset+5,gap=gap)==(series,ordinary)
        assert receiver(n,onset+5,ordinary_order=True)==(series,ordinary)
        plain=begin()
        for k in range(1,onset+6):
            z=one(plain,picture(n,k),recipient='')
            assert z.end==one(plain,picture(n,k)).end
            plain=z.end
        assert put(ordinary,'6h',5)==plain
    absent,after=receiver(2,10,hide={10})
    assert absent[-1][2]==-59 and put(after,'6h',11)==ordinary
    tests=[]
    for k in range(1,11):
        seq,_=receiver(2,10,skip={k})
        assert all(z[3] for z in seq[4:9])
        assert seq[9][2]==0
        tests.append(seq[9][2])
    for pair in ({1,2},{9,10}):
        seq,_=receiver(2,10,skip=pair)
        assert seq[9][2]==-2
    return {'six_from_onset':table,'sixth_at_10_without_j':absent[-1],
            'sixth_at_10_one_W_substitution':tests}


def matched():
    data={}
    for name, pair,expected in [('late',{9,10},4), ('early',{3,4},-6)]:
        stream,s = receiver(1,11,hide=pair)
        natural = receiver(1,11,hide=pair,ordinary_order=True)
        assert natural==(stream,s)
        assert sum(v[1] for v in stream)==7
        assert stream[-1][2]==expected
        data[name]=stream
    return data


def controls(r):
    n=2+11*r
    s=2*n+1
    t=s+20+5*r
    settings={'always':set(),'only during g':set(range(1,s)),
              'only before g':set(range(s,t+1)), 'never':set(range(1,t+1))}
    out={}
    for name,when in settings.items():
        stream,_=receiver(n,t,skip=when)
        earlier=sum(x[3] for x in stream[:s-1])
        first=next(k for k,z in enumerate(stream,1) if z[0] and not z[3])
        totals=[x[2] for x in stream[s-1:first]]
        start,delta={'always':(42+24*r,8),'only during g':(34,8),
                     'only before g':(40+24*r,10),'never':(32,10)}[name]
        assert earlier==(2*r if name in ('always','only before g') else 0)
        assert totals==[start-delta*i for i in range(len(totals))]
        out[name]=[earlier,first,totals]
    return out


def shared_age(m):
    T=550*m+5
    last=11+25*25*m
    end=last+12
    data={}
    same=None
    for r in range(22*m,25*m+1):
        n=2+11*r
        begin_g=2*n+1
        s,_=receiver(n,end)
        assert sum(v[3] for v in s[:begin_g-1])==2*r
        assert all(v[0] for v in s[T:])
        assert s[T-1][0]==1
        silent=next(k for k,v in enumerate(s,1) if v[0] and not v[3])
        assert silent==11+25*r and silent>T
        assert [v[2] for v in s[begin_g-1:silent]]==[42+24*r-8*j for j in range(7+3*r)]
        for k in range(silent,end+1):
            assert s[k-1][2]==[-6,-4,-2,0,2][(k-silent)%5]
        if same is None:
            same=s[last-1:]
        assert s[last-1:]==same
        data[r]=[begin_g,s[T-1][4],silent]
    assert len(set(z[1] for z in data.values()))==3*m+1
    return {'age':T,'by_r':[ [r,*v] for r,v in data.items() ],
            'common_from':last,'common_inputs_x12_and_counts':[[x[2],x[4]] for x in same]}


def present_not_needed():
    full,s=receiver(7,15)
    cut,z=receiver(7,15,hide={15})
    assert full[-1][0]==1 and cut[-1][2]==1 and z==s
    return [full[-1],cut[-1]]


if __name__=='__main__':
    emit({'read_order':['g','presented to recipient','signed input times twelve',
                        'pulse','6 pair count if included','W participation if included'],
          'l_after_onset':{n:fixed_recipient(n) for n in (0,1,2,10,50)},
          'l_intercept_or_omit':{i:cut_l(i) for i in (1,3)},
          'l_with_clock':against_parity(),
          'h_sixth':small(),'h_count_and_age_matched':matched(),
          'h_first_miss_columns':['earlier responses','first missed block','inputs x12 to first miss'],
          'h_participation':{r:controls(r) for r in (0,1,2,5)},
          'h_equal_age_columns':['r','first g','count after common age','first miss'],
          'h_equal_age':[shared_age(m) for m in (1,2)],
          'h_would_fire_without_j_at_15':present_not_needed()})
