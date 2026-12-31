"""One synchronous GPU run. All temporal feedback stays within a given field."""
from movies import *  # standalone
from oracle import detail_reference  # standalone


def detail_cupy():
    import importlib.util, shutil
    if importlib.util.find_spec("cupy") is None:
        major=None
        for exe,pattern in ((["nvcc","--version"],r"release (\d+)"),
                            (["nvidia-smi"],r"CUDA Version:\s*(\d+)")):
            if shutil.which(exe[0]):
                info=subprocess.run(exe,capture_output=True,text=True,timeout=20)
                match=re.search(pattern,info.stdout)
                if match:
                    major=int(match.group(1))
                    break
        detail_require(major in (12,13),"Select a Colab GPU runtime and rerun.")
        subprocess.check_call([sys.executable,"-m","pip","install","-q",f"cupy-cuda{major}x"])
    import cupy as cp
    detail_require(cp.cuda.runtime.getDeviceCount()>0,"Please select a Colab GPU runtime.")
    return cp


class DetailGPU:
    def __init__(self,cp,source):
        self.xp=cp
        with cp.cuda.Device() as dev:
            raw=cp.cuda.runtime.getDeviceProperties(dev.id)
            name=raw['name']
            free,cap=cp.cuda.runtime.memGetInfo()
            self.device=dict(name=name.decode() if isinstance(name,bytes) else str(name),
                             compute=dev.compute_capability,cupy=cp.__version__,
                             gpu_bytes=int(cap),initial_free=int(free))
        self.module=cp.RawModule(code=source,options=('--std=c++17',))
        self.functions={k:self.module.get_function(k+'_detail') for k in
                        ('render','field','history','probe','compare','rows','guard')}

    def dispatch(self,k,lanes,n,args,threads):
        grid=((n+threads-1)//threads,lanes) if k!='rows' else (args[-1],132,lanes)
        self.functions[k](grid,(threads,),tuple(np.int32(i) if type(i) is int else i for i in args))

    def host(self,x):
        return self.xp.asnumpy(x)

    def sync(self):
        self.xp.cuda.get_current_stream().synchronize()

    def release(self):
        self.sync()
        self.xp.get_default_memory_pool().free_all_blocks()

    def free(self):
        return int(self.xp.cuda.runtime.memGetInfo()[0])


class DetailRun:
    """Reuse only allocated buffers, never the preceding movie's state."""
    def __init__(self,backend,h,w,clip=None,threads=128):
        self.backend=backend
        self.h,self.w,self.n=int(h),int(w),int(h*w)
        self.threads=threads
        self.clip=int(clip is not None)
        self.groups=g=2 if self.clip else 3
        self.lanes=l=4*g
        detail_require(1<=h<=65535 and 1<=w and h*w<=35000000 and threads in (128,256),
                       "Image too large, invalid or bad layout")
        if self.clip:
            detail_require(clip.dtype==np.uint8 and clip.shape[1:]==(h,w) and clip.flags.c_contiguous,
                           'Expected contiguous monochrome frames')
        # Per lane six short integers, two pulse arrays, optical codes, one
        # word of probe responses. Per group the history, flags and pattern.
        self.needed=self.n*(l*32+g*19+4+(g-1)*8)+(2*g-1)*132*h*4+(clip.nbytes if self.clip else 0)
        detail_require(self.needed+max(256*1024**2,3*self.n)<backend.free(),
                       f"Need {self.needed/2**30:.2f} GiB plus scratch. Use fewer frames or a smaller raster.")
        xp=backend.xp
        self.movie=xp.asarray(clip) if self.clip else None
        self.image=xp.empty((4,h,w),np.uint8)
        self.weights=xp.empty((l,6,h,w),np.uint16)
        self.copy=xp.empty_like(self.weights)
        self.old=xp.empty((l,h,w),np.uint8)
        self.new=xp.empty_like(self.old)
        self.contacts=xp.empty_like(self.old)
        self.delivered=xp.empty_like(self.old)
        self.arrivals=xp.empty((g,h,w),np.uint16)
        self.hist=xp.empty((g,h,w),np.uint32)
        self.probes=xp.empty((l,h,w),np.uint32)
        self.flags=xp.empty((g,h,w),np.uint32)
        self.pattern=xp.empty((g,h,w),np.uint8)
        self.extra=xp.empty_like(self.flags)
        self.alt=xp.empty_like(self.hist)
        self.rows=xp.empty((g,132,h),np.int32)
        self.pair_rows=xp.empty((g-1,132,h),np.int32)
        self.pair_flags=xp.empty((g-1,h,w),np.uint32)
        self.pair_extra=xp.empty_like(self.pair_flags)

    def run(self,d,keep=False,freeze=False):
        xp=self.backend.xp
        w,h,n,g,l=self.w,self.h,self.n,self.groups,self.lanes
        s,t,half=d['s'],d['ticks'],d['half']
        detail_require(0<s<=4096 and 0<=half<128 and 1<=t<=8193 and
                       (d['kind']=='clip')==bool(self.clip),'Movie mismatch or integer bound')
        if self.clip:
            detail_require(self.movie.shape[0]==t,'Wrong number of decoded frames')
        else:
            detail_require(0<d['up']<=8192 and 0<d['down']<=8192,'Invalid texture period')
        if keep:
            detail_require(n*t*l<10000000,'Full movies are for small validation cases only')
        def go(k,count,*args):
            self.backend.dispatch(k,count,n,args,self.threads)
        base=self.movie if self.clip else xp.asarray(detail_texture(h,d))
        plan=xp.asarray(detail_plan(d))
        self.hist.fill(0)
        self.alt.fill(0)
        self.arrivals.fill(0)
        self.weights.fill(0)
        self.old.fill(0)
        if keep:
            frames,pulses,received,delivered=[],[],[],[]
        for tick in range(t):
            go('render',4,base,plan,self.image,w,h,n,tick,d['up'],d['down'],self.clip)
            go('field',l,self.image,self.weights,self.old,self.new,self.contacts,self.delivered,w,h,n,s,
               half,g,int(freeze),0)
            self.new,self.old=self.old,self.new
            go('history',g,self.old,self.contacts,self.hist,self.alt,self.delivered,self.arrivals,w,h,n,tick,self.clip,s)
            if keep:
                frames.append(self.backend.host(self.image).copy())
                pulses.append(self.backend.host(self.old).copy())
                received.append(self.backend.host(self.contacts).copy())
                delivered.append(self.backend.host(self.delivered).copy())
        go('probe',l,self.weights,self.probes,w,h,n,s)
        go('compare',g,self.weights,self.old,self.hist,self.alt,self.arrivals,self.probes,self.flags,self.extra,self.pattern,
           w,h,n,s,half,self.clip,t,*detail_traits(d))
        go('rows',g,self.flags,self.extra,self.pattern,self.rows,w,h)
        # Exact intersections between the same pixel in connected and
        # each control. Only the flag columns carry intersection meanings.
        xp.bitwise_and(self.flags[0],self.flags[1:],out=self.pair_flags)
        xp.bitwise_and(self.extra[0],self.extra[1:],out=self.pair_extra)
        go('rows',g-1,self.pair_flags,self.pair_extra,self.pattern,self.pair_rows,w,h)
        rows=self.backend.host(self.rows).copy()
        if rows[:,45].any():
            counts=self.backend.host(self.flags)>>28
            y,x=np.argwhere(counts.any(axis=0))[0]
            raise RuntimeError(f"Guard at ({x},{y}) gave {counts[:,y,x].tolist()} for {d}")
        detail_require(np.all(rows[:,28:45].sum(axis=1)==w),'Incomplete row counts')
        if keep:
            return rows,np.stack(frames),np.stack(pulses),np.stack(received),np.stack(delivered)
        return rows

    def actual_probe(self,d):
        """Replay the named response in three physical rasters on separate copies.
        This consumes the final pulse buffers, after saving examples.
        """
        xp=self.backend.xp
        w,h,n,g,l,s=self.w,self.h,self.n,self.groups,self.lanes,d['s']
        y=xp.arange(h,dtype=xp.int32)
        band=(y//s)%3
        trouble=xp.zeros((3,3),dtype=xp.uint32)
        for c in range(3):
            self.copy[:]=self.weights
            for t in range(3):
                if t==0:
                    self.image.fill(0)
                else:
                    frame=(band==(c+t)%3).astype(xp.uint8)*(255 if t==1 else 128)
                    self.image[:]=frame[None,:,None]
                self.backend.dispatch('field',l,n,
                    (self.image,self.copy,self.old,self.new,self.contacts,self.delivered,w,h,n,s,24,g,0,1),
                    self.threads)
                self.new,self.old=self.old,self.new
                self.backend.dispatch('guard',l,n,
                    (self.old,self.contacts,self.probes,trouble,n,w,h,s,c,t),self.threads)
        mistakes=self.backend.host(trouble)
        detail_require(not mistakes.any(),f'Physical probe mismatch {mistakes.tolist()}')
        return max(0,h-2*s)*w*l
