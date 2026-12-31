"""Trace the matched-category addresses in camera cases 4 and 5 independently.

Requires the exact NASA input named in camera.md, OpenCV and NumPy. The
stimulus and strength calculation use no accelerated field, stored counts or
journal. The full two pulse movies come from the small reference rule.
"""
import hashlib
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from oracle import detail_reference

DIRS=((-1,0),(0,1),(1,0),(0,-1))
SOURCE='c08ce210793f6b3d9b3706abc2ad1b9fbb59df1ca0a69738955a3edb177459fa'
LUMA='4297ea2a2d86f0f95b13c07c0e2d15c7d4489d9dbff7b3439f3d610ac64bfec2'


def read(path):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==SOURCE
    cap=cv2.VideoCapture(str(path))
    try:
        frames=[]
        for k in range(336):
            success,image=cap.read()
            if not success:
                raise ValueError('Missing frame %d'%k)
            if k>=240:
                frames.append(cv2.cvtColor(image,cv2.COLOR_BGR2GRAY))
    finally:
        cap.release()
    frames=np.stack(frames)
    assert hashlib.sha256(frames).hexdigest()==LUMA
    return frames


def describe(a,b,p,q,i,y,x,s):
    # Sites are examined separately. Destination light and source pulse
    # occupy the same address at spacing one, at different times.
    dy,dx=DIRS[i]
    yy,xx=y+dy,x+dx
    if not (0<=xx<a.shape[2] and 0<=yy<a.shape[1]):
        return [],0
    by,bx=y+s*dy,x+s*dx
    missing=not (0<=bx<a.shape[2] and 0<=by<a.shape[1])
    src=1<<((i+2)%4)
    diffs=np.nonzero((p[:-1,yy,xx]^q[:-1,yy,xx]) & src)[0]+1
    return [dict(t=int(t),site='NESW'[i],
                 light=[0 if missing else int(m[t,by,bx]) for m in (a,b)],
                 received=[int(bool(f[t-1,yy,xx]&src)) for f in (p,q)],
                 fired=[int(bool(f[t,y,x]&(1<<i))) for f in (p,q)])
            for t in diffs],0 if missing else int(np.count_nonzero(a[:,by,bx]!=b[:,by,bx]))


def replay(a,s):
    b=a.copy()
    b[1:-1]=a[-2:0:-1]
    p,u,z=detail_reference(a,s)
    q,v,j=detail_reference(b,s)
    # Eligibility is decided from the bytes before inspecting pulse output.
    levels=np.array([0]*104+[1]*48+[2]*104,dtype=np.uint8)
    altered=np.any(levels[a]!=levels[b],axis=0)
    h,w=altered.shape
    matched=np.ones_like(altered)
    changed=np.zeros_like(altered)
    sent=np.bitwise_or.reduce(p[:-1]^q[:-1],axis=0)
    for i,(dy,dx) in enumerate(DIRS):
        dest=np.s_[max(0,-dy):h-max(0,dy),max(0,-dx):w-max(0,dx)]
        near=np.s_[max(0,dy):h+min(0,dy),max(0,dx):w+min(0,dx)]
        ry,rx=s*dy,s*dx
        take=np.s_[max(0,-ry):h-max(0,ry),max(0,-rx):w-max(0,rx)]
        rays=np.s_[max(0,ry):h+min(0,ry),max(0,rx):w+min(0,rx)]
        matched[take]&=~altered[rays]
        changed[dest]|=(sent[near]&(1<<((i+2)%4)))!=0
    assert not np.any((matched & ~changed) & (p!=q).any(axis=0))
    addresses=[]
    for row,col in zip(*np.nonzero(matched&changed)):
        y,x=int(row),int(col)
        events=[]
        own=0
        for i in range(4):
            part,n=describe(a,b,p,q,i,y,x,s)
            events.extend(part)
            own+=n
        times=np.nonzero(p[:,y,x]!=q[:,y,x])[0].tolist()
        shift=(v[:,y,x].astype(int)-u[:,y,x]).tolist()
        available=sum(0<=y+dy*s<h and 0<=x+dx*s<w for dy,dx in DIRS)
        usable=available>=3 and len(set(shift))>1
        different=int(z[y,x]^j[y,x])
        assert not different or usable
        events.sort(key=lambda e:e['t'])
        exposed=[e for e in events if all(104<=k<152 for k in e['light'])]
        if times:
            for i,site in enumerate('NESW'):
                t=times[0]
                if (p[t,y,x]^q[t,y,x])&(1<<i):
                    assert any(e['t']==t and e['site']==site and e['fired']==e['received']
                               for e in exposed)
        addresses.append(dict(x=x,y=y,different_raw_contacts=own,
                              changed_deliveries=len(events),exposed=len(exposed),
                              first_delivery=events[0],first_exposure=next(iter(exposed),None),
                              first_firing_difference=next(iter(times),None),
                              different_firing_times=len(times),available=available,
                              usable=usable,changed_immediate_bits=different,
                              final_change_sixths=shift,changed_last=95 in times))
    return dict(spacing=s,matched=int(matched.sum()),addresses=addresses)


def run(path):
    a=read(path)
    single=replay(a,1)
    wide=replay(a,4)
    def pairs(d):
        return {(r['x'],r['y']) for r in d['addresses']}
    return dict(source=SOURCE,grey=LUMA,one=single,four=wide,
                in_both=sorted(pairs(single)&pairs(wide)))


if __name__=='__main__':
    print(json.dumps(run(sys.argv[1]),indent=2))
