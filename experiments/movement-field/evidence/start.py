"""Test which timing signals the four-picture field needs."""
from pathlib import Path
from collections import Counter
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from alternate import run, helpers, frames, advance, after, prepared
from ring import F as Q, on, load, signal, State, scale, films, contact


def images(n,film,cue='B',force=None,shift=False,mods=None):
    s = prepared(n,shift)
    return dict(advance(s,frames(n,film,cue,force),mods))


def companions(n,t):
    return ''.join(''.join('AB'[i-n] for i in on(t[key]) if i>=n) or '-'
                   for key in ('f1','f2','f3','f4'))


def shifted(n,h,h2):
    assert h.keys() == h2.keys()
    u = scale(n+8)//(n+7)
    for k,s in h.items():
        z=h2[k]
        assert on(s)==on(z)
        assert all(x+u*(i!=j)==z.loads[i][j] for i,row in enumerate(s.loads)
                   for j,x in enumerate(row))


def examine(n):
    A,B,C,R,F,Y,W,Z = helpers(n)
    ignore = {'*':('ignore_zero',)}
    miss = {'f4':('miss',A,B)}
    test = (0,1,3,4)
    reverse = (0,1,3,2)
    for f in (test,reverse):
        h = run(n,f)
        assert h == run(n,f,force='ABAB')
        raised = run(n,f,shift=True)
        shifted(n,h,raised)
        assert raised == run(n,f,shift=True,mods=ignore)
        assert h['f1'] != run(n,f,mods=ignore)['f1']
        for sender in (A,f[2]):
            cut = {'f4':('miss',sender,B)}
            shifted(n,run(n,f,mods=cut),run(n,f,shift=True,mods=cut))
    t = run(n,test,mods=miss)
    v = run(n,reverse,mods=miss)
    assert t['f4'] != v['f4'] and t['clear'] == v['clear']
    assert run(n,test,None)['f2'] == run(n,(2,1,3,4),None)['f2']
    dark = images(n,(None,)*4)
    repeat = images(n,(0,1,1,2))
    assert companions(n,dark)=='ABAB' and dark['f4'].loads==prepared(n).loads
    assert companions(n,repeat)=='ABA-'
    assert signal(repeat['f3'],B)==2*Q(n+3,n+7)-2
    blocked = images(n,test,cue='A',mods={'f4':('miss',B,A)})
    u = State(1<<3,blocked['f3'].loads)
    assert signal(u,A)==Q(2*n-25,3*(n+7))
    assert companions(n,blocked)==('BAB-' if n<13 else 'BABA')
    no_start = images(n,test,None)
    assert companions(n,no_start) == ('----' if n<=14 else '-ABA')
    assert Y not in on(run(n,test,None)['last']) or n<=14

    result=dict(n=n,uncued=companions(n,no_start),A_start_cut=companions(n,blocked),
                dark=companions(n,dark),repeated=companions(n,repeat))
    if n>12:
        return result
    counts=Counter()
    uncued = {}
    for f in films(n):
        a,b,c,d = f
        h = run(n,f)
        same = (b-a)%n == (d-c)%n
        # Compare pulses and complete states. The prescribed intensities differ.
        assert images(n,f,force='ABAB') == {k:h[k] for k in dark}
        assert images(n,f,'A','BABA') == images(n,f,'A')
        assert h['clear'] == contact(images(n,(a,b,d,c),force='ABBA')['f4'])
        assert (Y in on(run(n,f,force='ABBA')['last'])) != same
        for force in ('ABAA','ABBB'):
            assert contact(images(n,f,force=force)['f4']) == contact(
                images(n,(a,b,d,c),force=force)['f4'])
        unc = images(n,f,None)
        assert companions(n,unc) == '----'
        assert uncued.setdefault(b,unc['f2'])==unc['f2']
        assert unc['f4'].loads == prepared(n).loads
        assert images(n,f,mods={'f4':('miss',c,B)})['f4']==h['f4']
        assert images(n,f,mods={'f4':('high',B)})['f4']==h['f4']
        dropped = run(n,f,mods=miss)
        assert companions(n,dropped)=='ABA-' and Y not in on(dropped['last'])
        counts['lost_mark_last_changed'] += on(h['last']) != on(dropped['last'])
        counts['films'] += 1
        changed = run(n,f,mods=ignore)
        counts['ignore_zero_last_changed'] += on(h['last']) != on(changed['last'])
    result.update(counts)
    result.update(uncued_second_states=len(set(uncued.values())))
    return result


if __name__ == '__main__':
    print(json.dumps([examine(n) for n in range(5,17)],indent=2))
