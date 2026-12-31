"""Movie definitions. The emitter renders byte images. No sign reaches an Ada."""
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
import numpy as np


def detail_require(ok, message):
    if not ok:
        raise ValueError(message)


def detail_digest(item):
    return hashlib.sha256(json.dumps(item,separators=(',',':'),sort_keys=True,
                                     allow_nan=False).encode()).hexdigest()


def detail_random(seed):
    return np.random.Generator(np.random.PCG64(seed))


def detail_case(kind='continuous', s=1, half=24, period=32, speed=1, seed=0):
    up, down = period, period
    if kind in ('independent','reordered'):
        side = {8:3,16:4,32:8,64:8,128:15,256:15,512:24,1024:31}[period]
        up, down, period = side, side+1, side*(side+1)
        speed = 1
    if kind == 'alias':
        up, down, speed = 2, 2, 1
    if kind == 'pan':
        period //= math.gcd(period,speed)
    return dict(kind=kind,s=s,half=half,ticks=period+1,up=up,down=down,
                speed=speed,seed=seed)


def detail_cases(level, width=1920, clip_ticks=None):
    detail_require(level in ('First look','Study','Extended'), 'Unknown survey length')
    if clip_ticks is not None:
        items,seen = [],set()
        for seed,s,half in itertools.product(range({'First look':1,'Study':3,'Extended':8}[level]),
                                             (1,2,4,8,16,32), (24,0,8,48,80)):
            if not (half==0 and seed):
                d=dict(kind='clip',s=s,half=half,ticks=clip_ticks,up=0,down=0,speed=0,seed=seed)
                key=(s,half,detail_plan(d)[:,2,0,3].tobytes())
                if key not in seen:
                    items.append(d)
                    seen.add(key)
        return items
    group = ('continuous','seam','phase','inverse','fine','smooth','independent',
             'reordered','masked','scrambled','flicker','alias','still')
    cases, used = [], set()

    def add(*args):
        rec = detail_case(*args)
        code = tuple(rec.values())
        if code not in used:
            cases.append(rec)
            used.add(code)

    for name in group:
        add(name,1,24,32)
    add('pan',1,24,width,8)
    for name in ('continuous','seam','independent','masked'):
        add(name,1,0,32)
        add(name,2,24,32)
        add(name,4,48,128)
    if level == 'First look':
        return cases
    rounds = 1 if level == 'Study' else 8
    for seed in range(rounds):
        for period in (32,128,64,256,16):
            for s,half in itertools.product((1,2,4,8),(24,8,48,0)):
                for name in group[:10]:
                    add(name,s,half,period,1,seed)
                for name in ('continuous','seam','fine'):
                    for speed in (2,3):
                        add(name,s,half,period,speed,seed)
        if level == 'Extended':
            for s,half,name in itertools.product((1,4,12),(24,64),('independent','reordered')):
                add(name,s,half,1024,1,seed)
        for s,half,speed in itertools.product((1,4),(24,0),(1,4,8)):
            add('pan',s,half,width,speed,seed)
    return cases


def detail_texture(h,d):
    pitch = max(d['up'],d['down'])
    rng = detail_random(80953+d['seed']*100003+pitch*29)
    kind = d['kind']
    raw = rng.integers(0,256,(h,pitch),dtype=np.int32)-128
    if kind in ('fine','alias'):
        return np.ascontiguousarray(raw+128,dtype=np.uint8)
    a = raw
    layer = np.zeros_like(a)
    for step,gain in ((1,5),(2,8),(4,10),(8,12)):
        a = (4*a + np.roll(a,step,0)+np.roll(a,-step,0)+
             np.roll(a,step,1)+np.roll(a,-step,1))//8
        layer += gain*a
    base = np.clip(layer//10+(raw//4 if kind!='smooth' else 0)+135,0,255).astype(np.uint8)
    if kind in ('seam','phase','inverse'):
        base[h//2:] = np.roll(base[h//2:],pitch//2+(kind=='phase'),axis=1)
    if kind=='inverse':
        base = 255-base
    return np.ascontiguousarray(base)


def detail_plan(d):
    t = d['ticks']
    plan = np.zeros((t,4,2,4),dtype=np.int32)
    kind = d['kind']
    rng = detail_random(3201179+d['seed'])
    seq = np.arange(t,dtype=np.int32)
    if kind=='clip':
        orders = np.stack((seq,seq,seq,np.full_like(seq,t-1)),axis=1)
        orders[1:-1,1] = seq[-2:0:-1]
        orders[1:-1,2] = rng.permutation(seq[1:-1])
        if any(np.array_equal(orders[:,2],orders[:,j]) for j in (0,1)):
            orders[1:-1,2] = np.roll(seq[1:-1],1)
        plan[:,:,:,3] = orders[:,:,None]
        return plan
    if kind in ('scrambled','reordered'):
        seq[1:-1] = rng.permutation(seq[1:-1])
    plan[:,:,:,2] = 1
    for k,(upper,lower) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
        for strip,sign in enumerate((upper,lower)):
            if kind=='flicker':
                plan[:,k,strip,1] = ((seq*sign)%(t-1))*180//(t-1)-90
            elif kind!='still':
                plan[:,k,strip,0] = seq*sign*d['speed']
            if kind=='masked':
                plan[:,k,strip,2] = ((seq%2)==strip)
    return plan


def detail_traits(d):
    kind = d['kind']
    joint = kind in ('independent','reordered','masked','still','alias')
    identical = kind in ('still','alias')
    return int(joint), int(identical)


def detail_decode(path,start,length):
    # Read a file explicitly selected by the user. No remote lookup.
    import cv2
    path=Path(path).expanduser()
    detail_require(path.is_absolute() and path.is_file() and
                   path.suffix.lower() in ('.mp4','.mov','.avi','.mkv','.webm','.m4v'),
                   'Use an existing absolute path to a local video file')
    detail_require(type(start) is int and start>=0 and type(length) is int and
                   6<=length<=512, 'Use a nonnegative start and 6 to 512 frames')
    cap=cv2.VideoCapture(str(path))
    detail_require(cap.isOpened(),'OpenCV could not open that local movie')
    try:
        fps=float(cap.get(cv2.CAP_PROP_FPS))
        for _ in range(start):
            detail_require(cap.grab(),'Start frame is beyond readable video')
        out=None
        for k in range(length):
            ok,bgr=cap.read()
            if not ok:
                break
            grey=cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY)
            if out is None:
                h,w=grey.shape
                detail_require(w*h<=35000000 and w*h*length<4000000000,
                               'Choose fewer frames at this resolution')
                out=np.empty((length,h,w),np.uint8)
            detail_require(grey.shape==out.shape[1:],'Changing movie dimensions')
            out[k]=grey
        else:
            k=length
    finally:
        cap.release()
    detail_require(out is not None and k>=6,'Need at least six decoded frames')
    out=out[:k]
    info=dict(first=start,last=start+k-1,requested=length,frames=k,height=h,width=w,
              reported_fps=fps if math.isfinite(fps) and fps>0 else None,
              colour='OpenCV BGR to grey, no resizing',sha256=hashlib.sha256(out).hexdigest())
    return out,info
