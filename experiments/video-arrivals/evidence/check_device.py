"""Verification used before the actual survey on each fresh GPU runtime."""
from field_device import *  # standalone


def detail_frames(d,h,w,clip=None):
    """Independent NumPy playback. Reproduce every frame for calibration."""
    plan=detail_plan(d)
    if clip is not None:
        return clip[plan[:,:,0,3]]
    row=detail_texture(h,d)
    result=np.empty((d['ticks'],4,h,w),np.uint8)
    for t,frames in enumerate(result):
        for k,im in enumerate(frames):
            for j,part in enumerate((slice(None,h//2),slice(h//2,None))):
                dx,dy,on,_=plan[t,k,j]
                z=d['down' if j else 'up']
                line=np.roll(row[part,:z],int(dx),axis=1)
                im[part]=np.clip(np.tile(line,(1,math.ceil(w/z)))[:,:w].astype(np.int32)+dy,0,255)*on
    return result


def detail_match(label,a,b):
    if not np.array_equal(a,b):
        if a.shape!=b.shape:
            raise RuntimeError(f'{label} shape mismatch: {a.shape} versus {b.shape}')
        idx=tuple(int(k) for k in np.argwhere(a!=b)[0])
        raise RuntimeError(f'{label} differs at {idx}: {a[idx]} versus {b[idx]}')


def detail_optical(frames,s,half):
    t,k,h,w=frames.shape
    a=np.zeros_like(frames)
    for bit,axis,delta in [(1,2,s),(2,3,-s),(4,2,-s),(8,3,s)]:
        if abs(delta)>=frames.shape[axis]:
            continue
        v=np.roll(frames,delta,axis=axis)
        slices=[slice(None)]*4
        slices[axis]=slice(None,delta) if delta>0 else slice(delta,None)
        v[tuple(slices)]=0
        a|=(np.where(v>=128+half,16*bit,np.where(v>=128-half,bit,0))).astype(np.uint8)
    return a


def detail_reconstruct(p,s,mode):
    """Shift each sent bit to its receiving site on the following tick."""
    h=p.shape[1]
    wires=np.zeros_like(p)
    if mode==2:
        return wires
    prior=p[:-1]
    wires[1:,1:,:]|=(prior[:,:-1,:]&4)>>2
    wires[1:,:-1,:]|=(prior[:,1:,:]&1)<<2
    wires[1:,:,:-1]|=(prior[:,:,1:]&8)>>2
    wires[1:,:,1:]|=(prior[:,:,:-1]&2)<<2
    if mode==1:
        for y in (h//2-s,h//2+s):
            if 0<y<h:
                wires[:,y]&=14
                wires[:,y-1]&=11
    return wires


def detail_verify_small(run,d,clip=None):
    h,w,s=run.h,run.w,d['s']
    rows,frames,pulses,received,delivered=run.run(d,keep=True)
    expected=detail_frames(d,h,w,clip)
    detail_match('source movie',frames,expected)
    if clip is None:
        detail_match('first and last',frames[0],frames[-1])
        bags=[sorted(frame.tobytes() for frame in frames[:,v]) for v in range(4)]
        detail_require(bags[0]==bags[3] and bags[1]==bags[2], 'Opposite playback mismatch')
        if detail_traits(d)[0]:
            detail_require(bags[0]==bags[1],'Joint picture collections differ')
    else:
        bags=[sorted(frame.tobytes() for frame in frames[:,v]) for v in range(3)]
        detail_require(bags[0]==bags[1]==bags[2],'Native frame sets differ')
        detail_match('still',frames[:,3],np.broadcast_to(clip[-1],frames[:,3].shape))
    optical=detail_optical(frames,s,d['half'])
    host=run.backend.host
    weights,probe=host(run.weights),host(run.probes)
    flags,hist=host(run.flags),host(run.hist)
    y,x=np.indices((h,w))
    avail=(np.stack((y>=s,x+s<w,y+s<h,x>=s))).sum(0)
    modes=[0,2] if clip is not None else [0,1,2]
    for g,mode in enumerate(modes):
        first=4*g
        mark=np.zeros((h,w),np.int32)
        canon=[]
        for v in range(4):
            p,q,b=detail_reference(frames[:,v],s,d['half'],mode)
            i=first+v
            detail_match('brightness contacts',received[:,i],optical[:,v])
            detail_match('pulse stream',pulses[:,i],p)
            detail_match('incoming before gating',delivered[:,i],detail_reconstruct(p,s,mode))
            detail_match('six strengths',weights[i],q)
            detail_match('24 legal probes',probe[i],b)
            norm=q.copy()
            norm[:,avail<=2]=0
            norm-=norm.min(0)
            canon.append(norm)
            mark+=((b>>1)&1).astype(np.int32)<<v
        # S or N needs an out-of-frame pixel at the upper or lower margin.
        mark[(y<s)|(y+s>=h)]=16
        detail_match('named responses',host(run.pattern)[g],mark)
        ref=np.zeros((132,h),np.int32)
        compare=np.zeros((h,w),np.uint32)
        code=np.zeros_like(compare)
        contrast=np.zeros_like(compare)
        code2=np.zeros_like(compare)
        for a,b in ((0,1),(0,2),(0,3),(1,2),(3,2),(3,1)):
            i,j=first+a,first+b
            fire=pulses[:,i]!=pulses[:,j]
            cases=[(optical[:,a]!=optical[:,b]).any(0),fire.any(0),fire[-1],
                   (weights[i]!=weights[j]).any(0),(canon[a]!=canon[b]).any(0),
                   probe[i]!=probe[j],((probe[i]^probe[j])&2)>0]
            if a==3:
                key=np.where((y<h//2)|(clip is not None),2-b,b-1).astype(np.uint32)
            elif a==1:
                key=np.full((h,w),3,dtype=np.uint32)
            elif b==3:
                key=np.full((h,w),2,dtype=np.uint32)
            else:
                key=np.where((y<h//2)|(clip is not None),b-1,2-b).astype(np.uint32)
            difference=delivered[:,i]^delivered[:,j]
            arrival=(difference!=0).any(0)
            exposed=((difference&optical[:,a]&optical[:,b]&15)!=0).any(0)
            index=key+4 if a==3 else key
            contrast|=(arrival.astype(np.uint32)<<(20+index))
            contrast|=(exposed.astype(np.uint32)<<(26+index))
            for col,mask in enumerate((arrival,exposed,*cases[1:],cases[6]&~cases[2])):
                for leg in np.unique(index):
                    ref[78+9*int(leg)+col]+=((index==leg)&mask&~cases[0]).sum(1).astype(np.int32)
            out=code2 if a==3 else code
            out|=(cases[1].astype(np.uint32)<<key)|(cases[0].astype(np.uint32)<<(key+4))
            out|=np.where((key==0)&cases[1],(fire.argmax(0)+1)<<8,0).astype(np.uint32)
            out=contrast if a==3 else compare
            for bit,area in enumerate(cases):
                out|=area.astype(np.uint32)<<(7*key+bit)
            contrast|=(cases[6]&~cases[2]).astype(np.uint32)<<(key+(18 if a==3 else 14))
        detail_match('second history',host(run.alt)[g],code2)
        detail_match('second contrasts and joint events',host(run.extra)[g],contrast)
        for j in range(32):
            ref[j+46]=((contrast>>j)&1).sum(1)
        detail_match('history and first timing',hist[g],code)
        detail_match('causal and descriptive flags',flags[g],compare)
        for j in range(28):
            ref[j]=((compare>>j)&1).sum(1)
        for j in range(17):
            ref[j+28]=(mark==j).sum(1)
        detail_match('row totals',rows[g],ref)
        if g:
            shared=host(run.pair_rows)[g-1]
            for first_bit,left,right,number in [(0,base_flags,compare,28),
                                                (46,base_more,contrast,32)]:
                for j in range(number):
                    matched=(((left>>j)&1)!=0) & (((right>>j)&1)!=0)
                    detail_match('aligned centres',shared[first_bit+j],matched.sum(1))
            # The two wirings always receive the same optical history.
            for i in range(6):
                lo,hi=(base_flags,compare) if i<4 else (base_more,contrast)
                q=(i%4)*7
                same=((lo>>q)&1)==0
                for j in range(9):
                    if j in (0,1,8):
                        bit={0:20,1:26,8:14}[j]+i
                        both=(base_more&contrast)>>bit
                    else:
                        both=(lo&hi)>>(q+j-1)
                    detail_match('matched intersections',shared[78+9*i+j],
                                 (same & ((both&1)!=0)).sum(1))
        else:
            base_flags,base_more=compare,contrast
    run.actual_probe(d)
    return hashlib.sha256(rows.tobytes()+weights.tobytes()+probe.tobytes()+
                          pulses.tobytes()).hexdigest()


def detail_calibration(machine):
    movie=detail_random(17321).integers(0,256,(13,9,17),dtype=np.uint8)
    movie[:,:,:2:1]=np.array([104,152],np.uint8)
    labels=[]
    for kind,s,band in [('independent',1,24),('seam',2,0),('masked',1,48),
                        ('reordered',3,12),('flicker',1,24),('alias',2,24),
                        ('scrambled',1,8),('clip',2,24),('clip',1,0)]:
        clip=movie if kind=='clip' else None
        d=detail_case(kind,s,band,8)
        if clip is not None:
            d.update(ticks=len(movie),up=0,down=0,speed=0)
        h,w=(9,17) if clip is not None else (15,19)
        a=detail_verify_small(DetailRun(machine,h,w,clip,128),d,clip)
        labels.append(a)
        if kind in ('independent','clip'):
            b=detail_verify_small(DetailRun(machine,h,w,clip,256),d,clip)
            detail_require(a==b,'Thread layout changed a response')
    return dict(complete_movies=len(labels),layout_repeats=3,digest=detail_digest(labels))
