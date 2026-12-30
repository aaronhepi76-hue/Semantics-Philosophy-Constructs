#@title What did the first two images leave available? · Ada · 4 × 4 films
# Select a GPU and run this single cell. Approve the Drive mount to save.
# Finite study. It ends when all 16,384 middle images have been checked.
# Stop and run the same cell to resume. Use one writer per folder.
# The earlier evolving-groups survey is separate. Do not replace an active runtime.
# Live results and examples are in MyDrive/Fable-Video/<run>/Ada-video-live.json.
# Only this study folder is written. No links, credentials or earlier files needed.
# If missing, the cell installs CuPy for the Colab runtime's CUDA version.
# Every 64 middle images are checked against the separate CPU enumeration.
# Target interval or eight checked pieces, whichever comes first, plus the first piece.
# A device call or Drive write may extend the interval.
RUN_NAME = "four-by-four" #@param {type:"string"}
CHECKPOINT_SECONDS = 30 #@param {type:"number"}

# coord
# CPU reference. Each lit sample is a (time from M, column, row) tuple.
def ref_accounts(x, m, y=None):
    from itertools import combinations
    lights = {(t, i % 4, i // 4) for t, mask in enumerate((x, m, y), -1)
              if mask is not None for i in range(16) if mask & (1 << i)}
    times = (-1, 0) if y is None else (-1, 0, 1)
    paths, cover = {}, {}
    for d in range(9):
        dx, dy = d % 3 - 1, d // 3 - 1
        for t, a, b in lights:
            if t == 0:
                path = {(s, (a + s*dx) % 4, (b + s*dy) % 4) for s in times}
                if path <= lights:
                    paths.setdefault(d, set()).add((a, b))
                    cover.setdefault(d, set()).update(path)
    # All complete paths in a support may coexist because overlap is allowed.
    for size in (1, 2):
        for support in combinations(paths, size):
            if set().union(*(cover[d] for d in support)) == lights:
                yield {d: paths[d] for d in support}


def ref_pairbit(a, b):
    lo, hi = sorted((a, b))
    return 1 << (hi * (hi + 1) // 2 + lo)


def ref_prefix(x, m):
    choices = edges = 0
    lists = [set() for _ in range(16)]
    for account in ref_accounts(x, m):
        choices |= ref_pairbit(min(account), max(account))
        for i, directions in enumerate(lists):
            a, b = i % 4, i // 4
            here = {d for d in account if (a, b) in account[d]}
            directions.update(here)
            for axis, site in enumerate((((a + 1) % 4, b), (a, (b + 1) % 4))):
                for u in here:
                    for v in account:
                        if site in account[v]:
                            edges |= 1 << (i + 16*axis + 32*(u != v))
    choices |= sum(1 << (45 + 9*i + d) for i in (0, 1) for d in lists[i])
    numbers = sum(len(s) << (4*i) for i, s in enumerate(lists))
    return choices, numbers, edges


def ref_ordered(x, m, y):
    return tuple(sorted({(u, v) for account in ref_accounts(x, m, y)
                         for u in account if (0, 0) in account[u]
                         for v in account if (1, 0) in account[v]}))


def ref_triple(x, m, y):
    # For the survey both target sites are lit in M.
    word = 0
    for u, v in ref_ordered(x, m, y):
        word |= ref_pairbit(u, v) | (1 << (45 + u)) | (1 << (54 + v))
    return word


def ref_events(xs, m, y):
    from itertools import combinations
    movies = [ref_ordered(x, m, y) for x in xs]
    legal = [r for r in movies if r]
    if not legal:
        return 0
    distinct = set(legal)
    kinds = {frozenset(a == b for a, b in r) for r in distinct}
    marginals = {tuple(map(frozenset, zip(*r))) for r in distinct}
    singles = {next(iter(p)) for p, q in marginals if len(p) == 1} - {4}
    flags = (True, len(legal) < len(movies), len(legal) >= 2, len(distinct) > 1,
             len(kinds) > 1, {frozenset([True]), frozenset([False])} <= kinds,
             any(a + b == 8 for a, b in combinations(singles, 2)),
             len(marginals) < len(distinct))
    return sum(int(flag) << i for i, flag in enumerate(flags))


def ref_samples():
    from random import Random
    rng = Random(247)
    cases = [(0x02af, 0x005f, 0x208f), (0x08af, 0x005f, 0x208f),
             (0, 3, 0), (0, 3, 3), (3, 3, 0), (3, 3, 3),
             (9, 3, 6), (0x9000, 3, 0x60), (1, 3, 5),
             (0xffff, 0xffff, 0xffff), (0x9009, 0x900b, 0x9009)]
    # Generate legal translations from masks at M. Test corrupted films too.
    for u in range(9):
        for v in range(u, 9):
            parts = [(u, rng.getrandbits(16) | 1), (v, rng.getrandbits(16) | 2)]
            film = []
            for t in (-1, 0, 1):
                image = 0
                for d, mask in parts:
                    for i in range(16):
                        if mask & (1 << i):
                            a = (i % 4 + t*(d % 3 - 1)) % 4
                            b = (i // 4 + t*(d // 3 - 1)) % 4
                            image |= 1 << (a + 4*b)
                film.append(image)
            x, m, y = film
            cases.extend([(x, m, y), (x, m, y ^ (1 << rng.randrange(16))),
                          (rng.getrandbits(16), m, y)])
    return cases


# account
"""What to count for a single middle image, a checkpoint and a complete scan."""
import json, hashlib

FIELDS = ("any", "partial", "multiple", "different", "class_change",
          "shared_split", "opposite", "joint_only")
MASK_COUNT = 16384
STEP = 64
END = MASK_COUNT // STEP


def ensure(test, reason):
    if not test:
        raise ValueError(reason)


def movie_digest(doc):
    return hashlib.sha256(json.dumps(doc, separators=(',', ':'), sort_keys=True,
                                     allow_nan=False).encode('ascii')).hexdigest()


def make_piece(rows, prefix_bytes, get_members):
    # Each group of size >1 is ordered by least first mask. Keep one reproducible
    # class and third image per observed event. Tests within a class can overlap.
    lo = rows[0][0]
    ensure(lo % STEP == 0 and [r[0] for r in rows] == list(range(lo, lo+STEP)),
           "Wrong middle image range")
    examples = [None] * len(FIELDS)
    for i, row in enumerate(rows):
        for event, code in enumerate(row[13:21]):
            if code >= 0 and examples[event] is None:
                group, last = divmod(code, 65536)
                examples[event] = [row[0], group, last, get_members(i, group)]
    return dict(id=lo//STEP, membership=hashlib.sha256(prefix_bytes).hexdigest(),
                rows=rows, examples=examples)


def account(pieces):
    hist = {}
    examples = {}
    legal = many = groups = size = 0
    events = dict.fromkeys(FIELDS, 0)
    for piece in pieces:
        for r in piece['rows']:
            legal += r[1]
            groups += r[2]
            many += r[3]
            size = max(size, r[4])
            for name, n in zip(FIELDS, r[5:13]):
                events[name] += n
            for k, n in r[21]:
                hist[k] = hist.get(k, 0) + n
        for k, any_case in zip(FIELDS, piece['examples']):
            if any_case is not None:
                examples.setdefault(k, any_case)
    total = len(pieces)*STEP
    ensure(sum(hist.values()) == groups and sum(k*v for k, v in hist.items()) == many,
           "Membership accounting error")
    return dict(middle_images=total, prefix_positions=total*65536, legal_prefixes=legal,
                singleton_classes=legal-many, prefixes_in_repeated_classes=many,
                repeated_classes=groups, largest=size,
                sizes={str(k): hist[k] for k in sorted(hist)},
                class_and_last_image_positions=groups*65536, events=events, first=examples)


# ledger
import hashlib as store_hashlib
import json as store_json
import os as store_os
import tempfile as store_tempfile
from datetime import datetime as store_datetime, timezone as store_timezone
from pathlib import Path as store_path


def store_now():
    return store_datetime.now(store_timezone.utc).isoformat(timespec="seconds")


def store_bytes(obj):
    return store_json.dumps(obj, allow_nan=False, separators=(",", ":")).encode("utf-8")


def store_publish(path, data):
    # The rename is the commit point. A stranded .tmp is never a part.
    with store_tempfile.NamedTemporaryFile(dir=path.parent, suffix=".tmp", delete=False) as f:
        temp = store_path(f.name)
        f.write(data)
        f.flush()
        store_os.fsync(f.fileno())
    if temp.read_bytes() != data:
        raise OSError(f"Temporary write failed verification: {temp}")
    store_os.replace(temp, path)
    if path.read_bytes() != data:
        raise OSError(f"Published write failed verification: {path}. Reopen the store.")


class VideoStore:
    """One writer per dedicated folder. Only verified parts determine recovery."""

    def __init__(self, folder, study_id, validate, device):
        if type(study_id) is not str or not study_id.strip() or type(device) is not dict:
            raise ValueError("Expected a study ID and device dictionary")
        self.folder = store_path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)
        self._live = self.folder / "Ada-video-live.json"
        self._study, self._validate, self._device = study_id, validate, device
        self.pieces, self._parts, self._digest = [], [], None
        for path in self._files():
            if path.is_symlink() or not path.is_file():
                raise ValueError(f"Unexpected journal entry: {path}")
            data = path.read_bytes()
            expected, digest = self._name(data)
            if path != expected:
                raise ValueError(f"Gap, fork, damage or foreign file: {path}")
            self._accept(path, digest, self._check(data))

    @property
    def head(self):
        return self._digest and self._digest[:16]

    def _files(self):
        return sorted(p for p in self.folder.iterdir() if p != self._live and p.suffix != ".tmp")

    def _name(self, data):
        digest = store_hashlib.sha256(data).hexdigest()
        return self.folder / f"part-{len(self._parts):03d}-{digest}.json", digest

    def _check(self, data):
        part = store_json.loads(data)
        if (type(part) is not dict or set(part) != {"format", "study_id", "previous", "utc", "device", "pieces"}
                or part["format"] != "ada-video-1" or part["study_id"] != self._study
                or part["previous"] != self._digest or type(part["device"]) is not dict
                or type(part["utc"]) is not str or store_bytes(part) != data):
            raise ValueError("Incompatible study, format or journal chain")
        batch = part["pieces"]
        if type(batch) is not list or not batch:
            raise ValueError("A part needs at least one piece")
        for i, piece in enumerate(batch, len(self.pieces)):
            if (i >= 256 or type(piece) is not dict or type(piece.get("id")) is not int
                    or piece["id"] != i):
                raise ValueError(f"Expected consecutive piece {i} in range 0..255")
            self._validate(piece)
        return batch

    def _accept(self, path, digest, batch):
        self._parts.append(path)
        self._digest = digest
        self.pieces.extend(batch)

    def _publish(self, path, data):
        if self._files() != self._parts:
            raise RuntimeError("Journal changed. Stop other writers and reopen the store.")
        store_publish(path, data)

    def commit(self, pending):
        if type(pending) is not list:
            raise ValueError("Expected a list of pieces")
        data = store_bytes(dict(format="ada-video-1", study_id=self._study, previous=self._digest,
                                utc=store_now(), device=self._device, pieces=pending))
        batch = self._check(data)
        path, digest = self._name(data)
        self._publish(path, data)
        self._accept(path, digest, batch)

    def snapshot(self, info):
        journal = dict(study_id=self._study, head=self.head, pieces=len(self.pieces),
                       utc=store_now(), device=self._device)
        report = dict(info, journal=journal)
        self._publish(self._live, store_bytes(report))
        return report


# device
"""A single GPU scans every last view. Classes are ordered exactly on the host."""
import numpy as np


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


# meaning

INTERPRETATION = {
    "any": "At least one earlier movie works with this new image.",
    "partial": "Some earlier movies in this class fit the new image and some fail.",
    "multiple": "Two or more earlier movies in this class fit the new image.",
    "different": "Two legal movies give different sets of direction pairs.",
    "class_change": "They differ on whether sharing a direction is possible or compulsory.",
    "shared_split": "Sharing is compulsory in one and impossible in another.",
    "opposite": "The first square must move in opposite nonzero directions.",
    "joint_only": "Two legal movies agree on both individual lists and disagree on pairs."
}
DIRECTIONS = ['up left', 'up', 'up right', 'left', 'still', 'right',
              'down left', 'down', 'down right']


def accept_movie(piece, fixture):
    pid = piece['id']
    ensure(type(pid) is int and 0 <= pid < END, "Invalid piece number")
    ensure(movie_digest(piece) == fixture['pieces'][pid],
           f"CPU comparison failed on middle images {pid*STEP} through {(pid+1)*STEP-1}")


def unpack_case(k, example):
    idx, group, y, xs = example
    m = idx*4+3
    summaries = {ref_prefix(x,m) for x in xs}
    ensure(len(summaries)==1 and next(iter(summaries))[0], "Class membership mismatch")
    ensure((ref_events(xs,m,y)>>FIELDS.index(k)) & 1, "Event mismatch in "+k)
    return dict(middle_index=idx, class_in_middle=group,
                M=f'{m:04x}', Y=f'{y:04x}',
                earlier=[dict(X=f'{x:04x}', pairs=[list(z) for z in ref_ordered(x,m,y)])
                         for x in xs])


def video_live(pieces, status, evidence):
    return describe_video(account(pieces), account(pieces[-1:]), status, evidence)


def describe_video(total, recent, status, evidence):
    examples = {k: unpack_case(k,v) for k,v in total['first'].items()}
    return dict(status=status, checked=evidence, covered=total,
                final_piece_of_this_snapshot=recent, meanings=INTERPRETATION,
                count_unit="One earlier summary class of size at least two, with one possible third image. Events overlap.",
                direction_ids=DIRECTIONS, target="p=(0,0), q=(1,0) at M",
                reading="X then M then Y. Hex, bit 4*y+x. Each pair gives the direction at p then q. Empty means illegal.",
                earliest=examples,
                caution="Cumulative, ordered by middle mask. Do not add snapshots or estimate prevalence in ordinary films.")


# run_video
"""One exact direct comparison, independent of the earlier evolving-groups run."""
from pathlib import Path
import re, time



def show_video(info):
    s = info['covered']
    print(f"{info['status']}   {s['middle_images']:,} / {MASK_COUNT:,} middle images   "
          f"{s['legal_prefixes']:,} legal prefixes   "
          f"{s['events']['joint_only']:,} same two lists, different pairs", flush=True)
    if info['status']=='complete':
        print("Each count is for a class and third image. Counts may overlap.")
        for key, n in s["events"].items():
            print(f"{n:>14,}   {INTERPRETATION[key]}")
        ex = info["earliest"]["joint_only"]
        print("First case with equal lists. After the two different starts, both movies have",
              ex['M'], "then", ex['Y'], "(hex).")
        for k in ex["earlier"]:
            print("Start", k['X'], '   ',
                  [(DIRECTIONS[a], DIRECTIONS[b]) for a,b in k["pairs"]])
        print("The survey checks which distinctions survive a proposed memory. "
              "The tracking rule and the grid were supplied.")



def run_video(machine, folder, study, fixture, check_seconds, save_every=8):
    check = lambda p: accept_movie(p, fixture)
    ensure(type(save_every) is int and 1 <= save_every <= END and 0 < check_seconds <= 600,
           "Use a positive checkpoint interval up to 600 seconds")
    store = VideoStore(folder, study, check, machine.device)
    print("Live file", Path(folder)/"Ada-video-live.json")
    print("Recovered", len(store.pieces), "of", END, "verified pieces")
    evidence = dict(recovered=len(store.pieces), comparison="Every 64 middle images against the CPU census")
    def publish(status):
        details = video_live(store.pieces, status, evidence)
        if status == 'complete':
            ensure(details['covered'] == fixture['total'], "Complete totals differ")
        doc = store.snapshot(details)
        show_video(doc)
        return doc
    if len(store.pieces) == END:
        return publish("complete")
    print("Checking the GPU against independent coordinate calculations.", flush=True)
    evidence["reference_films"] = machine.test()
    # Replays are calibration of this examiner's work layout only.
    layouts = {}
    for sections, threads in [(1,128), (4,256), (8,128)]:
        at = time.monotonic()
        piece = machine.piece(3, sections, threads)
        check(piece)
        layouts[(sections,threads)] = time.monotonic()-at
    layout = min(layouts, key=layouts.get)
    evidence.update(layout=list(layout), repeated_test_piece=3, repeated_layouts=3)
    print(evidence["reference_films"], "reference films and three arrangements of piece 3 agree.")
    print("Survey layout", layout, "   These preliminary repeats are excluded.", flush=True)
    pending = []
    last = time.monotonic()
    for pid in range(len(store.pieces), END):
        try:
            block = machine.piece(pid, *layout)
            check(block)
            pending.append(block)
        except KeyboardInterrupt:
            print("Pausing at the last fully checked piece.")
            if pending:
                store.commit(pending)
            return publish("complete" if len(store.pieces)==END else "paused")
        if (pid==0 or pid==END-1 or len(pending)>=save_every or
                time.monotonic()-last >= check_seconds):
            # A hard disconnect during publication is handled on the next run.
            # Never retry a possibly committed write in this live instance.
            store.commit(pending)
            pending = []
            result = publish("complete" if pid==END-1 else "running")
            last = time.monotonic()
    return result


def video_colab(source, fixture, study, label, seconds):
    ensure(isinstance(label,str) and re.fullmatch("[A-Za-z0-9_-]{1,40}",label) is not None,
           "Run name may contain letters, numbers, hyphens and underscores")
    cp = video_cupy()
    gpu = MovieGPU(cp, source)
    print("Device", gpu.device, flush=True)
    from google.colab import drive
    drive.mount("/content/drive")
    folder = Path("/content/drive/MyDrive/Fable-Video")/(label+"-"+study[:10])
    return run_video(gpu, folder, study, fixture, seconds)


VIDEO_CUDA = r'''
// Exact image histories under at most two uniform displacements.
// Used unchanged by the CUDA module and the host check. No training or labels.
typedef unsigned int U;
typedef unsigned long long W;
#ifdef __CUDACC__
#define CALL __device__ __forceinline__
#define UNROLL _Pragma("unroll")
#define POP(x) __popc(x)
#else
#define CALL inline
#define UNROLL
#define POP(x) __builtin_popcount(x)
#endif

// Rows are nibbles and the top-left position has the low bit.
CALL U move16(U f, int v) {
    int dx = v%3;
    if (dx==0) f=((f & 0xeeeeu)>>1) | ((f & 0x1111u)<<3);
    if (dx==2) f=((f & 0x7777u)<<1) | ((f & 0x8888u)>>3);
    if (v<3) return (f>>4) | ((f&15u)<<12);
    if (v>5) return ((f&4095u)<<4) | (f>>12);
    return f;
}
CALL W up(U f) {
    W x=f;
    x=(x|(x<<24))&0xff000000ffULL;
    x=(x|(x<<12))&0x000f000f000f000fULL;
    x=(x|(x<<6))&0x0303030303030303ULL;
    return (x|(x<<3))&0x1111111111111111ULL;
}
struct Report {
    W choices; // 45 bits of global supports, then p and q, nine bits each.
    W number;  // 16 counts, four bits each
    W edges;   // possible equal horizontal, vertical, then possible unequal
};
CALL bool equal_report(const Report &a,const Report &b){
    return a.choices==b.choices && a.number==b.number && a.edges==b.edges;
}
CALL W pairbit(int u,int v){
    return 1ULL<<(u*(u+1)/2+v); // u >= v
}
CALL Report inspect_prefix(U x,U m){
    U here[9], past[9], others[9]; W viable=0;
    U live=0;
    UNROLL
    for(int i=0;i<9;i++){
        here[i]=m & move16(x,i);
        past[i]=move16(here[i],8-i);
        others[i]=0;
    }
    UNROLL
    for(int i=0;i<9;i++){
        UNROLL
        for(int j=0;j<=i;j++){
            // i==j denotes one velocity. No silent extra velocities.
            if(here[i] && here[j] && ((here[i]|here[j])==m)
                                    && ((past[i]|past[j])==x)){
                viable |= pairbit(i,j);
                live |= (1u<<i)|(1u<<j);
                if(i!=j){
                    others[i] |= here[j];
                    others[j] |= here[i];
                }
            }
        }
    }
    W number=0, common=0, separate=0;
    if(viable) {
        UNROLL
        for(int i=0;i<9;i++){
            U a=(live&(1u<<i)) ? here[i] : 0;
            W b=a;
            if (a&1) viable |= 1ULL<<(45+i);
            if (a&2) viable |= 1ULL<<(54+i);
            number+=up(a);
            common |= (b&move16(a,3))|((b&move16(a,1))<<16);
            separate |= (b&move16(others[i],3))|((b&move16(others[i],1))<<16);
        }
    }
    return Report{viable,number,common|(separate<<32)};
}
CALL U middle(U i) { return (i<<2)|3; }
// The index only schedules comparisons. Unequal reports never merge.
CALL U slot_of(Report r){
    W x=(r.number*2654435761ULL)^(r.edges*2246822519ULL)^(r.choices*3266489917ULL);
    return (U)(x^(x>>17)^(x>>34)^(x>>51))&131071u;
}


constexpr W low45=(1ULL<<45)-1;
constexpr W samebits=0x100808104225ULL; // pairbit(i,i) for 0<=i<=8
#ifdef __CUDACC__
#define FIRST64(x) (__ffsll(x)-1)
#define FIRST32(x) (__ffs(x)-1)
#else
#define FIRST64(x) __builtin_ctzll(x)
#define FIRST32(x) __builtin_ctz(x)
#endif
CALL int high_of(int bit){
    return (bit>=1)+(bit>=3)+(bit>=6)+(bit>=10)
          +(bit>=15)+(bit>=21)+(bit>=28)+(bit>=36);
}
CALL W reverse_pairs(W bits){
    W out=0;
    bits &= low45;
    while(bits){
        int bit=FIRST64(bits), i=high_of(bit), j=bit-i*(i+1)/2;
        out |= pairbit(8-j,8-i);
        bits &= bits-1;
    }
    return out;
}
// All maximal legal path masks for a particular support can coexist.
// For each unordered pair in the result, the p and q lists therefore
// recover the precise ordered possibilities. Diagonals have separate bits.
CALL W triple(U x,U m,U y,W possible){
    W rel=0;
    while(possible){
        int bit=FIRST64(possible), i=high_of(bit), j=bit-i*(i+1)/2;
        possible &= possible-1;
        U a=move16(x,i)&m&move16(y,8-i);
        U b=move16(x,j)&m&move16(y,8-j);
        if(!a || !b || (a|b)!=m || (move16(a,8-i)|move16(b,8-j))!=x
                              || (move16(a,i)|move16(b,j))!=y)
            continue;
        if(a&1)rel |= 1ULL<<(45+i);
        if(b&1)rel |= 1ULL<<(45+j);
        if(a&2)rel |= 1ULL<<(54+i);
        if(b&2)rel |= 1ULL<<(54+j);
        if((a&3)==3)rel |= pairbit(i,i);
        if((b&3)==3)rel |= pairbit(j,j);
        if(((a&1)&&(b&2))||((b&1)&&(a&2)))rel |= pairbit(i,j);
    }
    return rel;
}
CALL U sharing(W r){
    return ((r&samebits)!=0) | (((r&(low45^samebits))!=0)<<1);
}

CALL U classify(const U *xs,U n,U m,U y,W both){
    if(!both)return 0;
    W first=0;
    U legal=0, flags=0, classes=0, singles=0;
    for(U k=0;k<n;k++){
        W r=triple(xs[k],m,y,both);
        if(!r)continue;
        ++legal;
        classes |= 1u<<sharing(r);
        U p=(r>>45)&511u;
        if(p!=16u && POP(p)==1){
            if(singles & (1u<<(8-FIRST32(p))))flags |= 64u;
            singles |= p;
        }
        if(!first)first=r;
        if(r!=first)flags |= 8u;
        if(legal>1 && !(flags&128u)){
            if((r>>45)==(first>>45) && r!=first)flags |= 128u;
            // A failure can be between two later members. Check them too.
            if(legal>=3 && (flags&8u) && !(flags&128u)){
                for(U j=0;j<k;j++){
                    W other=triple(xs[j],m,y,both);
                    if((r>>45)==(other>>45) && r!=other){flags|=128u;break;}
                }
            }
        }
    }
    if(!legal)return 0;
    return flags|1u|((legal<n)<<1)|((legal>=2)<<2)|((POP(classes)>1)<<4)
           |(((classes&6u)==6u)<<5);
}

#ifdef __CUDACC__
extern "C" __global__ void prefixes(U start,Report *all,W *future){
    U tid=blockIdx.x*blockDim.x+threadIdx.x;
    Report r=inspect_prefix(tid&65535u,middle(start+(tid>>16)));
    all[tid]=r;
    future[tid]=reverse_pairs(r.choices);
}
// At most half full. Compare every word. A concurrent insertion need only
// identify a representative per class. Reports are already immutable.
extern "C" __global__ void mark(const Report *all,U *table,U *keep){
    U tid=blockIdx.x*blockDim.x+threadIdx.x;
    Report r=all[tid];
    if(!r.choices)return;
    U pos=slot_of(r), base=(tid>>16)*131072u;
    while(true){
        U prev=atomicCAS(table+base+pos,~0u,tid);
        if(prev==~0u)break;
        if(equal_report(r,all[prev])){
            atomicExch(keep+prev,1u);
            atomicExch(keep+tid,1u);
            break;
        }
        pos=(pos+1u)&131071u;
    }
}

// Each block owns a disjoint residue class of last images in its group.
extern "C" __global__ void continuations(U start,U sections,
        const U *group,const U *xs,const Report *all,const W *future,
        U *counts,U *lowest){
    U g=blockIdx.x/sections, section=blockIdx.x-g*sections;
    U b=group[3*g], offset=group[3*g+1], n=group[3*g+2];
    U m=middle(start+b);
    W supports=all[(b<<16)+xs[offset]].choices&low45;
    for(U y=section*blockDim.x+threadIdx.x;y<65536u;y+=blockDim.x*sections){
        W both=supports&future[(b<<16)+y];
        if(!both)continue;
        U f=classify(xs+offset,n,m,y,both);
        while(f){
            U index=g*8+FIRST32(f);
            atomicAdd(counts+index,1u);
            atomicMin(lowest+index,y);
            f&=f-1;
        }
    }
}
extern "C" __global__ void check_triples(const U *xyz,Report *ab,W *out){
    U p=threadIdx.x+blockIdx.x*blockDim.x;
    U x=xyz[3*p], m=xyz[3*p+1], y=xyz[3*p+2];
    Report r=inspect_prefix(x,m);
    ab[p]=r;
    W both=r.choices & reverse_pairs(inspect_prefix(y,m).choices);
    out[p]=triple(x,m,y,both);
}
#endif
'''


VIDEO_CPU = {
  "cpu_optional_trials": 397273701,
  "format": 1,
  "legal_triples_with_repeated_prefix": 179450599,
  "pieces": [
    "5c9ca3674148c1a67a1843a90d6747c5f4cdc415a5ff031b2ea377a0328c5555",
    "2760731aa6b1cdab6478d019e9bed3f148a292b1f5bac54950b76b5a6a934865",
    "e658199b9f81e52bf4f1220235387c1ad06ba7bcb84e12f9c6c20a85e2d7113e",
    "e4dc6cb9114bc75353c50d9561ceaad7e9f8b9708cc4c360cb863c80e0d8df8f",
    "87a4b615fcbb95ddcfb5b30af59f0dc620e573ca1513437d1e488710845d971c",
    "b410f93f1d48657ab29194bb772f831b70683b52b75fdb08e7ff2602a01340fd",
    "6ed5a8e075fba2a10b45b767c6f869980c4247046dd0a4fe039b7aa8ad3ee514",
    "610da6e5980153a43ac657dc647c86018d90dd231b5b582ee62d51c4bee69ef0",
    "4789d41adf8ff9b3333ea9f90b3820ad8099169b93dffd57500fa0b6c31f7bca",
    "9465dd0126a471a40d55ada87bc295007e1cd14869f0f8c14725b301152dd9db",
    "15cf256f506fcc929031042dc9e64b96205b10c8adb297d37d99a029f458936b",
    "ddf1e8e649ddb5046ba9451a53aa614016c82244e9a8126f8f2aade8e3315b24",
    "cef591f6add37b32f6f4c874fffbbd52054ddb1e6e7cafe354135083e1e7ca2f",
    "d6380d42baa3a5a06b122ef9d8e64820fd266349104a2901a49c16045c87950f",
    "b9e067b9654424f7d865bea3420dd0758d5fb219bd63836ab34c55b37d53d3d7",
    "f0839b6a008f2e3e3b081a47c37efe8ded0f06c9370545d1662ab1d2858e7260",
    "91db0dd354a2a7c63ec13d2aee0cac13966c507cc5bfb2a0ad59625be40e1e75",
    "a8ca853c57564759e021add4ee01e5973f00020dbb31b90c8085d2e1706962bf",
    "9b405893cf6680e4462c4d066f500d857506371be9a5f963272020f84efc32b9",
    "877273b84bb02894371471f65a1acfa8ff0cf1d080f0e690e53b1ad95a70c650",
    "5c6f98b8f1eb23a941c68b4445ed4492a77a1fc6f10db654d29da3035ff617e1",
    "b6ecb812be6aecfb5fb4075a80d9fed766825c5a8d4a37589dd5a2910c2d2223",
    "7c80bdda1812272ac8e05166fa94732d3d13b01f3504d7b217acd5a58dbd06ab",
    "0d0f4e63ee7ca5abaac6820a26f0d2a275e319a5a55b52e216ab301e4f918faa",
    "64ef24ca51d5a6330e00b29de69a8bf73d5063d354035151ea5ffc7136461e9f",
    "87c6be153957420db91f9c534a0ece09fa66f4c1af974cfd7a1d0404c04d3463",
    "9cb030765b87c5088f04c52325fe550f684306de2d7e13261f327016895a5b21",
    "c92d72157369687c51b2000fc4a5e6583cd5f58d9de7973c47e4295be1ccba89",
    "dbed03afe41c31e2b3a6a53a7e00c0186d270b10d683f3d670daabd5d44f7d3e",
    "40aa808203d46909ec17e408d8f3a337230718ea7c3a5ec125086d3fa2f76d30",
    "dd995522f16cab907735e160a1588cb0fecdff5bfa316d770cba199f17001de3",
    "16548121ca1af25ea9d13e6f996ecf41e0025ef3fd386436f9af41a9296357b9",
    "844ca5ecc466486a09f11cb9fbb3835e5ca1a9767a5b1d8737723bc41682918f",
    "8211d91dd99e28ffe734fe1a40b66f865f89abceb0c0255387339e7b819bf06c",
    "3e0d63a1b7cff0b07e5a0867af1981448caf4f6c98ee23ca1ade78692db82916",
    "438256ae731099a1a6de985fcba1941730b093f6a511f34e353c61377e9fa7ba",
    "f2eb552f6d36c65d8ef297cd25cf475bf8cebb1fa492fa1531ab4bf251a59629",
    "94f9dfaa9746e05e6248d46bdf731ef044e20265c73db1d686531ea937839c16",
    "402d2cb157afa4d49b98521756287372f8c4917e75a8a72073c2d44a0e4cd3ca",
    "799b2c670450168988b26a387947db48142fc214e482478be3a9bb04291e9af3",
    "761669f1c5941f25a997dd90b783215f578c9e6aecd0a5b8ef3d8e2036e5de07",
    "89899db3a98ec395054d0a805964cf2db38911bcfe69da3b2eefeb5c737ce55a",
    "878837c9cf5cbed18649ad70aa032a99cc6fff365b4982cf6cdaba7bbca921ef",
    "7ebb4592c3301e82cb3a73d5829b189222b999baa383366dcead32cff673d779",
    "05260e16e8392a98104341a7571f7657b15d7001b71987748ab57eb0bb24b83c",
    "93c8819f6342060b0a4ce9882d8b66dccaa472adf15bd9ca16d652345b27f864",
    "d43a85ed20347015934c69d8d2d3f6c1e0a497b3e7dfe22b301577e11f7bf000",
    "87989aedf239707f449748a9eedc6b3c75e581ffcb3e22e126710419df9fb5e5",
    "1f1048342a90368ed68c0826ae1d468a5e05f592667fdec243c92c8afead2dc9",
    "1dbbd8889df826bf9c5d5986c51e98bcca184f1216cf03166ff422f93dcd5dc7",
    "320a0657f80637f31c801d1406be18b392aafdb8adf2552502448363003ca426",
    "28eedbe413a9e306efbd808cfdf0d204f8568c8027b8112fa5512ea8364d3cf4",
    "ef8808a52ba10f9092e36e313b6d57f081945a88f97ceaeccc8cbab912afb426",
    "2d8da8edbe07d077aeee49c3bf36f060cfeb4391d704e43df423556431ace0da",
    "8ee6121e9caa159161d65d7c54645c641ff08e940619faa5241b6fa74cbb0c61",
    "ed7019875c8ab0f897ce77928a22bb9510350081fda3b1579092622c7d382655",
    "4db5b6bdde11d8f5bdb8c2e7fe3278c3c292ecb7d6f37b1fbd558111dbfb41c3",
    "acfcc9a4aa7b28858c46f352b65a28646afafc34c8d6340c34300deeca84f846",
    "15264f49bc6f2344537378bb61c8e63dbc626c4bd293d2faf8f8adbe00261ab1",
    "209f6c494a0d36b2dc2dd07656743bd6c537621365dfe5528363f3110f22e469",
    "d83ce687bd9314221e9ae510bbfcb3687d5442fd7eceba18496bdbf9645bba17",
    "24ded890a972219e03a3fdca9116d56f3d5b0ba56ef7e1f940d2bebfb42101c9",
    "91b94b0cc20c60087d773e9a431ba3c47d71aee387d12443c76184eeecd1e489",
    "22677b0478d0fe45f59617d566c8d1ddb83a5788b8eccb9e2f29f6e72950489e",
    "ab5f9143d658b2c833edd19845dcb05d340e5a68e9f26c365bfc49a67dd5c2e7",
    "3f9579ce4c552c2feda78cb0d4d7c500a3ebcab628dc910b4f1ba95ebd2aa843",
    "db2c890de10845b410bc0509f89dc9788d9687c9bbc4d264be034eed78978665",
    "8b9085b3f33ebe32f03ecf1e5932e48ea68696f56ea7f6aa8b6044fb00f0c059",
    "ddd14f57b1f2c5bb772b07217d09150e11cbc93f99a1f4f64ca097462d138bb7",
    "9b2f9d53d22233a22c315230d6df5856e1a1b7f904775cee01fee72de11f5ae9",
    "ed352d5baeccf50157a791c39ad6b63a470a4e068409619858ddfd6674f2b0a0",
    "aededf12dfe1d4c25ca8524b3902575127a80094f51fb3965c65f17773e58d2a",
    "6a03b0428675cf574235a1b2446b07189c862cb55de88c5d7e85ab3fd1b66547",
    "504daecb17c1312d9febae33f1ebe2580436414154ba33cd905646b83bfd7fd4",
    "baabb40107ec8ddc791ecda8a1be7cffd942b8a1f65e175f7cf43a0dd6c14831",
    "667fb66464b3ad6201decf098d99a91c57d651bb121cf88d829871abf02b8757",
    "4fc23626f07d6ee1f950af01f02454160076b106b6de58f239bfb0c8fbb1425c",
    "fde19f4ea375a9853209040d57202cf3b20735ee03158c6834b1f364ca271f04",
    "c30eea70e5629538502b5f53b3732400f31106e40622a510173205ce1c1f8f15",
    "08f82c9c5123ded83b94d9f8874f364598ea08d46682595b9483cab38150a2bd",
    "2aa93a7a8f15b3e0937ff8bed1a9c7e4789d4a5f3d1446203478c3a35e208ada",
    "df56130e04ae9566390612af64b5d20f7cb1d495f6742b2650d4ca841b616a03",
    "5d2d31943a65d72285cfe5d05907e50749378be074c1ebf1c85b0475ad0dcd03",
    "665430120900e49a740b7be261bee4954c4160fdfee0552b30a91c3b0f53cf34",
    "f349bd865f56efd681a0efa3d3bb96c1594b91d9b1e69c88b0161a1900c4b734",
    "2c12771c317504b7425b9616679f661e702f414abb2cffae52fdebbb4af5e6b1",
    "ca207618449c1a34562f09cb8ae0c64c1f9ef310a5b63ff106b3316c49e4b5df",
    "6f7199fc255d1024ed0ebb44c0cdccc90c8fbfd0083ec14a4cc8f9e3ea4504f7",
    "854c63a1204fb939c0aef7997cce6fdc7e81a46209c1403bec5adb268a14c936",
    "e6c1c5fb4e53d05eddb0ec177092899ddec9ace5f98630b629f0bca91e98ff4d",
    "5fa8d056698d6006bf27b92ff3002a50fc717def733229ac3fa9e32174fdc8dc",
    "bd716d4443e07ba0b3ca1f8875b730a08970687f8af1bf4a80e0fb91b92bbc1f",
    "cd23dc887545e361a880b011b3ee3d44dfe616a829e02f0c6c20430a359f875d",
    "0bedccacfb64c3cda9c6e4c2b220f898f317d36689a5f2b4535ee7fc7fb07d83",
    "9928840b37ecf73fc5c52faad8c7d8ef9473d6a26c94ceffe27f627883c552fa",
    "1649aee6abfe8a6effce0f8227a70bea64029983c46a39f90d6142e40831ed2f",
    "dc26baabd39437e6e5eae7d70f17596e160f2f0829e09b7b8f867fe1788b08e1",
    "4f205c299578f783ce97be465c0fb5b1061922cd22953e70ad2d3f8ccb7086be",
    "6514fe44ecbe2692e9e174ec23816ff075cc875f8a04b62a246b53f92ee38c52",
    "7a088a18ccb5e55e4547782a75f611ef4fe7dbabd24de1db1a2acab16c3a61be",
    "9a2278aec946df37a9e1d26759b34f8790347ff2c483204f556a9aaa63ff53e3",
    "f938dd7a121cfe9d173c40280fc7ea5a1c13bbd36a0a45b82a03c5001a344c5b",
    "06f360ff902fe24724dd3dfcbb57a959f125c30ad7f2368f38cc535b35ff9190",
    "564fd5555a95b94586af92ce7ddf38e3f3a95ce64a9b7dba866cdd3eafb94bf8",
    "a7322f26ac65e50042079249af5e491898f111f156b0391baa9fe1e8f3af45b4",
    "c5e76925454fb541d4cd8040de324e8d25186e285ae788fdb924accf8d7da2cc",
    "92e1cd49e55312ae1ce89433e4c81e17be4acbbc8220274916395ef823d94ae0",
    "08b597f7d28c831bf475671052b273f538d5073ef35f096ada248ff4f6490f50",
    "3edaf9c91ce590babfbafae21ffb9aec08a8ca0792717c354185b15a77fea147",
    "ff0b97c30d403afb5be8e56dc0e4dfd0d2d9473cad42f4db9f36b19ecbcc1d24",
    "0d78580607d29fadf09bd66a91658b86879a0b04c8aa1e6135f34acfaf5d41a7",
    "c39e27448c58b4f3b78dbb6e659bfbea5a35ece4ff017fcb068a06d3e76a1524",
    "09ba5dc58b6a0575bbeac2ec32e20ac6c88cc155367da3d53ef9ad939417d227",
    "7aef4afcd085695d95c64d752067b3b543e9f5f03aa8f9f570b8fba5aaf13fa9",
    "e1777d2434272140d5ac7de98f57e30ac16d889d96122b6f202723410dc8fdd6",
    "1ff5e5735b88362d2001a1b4a6acad71e91526331dbd9c20bc3b5b5a284f2b27",
    "4516a6ab7f534591ca034a965af89e83336c0b37a7449b196232882a398041ed",
    "e671a451a20e1bc53820b9865ded0c52e30a2e3b28c773e0b0cee04ff5fb899f",
    "d15ea8cce62f36ed88daa6ffa645519a708fc8c206b652eb74b595ca1d3b367b",
    "40b708b55163dd4fc88bb56759040d7c007bdd17f46394efd841ea2e0305ae9f",
    "d0d87a6e8e4a5cb65702958d023e981007d2a98acc7ad3c0e19a19c364349626",
    "1ca138df018a5a6f6a93008eac9b3220688c361123ac85393307acec2845bf70",
    "0f2abfae3c8c4b1b39826b127f2db1502b23fd63ea9835cb7b3047aceedc4d9d",
    "0199b69d699f7b2b235d5a7a2f5e702b8216cb1f1d952ac123d68bcda352f3d6",
    "df0275a21ce6618511af96c291b0f5f993ce06548004ee9711dd677a7df72439",
    "cdb506b0a72039735f22d510cf57962f490ea637876ae8a0d611834efcfd44bc",
    "f92386737738c393340d658614819369d38291c9f784e62a56484aebad6aa0ee",
    "f9a6bf7405f07cf54a010d4d4716c9b675baedfc1ebe6e08eb94798f463e567d",
    "2f45f8909323887b7c367fa62ee44ae2208d03bca6a89b50b135828e1964ba4d",
    "9824f4edf7cf7cd627cab921bf8ae4ddc7906910cc6427204c0d08f86430fe9a",
    "c14f56888ef68a5653635219e14d2134e3c3b60862b0fc7e03b38781b5cfc29d",
    "82a14c74a506238bd8b2f56eb7ba11542b2a428ea6581eb09cad8eb7bce3ca28",
    "28d4eeb7eb90b6d4d84a9de016497837e19e3b8b4f79aafa2a3cccebf73d92d2",
    "91e1da21b84e5cf5dcba3abdb5940fadbcd01de4b1c2d6f7d47ec0a62b5a1805",
    "2797054d63d4ebc541bae63a3ccfb78c1343e0033a136c9075685fe15d9082f8",
    "ca66b698d9476b5895d112779392c17750eded076f11019b8701394866af77a8",
    "9fee4e45e5bb5510d337c3f21bc86d4f1a25d377e655649664e67c3345fa1af2",
    "f3f88e17e61354479c805341ce7576f22338bf995b09f5573e5367f06f2a5caf",
    "60160b359e0b5baf4db2add4e24ea31e358d238987efc7cec4b36612814b3bbb",
    "bdacd0150050e7a7a03933b7ccc14f5ba65038a5bce75e60dc1b8d8987faf452",
    "b8eb0aeba6c86acd93d7138ae4243456102c8a789a2b8ccde43713dada21c4de",
    "18d9b4ca16b666219c476b09cce6c322f21517b91aaa8a66d4a729cdee6b7184",
    "f737a8eeed23bdcfbfde2e5c13a6ed5e974eeef542b38be0f23de35a7182bec9",
    "5a295b2218efe6faed0e970b14f7edebdf20ad8ce2919a3626544cfa996e5a89",
    "54d61e1604f1ac92a72687bbe5788eca08ce826093bc68e9fe8fc8ac9bf15d21",
    "5182beb75cd2ba7f79c4b2a5a2b027ddc70292b2716ca6f79c6c04dd43956af1",
    "90bfc69911a23fad01dc91cdcadec89785f1963d9329325dd06048df67242cc9",
    "1a7ca5ec60340b2c9fef1d939374abcd43f6bef28fc2897ee83431a27b047650",
    "49facbc8ca98acb535139cb6669dffc13d360d1e317e627e99b274f3b67d7724",
    "55d67a85e49395f30a9a6e6542970f70805bda7733946c8e8b85742ac31c7766",
    "10255dad557707ce71127b86e60405aad6e8de8755960cd6825b33f5a9ee0e62",
    "b2aa4c704485e9596079d984db9c6dce0a56a26dff78d12919478718a1b82989",
    "16a44a5f4491094456654dba9b5ec9fd3b7fecd3beb54f6c2b9488d8dbeb8327",
    "991d887b669d263aa90e4abd430cbd96e6ea222a4797d4d40e2fa60aa90e38a9",
    "6d8529d13840c991e49d7b4b7ca9c81324642cdb24b9c66a062f4a15e02979c3",
    "1a3edba6e749795a9a5a0f039016485a7cbc3783074943346bece3be62613a13",
    "e3e829ce2779b58bae5ee00a4f9236baca1cd9e084fbbe84c5cd1f283ff3b6a1",
    "3f639d8104e7f24e6de3d1a0401e3b24999a3033d987ac22a474319d5536e660",
    "c66926f650281a6573ae1ad00a558d05fc4774b11dc68fab19ec14ee5de8a63c",
    "d40eb8a21b72467e627b7eda897df0b50c992d908e28e7837a5dce91871b2e67",
    "5f93aa28b8f10187ace0e8948abe6e41e74c594274c0c432a38e4723d45a4750",
    "5e01e206173df1916434e20e185d0c08d27549237754fff3cd8f2b939c0b8125",
    "170ec4f5a6c4146b89a0cb509ac0f1d9aab6a9fda5d8326ecfb9409f6cbf3101",
    "af5b2509ce7cb426e24eff95da6ead2dd4f021c74598b275f5804add0d63255a",
    "cf0834af65bcd94226c83ccc9ba9dd827bdecf8a425aecc139c7ab91671277fa",
    "576974ac91e73d17b84d3d9ab151b21770deed7a077fcea4e2d98d57bcdf4f99",
    "01c23f456f28d07588886bce8ebb7544e4372d484c01d12a99128450e88865e1",
    "97fcf6f407813a5a32080d0e9433c00d3fdc98d9e2ebb71a69a25c65a2861c82",
    "a8fdf418faddbb793d69ba6c8a3947c7e258f693ee7008d5591e406031672312",
    "f4e0d8c56f874f4f8487d05cf003cf830d805d08f621b21eee5f7aaf4349ff06",
    "9ef27cd62387871793f968fe9d5ce877bcec6bcb57c739d0536e6fd2f0603810",
    "aa6be4f15fed211384061038dfe14034d9556d395e0bc200fa2d31700027537c",
    "d3b2354262206723ea093fb9d4edb3f1408c34395633373e224445230d641bca",
    "b4beda61891df36f071c6fa7f4c7a8e2f508f69b3ee272f3a73ba29de9b2a4ef",
    "47ee23d4ab5151f9b1e94d0ba67f10b9497d160b236ea2f9465b1a3ee2bee0d2",
    "98b514ed8bc338d06389139ccf254f7040029e2db2c3cd9d974d20f3dbaee7cd",
    "91b7c44a0e24abd362112d51346fe1104271b760ec1ba470d37babbdb0737cc3",
    "1dfd0e38ef440c694a36ab32b0c811a9e3d70e490fd24d95f2105ac35bd8ba8e",
    "a98a8a3d94288af95148a8a415ab046653b00624901f2ce73b9cda21d065881b",
    "ac601bce22b6ca66636c28ac45141f2c5e4de713434c360c0bf3b375cd20968c",
    "2030d6f668f61d88b8748ae47c06dbf6a3d69942dfeb95e51ef3eb6658461b97",
    "661e8117cd5a92f11b932d4d2f9a9874baa411547af7b740c84452126a2d08a4",
    "f97aff842f12d1fe41b700f600539b3724aac573f697f9a0da5289dc7c42d5e2",
    "0f1f24c119688efc80d0626ebe7843a405ff1064dcdf22b9d8be6a2d00ccf828",
    "66b99130c47de78b819ec4243ac953b5340fa34a377982a3a848ae5cf983c85e",
    "1f9233a5c96428057306c70629f97c38ebe61f5d9d1d1596d0bc78f3d0558f9f",
    "850247728c4b5927f594fe1605f70349d8ef721b5e99753ba72bc16af59493e1",
    "64d5c11f870c3b1720bd2b2a75196e81be96bcbccafa1a111cc87fb1fff9efc0",
    "b07a30cd2672788744a8e682a4d584abf11308089d69a7604dbc3b7b6ae929ec",
    "6d3a425e096537314015bbad4d492c7cbbf50790b25582a2cc757ee4a262226a",
    "c49710deb4bedea473106308a6b01b167fe6b7f07161c9f69a1ba4c56a711e5a",
    "1ba03a4ef91a160a7e43c9c937da62df2646bd9d36e60b39668bf75fb108f37b",
    "a3b1d79abd460d8066c8b984f13d25c42eec4867867e12f7ba6f9f60a0ef5c43",
    "f80c01cfee665b01555dd141a1e24c03cdf5b47586bead73de31be9b8ad54dcb",
    "db06b2fb3b3e0ab7885814d621968cd7cad6d48e3a39f330197ddcdee0c3bb58",
    "847b81835a847e57732572bcab28ba65d6d62193bd917412cff5af70eb7c8233",
    "0366dcb7c7d3aff894c26abd70c8d687ff3e43c2ab33d5693e4b93ca4b360d2d",
    "f3e3e326310bb07d84d8016c03b1e625f28d9db4d2e47f1223d515db3cf437ab",
    "4f7d6eaca5429a229fcd459dd5fc0cde6515456b0b914b078e9341a20e934dad",
    "783c551ff884a7ef63b2a2ce6ea1d085a4c8c4b77ffcf747194a12f520958330",
    "3edca4ffacc2268e2247f0026dbc86646c510c17ed0d3c2b9c861610273710ff",
    "a5874a9941b2d89cbba07c400792a8824e565921a9ca3eecbea7976bf8933ef2",
    "4c537868558c0d85e1a1989a771196fd776c579c0b992cef76f161dc4fb15e36",
    "e8dd66715aa6da95c2137d58cfd9a3fa55ea20e03585e718eb93d11d05506204",
    "459b9640c85add1dc58f62e2931edffce899491bb6a25b539975f6a3019c7483",
    "5e5af68dcd552cf421b39b674a5e88d4f42346ebf4260a07dbbeb58ac376944c",
    "4af0080b40b8d76cd5348a2c3cefdc250744616e3174f99ab1a1ddfd33db7626",
    "e2446415e437a96e716506f6bf09342ed6708ac368be0b196c31a8da8af05121",
    "70e7ccb1517aa750d27d209e3ae5843c35c38234723d9d0661749d974cf832aa",
    "8cdd2fb509c96282bbb6d32b7a1eb2126655741a0f6e0bcdccfe7774a76d1630",
    "eaf3651b722881596f723e584558e7471c965ddb2428490b94b1cb33436b5152",
    "5329ecb07c543eafc1dbec51f527451a9e315210a11bd33cec4408ff71c3d8a6",
    "7b86fc4e72d91d4b68610d9c4f23f24b705ade3aacaca49480692daea8407562",
    "5a03ac21c3b4e00c7c409fe6297389ff93b00b1f9b1838fa130b94c9825a77ed",
    "2575e692c82a1f957938b39563ba503470a4db975abdf442f30c473056526b0f",
    "02981fac56ae8335282a66f594af0a65c2412249eff37f441dc7b1a1ae402bb6",
    "fd65b41b81874331048b9887a8ddc4d563d86e1df38b9bff73946573e640d26a",
    "434e5dd04a8b1365f11ce37ccc916d3eb82bda395ed2fb6edb8bab210dfeeac1",
    "c9f9ed01c10486393d5cd475d8ca58368e8251f3ef08b91c905a40e15529c3b1",
    "6a5453ab2e48ce4b601f7f1d343479938145d05c23eabc8e9c585bbd07417053",
    "1d3645e63f9b0d03b4cec2aa50d32c6277036855f3bb7f28b1a4a6a8d7bf49e4",
    "87ee34fa4cf77e6ae90d208d756d522e0846952f0ba09c2b56892c552dd5b3ab",
    "862b143a9a452abe94e0f6f4607f534356eb821b0979146ede975711b05ec006",
    "f0aaa11e8ab0efd3f9db542f30c30bbb95d68c433aa7049850740ea8b56c787d",
    "41c2ccdf646046b0d2cb97f0ebf220bf05d20211ad6526fc3d98bf94334d33bf",
    "952065928fa324b352aa84b3ef35975aade1b9bf425c01d55abda64abace17dc",
    "1b9cb13a466fb4ceaa462c9521f4e7dcbb8a8519cbb32cf7aa0a23ba584d5478",
    "c64dae44f205a0fd5a6d01b8d731ca2382fcb6bb5967f308db3b8e00f3406eee",
    "c39e150bbf3c0d8c3447f3c6c46435e0a88ee0807c3425173f4136dfc331f3f7",
    "c0b7bc575f74fa656226bff4744a5764734b01b090222acd0e07a79421f6e85b",
    "eac7e05c65be7dbf4fdf0d39d057c0c692ce7a9194aef966d25ed0cdb42f4285",
    "69fbcc86f9661f155b0391ae47f7724d3441e06b9c9b55cdf780d55b79b9ce37",
    "766f0c894abb8313a6edffbfad0e8bb47c2db89d183d7ef5944746f6a74101f5",
    "388684572d77653ef9ec9be612e1a4f829fc682c0377f1b4b3afbd22685fe288",
    "d88d0bc0a0049b910873ef67a4ca2755cbc57de52d9b1716d43c3d1347816684",
    "0738374b6e584d295611bcb284326c4efa96533d6ca8307c4e0ceb098812cb58",
    "8e4d9862e7cede33020430ec1e8244fb8139920f167c20c6274779d4af6e1323",
    "40f4489a997447cb7530c7dd48aedb6280adab67a78d6126d19a6291c5306f0a",
    "e8fd2586c148cab1fd58567bfefaea868671c0dc426bdf837e75feb191b5c1d8",
    "5251406f67485e2d2d7aba82f386d9dd9dce96410f129afe64c7f1c02dc417a0",
    "e507a182cdc54f84cf76b929da2647ea4a4a7646e5999353286b10c533d35664",
    "0681783d30386886537b0a5a2dfe95932eae9a15c0279a4a1beb7ca91688faf9",
    "da1986d73667d695f5944222d65a3406340086bce5ac2dd42c69d93a9d997a0d",
    "0c384d61842eb4f5731970c06a3a78c2751d117bca492c507d54fed7fa2e0c20",
    "8062f014890a22a8dfcf14df270718608a5c41ad5c014d63d4707e4ff500fce3",
    "9ffdd693465f3af28002205e8d581fc45f4b13c8ff8a3aa058aa9cb8c803083e",
    "797cb9b03980475e5d7529b8e33f5c5debe75a53faba69d1798c4b00966ec7ca",
    "7444b7b732ec4f9577daf97fbc956022ebef3ceea95bc43198b8c511290debd1",
    "9b8ce393fbd36d619e83929f82cbc28f7b21e774093cf73981212a241fca18c4",
    "e87a3a89affaaa6461f4fd85ffbd2107511b330e31dd73594af81055ec416cbb",
    "d37c168be06116bddd6949dacd20c51c56230e6521de85a777f9d2906fa8eca2",
    "43f5eed5ee8be250172e3076d935544905072128be8f7410d5ea9aee6b2c1886",
    "a2695d3dcb7c90e0a84e56d12e6fddbb91410638ec8f6b553f6c8bdab3e0f85a",
    "6ad2315fcf1dd9d09513b14b4e931fc314e7167612d7b752a4824335865a1638",
    "8d114b9427ebc57dd27e5af38a3795fd4815fbacc3679c59cc62fa92f72d0244",
    "ecd6b200d5bbfe5e92ece2b46a1a0a755963edb86f5d453b718113757b7266f0"
  ],
  "total": {
    "class_and_last_image_positions": 1400342380544,
    "events": {
      "any": 176429863,
      "class_change": 213672,
      "different": 774028,
      "joint_only": 25034,
      "multiple": 3001746,
      "opposite": 69753,
      "partial": 173873907,
      "shared_split": 23704
    },
    "first": {
      "any": [
        1,
        0,
        24590,
        [
          155,
          185
        ]
      ],
      "class_change": [
        21,
        33,
        8334,
        [
          683,
          2219
        ]
      ],
      "different": [
        21,
        33,
        8334,
        [
          683,
          2219
        ]
      ],
      "joint_only": [
        23,
        13,
        8335,
        [
          687,
          2223
        ]
      ],
      "multiple": [
        21,
        33,
        174,
        [
          683,
          2219
        ]
      ],
      "opposite": [
        23,
        282,
        427,
        [
          41007,
          41103
        ]
      ],
      "partial": [
        1,
        0,
        24590,
        [
          155,
          185
        ]
      ],
      "shared_split": [
        252,
        50,
        30487,
        [
          5439,
          5949,
          6719,
          6974,
          7479,
          7739,
          7989,
          7994
        ]
      ]
    },
    "largest": 30,
    "legal_prefixes": 376379106,
    "middle_images": 16384,
    "prefix_positions": 1073741824,
    "prefixes_in_repeated_classes": 49987052,
    "repeated_classes": 21367529,
    "singleton_classes": 326392054,
    "sizes": {
      "10": 15890,
      "11": 6512,
      "12": 10118,
      "13": 4106,
      "14": 4654,
      "15": 1990,
      "16": 5970,
      "17": 28,
      "18": 66,
      "19": 16,
      "2": 17663928,
      "20": 50,
      "21": 50,
      "22": 72,
      "23": 32,
      "24": 22,
      "25": 26,
      "26": 2,
      "27": 10,
      "28": 28,
      "29": 4,
      "3": 1668725,
      "30": 2,
      "4": 1500493,
      "5": 153388,
      "6": 157706,
      "7": 69011,
      "8": 91524,
      "9": 13106
    }
  }
}

VIDEO_ID = '07a98b4f059a0612537848b243c96f797f8920d5a4ec9fe7c329d0cbd61c220c'

if __name__ == "__main__":
    VIDEO_RETURN = video_colab(VIDEO_CUDA, VIDEO_CPU, VIDEO_ID, RUN_NAME, CHECKPOINT_SECONDS)
