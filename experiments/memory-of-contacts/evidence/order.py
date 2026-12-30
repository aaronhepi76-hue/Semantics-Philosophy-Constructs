"""Can all earlier pulses and increases at j agree? Same external counts and future."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from itertools import combinations
from bench import emit
from study import intercept
from blocks import (one, begin, row, scaled, counts, twelve, who, active, F, put, q, send,
                    edges, NAMES)
A, B = '19','12'


def scan(word):
    s = begin()
    i = u = w = 0
    pulses,trace = [],[]
    for p in word:
        step = one(s,p)
        signal = active(step.sent,'2')
        b = twelve(step.cue,'2')
        o = twelve(step.cue,'o')
        if p==A:
            assert signal and o>0 and who(step.sent)=='258o'
            assert b == F(32,5)+6*(i-u)+2*w
            i += 1
        else:
            assert p==B and o==-2*i and who(step.sent) in ('58','258')
            assert b == -F(39,5)+3*i-9*u+w
            u += 1
            w += signal
        for t in step.upstream():
            trace.append((active(t,'j'),row(t,'j')))
        pulses.append(step.pulses())
        s = step.end
    assert sum(p for p,g in pulses)==counts(s,len(word))[0]
    return s,w,pulses,trace


def delta(w):
    v=F(w,2)
    return {'25':str(v),'28':str(v),'58':str(-v)}


def transplant(s, z, names):
    for name in names:
        s = put(s,name,q(z,name))
    return s


def family(h):
    key=None
    records=[]
    elapsed=22*h+1
    for d in range(h+1):
        past = A*(4*h)+B+A*(6*d)+B*(4*h-1)+A*(6*(h-d))+B*(8*h+1)
        pictures = tuple(past[k:k+2] for k in range(0,len(past),2))
        assert len(pictures)==elapsed and pictures.count(A)==10*h
        s,w,schedule,trace = scan(pictures)
        assert schedule==[(int(t<=4*h),int(t>8*h)) for t in range(1,elapsed+1)]
        assert w == 3*(4*h+6*d)//8
        if key is None:
            key=(s,w,trace)
        else:
            assert trace==key[2] and edges(key[0],s)==delta(w-key[1])
        L=(60*h-2-10*w + 19)//20
        assert 1<=L<=3*h
        near = []
        for r in range(3*h+1):
            step = one(s,A)
            d2 = twelve(step.cue,'2')
            assert d2==F(2,5)-12*h+2*w+4*r+2*max(0,r-L)
            assert who(step.sent)==('58o' if r<L else '258o')
            assert step.pulses()==(int(r<L),1)
            assert active(step.picture,'4')
            if r==0:
                assert scaled(step.sent,'j')==18+elapsed-12*h
            if r in (L-1,L):
                near.append([str(d2),scaled(step.sent,'j')])
            s=step.end
        records.append([d,w,L,*near])
    assert len({rec[2] for rec in records})==h+1
    return {'blocks':elapsed,'contacts_at_j_compared_per_history':elapsed*8,'suffix_length':3*h+1,
            'last_success_and_first_silence':records}


def terminal(s):
    block = one(s,A)
    return [str(twelve(block.cue,'2')),who(block.sent),scaled(block.sent,'j'),
            who(block.picture),int(q(block.end,'4j')-q(s,'4j'))]


def local(s,block):
    """Intervene on separate inputs after the sender changes. Preserve the rest."""
    state = block.sent
    without = intercept(state,'2')
    variants = {}
    for case,to4,toj in (('pass',state,state),('cut at j',state,without),
                         ('cut at 4',without,state),('cut at both',without,without)):
        responds = ('4' if active(send(to4,'','4'),'4') else '')+(
                    'j' if active(send(toj,'','j'),'j') else '')
        answer = send(state,responds)
        if case=='pass':
            assert answer == block.picture
        assert active(answer,'4')
        assert active(answer,'j') == (not active(toj,'2'))
        variants[case]=[str(twelve(to4,'4')),scaled(toj,'j'),who(answer),
                        int(q(answer,'4j')-q(s,'4j'))]
    changed = state
    for a in NAMES.replace('j',''):
        changed = put(changed,'j'+a,q(changed,'j'+a)+1)
    assert twelve(changed,'j')==twelve(state,'j')
    assert active(send(changed,'','j'),'j')==active(block.picture,'j')
    return variants


def small():
    prefix = [(A,A,B,B,A,A,A,A), (A,A,B,A,A,A,A,B)]
    records = [scan(x+6*(B,)) for x in prefix]
    assert [r[1] for r in records]==[0,1]
    assert records[0][2:]==records[1][2:]
    left,right = [r[0] for r in records]
    assert edges(left,right)==delta(1)
    nxt = [one(s,A) for s in (left,right)]
    assert [twelve(z.cue,'2') for z in nxt]==[F(-28,5),F(-18,5)]
    assert all(z.pulses()==(1,1) for z in nxt)
    assert all((active(x,'j'),row(x,'j'))==(active(y,'j'),row(y,'j'))
               for x,y in zip(nxt[0].upstream(),nxt[1].upstream(),strict=True))
    low,high=[z.end for z in nxt]
    assert edges(low,high)==delta(1)
    assert terminal(low)[0]=='-8/5' and terminal(high)[0]=='2/5'
    transfers={}
    for key,s,z,base,direction in [('lower',low,high,-F(8,5),1),('higher',high,low,F(2,5),-1)]:
        effects = {}
        for n in range(4):
            for subset in combinations(('25','28','58'),n):
                changed=transplant(s,z,subset)
                value=terminal(changed)
                predicted=base+direction*sum(v in subset for v in ('25','28'))
                assert F(value[0])==predicted and ('j' in value[3])==(predicted<=0)
                effects[' '.join(subset) or 'unchanged']=value
                if n==3:
                    assert changed==z
        new_j=transplant(s,z,['j'+a for a in NAMES if a!='j'])
        assert new_j==s
        transfers[key]=effects
    absent=put(low,'26',q(low,'26')+1)
    assert terminal(absent)==terminal(high)
    return {'prefix_pictures':prefix,'common_suffix':[B]*6+[A,A],
            'identical_contacts_at_j_before_last_picture':15*8,
            'p_and_g_before_last_picture':records[0][2]+[nxt[0].pulses()],
            'different_strengths_before_final_block':edges(low,high),
            'penultimate':[terminal(s) for s in (left,right)],'final_transfers':transfers,
            'different_absent_partner_on_lower':terminal(absent),
            'local_inputs_columns':['D4','Dj','picture pulses','added 4j'],
            'local_inputs_on_higher':local(high,one(high,A))}


if __name__=='__main__':
    emit({'units':'All inputs are signed totals times twelve.',
          'note':'A is 19, B is 12. Only pulses and changes at j, not its incoming sets, are matched.',
          'small_columns':['D2','senders','Dj','picture pulses','added 4j'],
          'small':small(),
          'family_columns':['d','B responses w','successes L',
                            'last successful A [D2,Dj]','first missed A [D2,Dj]'],
          'family':{h:family(h) for h in (1,2,3,8,17,32)}})
