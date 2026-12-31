#@title Which incoming signals change Ada's firing in a detailed movie?
# New recording format. Keep using Ada-detail to continue an earlier run.
# Counts centres with changed arrivals. Separate counts keep just the centres
# whose four brightness categories matched throughout both movies. Individual
# pulse streams are not saved. The original measurements are retained.
# Select a GPU. Run this one cell. Authorise the Drive mount for checkpoints.
# No file is required. The default experiment uses controlled moving textures.
# Optionally put the absolute path to ONE video in VIDEO_FILE. It then uses
# that movie instead. No clip images, file names, or share links are written.
# The study writes numerical results under MyDrive/Fable-Ada-Arrivals only.
# To pause, interrupt. To resume, rerun with the same inputs. One writer only.
# Share Ada-arrivals-live.json for progress or the study folder for verification.
# First save after one panel, then every 32 panels or the target below.
# Calibration, a long panel or a slow write can extend the interval.
# A different movie, survey length, resolution or build starts a separate run.
# Extended is a substantial survey (9,923 controlled panels, 12 fields each).
# Use First look for the 26 initial comparisons. No training or score.
# The cell uses the runtime's CuPy. If missing it installs the matching wheel.
RUN_NAME = "arrival-01" #@param {type:"string"}
RESOLUTION = "HD" #@param ["HD","4K","Small"]
LENGTH = "Extended" #@param ["First look","Study","Extended"]
CHECKPOINT_SECONDS = 30 #@param {type:"number"}
VIDEO_FILE = "" #@param {type:"string"}
FIRST_FRAME = 0 #@param {type:"integer"}
FRAME_COUNT = 96 #@param {type:"integer"}

# movies
"""Movie definitions. The emitter renders byte images. No sign reaches an Ada."""
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
import numpy as np


def detail_require(ok, message):
    if not ok:
        raise ValueError(message)


def detail_digest(item):
    return hashlib.sha256(json.dumps(item,separators=(',',':'),sort_keys=True,
                                     allow_nan=False).encode()).hexdigest()


def detail_random(seed):
    return np.random.Generator(np.random.PCG64(seed))


def detail_case(kind='continuous', s=1, half=24, period=32, speed=1, seed=0):
    up, down = period, period
    if kind in ('independent','reordered'):
        side = {8:3,16:4,32:8,64:8,128:15,256:15,512:24,1024:31}[period]
        up, down, period = side, side+1, side*(side+1)
        speed = 1
    if kind == 'alias':
        up, down, speed = 2, 2, 1
    if kind == 'pan':
        period //= math.gcd(period,speed)
    return dict(kind=kind,s=s,half=half,ticks=period+1,up=up,down=down,
                speed=speed,seed=seed)


def detail_cases(level, width=1920, clip_ticks=None):
    detail_require(level in ('First look','Study','Extended'), 'Unknown survey length')
    if clip_ticks is not None:
        items,seen = [],set()
        for seed,s,half in itertools.product(range({'First look':1,'Study':3,'Extended':8}[level]),
                                             (1,2,4,8,16,32), (24,0,8,48,80)):
            if not (half==0 and seed):
                d=dict(kind='clip',s=s,half=half,ticks=clip_ticks,up=0,down=0,speed=0,seed=seed)
                key=(s,half,detail_plan(d)[:,2,0,3].tobytes())
                if key not in seen:
                    items.append(d)
                    seen.add(key)
        return items
    group = ('continuous','seam','phase','inverse','fine','smooth','independent',
             'reordered','masked','scrambled','flicker','alias','still')
    cases, used = [], set()

    def add(*args):
        rec = detail_case(*args)
        code = tuple(rec.values())
        if code not in used:
            cases.append(rec)
            used.add(code)

    for name in group:
        add(name,1,24,32)
    add('pan',1,24,width,8)
    for name in ('continuous','seam','independent','masked'):
        add(name,1,0,32)
        add(name,2,24,32)
        add(name,4,48,128)
    if level == 'First look':
        return cases
    rounds = 1 if level == 'Study' else 8
    for seed in range(rounds):
        for period in (32,128,64,256,16):
            for s,half in itertools.product((1,2,4,8),(24,8,48,0)):
                for name in group[:10]:
                    add(name,s,half,period,1,seed)
                for name in ('continuous','seam','fine'):
                    for speed in (2,3):
                        add(name,s,half,period,speed,seed)
        if level == 'Extended':
            for s,half,name in itertools.product((1,4,12),(24,64),('independent','reordered')):
                add(name,s,half,1024,1,seed)
        for s,half,speed in itertools.product((1,4),(24,0),(1,4,8)):
            add('pan',s,half,width,speed,seed)
    return cases


