"""Independent verification by complete grouping of the hidden histories."""
from collections import defaultdict, Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import sys


def require(test, name):
    if not test:
        raise ValueError(name)


def verify(folder):
    raw=(folder/'Records.jsonl').read_bytes()
    require(sha256(raw).hexdigest()=='789659c84fba88f93153981a2f47d75450e3f4a1db2cce845caaa333740f9be3',
            'Different initial experiment')
    earlier=[json.loads(t) for t in raw.splitlines()]
    later=[json.loads(t) for t in (folder/'Later.jsonl').read_bytes().splitlines()]
    require(len(earlier)==len(later)==324,'row count')
    # Independently list causes and return answers consistent with each visible record.
    full=defaultdict(set)
    plain=defaultdict(set)
    for row in earlier:
        marks=''.join(t[0] for t in row[0][1])
        timing=tuple(t[1] for t in row[0][1])
        _,three,single,actual,answer=row[-1]
        require(three==marks[actual:actual+3] and single==marks[3*(1-actual)],'history')
        truth=(actual,int(three[0]==three[2]))
        plain[(marks,timing)].add(truth)
        full[(marks,timing,single)].add(truth)
    require(len(plain)==162 and len(full)==270,'distinct records')
    outcomes=Counter()
    for (marks,timing,single),accepted in full.items():
        unique_order = len({order for order,r in accepted})==1
        unique_return = len({r for order,r in accepted})==1
        if unique_order:
            require(unique_return,'known group but unknown match')
            outcomes['both_settled']+=1
        elif unique_return:
            outcomes['return_only']+=1
        else:
            outcomes['neither']+=1
    require(outcomes=={'both_settled':216, 'return_only':30, 'neither':24},'later counts')
    kept_by_input={}
    after={}
    witness={}
    first_states={}
    for row,report in zip(earlier,later):
        require([e[0] for e in report]==['kept','late','reference','triple'],'temporal order')
        x=''.join(t[0] for t in row[0][1])
        times=tuple(t[1] for t in row[0][1])
        k=report[0][1]
        late=report[1][1]
        require(late==row[-1][2],'witness accuracy')
        require(k==kept_by_input.setdefault((x,times),k),'leak of secret')
        start=0 if times[1]==1 else 1
        e=x[start:start+3]
        opposite=x[3*(1-start)]
        reference=x[3*start]
        code=('far' if reference==opposite else 'middle' if e[1]==opposite else 'other')
        require(k['with_triple']==[start,e,code] and k['close']==start,'triple state')
        require(k['provisional']==int(e[0]==e[2]),'provisional use')
        ids=[list(dict.fromkeys(x)).index(c) for c in x]
        require(k['patterns_only']==ids and k['with_reference']==[ids,x[0]],'pattern and anchor')
        require(set(k)=={'close','provisional','patterns_only','with_reference','with_triple'},
                'unexpected stored fields')
        a=full[(x,times,late)]
        expected={'groups':sorted({s for s,r in a}),'returns':sorted({r for s,r in a})}
        require(report[2][1]==expected==report[3][1],'late answers')
        after[(x,start,late)]=tuple(expected['returns'])
        witness[(x,start,late)]=tuple(expected['groups'])
        first_states[(x,start)]=(tuple(ids),e)
    # Each pair has a common possible later signal demanding opposite answers.
    triangle=[('ABAC','CACB','C'),('CACB','BCBA','B'),('BCBA','ABAC','A')]
    for x,y,w in triangle:
        require(first_states[(x,0)][0]==first_states[(y,0)][0],'same prior comparisons')
        require(after[x,0,w] != after[y,0,w],'need three distinctions')
        require({after[x,0,w], after[y,0,w]}=={(1,),(0,)}, 'opposite answers')
    xs=['ABAA','ABAB','ABAC']
    require([after[x,0,'A'] for x in xs]==[(0,1),(1,),(0,)],'triple lower bound')
    require(all(first_states[x,0][1]=='ABA' for x in xs),'same selected triple')
    # Same old pattern, same new letter, different answer.
    require(first_states['ABAC',0][0]==first_states['CBCA',0][0] and
            after['ABAC',0,'A']==(0,) and after['CBCA',0,'A']==(1,), 'new name')
    # On ABAC an unannounced exchange of A and C turns one legitimate message
    # into the other. The response to that spelling is already in the log.
    send=lambda c: {'A':'C','C':'A','B':'B'}[c]
    require(after['ABAC',0,send('A')]==(1,) and after['ABAC',0,send(send('A'))]==(0,),
            'misaligned names')
    # Check the extra comparison for an explicitly specified alternative.
    for x,start in kept_by_input:
        s=0 if start[1]==1 else 1
        close=x[s:s+3]
        hidden=x[3*(1-s)]
        require((close[1]==hidden)==(x[1-s]==x[3-s]),'middle and outside')
    return {'histories':len(earlier),'timed_inputs':len(plain),
            'timed_inputs_with_distinct_messages':len(full),'later_answers':dict(outcomes),
            'settled_after_witness':{'source_order':216,'return':246},
            'ordinary_uses_unchanged_by_hidden_order':len(kept_by_input),
            'reference_and_triple_exact_on_all_rows':True,
            'name_exchange_on_ABAC':{'correct_signal_A':list(after['ABAC',0,'A']),
                                     'same_meaning_but_misread_as_C':list(after['ABAC',0,'C'])}}


if __name__=='__main__':
    base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
    print(json.dumps(verify(base),indent=2,sort_keys=True))
