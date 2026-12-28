"""One, two and n bounded channels. Receipt order and pairing are separate
grants. The receiver of the samples does not get a parity decoder."""
from pathlib import Path
from itertools import product,combinations
from collections import Counter
import sys,gzip,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import HERE,deposit
from live import issue,permitted
from more import basic,extra,outside


def support(rows,which):
    return sorted(set(tuple(r[j] for j in which) for r in rows))


def viable(populations,item,cover):
    # Inputs are opaque ordered tuples. The argument for eliminating
    # an unseen combination requires coverage for that candidate.
    return [i for i,group in enumerate(populations) if not cover[i] or item in group]


def fields(n,bit):
    return [row for row in product((0,1),repeat=n) if sum(row)%2==bit]


def masked(gain,bit):
    return gain,gain^bit


def remove_pairing(group):
    return [sorted(r[j] for r in group) for j in range(2)]


def send(populations,item,cover,forms):
    surviving=viable(populations,item,cover)
    return issue([forms[i] for i in surviving])


def transfer():
    chosen=[]
    with gzip.open(HERE/'records/22-before.jsonl.gz') as stream:
        for line in stream:
            record=json.loads(line)
            if record['old']==record['current']:
                chosen.append(record)
    pending=[]
    for i,row in enumerate(chosen):
        b=row['received'][1]
        x=row['components']['fixed']
        comparison=x['calibrated'][1]
        forms=x['forms']
        for mask in (0,1):
            item=masked(mask,b)
            populations=[[masked(g,bit) for g in (0,1)] for bit in comparison]
            # Use all joint samples, then cut, mispair, and restore.
            cover=(True,True)
            timed=[item[0],item[1]]
            changed=[(mask,1-item[1]),(1-mask,item[1])]
            cycle=[item,masked(1-mask,b)]
            assert remove_pairing(changed)==remove_pairing(cycle)
            direct=send([[(k,)] for k in comparison],(b,),cover,forms)
            complete=send(populations,item,cover,forms)
            one=send([support(r,(0,)) for r in populations],(item[0],),cover,forms)
            two=send([support(r,(1,)) for r in populations],(item[1],),cover,forms)
            duplicate=send([support(r,(0,0)) for r in populations],(item[0],)*2,cover,forms)
            no_pairs=[k for k,group in enumerate(populations)
                          if remove_pairing(group)==remove_pairing(cycle)]
            unlinked=issue([forms[k] for k in no_pairs])
            restored=send(populations,cycle[0],cover,forms)
            crossed=send(populations,changed[0],cover,forms)
            serial=send(populations,tuple(timed),cover,forms)
            uncertain=send(populations,item,(False,False),forms)
            sample=[[group[0]] for group in populations]
            sparse=send(sample,item,(False,False),forms)
            overreach=send(sample,item,cover,forms)
            assert complete==serial==direct==restored==row['later']['fixed']
            assert len(one)==2 and one==two==duplicate==unlinked==uncertain==sparse
            if mask==1:
                assert overreach==[]
            else:
                assert overreach==complete
            if row['world']=='extended':
                assert len(complete)==len(crossed)==1 and complete!=crossed
            else:
                assert len(complete)==2 and not crossed
            pending.append(dict(source_index=i,gain=mask,world=row['world'],
                populations=populations,forms=forms,query=item,cycle=cycle,changed=changed,
                settings=dict(direct=direct,full=complete,serial=serial,first=one,
                    second=two,unpaired=unlinked,crossed=crossed,repeated=duplicate,
                    no_coverage=uncertain,partial=sparse,false_coverage=overreach,restored=restored)))
    deposit('23-before.jsonl.gz',pending)
    results=[]
    # These spellings and the outcomes have already been used in 22.
    # Replay new controls, not another novel prediction.
    for i,row in enumerate(pending):
        laws=basic if row['world']=='plain' else basic+(extra,)
        replies={n:permitted([outside(w,laws) for w in opts]) for n,opts in row['settings'].items()}
        assert replies['direct']==replies['full']==replies['serial']==replies['restored']
        if row['world']=='extended':
            assert replies['crossed']==1-replies['full']
            assert replies['unpaired']==replies['first']==replies['second']=='?'
        else:
            assert replies['crossed']=='!' and replies['unpaired']==0
        results.append([i,replies])
    deposit('23-after.jsonl.gz',results)
    print('transfer',Counter((p['world'],r['full'],r['crossed']) for p,(i,r) in zip(pending,results)))


def all_sizes():
    shots=[]
    for n in range(1,8):
        groups=[fields(n,b) for b in (0,1)]
        details=[]
        for m in range(n+1):
            for idx in combinations(range(n),m):
                a,b=(support(g,idx) for g in groups)
                assert (a==b)==(m<n)
                if m<n:
                    assert len(a)==2**m
                else:
                    assert set(a).isdisjoint(b)
                details.append((idx,len(a),len(b),len(set(a)&set(b))))
        shots.append(dict(n=n,profiles=groups,projections=details))
    deposit('23-bounds.json',shots)
    # The same component may be sampled twice. It still carries no
    # additional difference. With no trusted coverage, the same two
    # singleton visits can be extended in incompatible ways.
    first=[[(0,0)],[(0,1)]]
    unseen=(1,1)
    worlds=[]
    for who in (0,1):
        f=[list(s) for s in first]
        f[who].append(unseen)
        f[1-who].append((1,0))
        worlds.append(f)
        assert viable(f,unseen,(True,True))==[who]
    assert viable(first,unseen,(False,False))==[0,1]
    assert viable(first,unseen,(True,True))==[]
    deposit('23-partial.json',dict(first=first,unseen=unseen,alternatives=worlds))


if __name__=='__main__':
    transfer()
    all_sizes()
