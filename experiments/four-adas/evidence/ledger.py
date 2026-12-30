"""One writer. Content-labelled checkpoints. Readers never need the running process."""
from series import *  # standalone
import json
import math
import os
import re
import time
import uuid
from datetime import datetime, timezone


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def seal(body):
    return {**body, "checksum": sha(dump(body))}


def unseal(view):
    need(type(view) is dict and type(view.get("checksum")) is str, "Unsealed file")
    body = {k:v for k,v in view.items() if k != 'checksum'}
    need(sha(dump(body)) == view["checksum"], "File is incomplete or altered")
    return body


def read_json(path):
    return unseal(json.loads(Path(path).read_bytes()))


def replace_file(path, payload):
    # Unique temporary files never count as completed blocks.
    path = Path(path)
    tmp = path.with_name(".partial-"+uuid.uuid4().hex)
    with tmp.open('xb') as handle:
        handle.write(payload)
        handle.flush()
        try:
            os.fsync(handle.fileno())
        except OSError as exc:
            # Some Drive mounts do not implement fsync. Both read-backs remain mandatory.
            if exc.errno not in (22,38,95):
                raise
    need(tmp.read_bytes() == payload, "Temporary write did not verify")
    os.replace(tmp, path)
    need(path.read_bytes() == payload, "Saved file did not verify")


def write_json(path, data):
    replace_file(path, dump(seal(data)) + b"\n")


def start_header(spec):
    return sha(dump(spec))


def stamp(total, rows, samples, root):
    # Unchanged by hardware batching, stop points, diagnostics or wall time.
    return sha(dump([root,total,rows,samples]))


def initial(root):
    return dict(root=root, seq=0, lo=0, hi=0, previous=None, capture=None, delta={}, recent={},
                totals={}, examples={}, science=stamp(0, {}, {}, root))


def block_name(block, h):
    return (f"{block['seq']:09d}-{block['lo']}-{block['hi']}-"
            f"{block['previous']}-{h}.json.gz")


ARCHIVE_NAME = re.compile(r"(\d{9,})-(\d+)-(\d+)-([0-9a-f]{64})-([0-9a-f]{64})\.json\.gz")


def catalogue(folder, root):
    """Validate coverage and all parent names even on a fast recovery."""
    files = {}
    for path in folder.iterdir():
        if path.name.startswith(".partial-"):
            continue
        m = ARCHIVE_NAME.fullmatch(path.name)
        need(m, "Unrecognised or conflicting file in archive. Check Drive sync.")
        i, a, b = map(int, m.groups()[:3])
        need(i > 0 and i not in files, "Competing checkpoints. Use only one writer.")
        files[i] = (a,b,m[4],m[5],path)
    end, head = 0, root
    index = []
    for i in range(1, len(files)+1):
        need(i in files, "A checkpoint is missing. Wait for Drive to sync.")
        a,b,prev,h,path = files[i]
        need(a == end and a < b <= LIMIT and prev == head, "Broken checkpoint chain")
        end, head = b,h
        index.append((b,h,path))
    return index


def check_block(block, root, previous=None):
    need(set(block)==set(initial(root)) and block["root"]==root, "Foreign checkpoint")
    a,b = block["lo"],block["hi"]
    need(type(block['seq']) is int and block['seq']>=0, "Invalid checkpoint number")
    if block['seq']==0:
        need(block==initial(root), "Invalid empty checkpoint")
        return
    need(a < b and re.fullmatch('[0-9a-f]{64}', block['previous']), "Invalid parent or range")
    c = block["capture"]
    need(type(c) is dict and set(c)=={"utc","device","site_updates"} and
         isinstance(c["utc"],str) and datetime.fromisoformat(c["utc"]).tzinfo is not None and
         c["site_updates"]==step_count(block["delta"]), "Missing checkpoint record")
    check_rows(block["delta"],a,b)
    check_rows(block["totals"],0,b)
    check_samples(block["recent"],a,b)
    check_samples(block["examples"],0,b)
    need(block["science"]==stamp(b, block["totals"], block["examples"], root),
         "Inconsistent accumulated statistics")
    if previous is not None:
        head, prior = previous
        need(block["previous"]==head and block["seq"]==prior["seq"]+1 and a==prior["hi"],
             "Checkpoint is not a continuation")
        need(plus(prior["totals"],block["delta"])==block["totals"], "Totals disagree")
        need(add_sample(prior["examples"],block["recent"])==block["examples"],
             "Earliest examples disagree")
    elif block['seq'] == 1:
        need(block['previous']==root and a==0 and block['totals']==block['delta']
             and block['examples']==block['recent'], "Invalid opening block")


