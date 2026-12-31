"""Follow up the causal attribution in the first account at 7ad2876."""
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from alternate import helpers, frames, prepared, advance
from ring import change, on, signal, films, F
from field import step


def frozen(s,high,mid):
    levels=[1 if i in high else 0 if i in mid else -1 for i in range(len(s.loads))]
    z=step(s,levels,law='fixed')
    assert z.loads==s.loads
    return z


def main():
    results=[]
    for n in range(5,17):
        A,B,C,R,Fsite,Y,W,Z=helpers(n)
        initial=prepared(n)
        D=n+7
        c=0
        for f in films(n):
            for cue in ('A','B'):
                s=initial
                first=0
                for k,(name,high,mid) in enumerate(frames(n,f,cue,None)):
                    s=frozen(s,high,mid)
                    want=(A,B)[(k+int(cue=='B'))%2]
                    active=set(on(s)) & {A,B}
                    if active != {want} and not first:
                        first=k
                        assert active=={A,B}
                assert first==(0 if n<=14 else 2 if cue=='B' else 3)
                c+=1
        h=dict(advance(initial,frames(n,(0,1,3,4),'B',None)))
        s=h['f1']
        drives=[signal(x,A) for x in (
             s, change(s,(A,0,-1)), change(s,(A,0,-1),(A,C,1)))]
        assert drives==[F(2*n+1,D)-F(7,3),F(2*n,D)-F(4,3),F(2*n+1,D)-F(4,3)]
        assert (drives[1]>0)==(n>=15) and (drives[2]>0)==(n>=13)
        results.append(dict(n=n,runs=c,ordinary_undone_redirected=list(map(str,drives)),
                   companions_changed=0 if n<=14 else c))
    return results


if __name__=='__main__':
    print(json.dumps(main(),indent=2))
