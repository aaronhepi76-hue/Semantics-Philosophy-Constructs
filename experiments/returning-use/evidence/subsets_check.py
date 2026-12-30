"""Match the two contact implementations on the predictions they share."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import json
from bench import emit


def load(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_text())


def reconcile(actual, other, muted=0):
    record=other['rounds']
    assert len(record)==5
    first=record[0]
    assert actual['q']==first['q']
    assert sorted(actual['last'])==sorted(first['p'])
    assert actual['triple']==first['xza']
    count=0
    for j,(a,b) in enumerate(zip([actual['first']]+actual['later'][:4],record,strict=True)):
        for direct,indep in zip(a,b['reads'],strict=True):
            if not j and direct[0]==muted:
                # The reference prevents firing after measuring the ordinary
                # input. The direct implementation withholds the sender.
                assert direct[0:2]==indep[0:2] and direct[3]==indep[3]==0
                assert direct[2]=='0'
            else:
                assert direct==indep,(j,direct,indep)
                count+=1
    return count


def main():
    x=load('subsets')
    y=load('subsets_reference')
    assert not y['failures'] and x['edges']==y['edges']
    keys={'regular':'ordinary','18':'joint','11':'short',
          '7':'S at 7','9':'C at 9','7+9':'S at 7 and C at 9',
          '8':'C at 8','14':'C at 14','8+14':'C at 8 and 14'}
    matched=[]
    for name,ref in y['cases'].items():
        assert x['opportunities'][keys[name]]==y['words'][name].split()
        for h,r in ref.items():
            actual=x['cases'][h if h!='-' else 'none'][keys[name]]
            assert actual['totals']==r['totals']
            matched.append(reconcile(actual,r))
    assert len(matched)==36
    diag={'mute8':('S no pulse',8),'mute14':('A no pulse',14),
          'block14':('A no pulse',0),'noAB':('A no increase',0),
          'noCS':('S no increase',0),'noAB_low16':('neither gain',0),
          'high16':('both gains',0)}
    extra=[reconcile(x['both_reached'][act],y['diagnostics'][ref],diff)
           for ref,(act,diff) in diag.items()]
    for word,result in y['probes'].items():
        for i,n in enumerate(('18','11')):
            p=x['probes_joint_then_short'][word][i]
            assert p[-1][2][word[-1]]==result[n]['reads'][0][2]
    for i,keep in enumerate(('probe_CS','probe_noCS')):
        pr=x['changed_continuation_CS_then_cancelled'][i]
        aux=y['diagnostics'][keep]['rounds'][0]['reads']
        assert [(j,k,pr[j-9][2][k]) for j,k in [(9,'S'),(10,'B')]]==[
            tuple(v[:3]) for v in aux if 9<=v[0]<=10]
    return dict(ordinary_tables=len(matched),ordinary_readings=sum(matched),
                diagnostic_comparisons=len(extra),diagnostic_readings=sum(extra),
                pulse_only=2,changed_continuation=4,probes=6)


if __name__=='__main__':
    emit(main())
