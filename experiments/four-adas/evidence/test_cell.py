"""Execute the actual cell offline with a CPU endpoint for the CUDA call.

Tests argument order, buffer reuse, schedule, data collection and restarts.
It cannot verify Colab, the installed driver, GPU numerics or real Drive sync.
"""
import json
from pathlib import Path
import tempfile
import types
import numpy as np

from local import LocalCases
from build import notebook

HERE = Path(__file__).resolve().parent
cpu = LocalCases(True)
seen, sequence = [], []


class Buffer(np.ndarray):
    def get(self, stream, out=None, blocking=True):
        if out is None:
            assert blocking
            stream.synchronize()
            return np.asarray(self).copy()
        assert not blocking
        sequence.append(lambda: np.copyto(out,self))


class Stream:
    active = None
    def __init__(self, non_blocking):
        assert non_blocking
    def __enter__(self):
        assert self.active is None
        Stream.active = self
    def __exit__(self,*args):
        Stream.active = None
    def synchronize(self):
        while sequence:
            sequence.pop(0)()


class Event:
    def record(self,stream):
        assert Stream.active is stream
        self.stream = stream
        self.ready = False
        sequence.append(lambda: setattr(self,'ready',True))
    def synchronize(self):
        while not self.ready:
            sequence.pop(0)()


class Kernel:
    def __init__(self, code, name, options, backend):
        assert code.strip()==(HERE/"engine.cu").read_text().strip()
        assert name=='survey' and options==('--std=c++17',) and backend=='nvrtc'
    def __call__(self, grid, block, args):
        assert Stream.active is not None and len(args)==8
        assert type(args[0]) is np.uint64 and all(type(x) is np.uint32 for x in args[1:-1])
        k,count,seed,n,d,f,offers = map(int,args[:-1])
        target = args[-1]
        assert grid==((count*4*min(n,32)+block[0]-1)//block[0],)
        assert target.flags.c_contiguous and target.dtype == np.uint32 and target.shape[0]>=count
        seen.append((k,count,seed,n,d,f,offers))
        # Tuning compares three rows only. Emulation does no timing measurements.
        length = 3 if (1<<63) <= k < (1<<63)+10**8 else count
        def evaluate():
            target[:length] = cpu(k,length,n,d,f,seed,offers)
        sequence.append(evaluate)


def check():
    s,nb = notebook()
    assert nb == json.loads((HERE/'Ada-evolving-groups.ipynb').read_bytes())
    assert len(nb["cells"]) == 1 and ''.join(nb['cells'][0]['source']) == s
    assert s==(HERE/'Ada-evolving-groups.py').read_text()
    assert not [line for line in s.splitlines() if line.endswith('# standalone')]
    g = dict(__name__='emulated')
    exec(compile(s,'one_cell','exec'),g)
    assert all(name in g for name in ('Device','Writer','run_colab','signature','reference'))
    cp = types.SimpleNamespace(__version__="test-double", RawKernel=Kernel,
        cuda=types.SimpleNamespace(Device=lambda:types.SimpleNamespace(id=0,compute_capability='test'),
        Stream=Stream, Event=Event, get_elapsed_time=lambda a,b:0,
        alloc_pinned_memory=bytearray, runtime=types.SimpleNamespace(
        getDeviceProperties=lambda i:dict(name=b"CPU-TEST",multiProcessorCount=1),
        memGetInfo=lambda:(1<<30,1<<30))), uint32=np.uint32,
        empty=lambda *a,**kw:np.empty(*a,**kw).view(Buffer),
        full=lambda *a,**kw:np.full(*a,**kw).view(Buffer))
    spec = g["signature"](g["CODE_ID"],g["SEED"])
    device = g["Device"](cp,g["CUDA_SOURCE"])
    device.preflight(g["REFERENCE_ROWS"],g["SEED"])
    device.tune(g["SEED"])
    # Exercise the actual on-disk protocol across every group with tiny physical batches.
    with tempfile.TemporaryDirectory() as work:
        g["STRIDE"] = 2
        device.capacity = {n:1 for n in device.capacity}
        a=g["Writer"](work,spec)
        g["collect_run"](a,device,0,10,end=22)
        b=g["Writer"](work,spec,full=True)
        device.capacity = {n:2 for n in device.capacity}
        g["collect_run"](b,device,0,10,end=80)
        c=g["Writer"](work,spec,full=True)
        assert b.head==c.head and b.state["hi"]==80
        assert not sequence
        for i,group in enumerate(g["GROUPS"]):
            x = cpu(1024,2,*group)
            y = cpu(1024,2,1<<group[1],group[1],0) if g["duplicate"](group) else None
            assert c.state["totals"][str(i)]==g["batch_stats"](i*2,x,y)[1]
        assert c.state["hi"]==80
        print("OK. Simulated endpoints only.",len(seen),"dispatches.")


if __name__ == "__main__":
    check()
