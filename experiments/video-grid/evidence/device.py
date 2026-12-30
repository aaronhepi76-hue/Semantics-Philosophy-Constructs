"""A single GPU scans every last view. Classes are ordered exactly on the host."""
import numpy as np
from account import *  # standalone
from coord import *  # standalone


def video_cupy():
    import importlib.util, sys, subprocess, shutil, re
    if importlib.util.find_spec("cupy") is None:
        major = None
        for exe, pattern in ((["nvcc", "--version"], r"release (\d+)"),
                             (["nvidia-smi"], r"CUDA Version:\s*(\d+)")):
            if shutil.which(exe[0]):
                out = subprocess.run(exe, capture_output=True, text=True, timeout=20)
                m = re.search(pattern, out.stdout)
                if m:
                    major = int(m[1])
                    break
        ensure(major in (12, 13), "Select a recent Colab GPU runtime and rerun.")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", f"cupy-cuda{major}x"])
    import cupy as cp
    ensure(cp.cuda.runtime.getDeviceCount() > 0, "Select a Colab GPU and rerun.")
    return cp


def exact_classes(ids, values):
    # Each id is the concatenation of the local M index and 16-bit X.
    # Only duplicates have been copied from the GPU. Sort on all 3 words.
    if not len(ids):
        return np.empty((0, 3), 'uint32'), np.empty(0, 'uint32')
    ids = np.asarray(ids, dtype='uint32')
    order = np.lexsort((ids, values[:,2], values[:,1], values[:,0], ids >> 16))
    ids, val = ids[order], values[order]
    starts = np.flatnonzero(np.r_[True, ((ids[1:]>>16) != (ids[:-1]>>16)) |
                                  np.any(val[1:] != val[:-1], axis=1)])
    lengths = np.diff(np.r_[starts, len(ids)])
    ensure(np.all(lengths > 1), "A group has lost a member")
    pos = np.argsort(ids[starts])
    groups = np.column_stack((ids[starts]>>16, starts, lengths))
    return np.ascontiguousarray(groups[pos], dtype='uint32'), ids & np.uint32(65535)


def movie_rows(start, legal, groups, xs, hits, low):
    # Recover the same membership bytes as the independent host sort.
    # Each row stores the number of legal prefixes, number of repeated
    # classes, their sizes in order and each first mask in its exact class.
    n = len(legal)
    per = np.bincount(groups[:,0].astype(np.int64), minlength=n)
    progress = np.r_[0, np.cumsum(per)]
    sizes = groups[:,2].astype(np.int64)
    many = np.zeros(n, dtype=np.int64)
    np.add.at(many, groups[:,0], sizes)
    loc = np.r_[0, np.cumsum(2 + per + many)[:-1]]
    raw = np.empty(2*n + len(sizes) + len(xs), dtype='<u4')
    raw[loc] = legal
    raw[loc+1] = per
    if len(groups):
        begin = np.cumsum(sizes)-sizes
        idx = np.arange(len(groups))
        dest = begin + idx + (groups[:,0].astype(np.int64)+1)*2
        raw[dest] = sizes
        runs = np.repeat(idx, sizes)
        within = np.arange(len(xs)) - begin[runs]
        raw[dest[runs]+1+within] = xs[groups[runs,1]+within]
    rows = []
    for b in range(n):
        left, right = map(int, progress[b:b+2])
        freq = np.bincount(sizes[left:right])
        hist = [[int(k),int(freq[k])] for k in np.flatnonzero(freq)]
        count = hits[left:right].sum(axis=0, dtype=np.uint64).tolist()
        if left == right:
            first = [-1]*8
        else:
            first = ((np.arange(right-left, dtype=np.int64)[:,None] << 16)
                      + low[left:right].astype(np.int64))
            first[low[left:right] > 65535] = 1 << 60
            first = [v if v < 1<<60 else -1 for v in first.min(axis=0).tolist()]
        rows.append([start+b, int(legal[b]), right-left, int(many[b]),
                     max(0,len(freq)-1), *count, *first, hist])
    def members(b, k):
        row, offset, size = map(int, groups[progress[b]+k])
        ensure(row == b, "Invalid member index")
        return xs[offset:offset+size].tolist()
    return make_piece(rows, raw.tobytes(), members)



class MovieGPU:
    def __init__(self, cp, source):
        self.cp = cp
        self.module = cp.RawModule(code=source, options=("--std=c++17",), backend="nvrtc")
        self.functions = {k: self.module.get_function(k) for k in
                          ("check_triples", "prefixes", "mark", "continuations")}
        dev = cp.cuda.Device()
        prop = cp.cuda.runtime.getDeviceProperties(dev.id)
        name = prop["name"]
        self.device = dict(name=name.decode() if isinstance(name,bytes) else str(name),
                           gpu=str(dev.compute_capability), cupy=cp.__version__,
                           free_GiB=round(cp.cuda.runtime.memGetInfo()[0]/2**30, 2))

    def test(self):
        cp = self.cp
        rows = ref_samples()
        n = len(rows)
        packed = np.asarray(rows + [rows[0]]*((-n)%128), dtype='uint32')
        checks = cp.empty((len(packed),3), dtype='uint64')
        triples = cp.empty(len(packed), dtype='uint64')
        self.functions["check_triples"]((len(packed)//128,), (128,),
                                        (cp.asarray(packed), checks, triples))
        a, b = cp.asnumpy(checks), cp.asnumpy(triples)
        for i, (x,m,y) in enumerate(rows):
            ensure(tuple(map(int,a[i])) == ref_prefix(x,m), "Prefix mismatch "+str(i))
            ensure(int(b[i]) == ref_triple(x,m,y), "Film mismatch "+str(i))
        return n


    def piece(self, pid, sections=4, threads=256):
        cp = self.cp
        start = pid*STEP
        total = STEP*65536
        ensure(0 <= pid < END and threads in (128,256) and sections in (1,2,4,8,16),
               "Invalid GPU launch")
        records = cp.empty((total,3), dtype='uint64')
        future = cp.empty(total, dtype='uint64')
        table = cp.full(2*total, 0xffffffff, dtype='uint32')
        keep = cp.zeros(total, dtype='uint32')
        self.functions['prefixes']((total//threads,), (threads,),
                                   (np.uint32(start), records, future))
        self.functions['mark']((total//threads,), (threads,), (records, table, keep))
        legal = cp.asnumpy(cp.count_nonzero(records[:,0].reshape(STEP,65536),axis=1))
        where = cp.flatnonzero(keep)
        vals = cp.asnumpy(records[where])
        keys = cp.asnumpy(where)
        groups, xs = exact_classes(keys, vals)
        count = len(groups)
        hits = cp.zeros((count,8), dtype='uint32')
        low = cp.full((count,8), 0xffffffff, dtype='uint32')
        if count:
            arguments = (np.uint32(start), np.uint32(sections), cp.asarray(groups),
                         cp.asarray(xs), records, future, hits, low)
            self.functions['continuations']((count*sections,), (threads,), arguments)
        return movie_rows(start, legal, groups, xs, cp.asnumpy(hits), cp.asnumpy(low))
