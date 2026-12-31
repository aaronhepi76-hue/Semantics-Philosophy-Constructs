"""Serial dispatch of the actual per-pixel CuPy kernels for local checks."""
import ctypes
import numpy as np
from pathlib import Path
import subprocess
import tempfile


class DetailHost:
    xp=np
    device={'name':'serial C++ per-pixel check on CPU'}

    def __init__(self):
        self.temp=tempfile.TemporaryDirectory()
        so=Path(self.temp.name)/'host.so'
        subprocess.run(['g++','-std=c++17','-O3','-fPIC','-shared',
                        str(Path(__file__).with_suffix('.cpp')),'-o',str(so)],check=True)
        self.lib=ctypes.CDLL(str(so))

    @staticmethod
    def host(x):return np.asarray(x)
    @staticmethod
    def free():return 8000000000

    def dispatch(self,k,lanes,n,args,threads):
        args2=[]
        for a in args:
            if type(a) is int:
                args2.append(ctypes.c_int(a))
            else:
                assert isinstance(a,np.ndarray) and a.flags.c_contiguous
                args2.append(ctypes.c_void_p(a.ctypes.data))
        func=getattr(self.lib,'cpu_'+k+'_detail')
        func.restype=None
        func(ctypes.c_int(lanes),*args2)

    def sync(self):pass
    def release(self):pass


if __name__=='__main__':
    from check_device import *
    print(detail_calibration(DetailHost()))
