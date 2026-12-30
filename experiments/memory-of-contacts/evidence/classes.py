"""Compare complete histories with partitions obtained from the next contacts.
No formula is used to decide a transition or merge physical states.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter
from itertools import product
from bench import emit
from blocks import one, begin, counts, row, unit

PICS=('13','15')
ROLES=('p','g','pair')
T=20


def compress(seq):
    """Label classes by order of first occurrence, so equality tests membership."""
    labels={}
    return tuple(labels.setdefault(x,len(labels)) for x in seq)


def extend(previous,t,pic):
    n,z=previous
    return n+int(n==t and pic=='13'), z+int(pic=='13')


def graph():
    states = [[begin()]]
    arrivals=[]
    tags=[[(0,0)]]
    mass=[[1]]
    for t in range(2*T):
        by_state={}
        nxt=[]
        keys=[]
        table=[]
        weight=Counter()
        for i,s in enumerate(states[t]):
            line=[]
            for pic in PICS:
                step=one(s,pic)
                new=step.end
                target=by_state.setdefault(new,len(by_state))
                k=extend(tags[t][i],t,pic)
                if target==len(nxt):
                    nxt.append(new)
                    keys.append(k)
                else:
                    assert nxt[target]==new and keys[target]==k
                weight[target]+=mass[t][i]
                p,g=step.pulses()
                line.append((target,(p,g,2*p+g)))
            table.append(tuple(line))
        assert len(nxt)==1+(t+1)*(t+2)//2
        assert len(set(keys))==len(nxt)
        for (n,z),s in zip(keys,nxt,strict=True):
            assert sum(row(s,'o'))==(2+z)*unit(s)
            assert counts(s,t+1)==(z if n==0 else n, t+1 if n==0 else max(0,t+1-2*n))
        states.append(nxt)
        tags.append(keys)
        arrivals.append(table)
        mass.append([weight[i] for i in range(len(nxt))])
        assert sum(mass[t+1])==2**(t+1)
    return states,tags,arrivals,mass


def all_prefixes(states,tags,mass):
    prior=[(begin(),(0,0),'','')]
    record={}
    for t in range(10):
        indices={s:i for i,s in enumerate(states[t+1])}
        rows=[]
        words=[]
        for s,past,ps,gs in prior:
            for p in PICS:
                z=one(s,p)
                ns=z.end
                f,g=z.pulses()
                key=extend(past,t,p)
                i=indices[ns]
                assert tags[t+1][i]==key
                rows.append((ns,key,ps+str(f),gs+str(g)))
                words.append(i)
        j=t+1
        assert len(rows)==2**j
        cnt=Counter(words)
        assert [cnt[i] for i in range(len(indices))]==mass[j]
        records=len(set((k[1],p,g) for _,k,p,g in rows))
        assert records==1+2**(j-1)+j*(j-1)//2
        assert compress(k for _,k,p,g in rows)==tuple(words)
        if j==3:
            assert rows[5][0]==rows[6][0] and rows[5][2:]!=rows[6][2:]
        record[j]={'records':records,'boundary_by_picture_word':words}
        prior=rows
    return record


def expected(t,k,idx):
    n,_=k
    if t==0:
        return 'initial'
    if n==t:
        return 'all 13'
    if not n:
        return 'protected' if idx!=1 else 'delay 0'
    return 'lost' if idx==0 else 'delay '+str(max(0,2*n-t))


def fixed(table,t,word):
    output=[]
    for start in range(len(table[t])):
        s=start
        collected=[]
        for j,letter in enumerate(word):
            s,seen=table[t+j][s][letter]
            collected.append(seen)
        output.append(collected)
    return [compress(tuple(v[i] for v in values) for values in output) for i in range(3)]


def every(table):
    # Exact classes for all words through depth d, computed backwards.
    # Parent classes depend on immediate outputs and successor classes.
    n=len(table)
    prev=[[tuple(0 for _ in row) for _ in ROLES] for row in table]
    prev.append([tuple(0 for _ in range(1+n*(n+1)//2)) for _ in ROLES])
    levels=[prev[:T+1]]
    for d in range(1,T+1):
        step=[]
        for t in range(n-d+1):
            parent=[]
            for i in range(3):
                labels=prev[t+1][i]
                parent.append(compress(
                    tuple((out[i],labels[dst]) for dst,out in line) for line in table[t]))
            step.append(parent)
        levels.append(step[:T+1])
        prev=step
    return levels


def shortest(table,t,want):
    best=[None]*4
    for d in range(1,max(4,t+1)):
        for w in product((0,1),repeat=d):
            fixed_answer=fixed(table,t,w)
            ok=[a==b for a,b in zip(fixed_answer,want,strict=True)]
            for i,success in enumerate(ok+[ok[0] and ok[1]]):
                if success and best[i] is None:
                    best[i]=d
        if None not in best:
            return best
    raise AssertionError((t,best))


def certificates():
    states,tags,table,mass=graph()
    record=all_prefixes(states,tags,mass)
    classes=every(table)
    summary={}
    for t in range(1,T+1):
        keys=tags[t]
        want=[compress(expected(t,k,i) for k in keys) for i in range(3)]
        reached=classes[T][t]
        assert reached==want
        for level in classes:
            for first,second in zip(want,level[t],strict=True):
                assert compress(zip(first,second,strict=True))==first
        sizes=[len(set(group)) for group in reached]
        assert sizes==([2,2,2] if t==1 else [3,1+(t+1)//2,2+(t+1)//2])
        repetitions=fixed(table,t,(0,)*t)
        assert repetitions[1:]==want[1:] and repetitions[0]!=want[0]
        length=max(1,t-3)
        act=(0,)*length+(1,0) if t>1 else (1,0)
        assert fixed(table,t,act)==want
        assert fixed(table,t,(0,)*length)[2]==want[2]
        assert fixed(table,t,(0,)*max(1,t-1))[1]==want[1]
        first_only=(1,0) if t==1 else (0,1,0)
        assert fixed(table,t,first_only)[0]==want[0]
        minima=[2,1,1,2] if t==1 else [3,t-1,length,len(act)]
        if t<=9:
            assert shortest(table,t,want)==minima
        rowdata=[[n,z,mass[t][i],*(a[i] for a in reached)] for i,(n,z) in enumerate(keys)]
        summary[t]={'counts':[2**t,len(keys),*sizes],
                    'shortest_lengths':minima,
                    'first_response_test':[PICS[j] for j in first_only],
                    'one_word_for_both_separately':[PICS[j] for j in act],
                    'membership':rowdata}
    return {'checked_depth_each_age':T,'field_through_age':2*T,
            'prefix_order':'lexicographic, 13 before 15, zero based row indices',
            'rows':['leading 13','total 13','history count','p class','g class','joint class'],
            'counts':['histories','physical states','p classes','g classes','joint classes'],
            'lengths':'p, g, joint pair, both separately. All shorter words checked through age 9.',
            'all_prefixes':record,'partitions':summary}


if __name__=='__main__':
    emit(certificates())
