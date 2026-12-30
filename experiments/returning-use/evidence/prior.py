"""Rebuild the five-site preparation and test one arrival at R."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))

# Translate UVABR in the earlier context study to SABDC solely for the
# existing field's site order. Keep all other incoming signals intact.
from activity import blank,contact,delta,force,label
from bench import emit

SITE='UVABR'
PAIRS={'UA':0,'UB':2,'UR':5,'VA':3,'VB':2,'VR':7,'AB':3,'AR':2,'BR':1}


def translate(text):
    return text.translate(str.maketrans(SITE,'SABDC'))


def original(text):
    return text.translate(str.maketrans('SABDC',SITE))


def prior(active,block):
    pairs=dict(PAIRS)
    if not active:
        pairs['UA']=3
    start=[translate(e) for e,n in pairs.items() for _ in range(n)]
    s=force(blank(5),*(start+['']*(28-len(start))))
    sample=[]
    initial=s
    for t in range(3):
        records=[]
        for j,word in enumerate(('UV','?UAB','?ABR')):
            cut=(translate('A'),translate('R')) if (block and t==0 and j==2) else None
            if (t,j)==(2,0):
                before=s
            row=contact(s,translate(word),cut)
            s=row.after
            if (t,j)==(2,0):
                after=s
            records.append([original(label(s)) or '-',{original(i):v for i,v in row.values.items()}])
        sample.append(records)
    signature=''.join(str(int('R' in episode[-1][0])) for episode in sample)
    return initial,before,after,signature,sample


def main():
    a=prior(True,False)
    b=prior(True,True)
    z=prior(False,False)
    assert (a[3],b[3],z[3])==('101','011','000')
    assert a[1].pulses!=b[1].pulses and a[1].loads==b[1].loads
    assert a[2]==b[2]
    gains={original(k):v for k,v in delta(a[0],a[1]).items()}
    assert gains=={'UA':2,'UV':2,'AR':1}
    assert b[4][1][2][1]['A']==2
    return dict(pairs_for_10=PAIRS,inputs='four times signed inputs',
                fields='pulses then all effective intermediate numerators. Dash for silence.',
                gains_on_10_through_two_rounds=gains,
                full_state_equal_after_third_UV=True,
                without_edit=a[3:],intercept_only_first_A_at_R=b[3:],
                preparation_00=z[3:])


if __name__=='__main__':
    emit(main())
