"""Series 27. A faithful delayed delivery can alter what must be kept.
The investigator schedules the comparisons. No new source law is inferred.
Each sender and the reader receive just the arguments shown."""
from pathlib import Path
from itertools import combinations, product
from collections import Counter
import sys, json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import HERE, deposit
from four import codes, choices, tapes, Holding, laws, surround
from same import make
from more import basic, outside


def connected(edges):
    # Three sides imply the fourth for constant equality (or inequality).
    # Apply the same rule on any finite bipartite graph until stable.
    done=set(edges)
    while True:
        new={(a,d) for a,b in done for c,d in done if (c,b) in done}
        if new <= done:
            return tuple(sorted(done))
        done |= new


def send(pairs,report,reg):
    # Encode canonical lists. No order, count or trace of the incoming
    # relation passes beyond the saved list for the sender under study.
    occupied={x for x,y in pairs}
    cover=[(i,j) for i,u in enumerate(reg) for j,v in enumerate(reg)
           if i not in occupied and (u[0],v[1])==report]
    return dict(exact=tuple(sorted(pairs)),grouped=connected(pairs),
                filled=tuple(sorted(set(pairs)|set(cover))),
                separate=tuple(sorted(product(occupied,{y for x,y in pairs}))))


def stage(saved,receipt,reg,parts,frames):
    # This reader receives one message in each trial. The schedule,
    # original mask, and whether a specific row is possible are withheld.
    use=[(x,y) for x,y in saved if receipt is None or reg[x][1]==receipt]
    return [([make(parts[x],u) for u in frames],
             [make(parts[y],v) for v in frames]) for x,y in use]


def compare(acts,device):
    if not acts:
        return '!'*256
    bits=[([device(w) for w in one],[device(w) for w in two]) for one,two in acts]
    def common(values):
        if all(values):return '1'
        if any(values):return '?'
        return '0'
    return ''.join(common([x[i]==y[j] for x,y in bits])
                   for i,j in product(range(16),repeat=2))


def freeze():
    prior=json.loads((HERE/'records/26-prior.json').read_text())
    reg=tuple(map(tuple,prior['register']))
    parts=tuple(prior['parts'])
    assert reg==codes and parts==choices
    saved=[]
    for s in prior['records']:
        if not s['kept']:
            continue
        pairs=tuple(map(tuple,s['kept']))
        report=tuple(s['heard'])
        msg=send(pairs,report,reg)
        saved.append(dict(report=report,mask=s['mask'],saved=msg))
    assert len(saved)==60
    deposit('27-saved.jsonl.gz',saved)
    return saved,reg,parts


def delayed(reg):
    # The experimenter grants an earlier sample independently of storage.
    # Use the same receiver-independent frame as in the calibration.
    table=laws(reg)
    reader=lambda w:outside(w,table)
    notices=[]
    for i,tape in enumerate(tapes):
        preserved=Holding(tape,basic)
        old=preserved.expose(surround(0),reader)
        bit=preserved.expose(surround(1),reader)
        assert (old,bit)==reg[i]
        notices.append(bit)
    return notices


def assemble(saved,reg,parts):
    notices=delayed(reg)
    frames=[surround(i) for i in range(2,18)]
    acts=[]
    origins=[]
    for k,row in enumerate(saved):
        pairs=row['saved']['exact']
        for x,y in pairs:
            origins.append((k,x,y,notices[x]))
        # Some test receipts below are possible only under protocol D.
        for receipt in (None,0,1):
            out={key:stage(msg,receipt,reg,parts,frames) for key,msg in row['saved'].items()}
            acts.append(dict(index=k,receipt=receipt,acts=out))
    deposit('27-samples.json',origins)
    deposit('27-acts.jsonl.gz',acts)
    return acts


def conclude(acts,reg):
    source=laws(reg)
    cache={}
    def device(word):
        if word not in cache:
            cache[word]=outside(word,source)
        return cache[word]
    uses=[{name:compare(a,device) for name,a in row['acts'].items()} for row in acts]
    deposit('27-uses.jsonl.gz',uses)
    return uses


def expected(pairs,reg,receipt):
    # Independent truth columns for the examiner only.
    allowed=[(x,y) for x,y in pairs if receipt is None or reg[x][1]==receipt]
    out=[]
    for i,j in product(range(16),repeat=2):
        s={int(format(i,'04b')[x]==format(j,'04b')[y]) for x,y in allowed}
        out.append('!' if not s else '?' if len(s)>1 else str(s.pop()))
    return ''.join(out)


def distinct(one,two,times):
    for t in times:
        a,b=one[t],two[t]
        if a==b:continue
        j=next(k for k in range(256) if a[k]!=b[k])
        return (t,*divmod(j,16),a[j],b[j])
    return None


def audit(saved,reg,uses):
    results=[]
    witnesses=[]
    for base in range(0,60,15):
        states=saved[base:base+15]
        assert [s['mask'] for s in states]==list(range(1,16))
        actual={}
        failures=Counter()
        for k,s in enumerate(states,base):
            m=s['mask']
            actual[m]={}
            for offset,t in enumerate((None,0,1)):
                truth=expected(s['saved']['exact'],reg,t)
                actual[m][t]=truth
                r=uses[3*k+offset]
                assert r['exact']==truth
                if t is None:assert r['grouped']==truth
                if t is not None and truth[0]!='!':assert r['filled']==truth
                branch='without' if t is None else 'impossible' if truth[0]=='!' else 'accurate'
                for label,reply in r.items():
                    if reply!=truth:
                        failures[label+' '+branch]+=1
        lower={}
        for mode,label in [('A','grouped'),('B','exact'),('C','filled'),('D','exact')]:
            selected=[s['mask'] for s in states
                      if mode!='C' or all(actual[s['mask']][t][0]!='!' for t in (0,1))]
            if mode=='A':
                rep={}
                for k in selected:
                    rep.setdefault(actual[k][None],k)
                selected=list(rep.values())
            for x,y in combinations(selected,2):
                valid=[t for t in (0,1) if all(actual[u][t][0]!='!' for u in (x,y))]
                times={'A':[None],'B':[None]+valid,'C':valid,'D':[0,1]}[mode]
                e=distinct(actual[x],actual[y],times)
                assert e is not None,(x,y,mode)
                witnesses.append([base//15,mode,x,y,*e])
            lower[mode]=len(selected)
            assert len(selected)==len({s['saved'][label] for s in states})
        assert lower==dict(A=11,B=15,C=9,D=15)
        assert failures['grouped accurate'] and failures['filled without']
        results.append(dict(report=states[0]['report'],counts=lower,failed_profiles=dict(failures)))
        if base==0:
            # Missing 11 versus the full square. Compare the two unobserved bits.
            slot=16*5+3
            assert actual[7][None]==actual[15][None]
            assert actual[7][1][slot]=='0' and actual[15][1][slot]=='?'
            assert uses[3*6+2]['grouped'][slot]=='?'
            assert uses[0]['exact'][slot]=='1' and uses[0]['filled'][slot]=='?'
    deposit('27-witnesses.jsonl.gz',witnesses)
    deposit('27-totals.json',results)
    print(results[0])


if __name__=='__main__':
    data,reg,parts=freeze()
    acts=assemble(data,reg,parts)
    uses=conclude(acts,reg)
    audit(data,reg,uses)
