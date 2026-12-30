"""Independent optional C++17 run of a specified interval. No Drive or CUDA."""
import ctypes as ct
import os
from pathlib import Path
import subprocess
import tempfile

import numpy as np

HERE = Path(__file__).resolve().parent


class LocalCases:
    def __init__(self, parallel=False):
        with tempfile.TemporaryDirectory() as tmp:
            library = Path(tmp)/"cpu.so"
            subprocess.run([os.environ.get("CXX", "g++"), "-O3", "-std=c++17",
                            "-shared", "-fPIC", *(["-fopenmp", "-march=native"] if parallel else []),
                            str(HERE/"cpu.cpp"), "-o", str(library)], check=True)
            self._compare = ct.CDLL(str(library)).compare
            self._compare.argtypes = [ct.c_uint64]+[ct.c_uint32]*6+[ct.c_void_p]
            self._compare.restype = None

    def __call__(self, first, count, n, d, family, seed=230237, offers=2):
        if (n not in (4, 8, 16, 32, 64) or d not in (2, 4, 8, 16) or family not in (0, 1, 2, 3)
                or (family == 2 and n <= (1<<d)) or (family == 3 and (n,d)!=(8,2))
                or not 0 <= first < first+count <= 2**64 or not 0 < count <= 2**24
                or not 0 <= seed < 2**32 or offers not in range(4)):
            raise ValueError("Invalid case range or group")
        result = np.full((count, 4, 5), 0xffffffff, dtype=np.uint32)
        self._compare(first, count, seed, n, d, family, offers, result.ctypes.data)
        if np.any(result == 0xffffffff):
            raise ValueError("Incomplete case")
        return result
