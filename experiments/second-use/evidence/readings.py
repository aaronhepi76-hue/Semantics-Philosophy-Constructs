"""Study 1. Matched copies with different delivery of old readings."""
from collections import Counter,defaultdict
from dataclasses import astuple
from itertools import product
import copy

from bench import Circle,BASE,TWO,EFG,field,run,pair,LEVELS,SCALES
from uses import Record,contacts,last_only,alternatives,apply_scale,compare,one_occasion

MODES=('last','present','counts','ordered','sealed')
CHANGE=(1,1,3)


def freeze(seq,other):
    data=field(seq,other=other)
    control,history=run(data+(pair(3,0),))
    # The same original stream serves parallel read-only attachments.
    # Passive copies have no communication with one another or with Circle.
    original=Circle()
    attachments={kind:Record(kind) for kind in ('present','counts','ordered')}
    for frame,(expected,expected_state) in zip(data,history[:6],strict=True):
        report=original.step(frame)
        for a in attachments.values():
            a.take(contacts(report))
        assert report==expected and original.state()==expected_state
    before=original.state()
    # This object is evaluated and frozen before the common seventh reading.
    snapshots={j:{k:a.deliver(j) for k,a in attachments.items()} for j in (0,3)}
    for j,s in snapshots.items():
        assert s["ordered"] == (seq if j==3 else other)
        assert s["present"]==tuple(sorted(set(s["ordered"])))
        assert s["counts"]==tuple(s["ordered"].count(x) for x in LEVELS)
    report=original.step(pair(3,0))
    assert (report,original.state())==history[-1]
    return last_only(report),snapshots,(before,report,original.state())


def open_copy(last, snap, mode):
    # 'sealed' has a history in the experimental copy, with no route to
    # this computation. Both last-only interfaces are literally identical.
    if mode in ('last','sealed'):
        return (last,'last',None)
    return (last,mode,snap[mode])


def derive(envelope,scale=CHANGE):
    last,kind,message=envelope
    rows=alternatives(last,kind,message)
    assert rows
    values=apply_scale(rows,scale)
    effects=tuple(sorted({compare(last.level,last.count,z) for z in values}))
    return rows,values,effects


def edits(snapshots):
    rows=[]
    for a,b in product(EFG,EFG):
        if a==b:continue
        (out,one,lower),(other,two,low2)=(snapshots[i] for i in (a,b))
        assert lower==low2 and out==other
        for k in MODES:
            s=copy.deepcopy(one)
            original=derive(open_copy(out[3],s[3],k))
            # Exchange ONLY the accessible item or the inaccessible ordered
            # record. The ordinary result and the surrounding apparatus stay.
            part=k if k in ('present','counts','ordered') else 'ordered'
            old=s[3][part]
            s[3][part]=two[3][part]
            changed=derive(open_copy(out[3],s[3],k))
            assert changed==derive(open_copy(out[3],two[3],k))
            s[3][part]=old
            restored=derive(open_copy(out[3],s[3],k))
            assert restored==original
            if k in ('last','sealed'):assert original==changed
            rows.append(dict(source=a,donor=b,delivery=k,part=part,
                             before=original[1],exchange=changed[1],restored=restored[1]))
    return rows


def run_first():
    allseq=list(product(LEVELS,repeat=6))
    examples={}
    saved={}
    book=[]
    classes=defaultdict(list)
    by_delivery={k:Counter() for k in MODES}
    messages=defaultdict(set)
    # The examiner computes a separate catalogue of histories agreeing on
    # each delivered envelope. It never gives these lists to a recipient.
    for ix,s in enumerate(allseq):
        out,snap,lower=freeze(s,TWO)
        for k in MODES:
            classes[open_copy(out[3],snap[3],k)].append(s)
        # Every level sequence also occurs on the other light. A change
        # there must not change any of the first light's deliveries.
        nuisance=allseq[(ix*19+173)%len(allseq)]
        oo,ss,_=freeze(s,nuisance)
        assert ss[3]==snap[3] and oo[3]==out[3]
        assert ss[0]['ordered']==nuisance
        outcomes={}
        for k in MODES:
            packet=open_copy(out[3],snap[3],k)
            rows,vals,effects=derive(packet)
            messages[k].add(packet)
            assert sum(CHANGE[v-1] for v in s) in vals
            by_delivery[k][str(len(vals))]+=1
            outcomes[k]=[vals,effects]
        assert outcomes['last']==outcomes['sealed']
        assert outcomes['counts']==outcomes['ordered']
        book.append([s,astuple(out[3]),snap[3]['present'],snap[3]['counts'],
                     [outcomes[k][0] for k in MODES]])
        for name,e in EFG.items():
            if s==e:
                saved[name]=(out,snap,lower)
                examples[name]=dict(values=s,before_seventh=snap,original=lower,
                                    delivered=outcomes)
    tests=0
    dates=0
    for envelope,poss in classes.items():
        last,kind,msg=envelope
        rows=alternatives(*envelope)
        assert set(rows)=={tuple(s.count(x) for x in LEVELS) for s in poss}
        for scale in SCALES:
            totals=set(apply_scale(rows,scale))
            assert totals=={sum(scale[x-1] for x in s) for s in poss}
            tests+=1
        for t in range(6):
            totals=one_occasion(rows,msg if kind=='ordered' else None,t)
            assert set(totals)=={sum(s)-int(s[t]==2) for s in poss}
            dates+=1
    assert len(classes)==sum(len(messages[k]) for k in MODES if k!='sealed')
    # Same values, counts and mean. Change the second reading only.
    u=EFG["E"]
    v=(1,3,2,3,2,1)
    timing={}
    for name,s in [('E',u),('permuted',v)]:
        out,snap,_=freeze(s,TWO)
        per={}
        for k in MODES:
            env=open_copy(out[3],snap[3],k)
            rows=alternatives(*env)
            per[k]=one_occasion(rows,env[2] if k=='ordered' else None,1)
        timing[name]=[s,per]
    return dict(examples=examples,exchanges=edits(saved),dated=timing,scale=CHANGE,
                modes=MODES,all_scales=len(SCALES),present=2,
                histories=len(allseq),sum12=sum(sum(s)==12 for s in allseq),
                packets={k:len(messages[k]) for k in MODES},changes_checked=tests,
                single_changes_checked=dates,widths=by_delivery),book
