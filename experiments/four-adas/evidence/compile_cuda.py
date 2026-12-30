from ctypes import *
from pathlib import Path
import sys
root = Path(__file__).resolve().parent
lib=CDLL(str(__import__("os").environ.get("NVRTC","libnvrtc.so.12")))
lib.nvrtcGetErrorString.restype = c_char_p
def check(code):
    if code:
        raise RuntimeError(lib.nvrtcGetErrorString(code))
for arch in sys.argv[1:]:
    prog=c_void_p()
    print(arch)
    check(lib.nvrtcCreateProgram(byref(prog),(root/'engine.cu').read_bytes(),b'engine.cu',0,None,None))
    options=[b'--std=c++11',b'--gpu-architecture='+arch.encode(),b'--ptxas-options=-v']
    code=lib.nvrtcCompileProgram(prog,len(options),(c_char_p*len(options))(*options))
    size=c_size_t()
    check(lib.nvrtcGetProgramLogSize(prog,byref(size)))
    msg=create_string_buffer(size.value)
    check(lib.nvrtcGetProgramLog(prog,msg))
    print(msg.value.decode())
    check(code)
    for fmt in ['PTX', 'CUBIN']:
        check(getattr(lib,'nvrtcGet'+fmt+'Size')(prog,byref(size)))
        if not size.value:
            continue
        data=create_string_buffer(size.value)
        check(getattr(lib,'nvrtcGet'+fmt)(prog,data))
        print(fmt, size.value)
        if fmt=='PTX':
            print([l for l in data.value.decode().splitlines() if '.entry' in l or '.local' in l][:20])
    check(lib.nvrtcDestroyProgram(byref(prog)))
