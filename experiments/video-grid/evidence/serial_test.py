"""Run the GPU entry points as C++ for layout and arithmetic tests only."""
import ctypes, os, sys, json, tempfile, subprocess
from pathlib import Path
from types import SimpleNamespace
import numpy as np
ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from device import MovieGPU, movie_digest


def serial(root=ROOT):
    with tempfile.TemporaryDirectory() as tmp:
        lib = Path(tmp)/'serial.so'
        subprocess.run([os.environ.get("CXX","g++"), "-O3", "-std=c++17", "-fPIC", "-shared",
                        str(root/"serial_device.cpp"), "-o", str(lib)], check=True)
        launch = ctypes.CDLL(str(lib)).cpu_call
        U = ctypes.c_uint
        launch.argtypes = [U,U,U,ctypes.POINTER(ctypes.c_void_p),U,U,U]
        launch.restype = None
    class CPU:
        def __init__(self):
            self.back = False
            self.cuda = SimpleNamespace(
                runtime=SimpleNamespace(getDeviceProperties=lambda _: {"name":"serial"},
                                         memGetInfo=lambda: (1,1)),
                Device=lambda: SimpleNamespace(id=0,compute_capability="host"))
        def __getattr__(self, attr):
            return getattr(np,attr)
        asnumpy = staticmethod(np.asarray)
        def RawModule(self, **kwargs):
            return self
        def get_function(self, name):
            what = ("prefixes","mark","continuations","check_triples").index(name)
            def run(grid, block, args):
                fields = (1,0,2,0)[what]
                start, sections = (*map(int,args[:fields]),0,0)[:2]
                arrays = args[fields:]
                assert len(arrays)==(2,3,6,3)[what] and all(a.flags.c_contiguous for a in arrays)
                data = (ctypes.c_void_p*6)(*[a.ctypes.data for a in arrays])
                launch(what, grid[0], block[0], data, start, sections, int(self.back))
            return run
    return CPU()


def exercise():
    cp = serial()
    ref = json.loads((ROOT/'fixture.json').read_text())
    machine = MovieGPU(cp, (ROOT/'engine.cu').read_text())
    print('Host entry-point reference cases',machine.test(),flush=True)
    work = [(0,4,256,False),(0,1,128,True)]
    work.extend((int(piece),8,256,True) for piece in sys.argv[1:])
    for idx, sections, threads, reverse in work:
        cp.back = reverse
        piece = machine.piece(idx,sections,threads)
        obs = movie_digest(piece)
        print(idx,sections,threads,reverse,obs,flush=True)
        assert ref['pieces'][idx] == obs


if __name__ == '__main__':
    exercise()
