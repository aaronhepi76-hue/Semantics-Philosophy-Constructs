"""GPU preflight and two-buffer collection. No simulation ever falls back silently."""
from ledger import *  # standalone
import importlib.util
import shutil
import subprocess
import sys


def load_cupy():
    if importlib.util.find_spec("cupy") is None:
        # Colab usually supplies this. Match its CUDA toolkit if an install is necessary.
        major = None
        for exe, pattern in ((["nvcc", "--version"], r"release (\d+)"),
                             (["nvidia-smi"], r"CUDA Version:\s*(\d+)")):
            if shutil.which(exe[0]):
                out = subprocess.run(exe, capture_output=True, text=True, timeout=20)
                m = re.search(pattern, out.stdout)
                if m:
                    major = int(m[1])
                    break
        need(major in (11,12,13), "Select a Colab NVIDIA GPU runtime first.")
        package = "cupy-cuda%dx" % major
        print("Installing", package, "in this Colab runtime")
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", package], check=True)
    import cupy as cp
    need(cp.cuda.runtime.getDeviceCount() > 0, "No CUDA GPU. Select a Colab GPU runtime.")
    return cp


def changed_offers(raw, offers):
    record = raw.copy()
    mask = np.array([63,15,15,15,15],dtype=np.uint32)
    return (record & ~mask if offers == 0 else record ^ mask if offers == 1
            else record if offers == 2 else record | mask)


class Device:
    def __init__(self, cp, source):
        self.cp = cp
        self.stream = cp.cuda.Stream(non_blocking=True)
        self.kernel = cp.RawKernel(source, "survey", options=("--std=c++17",), backend="nvrtc")
        dev = cp.cuda.Device()
        prop = cp.cuda.runtime.getDeviceProperties(dev.id)
        label = prop["name"]
        self.info = dict(model=label.decode() if isinstance(label,bytes) else str(label),
                         compute=str(dev.compute_capability), cupy=cp.__version__,
                         free_GiB=round(cp.cuda.runtime.memGetInfo()[0]/2**30,2),
                         processors=int(prop["multiProcessorCount"]))
        self.block = {n:128 for n in (4,8,16,32,64)}
        self.capacity = {n:STRIDE for n in self.block}
        self.buffers = []
        for _ in range(2):
            host = cp.cuda.alloc_pinned_memory(2*STRIDE*20*4)
            self.buffers.append((cp.empty((2, STRIDE,4,5), dtype=cp.uint32),
                                 np.frombuffer(host, dtype=np.uint32).reshape(2,STRIDE,4,5)))
        print("Device",self.info,flush=True)

    def dispatch(self, target, k, count, group, seed, offers=2, block=None):
        n,d,f = group
        threads = self.block[n] if block is None else block
        need(threads % 32 == 0 and 0 < count <= STRIDE and count*20 <= target.size
             and 0 <= k < k+count <= 1 << 64, "Invalid GPU launch")
        grid = (count*4*min(n,32)+threads-1)//threads
        args = (np.uint64(k), np.uint32(count), np.uint32(seed), np.uint32(n),
                np.uint32(d), np.uint32(f), np.uint32(offers), target)
        self.kernel((grid,), (threads,), args)  # called inside the explicit stream context

    def one(self, k, count, group, seed, offers=2, block=128):
        with self.stream:
            # Sentinels expose any unwritten word in tiny padding tests.
            out = self.cp.full((count,4,5), 0xffffffff, dtype=self.cp.uint32)
            self.dispatch(out,k,count,group,seed,offers,block)
            data = out.get(stream=self.stream)
        return data

    def preflight(self, cases, seed):
        print("Checking all group sizes, histories, transfer conditions and offers.",flush=True)
        for j,(k,g,s,expected) in enumerate(cases):
            raw = self.one(k,1,g,s,block=(64,128,256)[j%3])
            need(raw[0].tolist()==expected, f"GPU mismatch at reference {j}, group {g}")
            if j in (0,9,18,31,39):
                for pair in (0,1,3):
                    probe = self.one(k,1,g,s,pair)
                    need(np.array_equal(probe, changed_offers(raw,pair)), "Offer route mismatch")
        for n,d in ((4,2),(8,4),(16,8),(32,16),(64,2)):
            group = [n,d,0]
            whole = self.one(758,9,group,seed,block=256)
            check_records(whole)
            parts = [self.one(758,4,group,seed,block=64),
                     self.one(762,5,group,seed,block=128)]
            need(np.array_equal(whole,np.concatenate(parts)), "GPU batch boundary changed answers")
            if n==4:
                need(whole[0].tolist()==reference(758,n,d,0,seed), "Own-seed CPU check failed")
            if duplicate(group):
                pair_stats(whole,self.one(758,9,[1<<d,d,0],seed))
        self.info["reference_records"] = len(cases)
        print(len(cases), "full reference records, changed offers and split batches passed.",flush=True)

    def tune(self, seed):
        # Tune physical launches on a disjoint range. No case feeds selection inside Ada.
        cp = self.cp
        frame = self.buffers[0][0][0]
        marks = []
        for n in (4,8,16,32,64):
            # Compare thread block shapes and enough simultaneous rings to occupy the card.
            test_size = {4:16384,8:8192,16:4096,32:2048,64:2048}[n]
            group = [n,4,0]
            # Only hardware tuning uses this high, non-survey range.
            first = (1<<63)+n*65536
            opts = []
            for threads in (128,256,64):
                with self.stream:
                    left,right = cp.cuda.Event(),cp.cuda.Event()
                    left.record(self.stream)
                    self.dispatch(frame, first, test_size, group, seed, block=threads)
                    right.record(self.stream)
                right.synchronize()
                elapsed = max(cp.cuda.get_elapsed_time(left,right)*.001,1.e-6)
                opts.append((elapsed,threads))
                take = frame[:3].get(stream=self.stream)
                if threads==128:
                    original = take
                    check_records(take)
                else:
                    need(np.array_equal(original,take),"Inconsistent tuning launches")
            seconds, threads = min(opts)
            self.block[n] = threads
            # Target a device call under about one second. The first tuning call
            # and host/Drive delays need not fit this target.
            target = int(test_size/max(.001,seconds))
            self.capacity[n] = min(STRIDE,max(128,1<<max(0,target.bit_length()-1)))
            marks.append([n,threads,self.capacity[n],round(seconds,5),test_size])
        self.info['launches'] = marks
        print("Members, threads per block, cases per launch, test seconds, test size")
        for row in marks:
            print(*row)
        print("Only the main comparisons count. State and rule draws ignore tuning.",flush=True)

    def submit(self, position, slot, max_count):
        i,k,room = locate(position)
        group = GROUPS[i]
        n,d,f = group
        paired = duplicate(group)
        size = min(room, self.capacity[n], max_count)
        dev,host = self.buffers[slot]
        with self.stream:
            begin,end,done = (self.cp.cuda.Event() for _ in range(3))
            begin.record(self.stream)
            self.dispatch(dev[0],k,size,group,self.seed)
            if paired:
                self.dispatch(dev[1],k,size,[1<<d,d,0],self.seed)
            end.record(self.stream)
            for j in range(1+int(paired)):
                dev[j,:size].get(out=host[j,:size],stream=self.stream,blocking=False)
            done.record(self.stream)
        def collect():
            done.synchronize()
            return (host[0,:size],host[1,:size] if paired else None,
                    self.cp.cuda.get_elapsed_time(begin,end)*.001)
        return size,collect

    def sync(self):
        self.stream.synchronize()
