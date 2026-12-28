"""New continuations from actual prefixes of record 16. Only the examiner
can see the whole source stream and the original gate after formation."""
from pathlib import Path
import sys,json,gzip
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import HERE,deposit
from more import Provisional
from erase import residue
from partial import GAP

def read():
    worlds={}
    with gzip.open(HERE/'records/16-stream.jsonl.gz') as lines:
        for line in lines:
            name,w,prior,actual,count=json.loads(line)
            worlds.setdefault(name,[]).append((w,actual))
    old,other=([pair for pair in world if len(pair[0])<=4] for world in worlds.values())
    assert old==other and len(old)==340
    return old,{key:dict(rows) for key,rows in worlds.items()}


def make(p,frame):
    return frame[0]+p+frame[1]


def heads(early):
    mechanism=Provisional()
    for w,b in early:
        mechanism.hear(w,b)
    assert set(mechanism.stock)=={'aA','bB'}
    # The source list is common to both histories. The gate belongs to
    # the examiner until a signal from that occurrence has passed.
    previous=[]
    for w in ('aB','bA'):
        assert mechanism.log[w]==0
        x=residue(w,mechanism.stock)
        u=make(x,('a','B'))
        previous.append((x,u,mechanism.log[u]))
    return previous,mechanism.stock


def later(common,frame,link=None,copy=None,handed=None):
    if handed is not None:
        return [handed]
    if link is None:
        link=copy
    if link is not None:
        return [make(link,frame)]
    return sorted(set(make(x,frame) for x,u,b in common))


def route(options,replies):
    answers=[replies[w] for w in options]
    return answers[0] if len(set(answers))==1 else GAP


def main():
    early,worlds=read()
    assembly,stock=heads(early)
    assert [t[2] for t in assembly]==[0,0]
    # The old operation has selected an operand, hence which answer
    # reached its outlet, before knowing about the new use.
    stored=[]
    for gate in (0,1):
        chosen=assembly[gate]
        shared=dict(old_result=chosen[2],alternatives=assembly,stock=stock)
        stored.append((shared,chosen[0]))
    assert stored[0][0]==stored[1][0] and stored[0][1]!=stored[1][1]
    deposit('21-boundary.json',dict(original=early,carried=stored))
    frame=('aa','BB')
    plans=[]
    for gate,(port,x) in enumerate(stored):
        base=port['alternatives']
        other=stored[1-gate][1]
        acts=dict(carried=later(base,frame,x),switched=later(base,frame,other),
            lost=later(base,frame),independent=later(base,frame,copy=x),
            supplied=later(base,frame,handed=make(x,frame)),restored=later(base,frame,x))
        assert all(w not in dict(early) for choices in acts.values() for w in choices)
        plans.append(acts)
    assert plans[0]['lost']==plans[1]['lost']
    deposit('21-formed.json',plans)
    results={}
    for case,source in worlds.items():
        answers=[]
        for gate,acts in enumerate(plans):
            given={k:route(v,source) for k,v in acts.items()}
            original=assembly[gate][0]
            target=source[make(original,frame)]
            assert given['carried']==given['restored']==given['independent']==given['supplied']==target
            assert given['lost']==(GAP if case=='extended' else 0)
            assert (given['switched']!=target)==(case=='extended')
            answers.append(given)
        both=plans[0]['lost']
        results[case]=dict(answers=answers,pairs=[(u,source[u]) for u in both])
    deposit('21-results.json',results)
    print(results)


if __name__=='__main__':
    main()
