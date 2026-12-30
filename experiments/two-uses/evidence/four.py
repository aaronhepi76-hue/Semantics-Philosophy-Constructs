"""One arrival in two four-site preparations. Applications are prescribed externally."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bench import (F, State, active, blank, d, delta, emit, exclude, force, give,
                   intercept, label, q, transplant)

HALF=F(1,2)
EFFECT={'both':'AB','without':'','no-A':'B','no-B':'A','neither':'',
        'drop-A':'B','drop-B':'A','drop-both':'','drop-shared':''}
WHO={'both':'AB','without':'','no-A':'B','no-B':'A','neither':''}
LOSS={'drop-A':'A','drop-B':'B','drop-both':'AB','drop-shared':''}
U={'A':('RA','KB','KB'),'B':('RB','KA','KA')}
P=('BS','AC')
Q=('AS','BC')


def prepare(case='both',coupled=True,low=False):
    yes=case!='without'
    before=('SAB','AB','AB') if coupled else ('ABC',)
    s=force(blank(4),*before,'SC' if yes else '','A')
    pulse=give(s,'','S')
    assert label(pulse)==('S' if yes else '') and pulse.loads==s.loads
    expected_sender=(HALF if yes else -HALF) if coupled else int(yes)
    assert d(s,'S')==expected_sender
    partner='C' if coupled else 'S'
    arrived=WHO.get(case,'AB')
    stop=exclude('AB',arrived) if yes else ''
    unedited=give(pulse,partner,'AB')
    cut=intercept(pulse,partner,'AB','S',stop)
    actual=give(pulse,partner,exclude('AB',stop))
    assert actual==cut
    receipt=actual if low else cut
    assert all(active(receipt,i)==int(i in arrived) for i in 'AB')
    assert intercept(pulse,partner,'AB','S','')==unedited
    # The positive sender acted before the local deletion.
    if case in LOSS:
        changes=['AB'] if case=='drop-shared' else [i+partner for i in LOSS[case]]
        receipt=transplant(unedited,pulse,changes)
        assert transplant(receipt,unedited,changes)==unedited
        assert receipt.pulses==unedited.pulses
    end=force(receipt,'AS','BS') if coupled else receipt
    cue='S' if coupled else 'C'
    vals=tuple(d(end,i,cue) for i in 'AB')
    expected=tuple(HALF if i in EFFECT[case] else 0 if case in LOSS else -HALF
                   for i in 'AB')
    assert vals==expected
    return end,(d(s,'S'),label(pulse),label(receipt),delta(pulse,receipt),vals)


def application(s,i,coupled=True,how='actual'):
    j=exclude('AB',i)
    source='S' if coupled else 'C'
    high=j+'C' if coupled else 'S'
    prev=give(s,source)
    ordinary=give(prev,high,i)
    no=give(prev,high)
    withheld=intercept(prev,high,i,source,i)
    assert withheld==no
    if how=='actual':
        end=ordinary
    elif how in ('force','low'):
        end=give(prev,high+i) if how=='force' else no
    elif how=='block':
        end=withheld
    elif how=='replace':
        end=State(ordinary.pulses,no.loads)
    elif how=='erase':
        end=State(ordinary.pulses,prev.loads)
    elif how=='one':
        assert coupled
        end=transplant(ordinary,prev,[i+'C'])
    else:
        raise ValueError(how)
    bit=active(end,i)
    if how=='actual':
        assert bit==int(d(prev,i)>0)
        assert d(end,i,source)==d(prev,i)+bit
        assert d(end,j,source)==d(prev,j,source)+int(coupled)
        assert q(end,i,'C' if coupled else 'S')-q(s,i,'C' if coupled else 'S')==bit*(HALF if coupled else 1)
    # Record the effective numerator under interception. Under forced intensities
    # the ordinary input is still present but its sign does not select the pulse.
    return end,(0 if how=='block' else d(prev,i),bit)


def unit(s,name):
    if name[0]=='R':
        return application(s,name[1])
    if name[0]=='K':
        i=name[1]
        t=give(s,i+'SC')
        assert d(t,i,'S')-d(s,i,'S')==-HALF
        j=exclude('AB',i)
        assert d(t,j,'S')==d(s,j,'S')
        return t,None
    return give(s,name),None


def apply(s,sequence):
    history=[]
    for name in sequence:
        s,read=unit(s,name)
        if read is not None:
            history.append((name,)+read)
    return s,history


def mixed(s,coupled,word,expected):
    history=[]
    for i in word:
        initial=s
        s,read=application(s,i,coupled)
        no,blocked=application(initial,i,coupled,'block')
        assert blocked==(0,0) and (s==no)==(not read[1])
        if coupled:
            s,_=apply(s,U[i][1:])
        for j in 'AB':
            src='S' if coupled else 'C'
            assert d(s,j,src)==d(initial,j,src)+(j==i)*read[1]
        assert read[1]==(i in expected)
        history.append(read)
    return s,history


def prepare_report():
    out={}
    for coupled in (False,True):
        name='coupled' if coupled else 'simple'
        report=out[name]={}
        for case,enabled in EFFECT.items():
            s,row=prepare(case,coupled)
            assert prepare(case,coupled,True)[0]==s
            # The first two examples, each order, and an unequal long run.
            examples=[]
            for word in ('ABBA','BAAB','A'*41+'B'+'A'*3+'B'*37):
                t,h=mixed(s,coupled,word,enabled)
                samples=h if len(h)<6 else [h[k] for k in (0,40,41,45,-1)]
                examples.append([word,samples])
            # Check signs of the two contributions to each future input.
            slopes=[]
            for i in 'AB':
                t,h=mixed(s,coupled,i,enabled)
                src='S' if coupled else 'C'
                terms=[d(t,j,src)-d(s,j,src) for j in 'AB']
                assert terms==[int(j==i and j in enabled) for j in 'AB']
                slopes.append(terms)
            report[case]=[row,slopes,examples]
        for a,b in [('no-A','no-B'),('drop-A','drop-B')]:
            assert sum(report[a][0][3].values())==sum(report[b][0][3].values())
        if coupled:
            assert prepare('both',True)[0].loads[0][3]!=prepare('without',True)[0].loads[0][3]
    return out


if __name__=='__main__':
    emit(dict(columns=['receipt','slopes from complete A,B on A,B','readings'],
              receipt=['S numerator','sent','active before edits','retained changes','initial A,B numerators'],
              readings='word, then [numerator, pulse] per call. Long words use calls 1,41,42,46,last.',
              cases=prepare_report()))