def read_block(file, root, previous=None):
    end,h,path = file
    payload = gzip.decompress(path.read_bytes())
    block = json.loads(payload)
    need(sha(payload)==h and dump(block)==payload and end==block['hi'] and
         path.name==block_name(block,h), "Block content or name mismatch")
    check_block(block,root,previous)
    return h,block


def load_archive(folder, spec, full=False, through=None):
    """Fast recovery checks the last two payloads. Full readers check every payload."""
    root = start_header(spec)
    index = catalogue(folder/"archive", root)
    if through is not None:
        need(0 <= through <= len(index), "Requested checkpoint missing")
        index = index[:through]
    head, state = root, initial(root)
    start = 0 if full else max(0,len(index)-2)
    for j in range(start, len(index)):
        head,state = read_block(index[j], root, (head,state) if not start or j>start else None)
    return head,state,index


def row_digest(rows):
    return {i:highlights(row[:WIDTH]) for i,row in rows.items()}


def repeated_counts(rows):
    return {i:row[WIDTH:] for i,row in rows.items() if duplicate(GROUPS[int(i)])}


def aggregate(rows):
    numbers = [sum(col) for col in zip(*row_digest(rows).values())] if rows else [0]*len(HIGHLIGHTS)
    return dict(zip(HIGHLIGHTS,numbers))


def recent_heads(index):
    return [[j+1,index[j][0],index[j][1]] for j in range(max(0,len(index)-32),len(index))]


def step_count(row):
    """Logical site updates including smaller equivalent controls."""
    return 64*(6+16*64)*sum((GROUPS[int(i)][0]+
                           ((1<<GROUPS[int(i)][1]) if duplicate(GROUPS[int(i)]) else 0))*v[0]
                           for i,v in row.items())


def views(spec, index, head, state, info, trace):
    light = dict(kind="live", protocol=spec, root=state["root"], checkpoint=state["seq"],
                 head=head, previous=state["previous"], begin=state["lo"], end=state["hi"],
                 science=state["science"], published_utc=utc(), status=info, history=recent_heads(index),
                 capture=state["capture"],
                 completed_rounds=state["hi"]//(STRIDE*len(GROUPS)),
                 next=locate(state["hi"])[:2], cumulative=aggregate(state["totals"]),
                 interval=aggregate(state["delta"]), fields=list(HIGHLIGHTS),
                 paired_fields=list(PAIR_FIELDS),
                 groups=row_digest(state["totals"]), latest_groups=row_digest(state["delta"]),
                 repeats=repeated_counts(state["totals"]), latest_repeats=repeated_counts(state["delta"]),
                 latest_examples=state["recent"], first_case=trace,
                 read="Capture dates a committed interval. Status describes the current process, even on restart. Inventories and matched counts concern the original cross, before birth variation. Ranges exclude the upper end. Group indices point into protocol.groups. Each group is members, ordinary bits, family. Copies use the same keyed case. Paired rows give birth only, then both. Counts describe matched cases, never scores.")
    full = dict(kind="return", protocol=spec, status=info, published_utc=light["published_utc"], head=head,
                checkpoint=state["seq"], history=light["history"], block=state, first_case=trace,
                fields=dict(parents=list(PARENT_FIELDS), observation=list(OBS_FIELDS),
                            pairs=list(PAIR_FIELDS)))
    return light, full


