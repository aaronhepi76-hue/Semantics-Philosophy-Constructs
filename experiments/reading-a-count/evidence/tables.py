"""One intermediate site gives any of sixteen four-label assignments."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from itertools import product
from bench import names, give, actors, d, q, active, exclude, emit
from schedule import J, Builder, perform
from scalar import compile_part
from compare import at, checked, fixed, histories, no_completion, replay, z


def one(m, values, tail):
    b = Builder(m+2)
    labels = dict(enumerate(values))
    p = compile_part(b.sites,{i:i for i in labels},labels,tail=tail)
    p.append(b)
    return fixed(b,*p.pairs[0]),p


def replies(start,p):
    result = []
    for high,mid,key in p.contacts:
        start = give(start,high,mid)
        if mid:
            result.append(active(start,mid))
    return tuple(result)


def all_rules():
    cases = []
    for m in (2,3,5):
        rows = []
        for vals in product((0,1),repeat=4):
            bits = ''.join(map(str,vals))
            if m != 2 and bits not in ('0000','1111','0101','1010','0110'):
                continue
            for tail in (False,True):
                plan,p = one(m,vals,tail)
                done,independent = 0,0
                answers = []
                branches = None
                for r in ([0,1,2,3,4,11] if tail else range(4)):
                    for i,state in enumerate(histories(names(m+2),{J:r})):
                        second = i==0 and (m==2 and bits=='0101' or tail and bits=='1010' and r==4)
                        observed = checked(state,plan,vals[min(r,3)],second=second)
                        pure = observed.end_core
                        assert z(pure)==r
                        assert q(pure,J,'S')-q(state,J,'S')==p.H
                        assert q(pure,J,'C')-q(state,J,'C')==m*p.H
                        if tail and r>=3:
                            branch = replies(state,p)
                            if branches is None:
                                branches = branch
                            assert branch == branches
                        done += 1
                        independent += second
                        if i==0:
                            answers.append(active(observed.reads['read'].after,J))
                rows.append(dict(bits=bits,tail=tail,contacts=len(plan.contacts),read=at(plan),
                                 answers=''.join(map(str,answers)),gain=plan.gain,H=p.H,
                                 W=p.repeats,fields=done,separate=independent))
        cases.append(dict(m=m,tests=rows))
    return cases


def signed():
    records = []
    labels = [-3,-1,0,2,7]
    for m in (2,3,5):
        sites = names(m+2)
        for goals in (labels,labels[::-1],[3,-1,4,0,2],[2,0,2,0,2]):
            end = dict(zip(labels,goals))
            extra = dict(zip(labels,(-2,0,3,-1,2)))
            bits = dict(zip(labels,(0,1,0,1,0)))
            p = compile_part(sites,end,bits,extra)
            plan = no_completion(p.contacts)
            pairs = []
            for r in labels:
                old = histories(sites,{J:max(0,r)})[0]
                while z(old)>r:
                    old = give(old,'S'+J)
                while z(old)<r:
                    old = give(old,J+'C')
                assert z(old)==r
                run = perform(old,plan)
                assert active(run.reads['read'].after,J)==bits[r]
                assert z(run.final)==end[r]
                pair = tuple(q(run.final,J,t)-q(old,J,t) for t in 'SC')
                assert pair == p.pairs[r] == (p.H+extra[r],m*(p.H+extra[r])+end[r]-r)
                pairs.append([int(a) for a in pair])
                for i,a in enumerate(sites):
                    for b in sites[i+1:]:
                        if J in (a,b):
                            continue
                        expected = p.repeats if 'S' not in (a,b) else 0
                        assert (m-1)*(q(run.final,a,b)-q(old,a,b))==expected
                if m==2 and r==-3:
                    assert replay(old,plan)==run.final
            records.append(dict(m=m,labels=labels,end=goals,answer='01010',H=p.H,
                                SJ_JC=pairs,W=p.repeats,contacts=len(plan.contacts)))
    return records


def opposite():
    rows = []
    for m in (2,3,5):
        for r in (0,1):
            s = histories(names(m+2),{J:r})[0]
            a,b = [give(s,cue) for cue in ('S',exclude(actors(s),'S'+J))]
            assert d(a,J)==-d(b,J) and d(a,J)!=0
            rows.append([m,r,str(d(a,J)),str(d(b,J))])
    return rows


if __name__=='__main__':
    records = all_rules()
    emit(dict(ordinary=records,translated_control=signed(),S_and_W=opposite(),
              fields=sum(r['fields'] for case in records for r in case['tests']),
              separate=sum(r['separate'] for case in records for r in case['tests'])))