def detail_texture(h,d):
    pitch = max(d['up'],d['down'])
    rng = detail_random(80953+d['seed']*100003+pitch*29)
    kind = d['kind']
    raw = rng.integers(0,256,(h,pitch),dtype=np.int32)-128
    if kind in ('fine','alias'):
        return np.ascontiguousarray(raw+128,dtype=np.uint8)
    a = raw
    layer = np.zeros_like(a)
    for step,gain in ((1,5),(2,8),(4,10),(8,12)):
        a = (4*a + np.roll(a,step,0)+np.roll(a,-step,0)+
             np.roll(a,step,1)+np.roll(a,-step,1))//8
        layer += gain*a
    base = np.clip(layer//10+(raw//4 if kind!='smooth' else 0)+135,0,255).astype(np.uint8)
    if kind in ('seam','phase','inverse'):
        base[h//2:] = np.roll(base[h//2:],pitch//2+(kind=='phase'),axis=1)
    if kind=='inverse':
        base = 255-base
    return np.ascontiguousarray(base)


def detail_plan(d):
    t = d['ticks']
    plan = np.zeros((t,4,2,4),dtype=np.int32)
    kind = d['kind']
    rng = detail_random(3201179+d['seed'])
    seq = np.arange(t,dtype=np.int32)
    if kind=='clip':
        orders = np.stack((seq,seq,seq,np.full_like(seq,t-1)),axis=1)
        orders[1:-1,1] = seq[-2:0:-1]
        orders[1:-1,2] = rng.permutation(seq[1:-1])
        if any(np.array_equal(orders[:,2],orders[:,j]) for j in (0,1)):
            orders[1:-1,2] = np.roll(seq[1:-1],1)
        plan[:,:,:,3] = orders[:,:,None]
        return plan
    if kind in ('scrambled','reordered'):
        seq[1:-1] = rng.permutation(seq[1:-1])
    plan[:,:,:,2] = 1
    for k,(upper,lower) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
        for strip,sign in enumerate((upper,lower)):
            if kind=='flicker':
                plan[:,k,strip,1] = ((seq*sign)%(t-1))*180//(t-1)-90
            elif kind!='still':
                plan[:,k,strip,0] = seq*sign*d['speed']
            if kind=='masked':
                plan[:,k,strip,2] = ((seq%2)==strip)
    return plan


def detail_traits(d):
    kind = d['kind']
    joint = kind in ('independent','reordered','masked','still','alias')
    identical = kind in ('still','alias')
    return int(joint), int(identical)


def detail_decode(path,start,length):
    # Read a file explicitly selected by the user. No remote lookup.
    import cv2
    path=Path(path).expanduser()
    detail_require(path.is_absolute() and path.is_file() and
                   path.suffix.lower() in ('.mp4','.mov','.avi','.mkv','.webm','.m4v'),
                   'Use an existing absolute path to a local video file')
    detail_require(type(start) is int and start>=0 and type(length) is int and
                   6<=length<=512, 'Use a nonnegative start and 6 to 512 frames')
    cap=cv2.VideoCapture(str(path))
    detail_require(cap.isOpened(),'OpenCV could not open that local movie')
    try:
        fps=float(cap.get(cv2.CAP_PROP_FPS))
        for _ in range(start):
            detail_require(cap.grab(),'Start frame is beyond readable video')
        out=None
        for k in range(length):
            ok,bgr=cap.read()
            if not ok:
                break
            grey=cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY)
            if out is None:
                h,w=grey.shape
                detail_require(w*h<=35000000 and w*h*length<4000000000,
                               'Choose fewer frames at this resolution')
                out=np.empty((length,h,w),np.uint8)
            detail_require(grey.shape==out.shape[1:],'Changing movie dimensions')
            out[k]=grey
        else:
            k=length
    finally:
        cap.release()
    detail_require(out is not None and k>=6,'Need at least six decoded frames')
    out=out[:k]
    info=dict(first=start,last=start+k-1,requested=length,frames=k,height=h,width=w,
              reported_fps=fps if math.isfinite(fps) and fps>0 else None,
              colour='OpenCV BGR to grey, no resizing',sha256=hashlib.sha256(out).hexdigest())
    return out,info


# oracle
def detail_reference(frames, s=1, half=24, mode=0):
    """Small CPU replay. Rows increase south, site order is N, E, S, W.

    Return the pulse movie, final pair strengths in sixths, and the 24
    post-dark responses with unavailable optical arguments masked out.
    Modes 0, 1 and 2 use all wires, two horizontal cuts and no wires.
    """
    from itertools import combinations, permutations
    from operator import index
    import numpy as np

    frames = np.asarray(frames)
    s, half, mode = map(index, (s, half, mode))
    if frames.ndim != 3 or frames.dtype != np.uint8 or min(frames.shape[1:]) < 1:
        raise ValueError("expected uint8 frames shaped (ticks, height, width)")
    if s < 1 or not 0 <= half <= 128 or mode not in (0, 1, 2):
        raise ValueError("invalid optical offset, threshold or wiring mode")
    _, h, w = frames.shape
    sites = range(4)
    pairs = tuple(combinations(sites, 2))

    def offset(planes, d):
        """Read each plane d pixels along its own direction, without wrap."""
        out = np.zeros_like(planes)
        out[0, d:, :] = planes[0, :-d, :]
        out[1, :, :-d] = planes[1, :, d:]
        out[2, :-d, :] = planes[2, d:, :]
        out[3, :, d:] = planes[3, :, :-d]
        return out

    old = np.zeros((4, h, w), dtype=bool)
    available = offset(np.ones_like(old), s)
    loads = np.zeros((4, 4, h, w), dtype=np.int64)
    increments = np.array([0, 0, 6, 3, 2], dtype=np.int64)
    pulses = np.empty_like(frames)
    for t, frame in enumerate(frames):
        light = offset(np.broadcast_to(frame, old.shape), s)
        wire = offset(old[[2, 3, 0, 1]], 1)
        if mode == 1:
            for cut in (h // 2 - s, h // 2 + s):
                if 0 < cut < h:
                    wire[0, cut] = wire[2, cut - 1] = False
        elif mode == 2:
            wire.fill(False)

        # The zero diagonal excludes self from the strength sums.
        others = old.sum(axis=0) - old
        drive = others * loads.sum(axis=1) - 3 * (loads * old).sum(axis=1)
        now = available & ((light >= 128 + half) |
                           ((light >= 128 - half) & (wire | (drive > 0))))
        pulses[t] = np.packbits(now, axis=0, bitorder="little")[0]
        add = increments[now.sum(axis=0)]
        for i, j in pairs:
            loads[i, j] += add * (now[i] & now[j])
            loads[j, i] = loads[i, j]
        old = now

    if loads.max() > np.iinfo(np.uint16).max:
        raise OverflowError("final strength exceeds uint16")
    weights = np.stack([loads[i, j] for i, j in pairs]).astype(np.uint16)
    probes = np.zeros((h, w), dtype=np.uint32)
    row = loads.sum(axis=1)
    for bit, (i, j) in enumerate(permutations(sites, 2)):
        # After darkness the two complementary drives have opposite signs.
        a, b = (k for k in sites if k != i and k != j)
        single = row[i] - 3 * loads[i, j]
        probes[available[i] & available[j] & (single > 0)] |= 1 << bit
        probes[available[i] & available[a] & available[b] & (single < 0)] |= 1 << (12 + bit)
    return pulses, weights, probes


# journal
"""One-writer restart journal for the detailed movie study. Adapted from video-grid."""

import errno as _detail_errno
import hashlib as _detail_hash
import json as _detail_json
import os as _detail_os
import stat as _detail_stat
import tempfile as _detail_temp
from datetime import datetime as _detail_date, timezone as _detail_zone
from pathlib import Path as _detail_path


def _detail_bytes(doc):
    return (_detail_json.dumps(doc, allow_nan=False, indent=2) + "\n").encode("utf-8")


def _detail_seal(doc, live=False):
    meta = doc["journal"] if live else doc
    meta["sha256"] = _detail_hash.sha256(_detail_bytes(doc)).hexdigest()
    return _detail_bytes(doc)


def _detail_read(path):
    try:
        mode = path.lstat().st_mode
    except FileNotFoundError:
        return None
    if not _detail_stat.S_ISREG(mode):
        raise ValueError(f"Expected a regular journal file at {path}")
    return path.read_bytes()


def _detail_decode(data, study_id, total, live=False):
    if data is None:
        raise ValueError("Missing journal document. Check Drive sync.")
    doc = _detail_json.loads(data)
    if type(doc) is not dict:
        raise ValueError("Expected a journal dictionary")
    meta = doc.get("journal") if live else doc
    common = {"format", "study_id", "total", "device", "utc", "pieces", "sha256"}
    fields = common | ({"head", "parts"} if live else {"previous", "part"})
    if type(meta) is not dict or set(meta) != fields:
        raise ValueError("Unrecognised journal document")
    digest = meta.pop("sha256")
    if _detail_seal(doc, live) != data or meta["sha256"] != digest:
        raise ValueError("Damaged journal document or wrong checksum")
    if (meta["format"] != "ada-arrivals-1" or meta["study_id"] != study_id
            or type(meta["total"]) is not int or meta["total"] != total):
        raise ValueError("Different study, format or total. Check the run folder.")
    if type(meta["device"]) is not dict or type(meta["utc"]) is not str:
        raise ValueError("Missing device or time")
    stamp = _detail_date.fromisoformat(meta["utc"])
    if stamp.tzinfo != _detail_zone.utc or stamp.isoformat(timespec="seconds") != meta["utc"]:
        raise ValueError("Expected a UTC timestamp")
    if live:
        n, k, head = meta["pieces"], meta["parts"], meta["head"]
        if (type(n) is not int or type(k) is not int or not 0 <= k <= n <= total
                or (k == 0 and (n or head is not None))
                or (k and (type(head) is not str or len(head) != 64
                           or any(c not in "0123456789abcdef" for c in head)))):
            raise ValueError("Invalid snapshot coverage or head")
    return doc


def read_detail_snapshot(path, study_id, total):
    """Check a standalone live file's integrity and identity. Use the folder to check continuity."""
    data = _detail_read(_detail_path(path))
    if data is None:
        raise FileNotFoundError(path)
    return _detail_decode(data, study_id, total, live=True)


class DetailStore:
    """Open one dedicated folder with DetailStore(folder, study_id, total, validate, device).

    Treat .pieces as read-only. It contains consecutive records starting at id 0.
    The pure callback validate(piece) raises for an unacceptable record.
    commit(pending) publishes one nonempty list as an immutable numbered part.
    snapshot(info) writes Ada-arrivals-live.json and returns info with added journal
    metadata. The full SHA-256 head identifies the last part, or None if empty.
    Each checksum covers the indented JSON with final newline, omitting the
    checksum field itself. The next part cites that checksum as its previous.

    Only parts advance progress. A snapshot may lag by any intact prefix. A
    snapshot beyond the chain indicates loss or incomplete Drive sync. Reopen
    after an interrupted write. Never run two writers or edit this directory.
    Checksums detect damage. External retention is needed to detect rollback
    of both the parts and all witnesses to their former extent.
    """

    def __init__(self, folder, study_id, total, validate, device):
        if (type(study_id) is not str or not study_id.strip() or type(total) is not int
                or total <= 0 or not callable(validate) or type(device) is not dict):
            raise ValueError("Expected a study ID, positive total, validator and device dictionary")
        self._study, self._total, self._validate = study_id, total, validate
        self._device = _detail_json.loads(_detail_bytes(device))
        self.folder = _detail_path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)
        self._live = self.folder / "Ada-arrivals-live.json"
        self._stamp = self._directory()
        self._uncertain = False
        self.pieces, self._prefix = [], [(0, None)]
        for path in self._parts():
            if path != self._slot(self._count):
                raise ValueError(f"Gap, fork or foreign file at {path}. Check Drive sync.")
            try:
                self._accept(self._check(_detail_read(path)))
            except ValueError as exc:
                raise ValueError(f"Cannot recover {path.name}. {exc}") from exc
        self._live_data = _detail_read(self._live)
        if self._live_data is not None:
            try:
                meta = _detail_decode(self._live_data, study_id, total, live=True)["journal"]
            except ValueError as exc:
                raise ValueError(f"Cannot verify {self._live.name}. {exc}") from exc
            if meta["parts"] > self._count or meta["pieces"] > len(self.pieces):
                raise ValueError("Snapshot is ahead. Missing parts or incomplete Drive sync.")
            if (meta["pieces"], meta["head"]) != self._prefix[meta["parts"]]:
                raise ValueError("Snapshot refers to a different history. Check for a fork.")

    @property
    def head(self):
        return self._prefix[-1][1]

    @property
    def _count(self):
        return len(self._prefix) - 1

    def _directory(self):
        s = self.folder.lstat()
        if not _detail_stat.S_ISDIR(s.st_mode):
            raise ValueError("Expected a dedicated directory without a symbolic link")
        return s.st_dev, s.st_ino, s.st_mtime_ns

    def _slot(self, number):
        width = max(8, len(str(self._total - 1)))
        return self.folder / f"part-{number:0{width}d}-v1.json"

    def _parts(self):
        return sorted(p for p in self.folder.iterdir() if p != self._live
                      and not (p.name.endswith(".tmp") and not p.is_symlink() and p.is_file()))

    def _check(self, data):
        part = _detail_decode(data, self._study, self._total)
        if type(part["part"]) is not int or part["part"] != self._count or part["previous"] != self.head:
            raise ValueError("Broken part sequence or previous checksum")
        batch = part["pieces"]
        if type(batch) is not list or not batch:
            raise ValueError("A part needs a nonempty list of pieces")
        for i, p in enumerate(batch, self._prefix[-1][0]):
            if (i >= self._total or type(p) is not dict or type(p.get("id")) is not int
                    or p["id"] != i):
                raise ValueError(f"Expected consecutive piece {i} in range 0..{self._total - 1}")
            self._validate(p)
        if _detail_bytes(part) != data:
            raise ValueError("Validator changed the part")
        return part

    def _accept(self, part):
        self.pieces.extend(part["pieces"])
        self._prefix.append((len(self.pieces), part["sha256"]))

    def _guard(self, full):
        changed = "Journal changed. Stop other writers, check Drive sync and reopen."
        if self._uncertain:
            raise RuntimeError("Uncertain write. Reopen the journal before continuing.")
        stamp = self._directory()
        if (stamp[:2] != self._stamp[:2] or len(self.pieces) != self._prefix[-1][0]
                or _detail_read(self._live) != self._live_data
                or _detail_read(self._slot(self._count)) is not None):
            raise RuntimeError(changed)
        # Fixed next slot, current tip and live bytes in the ordinary case.
        # Recheck every part on directory changes and at the final report.
        if full or stamp != self._stamp:
            if self._parts() != [self._slot(i) for i in range(self._count)]:
                raise RuntimeError(changed)
            start = 0
        else:
            start = max(0, self._count - 1)
        for i in range(start, self._count):
            data = _detail_read(self._slot(i))
            if data is None or _detail_decode(data, self._study, self._total)["sha256"] != self._prefix[i+1][1]:
                raise RuntimeError(changed)

    def _publish(self, path, data):
        self._guard(path == self._live and len(self.pieces) == self._total)
        self._uncertain = True
        with _detail_temp.NamedTemporaryFile(dir=self.folder, suffix=".tmp", delete=False) as out:
            tmp = _detail_path(out.name)
            out.write(data)
            out.flush()
            try:
                _detail_os.fsync(out.fileno())
            except OSError as exc:
                # Some Drive mounts do not implement fsync. Verify both writes below.
                if exc.errno not in (_detail_errno.EINVAL, _detail_errno.ENOSYS, _detail_errno.ENOTSUP):
                    raise
        if tmp.read_bytes() != data:
            raise OSError(f"Temporary write failed verification at {tmp}")
        if _detail_read(path) != (self._live_data if path == self._live else None):
            raise RuntimeError(f"Destination changed at {path}. Reopen the journal.")
        _detail_os.replace(tmp, path)
        if _detail_read(path) != data:
            raise OSError(f"Published write failed verification at {path}. Reopen the journal.")
        self._stamp = self._directory()

    def _metadata(self):
        now = _detail_date.now(_detail_zone.utc).isoformat(timespec="seconds")
        return dict(format="ada-arrivals-1", study_id=self._study, total=self._total,
                    utc=now, device=self._device)

    def commit(self, pending):
        if type(pending) is not list:
            raise ValueError("Expected a list of pieces")
        data = _detail_seal(dict(self._metadata(), part=self._count, previous=self.head, pieces=pending))
        part = self._check(data)
        self._publish(self._slot(self._count), data)
        self._accept(part)
        self._uncertain = False

    def snapshot(self, info):
        if type(info) is not dict or "journal" in info:
            raise ValueError("Expected a report dictionary without a reserved journal key")
        meta = dict(self._metadata(), parts=self._count, pieces=len(self.pieces), head=self.head)
        data = _detail_seal(dict(info, journal=meta), live=True)
        report = _detail_decode(data, self._study, self._total, live=True)
        self._publish(self._live, data)
        self._live_data = data
        self._uncertain = False
        return report


# field_device
"""One synchronous GPU run. All temporal feedback stays within a given field."""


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


# check_device
"""Verification used before the actual survey on each fresh GPU runtime."""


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


# summaries
"""Post-film accounting. No values from these routines return to an Ada."""
import base64
import zlib


DETAIL_NAMES=('light','firing','last','strength','usable','next','S_then_N')
DETAIL_MATCHED=('arrival','exposed','firing','last','strength','usable','next','S_then_N','same_last_changed')
DETAIL_WIRES=('connected','separated','isolated')


def detail_keys(clip):
    return (['reverse','reorder','still','reverse_vs_reorder','still_vs_reorder','still_vs_reverse'] if clip
            else ['far_strip','own_strip','both_from_equal','both_from_opposite','far_from_minus','own_from_minus'])


def detail_legend(clip):
    return dict(
      order=list(DETAIL_NAMES),
      comparisons=detail_keys(clip),
      films=['recorded','interior reversed','interior shuffled','last frame held'] if clip else
            ['++','+-','-+','--'],
      wires=['connected','isolated'] if clip else list(DETAIL_WIRES),
      totals="Six rows of counts per wiring. Entries in a row concern the same pair of films.",
      comparisons_read=('From recorded to each playback, then reversed vs shuffled, still vs shuffled and still vs reversed.' if clip else
        'Compare ++ with the far sign reversed, then the near sign, then --. Also compare +- and -+. '
        'Then reverse the far or near sign from --. Far means across the join from this centre.'),
      same_last_changed_test='Same final four pulses and different later N at that very centre.',
      panels_to_replay='Selected panel IDs, not selected individual addresses. Each separate example is labelled with the metric used to choose that address.',
      quantities=[
        'At least one of four own brightness categories differed during the movies.',
        'A pulse differed during the movies.', 'The final pulse patterns differed.',
        'Some strength differed.', 'After dark some legal later movie can separate these states '
        'at this centre in isolation. Intermediate contacts are allowed again.',
        'At least one of the 24 immediate probes with available contacts differs.',
        'The displayed response at N after S differs. A change can release or prevent a pulse.'],
      patterns='N after S, bits 1,2,4,8 in movie order. Bin 16 unavailable.'+
        ('' if clip else ' 6 only opposite signs, 9 only equal signs.'),
      distances=('There is no supplied boundary.' if clip else
        'd = vertical steps to the nearest other strip row. d>s keeps every direct history fixed '
        'under far-strip reversal. exterior counts those centres alone. profile rows give d then '
        'the seven counts on connected copies for the far comparison, nonzero distances only.'),
      rows_by_y='Use detail_rows(piece,height). Shape (wiring,132,height), top to bottom. '
                '0..27 first four contrasts, 28..44 seventeen bins, 45 fault count, '
                '46..59 final two contrasts, 60..65 equal last pulses and changed N. '
                '66..71 delivery, 72..77 differing delivery on intermediate at same site and time. '
                '78..131 six groups with fixed direct categories in the following order.',
      matched_columns=list(DETAIL_MATCHED),
      filtered='For fixed_light count only centres whose direct category history agrees in the given comparison. '
               'Of these those with differing arrivals include all those exposed, and all firing differences '
               'require an exposure. This inclusion need not hold without matching. Compare centres, not events.',
      aligned='Connected and the named control both change at the same centres. Subtract '
              'from either total for the counts unique to that wiring. All six pairs in order.',
      clip_order='Clip indices in each part are relative to the first decoded frame. Only interior frames change order. The still repeats the last frame.',
      examples='Zero-based (x,y), y increases down. Weights in sixths NE NS NW ES EW SW. '
               'Pulse bits 1 2 4 8 = N E S W. A single response is distinct from the whole probe table.',
      limits='A difference need not signify motion, an object or a judgement. Repeated locations '
             'and related controls are not independent trials.')


def detail_distance(h):
    y=np.arange(h)
    return np.where(y<h//2,h//2-y,y-h//2+1)


def detail_counts(v):
    return {key:int(x) for key,x in zip(DETAIL_NAMES,v)}


def detail_example(run,d,rows,negative=False):
    # Select by a fixed priority. The content is an example, not a new prediction.
    # Only a row is copied back to find the column. No image is saved.
    h,w,s=run.h,run.w,d['s']
    dist=detail_distance(h)
    choice=None
    for outside in ([False] if run.clip else [True,False]):
        for i in (6,5,4,3,1):
            allowed=rows[0,i+(46 if negative else 0)]>0
            if outside:
                allowed &= dist>s
            if allowed.any():
                y=int(np.argmax(allowed*(dist if outside else 1)))
                choice=(i,y)
                break
        if choice:
            break
    if not choice:
        return None
    i,y=choice
    read=run.backend.host
    flags=run.extra if negative else run.flags
    history=run.alt if negative else run.hist
    x=int(np.flatnonzero((read(flags[0,y])>>i)&1)[0])
    target=1 if run.clip or y<h//2 else 2
    k=int(read(history[0,y:y+1,x:x+1])[0,0])
    q=read(run.weights[:4,:,y,x])
    p=read(run.old[:4,y,x])
    u=read(run.probes[:4,y,x])
    views=[dict(film=j,last=int(p[j]),weights=q[j].tolist(),probes=int(u[j]),
                S_then_N=int((u[j]>>1)&1) if s<=y<h-s else None) for j in ((3,3-target) if negative else (0,target))]
    return dict(x=x,y=y,selected=DETAIL_NAMES[i],distance=None if run.clip else int(dist[y]),
                own_contacts_match=not bool(k&16),first_pulse_change=(k>>8)-1,views=views)


def detail_rows(piece,h):
    raw=base64.b64decode(piece['rows_by_y'],validate=True)
    size=len(piece['readings'])*132*h*4
    buf=zlib.decompressobj()
    data=buf.decompress(raw,size+1)
    detail_require(len(data)==size and buf.eof and not buf.unused_data,'Damaged row profile')
    return np.frombuffer(data,dtype='u1').reshape(4,-1).T.copy().view('<u4').reshape(-1,132,h)


def detail_unpack(piece,h):
    return detail_rows(piece,h)[:,28:45]


def detail_piece(run,pid,d):
    rows=run.run(d)
    h,w=run.h,run.w
    counts=rows.sum(axis=2,dtype=np.int64)
    pack=zlib.compress(rows.astype('<u4').view('u1').reshape(-1,4).T.tobytes(),3)
    pairs=run.backend.host(run.pair_rows).sum(axis=2,dtype=np.int64)
    aligned=[dict(both=np.r_[r[:28],r[46:60]].reshape(6,7).tolist(),
                  both_same_last_changed=r[60:66].tolist(),
                  both_arrival=r[66:72].tolist(),both_exposed=r[72:78].tolist(),
                  both_fixed_light=r[78:].reshape(6,9).tolist()) for r in pairs]
    result=dict(id=pid,film=d,rows_by_y=base64.b64encode(pack).decode('ascii'),aligned=aligned,
                readings=[dict(totals=np.r_[r[:28],r[46:60]].reshape(6,7).tolist(),
                               same_last_changed_test=r[60:66].tolist(),patterns=r[28:45].tolist(),
                               arrival=r[66:72].tolist(),exposed=r[72:78].tolist(),
                               fixed_light=r[78:].reshape(6,9).tolist())
                          for r in counts],
                example=detail_example(run,d,rows))
    if not run.clip:
        result['minus_example']=detail_example(run,d,rows,True)
        dist=detail_distance(h)
        exterior=dist>d['s']
        for item,row in zip(result['readings'],rows):
            for key,z in [('exterior',0),('minus_exterior',46)]:
                item[key]=row[z:z+7,:][:,exterior].sum(axis=1,dtype=np.int64).tolist()
            item['same_last_outside']=row[[60,64]][:,exterior].sum(axis=1,dtype=np.int64).tolist()
            item['at_join']=row[28:45,:][:,~exterior].sum(axis=1,dtype=np.int64).tolist()
            item['received_outside']=row[[66,72,70,76]][:,exterior].sum(1,dtype=np.int64).reshape(2,2).tolist()
        for key,z in [('profile',0),('minus_profile',46)]:
            bins=np.zeros((int(dist.max())+1,7),np.int64)
            np.add.at(bins,dist,rows[0,z:z+7].T)
            result[key]=[[int(k),*bins[k].tolist()] for k in np.flatnonzero(bins.any(1))]
    else:
        result['shuffle_indices']=detail_plan(d)[:,2,0,3].tolist()
    result['probed']=run.actual_probe(d)
    return result


def detail_validate(piece,cases,h,w):
    i=piece['id']
    def ok(test):
        detail_require(test,f'Inconsistent panel {i}')
    def counts(values,n,high):
        return type(values) is list and len(values)==n and all(
            type(v) is int and 0<=v<=high for v in values)
    def row(q,n):
        ok(counts(q,7,n))
        ok(q[1]>=q[2] and q[1]>=q[3]>=q[4]>=q[5]>=q[6])
    def same(q,num):
        ok(type(num) is int and max(0,q[6]-q[2])<=num<=min(q[6],q[1]-q[2]))
    ok(type(i) is int and 0<=i<len(cases))
    d=cases[i]
    clip=d['kind']=='clip'
    s=d['s']
    g=2 if clip else 3
    n=h*w
    outside=max(0,h-2*s)*w
    fields={'shuffle_indices'} if clip else {'profile','minus_profile','minus_example'}
    ok(set(piece)==({'id','film','readings','probed','example','rows_by_y','aligned'}|fields))
    ok(piece['film']==d and len(piece['readings'])==g)
    ok(type(piece['probed']) is int and piece['probed']==g*4*outside)
    if clip:
        ok(piece['shuffle_indices']==detail_plan(d)[:,2,0,3].tolist())
    full=detail_rows(piece,h)
    ok(np.all(full<=w) and not full[:,45].any() and len(piece['aligned'])==g-1)
    packed=full[:,28:45]
    ok(np.all(packed.sum(axis=1)==w))
    dist=detail_distance(h)
    for j,item in enumerate(piece['readings']):
        ok(len(item['totals'])==6 and len(item['same_last_changed_test'])==6)
        all_counts=full[j].sum(axis=1,dtype=np.int64)
        ok(np.r_[all_counts[:28],all_counts[46:60]].reshape(6,7).tolist()==item['totals'])
        ok(all_counts[60:66].tolist()==item['same_last_changed_test'])
        ok(all_counts[66:72].tolist()==item['arrival'])
        ok(all_counts[72:78].tolist()==item['exposed'])
        ok(all_counts[78:].reshape(6,9).tolist()==item['fixed_light'])
        grids=full[j].astype(np.int64)
        light=grids[[0,7,14,21,46,53]]
        ok(np.array_equal(light,full[0,[0,7,14,21,46,53]]))
        fixed=grids[78:].reshape(6,9,h)
        ok(np.all(grids[72:78]<=grids[66:72]))
        if j==g-1: ok(not grids[66:78].any())
        if not d['half']: ok(not grids[72:78].any())
        unrestricted=np.concatenate((grids[66:72,None,:],grids[72:78,None,:],
            np.concatenate((grids[:28],grids[46:60])).reshape(6,7,h)[:,1:],
            grids[60:66,None,:]),axis=1)
        ok(np.all(fixed<=unrestricted) and np.all(unrestricted-fixed<=light[:,None,:]))
        ok(np.all(fixed<=w-light[:,None,:]))
        ok(np.all(fixed[:,0]>=fixed[:,1]) and np.all(fixed[:,1]>=fixed[:,2]))
        ok(np.all(fixed[:,3]<=fixed[:,2]) and np.all(fixed[:,4]<=fixed[:,2]))
        ok(np.all(fixed[:,4:7]>=fixed[:,5:8]))
        ok(np.all(fixed[:,8]<=fixed[:,7]) and np.all(fixed[:,8]+fixed[:,3]<=fixed[:,2]))
        ok(np.all(fixed[:,8]+fixed[:,3]>=fixed[:,7]))
        if j:
            for tag,source in [('both','totals'),('both_same_last_changed','same_last_changed_test'),
                               ('both_arrival','arrival'),('both_exposed','exposed'),
                               ('both_fixed_light','fixed_light')]:
                z=np.asarray(piece['aligned'][j-1][tag])
                a=np.asarray(piece['readings'][0][source])
                b=np.asarray(item[source])
                ok(z.shape==a.shape and z.dtype.kind in 'iu')
                ok(np.all((z>=0)&(z<=a)&(z<=b)&(a+b-z<=n)))
        for q,count in zip(item['totals'],item['same_last_changed_test']):
            row(q,n)
            same(q,count)
        p=item['patterns']
        ok(counts(p,17,n) and sum(p)==n and p[16]==n-outside)
        ok(packed[j].sum(axis=1).tolist()==p)
        expected=[0]*6
        for side,part in enumerate((slice(None,h//2),slice(h//2,None))):
            rem=1 if not side or clip else 2
            local=packed[j,:,part].sum(1).tolist()
            order=((0,rem),(0,3-rem),(0,3),(1,2),(3,3-rem),(3,rem))
            for slot,(a,b) in enumerate(order):
                expected[slot]+=sum(local[k] for k in range(16) if ((k>>a)^(k>>b))&1)
        ok(expected==[q[6] for q in item['totals']])
        if not clip:
            region=dist>s
            joint=grids[[66,72,70,76]][:,region].sum(1).reshape(2,2)
            ok(joint.tolist()==item['received_outside'])
            if j: ok(not joint.any())
            for slot,ex_key in [(0,'exterior'),(4,'minus_exterior')]:
                ex=item[ex_key]
                row(ex,outside)
                same(ex,item['same_last_outside'][slot//4])
                ok(not ex[0] and (j==0 or not any(ex)))
                ok(all(0<=a-b<=n-outside for a,b in zip(item['totals'][slot],ex)))
            ok(packed[j][:,dist<=s].sum(1).tolist()==item['at_join'])
        if not d['half']:
            ok(not any(item['totals'][k][3] for k in ([0,1,3] if clip else [2,3])))
            if not clip and detail_traits(d)[0]:
                ok(not any(q[3] for q in item['totals']))
    if not clip:
        item=piece['readings'][0]
        for key,z in [('',0),('minus_',4)]:
            previous=0
            totals,ext=[0]*7,[0]*7
            for r in piece[key+'profile']:
                distance=r[0]
                ok(type(distance) is int and previous<distance<=(h+1)//2)
                previous=distance
                row(r[1:],w*(1 if distance*2>h else 2))
                ok(any(r[1:]) and distance<=s+(d['ticks']-2)//2)
                for j,v in enumerate(r[1:]):
                    totals[j]+=v
                    if distance>s:
                        ext[j]+=v
            ok(totals==item['totals'][z] and ext==item[key+'exterior'])
    for label,z in ([('example',0)] if clip else [('example',0),('minus_example',4)]):
        e=piece[label]
        ok((e is None)==(piece['readings'][0]['totals'][z][1]==0))
        if e is not None:
            ok(0<=e['x']<w and 0<=e['y']<h and 0<=e['first_pulse_change']<d['ticks'])
            ok(e['selected'] in DETAIL_NAMES and len(e['views'])==2)
            for v in e['views']:
                ok(counts(v['weights'],6,d['ticks']*6) and 0<=v['probes']<2**24 and 0<=v['last']<16)
                status=int((v['probes']>>1)&1) if s<=e['y']<h-s else None
                ok(v['S_then_N']==status)
            if e['selected']=='S_then_N':
                ok(e['views'][0]['S_then_N']!=e['views'][1]['S_then_N'])


def detail_partition(air,met,fired):
    detail_require(0<=fired<=met<=air,'Invalid division of matched recipients')
    return dict(different_deliveries=air,only_forced=air-met,
                intermediate_same_firing=met-fired,changed_firing=fired)


class DetailProgress:
    """Derived view. Only the committed parts are authoritative for restart."""
    def __init__(self,settings):
        self.settings=settings
        self.clip=settings['source']=='clip'
        self.ticks=0
        self.count=0
        self.probed=0
        self.kinds={}
        self.events={}
        self.since_last={}
        self.last=None

    def add(self,pieces):
        self.since_last={}
        for p in pieces:
            d=p['film']
            k=d['kind']
            self.count+=1
            self.ticks+=d['ticks']
            self.probed+=p['probed']
            self.last=p
            if k not in self.kinds:
                self.kinds[k]=dict(panels=0,counts=[0]*7,minus_counts=[0]*7,
                                   same_last=0,minus_same_last=0,pattern_6=0,pattern_9=0,
                                   matched_arrivals={},minus_matched_arrivals={},
                                   all_pattern_panels=0,all_pattern_6=0,all_pattern_9=0)
            entry=self.kinds[k]
            wired=p['readings'][0]
            entry['all_pattern_panels']+=1
            for j in (6,9):
                entry['all_pattern_'+str(j)]+=wired['patterns'][j]
            # Repeated fixed clip contrasts check the same replay with different
            # shuffles. Count a fixed comparison once per optical setting.
            if self.clip and d['seed']!=0:
                continue
            entry['panels']+=1
            entry['pattern_6']+=wired['patterns'][6]
            entry['pattern_9']+=wired['patterns'][9]
            for key in ([''] if self.clip else ['','minus_']):
                q=wired['totals'][0] if self.clip else wired[key+'exterior']
                count=(wired['same_last_changed_test'][0] if self.clip else
                       wired['same_last_outside'][int(bool(key))])
                entry[key+'counts']=[a+b for a,b in zip(entry[key+'counts'],q)]
                entry[key+'same_last']+=count
                if self.clip:
                    seen=detail_partition(*wired['fixed_light'][0][:3])
                else:
                    seen=detail_partition(*wired['received_outside'][int(bool(key))],q[1])
                rec=entry[key+'matched_arrivals']
                for label,num in seen.items():
                    rec[label]=rec.get(label,0)+num
                def keep(label,when,dist=None):
                    label=key+label
                    if not when:
                        return
                    if label not in self.events or (dist is not None and dist>self.events[label]['d']):
                        self.events[label]=dict(id=p['id'],film=d,counts=detail_counts(q),
                                                same_last_changed_test=count,d=dist)
                        self.since_last[label]=p['id']
                keep('received_with_no_intermediate',seen['only_forced']>0)
                keep('intermediate_and_same_firing',seen['intermediate_same_firing']>0)
                keep('same_last_pulses_yet_later_use',count>0)
                keep('strength_without_future_use_in_some_copies',q[3]>q[4])
                keep('future_difference_missing_from_all_immediate_tests',q[4]>q[5])
                if not self.clip:
                    keep('ordered_remote',k in ('continuous','seam','pan','phase','fine') and q[6]>0)
                    keep('matched_joint_collection',detail_traits(d)[0] and q[6]>0)
                    for index in (1,4,6):
                        distance=max([row[0] for row in p[key+'profile'] if row[1+index]]+[0])
                        keep('farthest_'+DETAIL_NAMES[index],distance>d['s'],distance)

    def report(self,status,calibration,pace,total):
        n=self.settings['width']*self.settings['height']
        fields=8 if self.clip else 12
        over=dict(completed=self.count,total=total,Adas_in_one_field=n,
                  fields_per_panel=fields,viewing_updates=n*fields*self.ticks,
                  individual_named_tests=self.probed)
        r=self.last
        latest=None
        if r:
            brief={}
            for name,item in zip(detail_legend(self.clip)['wires'],r['readings']):
                brief[name]={k:detail_counts(a) for k,a in
                             zip(detail_keys(self.clip),item['totals'])}
                brief[name]['equal_last_changed_N']=dict(zip(detail_keys(self.clip),
                                                            item['same_last_changed_test']))
                brief[name]['same_direct_categories']={
                    key:dict(eligible=n-item['totals'][j][0],
                             **dict(zip(DETAIL_MATCHED,values)),
                             partition=detail_partition(*values[:3]))
                    for j,(key,values) in enumerate(zip(detail_keys(self.clip),item['fixed_light']))}
                if not self.clip:
                    brief[name]['remote_arrivals_plus_minus']=[
                        detail_partition(*pair,item[key][1]) for pair,key in
                        zip(item['received_outside'],['exterior','minus_exterior'])]
                    brief[name]['far_from_minus_direct_fixed']=detail_counts(item['minus_exterior'])
                    brief[name]['same_last_outside_plus_minus']=item['same_last_outside']
                    brief[name]['far_with_direct_history_fixed']=detail_counts(item['exterior'])
                    brief[name]['pattern_6_and_9_at_join']=[item['at_join'][j] for j in (6,9)]
            latest=dict(id=r['id'],film=r['film'],contrasts=brief,one_example=r['example'],
                        raw=r)
        return dict(status=status,progress=over,settings=self.settings,pace=pace,
                    verified_before_survey=calibration,latest=latest,
                    panels_to_replay=self.events,latest_example_ids=self.since_last,
                    totals_scope=('Connected, recorded vs reversed interior once per s and half. matched_arrivals also requires equal direct categories. Minus counts unused. pattern_6 and pattern_9 count seed zero. all_pattern_* counts every saved shuffle, including seed zero.' if self.clip else
                    'Connected, far reversal at d>s. Counts start at ++, minus_counts at --. Pattern bins cover '
                    'all eligible centres across the four sign combinations. Each partition of differing arrivals counts centres once, even with several arrival times.'),
                    totals_by_movie=self.kinds,guide=detail_legend(self.clip))


# run_detail
"""One writer. Timings are for arranging the examiner's GPU work only."""


def detail_describe(w,h,level,info,code,cases):
    return dict(version=code,source='clip' if info else 'controlled',width=w,height=h,
                level=level,decoded=info,sequence=detail_digest(cases),panels=len(cases),
                brightness='Low below 128-half. High from 128+half. At half=0 film binary. '
                           'After darkness the optical probe always permits intermediate.',
                coordinate='Origin upper left. N E S W. No wrapping of optical or wire contacts.')


def detail_show(report):
    s=report['progress']
    print(f"{report['status']}   {s['completed']:,} / {s['total']:,} panels   "
          f"{s['viewing_updates']:,} viewing updates   {s['individual_named_tests']:,} probe readings",
          flush=True)
    if report['latest']:
        q=report['latest']
        name=('reverse' if report['settings']['source']=='clip' else 'far_with_direct_history_fixed')
        v=q['contrasts']['connected'][name]
        print(f"  {q['film']['kind']}   {name}   firing changed at {v['firing']:,} centres, "
              f"last pulses at {v['last']:,}, later N response at {v['S_then_N']:,}",flush=True)
        original=q['contrasts']['connected']
        remote=original.get('remote_arrivals_plus_minus')
        if remote is None:
            groups=[('Same direct categories',original['same_direct_categories']['reverse']['partition'])]
        else:
            groups=zip(['Outside direct reach from ++','Outside direct reach from --'],remote)
        for label,item in groups:
            print(f"  {label}   changed incoming histories {item['different_deliveries']:,}   "
                  f"forced only {item['only_forced']:,}   intermediate but same firing "
                  f"{item['intermediate_same_firing']:,}   firing changed {item['changed_firing']:,}",flush=True)
        if 'far_from_minus_direct_fixed' in original:
            minus=original['far_from_minus_direct_fixed']
            print(f"  Other direction held fixed   firing changed at {minus['firing']:,}, "
                  f"later N response at {minus['S_then_N']:,}",flush=True)
        else:
            print(f"  Same last pulses and changed N at {original['equal_last_changed_N']['reverse']:,}",
                  flush=True)
    if report['latest_example_ids']:
        print('  New examples, by panel ID',report['latest_example_ids'],flush=True)
    if report['status']=='complete':
        print('Complete. The counts compare supplied films. They are not judgements of movement.')


def detail_prepare(device,w,h,clip,first):
    device.release()
    print("Comparing the GPU with the independent CPU calculation, including displayed probes.",
          flush=True)
    calibration=detail_calibration(device)
    detail_require(calibration['digest']==DETAIL_CPU_REFERENCE,'Calibration digest changed')
    device.release()
    run=DetailRun(device,h,w,clip)
    print(f"Buffers {run.needed/2**30:.2f} GiB   "
          f"{w*h:,} Adas in each of {run.lanes} separate fields",flush=True)
    # Equal material under two layouts on the actual raster. Tuning runs do not count.
    d=dict(first)
    if not run.clip:
        d=detail_case('continuous',1,24,16)
    timing={128:[],256:[]}
    reference=None
    for threads in [128,256,256,128]:
        run.threads=threads
        device.sync()
        begin=time.perf_counter()
        result=detail_piece(run,0,d)
        device.sync()
        timing[threads].append(time.perf_counter()-begin)
        if reference is not None:
            detail_require(result==reference,'Full-size layout comparison failed')
        reference=result
    run.threads=min(timing,key=lambda k:min(timing[k]))
    calibration.update(layout_seconds={str(k):v for k,v in timing.items()},
                       threads=run.threads,full_size_repeat=detail_digest(reference))
    print(f"Reference checks passed. Using {run.threads} threads. "
          "The four full-size repeats are excluded.",flush=True)
    return run,calibration


def detail_execute(folder,device,settings,cases,clip,interval=30,cap=32,limit=None,
                   prepare=detail_prepare,show=detail_show):
    w,h=settings['width'],settings['height']
    detail_require(type(cap) is int and 1<=cap<=64 and type(interval) in (int,float)
                   and 1<=interval<=600,'Use a checkpoint target of 1 to 600 seconds')
    total=len(cases)
    def validate(p):
        detail_validate(p,cases,h,w)
    log=DetailStore(folder,detail_digest(settings),total,validate,device.device)
    start=len(log.pieces)
    print('Live results',Path(folder)/'Ada-arrivals-live.json')
    print(f'Recovered {start:,} / {total:,} checked panels', flush=True)
    progress=DetailProgress(settings)
    progress.add(log.pieces)
    progress.since_last={}
    pace=dict(resumed_at=start,interval_target_seconds=interval,
              max_panels_between_saves=cap,writer='one runtime per folder')
    if start==total:
        live=Path(folder)/'Ada-arrivals-live.json'
        if live.is_file():
            from_snapshot=read_detail_snapshot(live,detail_digest(settings),total)
            if (from_snapshot.get('status')=='complete' and
                from_snapshot['journal']['pieces']==total):
                rebuilt=progress.report('complete',calibration={},pace=pace,total=total)
                if all(from_snapshot.get(k)==rebuilt[k] for k in rebuilt if k not in
                       ('latest_example_ids','pace','verified_before_survey')):
                    show(from_snapshot)
                    return from_snapshot
        report=log.snapshot(progress.report('complete',{'note':'Rebuilt from all parts.'},pace,total))
        show(report)
        return report
    run,calibration=prepare(device,w,h,clip,cases[start])
    pending=[]
    t0=last=time.perf_counter()
    base=progress.ticks

    def publish(status):
        nonlocal last
        if pending:
            log.commit(pending)
            progress.add(pending)
            pending.clear()
        elapsed=time.perf_counter()-t0
        pace.update(session_seconds=round(elapsed,3),
                    saved_updates_per_second=int((progress.ticks-base)*run.n*run.lanes/max(.001,elapsed)),
                    checkpoint_target_is_soft=True)
        report=log.snapshot(progress.report(status,calibration,pace,total))
        show(report)
        last=time.perf_counter()
        return report

    for i in range(start,total):
        try:
            result=detail_piece(run,i,cases[i])
            validate(result)
            pending.append(result)
        except KeyboardInterrupt:
            print('Interrupted. Saving only complete panels. Rerun this cell to resume.',flush=True)
            return publish('complete' if len(log.pieces)+len(pending)==total else 'paused')
        if i+1==total:
            return publish('complete')
        if limit is not None and i-start+1>=limit:
            return publish('paused')
        if i==start or len(pending)>=cap or time.perf_counter()-last>=interval:
            publish('running')


DETAIL_CPU_REFERENCE='50418873f6d5d0f75ea42d38cb51093730b1948608ce859363507652b6b6d242'


def detail_colab(source,code,label,resolution,level,video,first,count,interval):
    detail_require(isinstance(label,str) and re.fullmatch(r'[A-Za-z0-9_-]{1,40}',label),
                   'Use a short run name with letters, digits, - and _')
    cp=detail_cupy()
    device=DetailGPU(cp,source)
    print('GPU',device.device,flush=True)
    from google.colab import drive
    drive.mount('/content/drive')
    clip=info=None
    if video.strip():
        clip,info=detail_decode(video.strip(),first,count)
        t,h,w=clip.shape
        print(f"Using {t} decoded frames at native {w} by {h}. "
              "No source frames or file name in checkpoints.",flush=True)
    else:
        w,h={'HD':(1920,1080),'4K':(3840,2160),'Small':(960,540)}[resolution]
    cases=detail_cases(level,w,None if clip is None else len(clip))
    settings=detail_describe(w,h,level,info,code,cases)
    print(f"{len(cases):,} comparisons   {sum(c['ticks'] for c in cases)*w*h*(12 if clip is None else 8):,} "
          "viewing updates planned. One writer per folder.",flush=True)
    path=Path('/content/drive/MyDrive/Fable-Ada-Arrivals')/(label+'-'+detail_digest(settings)[:12])
    saved=detail_execute(path,device,settings,cases,clip,interval)
    if saved['status']=='complete':
        print('All panels committed on the mount. Allow Drive to finish syncing before disconnecting.',flush=True)
    return saved


DETAIL_SOURCE = r'''// A pixel is the centre of one independent four-site state in EACH lane.
// A lane is a whole field. No events, aggregates or signs cross lanes.
// Only the renderer and examiner use movie identity. Strengths in sixths.
typedef unsigned char U8;
typedef unsigned short U16;
typedef unsigned int U32;
#define EACH int z=blockIdx.x*blockDim.x+threadIdx.x, l=blockIdx.y; if(z>=n) return
#define DEV __device__ __forceinline__

DEV int modx(int x, int w){ int r=x%w; return r<0 ? r+w : r; }
DEV int sat(int x){ return x<0 ? 0 : x>255 ? 255 : x; }
DEV int pop4(int p){return (p&1)+((p>>1)&1)+((p>>2)&1)+((p>>3)&1);}

// One small instruction per picture, lane and strip. (column shift,
// added brightness, visible, decoded frame number). The top/bottom halves
// can have different repetition lengths. Only the texture tiles, never wires.
extern "C" __global__ void render_detail(const U8 *base, const int *plan, U8 *image,
    int w, int h, int n, int tick, int up, int down, int clip){
    EACH;
    int y=z/w,x=z-y*w, strip=y>=h/2;
    const int *p=plan+((tick*4+l)*2+strip)*4;
    int val=0;
    if(clip) val=base[(long long)p[3]*n+z];
    else if(p[2]){
        int pitch=up>down ? up : down;
        val=sat((int)base[y*pitch+modx(x-p[0],strip ? down : up)]+p[1]);
    }
    image[l*n+z]=(U8)val;
}

DEV int responds(int i,int x,int bit,int old,int incoming,int half,
                  int a,int b,int c,int &contacts){
    if(x>=128+half){contacts|=(bit<<4); return bit;}
    if(x<128-half) return 0;
    contacts|=bit;
    if(incoming&bit) return bit;
    // Three other bits in ascending order, skipping this site.
    int q=(old&(bit-1)) | ((old>>(i+1))<<i);
    int sum=(q&1?a:0)+(q&2?b:0)+(q&4?c:0);
    return (pop4(q)*(a+b+c)>3*sum) ? bit : 0;
}

// Synchronous step. The table belongs exclusively to this thread.
// The previous pulses, also used for wires, never alias the next ones.
extern "C" __global__ void field_detail(const U8 *image, U16 *table,
    const U8 *old, U8 *next, U8 *contacts, U8 *delivered, int w,int h,int n,int s,int half,
    int groups,int freeze,int disconnect){
    EACH;
    int y=z/w, x=z-y*w, mode=(l/4==1 && groups==2) ? 2 : l/4;
    const U8 *a=image+(l%4)*n;
    const U8 *r=old+l*n;
    int p=r[z], in=0, opt=0, cut=h/2;
    if(!disconnect && mode!=2){
        if(y && !(mode==1 && (y==cut-s || y==cut+s))) in|=(r[z-w]&4)>>2;
        if(x+1<w) in|=(r[z+1]&8)>>2;
        if(y+1<h && !(mode==1 && (y+1==cut-s || y+1==cut+s))) in|=(r[z+w]&1)<<2;
        if(x) in|=(r[z-1]&2)<<2;
    }
    delivered[l*n+z]=(U8)in;  // copy before the light gate
    U16 *q=table+6*l*n+z;
    int ne=q[0],ns=q[n],nw=q[2*n],es=q[3*n],ew=q[4*n],sw=q[5*n];
    int fired=responds(0,y>=s?a[z-s*w]:0,1,p,in,half,ne,ns,nw,opt);
    fired|=responds(1,x+s<w?a[z+s]:0,2,p,in,half,ne,es,ew,opt);
    fired|=responds(2,y+s<h?a[z+s*w]:0,4,p,in,half,ns,es,sw,opt);
    fired|=responds(3,x>=s?a[z-s]:0,8,p,in,half,nw,ew,sw,opt);
    next[l*n+z]=(U8)fired;
    contacts[l*n+z]=(U8)opt;
    int k=pop4(fired);
    if(!freeze && k>1){
        int add=k==2 ? 6 : (k==3 ? 3 : 2);
        if((fired&3)==3) q[0]=ne+add;
        if((fired&5)==5) q[n]=ns+add;
        if((fired&9)==9) q[2*n]=nw+add;
        if((fired&6)==6) q[3*n]=es+add;
        if((fired&10)==10) q[4*n]=ew+add;
        if((fired&12)==12) q[5*n]=sw+add;
    }
}

DEV int four_pairs(const U8 *v,int n,int rem){
    int a=v[0], b=v[n], c=v[2*n], d=v[3*n];
    return (a!=v[rem*n]) | ((a!=v[(3-rem)*n])<<1) | ((a!=d)<<2) | ((b!=c)<<3);
}

// Each line is one row of the examiner's record. A video of unknown origin
// always uses the fixed comparisons 01,02,03,12. No temporal input stored.
extern "C" __global__ void history_detail(const U8 *p,const U8 *o,U32 *hist, U32 *alt,
    const U8 *delivered, U16 *arrivals,
    int w,int h,int n,int tick,int clip,int s){
    EACH;
    int rem=(clip || (z/w<h/2)) ? 1 : 2;
    int diff=four_pairs(p+4*l*n+z,n,rem);
    int direct=four_pairs(o+4*l*n+z,n,rem);
    U32 k=hist[l*n+z];
    if((diff&1) && !(k&1)) k|=((U32)(tick+1)<<8);
    hist[l*n+z]=k|diff|(direct<<4);
    const U8 *v=p+4*l*n+z,*a=o+4*l*n+z;
    int df=(v[3*n]!=v[(3-rem)*n])|((v[3*n]!=v[rem*n])<<1);
    int dr=(a[3*n]!=a[(3-rem)*n])|((a[3*n]!=a[rem*n])<<1);
    U32 q=alt[l*n+z];
    if((df&1) && !(q&1)) q|=((U32)(tick+1)<<8);
    alt[l*n+z]=q|df|(dr<<4);
    // Each bit refers to one pair. Light code bits 0..3 are intermediate,
    // bits 4..7 high. Compare at the receiving instant, never on send.
    const U8 *m=delivered+4*l*n+z;
    int hits=0;
    #pragma unroll
    for(int j=0;j<6;j++){
        int ia=(j>=4 ? 3 : j==3 ? 1 : 0);
        int ib=(j==0||j==5) ? rem : (j==1||j==4) ? 3-rem : (j==2 ? 3 : 2);
        int difference=m[ia*n]^m[ib*n];
        hits |= (difference!=0)<<j;
        hits |= ((difference&a[ia*n]&a[ib*n]&15)!=0)<<(6+j);
    }
    if(!clip && (hits&17)){
        int y=z/w;
        int d=y<h/2 ? h/2-y : y-h/2+1;
        if(d>s && tick<1+2*(d-s)) hits|=4096;
    }
    arrivals[l*n+z]|=(U16)hits;
}

DEV int mask_detail(int z,int w,int h,int s){
    int y=z/w,x=z-y*w;
    return (y>=s)|((x+s<w)<<1)|((y+s<h)<<2)|((x>=s)<<3);
}

// One row of the ten forced frames in independent copies after darkness.
// First three bits are the ordered singleton trials, the top three their
// complements. They are legitimate individual raster probes, not one image.
DEV U32 tests3(int avail,int i,int a,int b,int c){
    if(!(avail&(1<<i))) return 0;
    int q=(avail&((1<<i)-1))|((avail>>(i+1))<<i);
    int t=a+b+c;
    U32 lo=((t>3*a) | ((t>3*b)<<1) | ((t>3*c)<<2)) & q;
    int comps=((q&6)==6)|(((q&5)==5)<<1)|(((q&3)==3)<<2);
    U32 hi=((t<3*a) | ((t<3*b)<<1) | ((t<3*c)<<2)) & comps;
    return (lo|(hi<<12))<<(3*i);
}

extern "C" __global__ void probe_detail(const U16 *table,U32 *probes,int w,int h,int n,int s){
    EACH;
    int av=mask_detail(z,w,h,s);
    const U16 *q=table+6*l*n+z;
    int a=q[0],b=q[n],c=q[2*n],d=q[3*n],e=q[4*n],f=q[5*n];
    probes[l*n+z]=tests3(av,0,a,b,c)|tests3(av,1,a,d,e)|
                  tests3(av,2,b,d,f)|tests3(av,3,c,e,f);
}

// Seven bits per comparison. The high four bits are validity checks.
// The inputs to the classification are post-film states, with old deliveries
// cleared for the three strength-dependent comparisons.
DEV U32 compare_pair(const U16 *a, const U16 *b, U32 pa, U32 pb,
                    int n,int av,int timeline,int optical,int last){
    int delta=(int)a[0]-b[0], raw=(delta!=0), unequal=0;
    #pragma unroll
    for(int j=1;j<6;j++){
        int v=(int)a[j*n]-b[j*n];
        raw|=v!=0; unequal|=v!=delta;
    }
    int usable= av==15 ? unequal : (pop4(av)==3 ? raw : 0);
    int report=(pa!=pb), named=((pa^pb)&2)!=0;
    return optical|(timeline<<1)|(last<<2)|(raw<<3)|(usable<<4)|(report<<5)|(named<<6);
}

extern "C" __global__ void compare_detail(const U16 *table, const U8 *old,
    const U32 *hist, const U32 *alt, const U16 *arrivals, const U32 *probes, U32 *flags, U32 *extra, U8 *pattern, int w, int h,
    int n, int s, int half, int clip, int ticks, int joint, int identical){
    EACH;
    int y=z/w;
    int rem=(clip || y<h/2) ? 1 : 2;
    int d=y<h/2 ? h/2-y : y-h/2+1;
    int av=mask_detail(z,w,h,s);
    U32 v=0, v2=0;
    int mark=0, fault=0;
    const U16 *a=table+l*24*n+z;
    const U32 *u=probes+l*4*n+z;
    const U8 *p=old+l*4*n+z;
    #pragma unroll
    for(int j=0;j<6;j++){
        int ia=(j>=4 ? 3 : j==3 ? 1 : 0);
        int ib=(j==0||j==5) ? rem : (j==1||j==4) ? 3-rem : (j==2 ? 3 : 2);
        U32 k=j<4 ? hist[l*n+z] : alt[l*n+z];
        int when=k>>8, jj=j%4;
        U32 r=compare_pair(a+ia*6*n,a+ib*6*n,u[ia*n],u[ib*n],n,av,
                           (k>>jj)&1,(k>>(4+jj))&1,p[ia*n]!=p[ib*n]);
        if(((r&12) && !(r&2)) || ((r&32) && !(r&16)) ||
           (u[ia*n]&(u[ia*n]>>12)&4095U)) fault|=1;
        if(!clip && jj==0 && d>s && ((r&1) || (l!=0 && r) ||
                     (when && when<2+2*(d-s)))) fault|=2;
        if(!half && (r&8) &&
           (clip ? (j<2 || j==3) : (j==2 || j==3 || joint || (jj==0 && d>s)))) fault|=4;
        if((identical && r) || when>ticks || (!!when!=!!(k&1))) fault|=8;
        if(j<4){
            v |= r<<(7*j);
            mark |= ((u[j*n]>>1)&1)<<j;
        }else v2 |= r<<(7*jj);
        v2 |= (U32)((r&68)==64)<<(14+j);
    }
    U32 hit=arrivals[l*n+z];
    U32 wire=hit&63U, mid=hit>>6;
    if(hit>=4096U || (mid&~wire) || (wire && (l==(clip?1:2) || identical)) || (!half && mid)) fault|=8;
    if(!clip && d>s && l!=0 && (wire&17U)) fault|=8;
    #pragma unroll
    for(int j=0;j<6;j++){
        U32 bits=j<4 ? (v>>(7*j)) : (v2>>(7*(j-4)));
        if((bits&3U)==2U && !(mid&(1U<<j))) fault|=8;
    }
    v2 |= hit<<20;
    pattern[l*n+z]=((av&5)==5) ? (U8)mark : 16;
    flags[l*n+z]=v|((U32)fault<<28);
    extra[l*n+z]=v2;
}

// A warp-independent population sum. No atomic changes to field states.
// Exactly one block (128 or 256 threads) per group, feature and row.
// Metric 45 is a count of validation failures and must always be zero.
DEV int item_detail(U32 f,U32 extra,int mark,int j){
    // Filter by identical direct category histories before summing.
    if(j>=78){
        int i=(j-78)/9, c=(j-78)%9;
        U32 r=i<4 ? (f>>(7*i)) : (extra>>(7*(i-4)));
        if(r&1U) return 0;
        if(c==0) return (extra>>(20+i))&1U;
        if(c==1) return (extra>>(26+i))&1U;
        if(c==8) return (extra>>(14+i))&1U;
        return (r>>(c-1))&1U;
    }
    if(j>=46) return (int)((extra>>(j-46))&1);
    return j<28 ? (int)((f>>j)&1) : (j<45 ? (mark==j-28) : (f>>28)!=0);
}

#ifndef ADA_HOST
extern "C" __global__ void rows_detail(const U32 *flags,const U32 *extra,const U8 *pattern,
    int *rows,int w,int h){
    int y=blockIdx.x, j=blockIdx.y, l=blockIdx.z, id=threadIdx.x;
    int off=(l*h+y)*w, sum=0;
    for(int x=id;x<w;x+=blockDim.x)
        sum+=item_detail(flags[off+x],extra[off+x],pattern[off+x],j);
    __shared__ int sub[256];
    sub[id]=sum;
    __syncthreads();
    for(int b=blockDim.x>>1;b;b>>=1){
        if(id<b) sub[id]+=sub[id+b];
        __syncthreads();
    }
    if(id==0) rows[(l*132+j)*h+y]=sub[0];
}
#endif


extern "C" __global__ void guard_detail(const U8 *pulse,const U8 *contacts,
    const U32 *probes,U32 *problem,int n,int w,int h,int s,int colour,int t){
    EACH;
    int y=z/w;
    if(y>=s && y+s<h && (y/s)%3==colour){
        int i=l*n+z;
        int expected=t==0 ? 0 : t==1 ? 4 : (int)((probes[i]>>1)&1);
        int optical=t==0 ? 0 : t==1 ? 64 : 1;
        U32 err=(pulse[i]!=expected)|((contacts[i]!=optical)<<1);
        if(err){
#ifdef ADA_HOST
            problem[3*colour+t] |= err;
#else
            atomicOr(problem+3*colour+t,err);
#endif
        }
    }
}
'''

DETAIL_VERSION = 'a4eba0e16af5d904d8b178b805c36092d159266e1b2169034aaceeb78ab288de'

if __name__ == "__main__":
    ADA_RESULTS = detail_colab(DETAIL_SOURCE,DETAIL_VERSION,RUN_NAME,RESOLUTION,LENGTH,
                                VIDEO_FILE,FIRST_FRAME,FRAME_COUNT,CHECKPOINT_SECONDS)