class Interval:
    def __init__(self, lo):
        self.lo = lo
        self._data = (lo,{},{})

    hi = property(lambda self:self._data[0])
    rows = property(lambda self:self._data[1])
    samples = property(lambda self:self._data[2])

    def add(self, position, z, small=None):
        need(position == self.hi, "Out-of-order batch")
        i,counts,samples = batch_stats(position,z,small,set(NAMES)-self.samples.keys())
        # Publish a single tuple so that interruption sees either complete prefix.
        self._data = (self.hi+len(z), plus(self.rows,{i:counts}), {**self.samples,**samples})

    def make(self, head, old, info):
        need(self.lo == old["hi"] and self.lo < self.hi, "Empty or misordered commit")
        totals = plus(old["totals"],self.rows)
        saved = add_sample(old["examples"],self.samples)
        return dict(root=old["root"],seq=old["seq"]+1,lo=self.lo,hi=self.hi,previous=head,
                    capture=dict(utc=utc(),device=info.get("device"),site_updates=step_count(self.rows)),
                    delta=self.rows,recent=self.samples,totals=totals,examples=saved,
                    science=stamp(self.hi,totals,saved,old["root"]))


class Writer:
    """Use one live Colab writer per run. This guard cannot lock a remote Drive."""
    def __init__(self, folder, spec, full=False):
        self.folder = Path(folder)
        self.spec, self.key = spec, uuid.uuid4().hex
        self.root = start_header(spec)
        self.folder.mkdir(parents=True, exist_ok=True)
        manifest = self.folder/"protocol.json"
        if not manifest.exists():
            need(not any(not p.name.startswith(".partial-") for p in self.folder.iterdir()),
                 "Missing protocol in nonempty folder. Check Drive sync.")
            write_json(manifest, spec)
        need(read_json(manifest)==spec, "Incompatible run folder. Select a different label.")
        self.archive = self.folder/"archive"
        self.archive.mkdir(exist_ok=True)
        self.head, self.state, self.index = load_archive(self.folder, spec, full)
        self.trace = None
        any_view, valid = False, False
        for name in ("Ada-live.json","Ada-return.json"):
            p = self.folder/name
            if not p.exists():
                continue
            any_view = True
            try:
                view = read_json(p)
            except (ValueError,UnicodeError):
                continue
            seq = view["checkpoint"]
            need(view["protocol"]==spec and type(seq) is int and 0 <= seq <= len(self.index) and
                 view["head"]==(self.root if seq==0 else self.index[seq-1][1]),
                 "A summary records another or newer prefix. Check Drive sync.")
            valid = True
        need(valid or not any_view or bool(self.index), "Unreadable summaries and no saved blocks")
        if self.state["hi"]:
            self.trace = describe_first(self.state["recent"]["example"], spec["seed"])
        self.guard = self.folder/"session.json"
        if self.guard.exists():
            guard = read_json(self.guard)
            need(guard["root"]==self.root and 0 <= guard["seq"] <= len(self.index) and
                 guard["head"]==(self.root if not guard["seq"] else self.index[guard["seq"]-1][1]),
                 "Session points to a missing checkpoint")
        self.claim()

    def claim(self):
        write_json(self.guard, dict(root=self.root, owner=self.key, seq=len(self.index), head=self.head))

    def ensure_writer(self):
        current = read_json(self.guard)
        need(current['owner']==self.key and current['head']==self.head,
             "Another session took over. Do not run two copies at once.")

    def publish(self, info):
        self.ensure_writer()
        live,full = views(self.spec,self.index,self.head,self.state,info,self.trace)
        write_json(self.folder/"Ada-return.json",full)
        write_json(self.folder/"Ada-live.json",live)
        return live

    def commit(self, chunk, info):
        self.ensure_writer()
        block = chunk.make(self.head,self.state,info)
        check_block(block, self.root, (self.head,self.state))
        trace = describe_first(block["recent"]["example"], self.spec["seed"])
        raw = dump(block)
        h = sha(raw)
        dest = self.archive/block_name(block,h)
        need(not dest.exists(), "Block already exists. Reopen to recover.")
        self.ensure_writer()
        replace_file(dest, gzip.compress(raw,compresslevel=4,mtime=0))
        need(gzip.decompress(dest.read_bytes())==raw, "Read-back failed")
        self.ensure_writer()
        self.head,self.state,self.trace = h,block,trace
        self.index.append((block['hi'],h,dest))
        self.claim()
        return self.publish(info)
