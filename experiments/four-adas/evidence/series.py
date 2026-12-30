"""Coverage and complete comparison counts in stable, reproducible order."""
import hashlib
import json
import gzip
from pathlib import Path
import numpy as np
from counts import *  # standalone
from reference import FourReplay, reference  # standalone

SCHEMA = "fable.ada.cycles.v1"
FIRST = 1024
STRIDE = 32768
GROUPS = [[n, d, f] for d in (2, 4, 8, 16)
          for n in (4, 8, 16, 32, 64) for f in (0, 1)]
# Beyond this formal bound integer sum checks could overflow. No hardware target.
LIMIT = (1 << 50)*len(GROUPS)
PAIR_FIELDS = ("neither", "copies_only", "departures_only", "both",
               "copies_merged_by_16", "departures_only_after_merger")
PAIR_NAMES = ("after_merger", "copies_only")
NAMES = WITNESS_NAMES + PAIR_NAMES
EXTRA = 2 * len(PAIR_FIELDS)
COLS = WIDTH + EXTRA


def need(condition, message):
    if not condition:
        raise ValueError(message)


def dump(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('ascii')


def sha(blob):
    return hashlib.sha256(blob).hexdigest()


def signature(code, seed):
    need(type(seed) is int and 0 <= seed < 2**32, "Seed must be a 32-bit unsigned integer")
    return dict(schema=SCHEMA, code=code, seed=seed, origin=FIRST, groups=GROUPS,
                block=STRIDE, generations=list(AGES), conditions=list(TREATMENTS))


def locate(pos):
    """A logical position, unlike a batch index, survives any hardware change."""
    rnd, offset = divmod(pos, STRIDE * len(GROUPS))
    index, inner = divmod(offset, STRIDE)
    return index, FIRST + rnd*STRIDE + inner, STRIDE-inner


def count_at(pos, i):
    runs, offset = divmod(pos, STRIDE*len(GROUPS))
    return runs*STRIDE + min(STRIDE, max(0, offset-i*STRIDE))


def duplicate(group):
    n, d, f = group
    return f == 0 and n > (1 << d)


def pair_stats(z, small):
    check_records(small)
    need(np.array_equal(z[:, :2], small[:, :2]), "An exact copy diverged without birth variation")
    data = []
    for mode in (2, 3):
        left = small[:, mode, 4]
        right = z[:, mode, 4]
        a = (left ^ (left >> 3)) & 1
        b = (right ^ (right >> 3)) & 1
        u = a + 2*b
        ended = (small[:, mode, 3] & 192) == 192
        need(not np.any(ended & (a == 1)), "Split after complete erasure")
        extra = ended & (b == 1)
        data.extend(np.bincount(u, minlength=4).tolist())
        data.extend([int(ended.sum()), int(extra.sum())])
    return data, (extra, u == 1)


def batch_stats(pos, z, small=None, wanted=NAMES):
    i, k, remaining = locate(pos)
    group = GROUPS[i]
    need(0 <= pos and pos+len(z) <= LIMIT and len(z) <= remaining,
         "Invalid or straddling batch")
    stats, saved = summary_of(z, group, k, pos, wanted)
    need(duplicate(group) == (small is not None), "Missing copy comparison")
    more = [0]*EXTRA
    if small is not None:
        more, matches = pair_stats(z, small)
        for label, mask in zip(PAIR_NAMES, matches):
            if label in wanted and mask.any():
                j = int(mask.argmax())
                saved[label] = dict(group=group, k=k+j, index=pos+j, condition=3,
                                    generation=64, words=z[j].tolist(), control=small[j].tolist())
    return str(i), stats.tolist()+more, saved


def check_rows(rows, lo, hi):
    need(type(lo) is int and type(hi) is int and 0 <= lo <= hi <= LIMIT,
         "Bad checkpoint range")
    required = {str(i): count_at(hi,i)-count_at(lo,i) for i in range(len(GROUPS))}
    need(set(rows) == {k for k,v in required.items() if v}, "Missing or extra groups")
    for key, row in rows.items():
        qty = required[key]
        need(type(row) is list and len(row)==COLS and
             all(type(x) is int and 0 <= x <= qty for x in row), "Bad counts")
        validate_counts(row[:WIDTH], qty)
        extra = row[WIDTH:]
        if duplicate(GROUPS[int(key)]):
            for j in (0, 6):
                a, b, c, d, e, f = extra[j:j+6]
                need(a+b+c+d == qty and f <= min(c,e) and e-f <= a, "Copy totals disagree")
                want = unpack(row[:WIDTH])[-1][2+j//6, -1, 0]
                need(c+d == want, "Split count disagrees with copy comparison")
        else:
            need(not any(extra), "Unplanned copy comparison")


def plus(a, b):
    """Never mutate an older published interval."""
    c = a.copy()
    for i, row in b.items():
        c[i] = row if i not in a else [x+y for x,y in zip(a[i], row, strict=True)]
    return c


def add_sample(old, incoming):
    return {**incoming, **old}


def check_samples(samples, lo, hi):
    need(set(samples) <= set(NAMES) and bool(samples)==(hi>lo), "Unexpected sample set")
    if hi > lo:
        need(samples["example"]["index"] == lo, "Missing first case")
    for label, s in samples.items():
        pos = s["index"]
        need(type(pos) is int and lo <= pos < hi, "Sample outside coverage")
        i, k, _ = locate(pos)
        need(s["group"] == GROUPS[i] and s['k'] == k, "Example key mismatch")
        z = np.asarray([s["words"]], dtype=np.uint32)
        if label in PAIR_NAMES:
            _, _, reproduced = batch_stats(pos, z, np.asarray([s["control"]], dtype=np.uint32))
        else:
            _, reproduced = summary_of(z, GROUPS[i], k, pos)
        need(reproduced.get(label)==s, "Example does not show its stated pattern")


def verify_sample(sample, seed, full=False):
    """Replay one complete comparison or all founders and four first generations."""
    k = sample["k"]
    n, d, f = sample["group"]
    sim = FourReplay(k, n, d, f, seed)
    obs = sample["words"]
    if full:
        need(reference(k,n,d,f,seed) == obs, "Full reference mismatch")
        if "control" in sample:
            need(reference(k,1<<d,d,0,seed) == sample['control'], "Copy reference mismatch")
    else:
        w = sim.founder_word()
        for m in range(4):
            need(obs[m][:2] == [w, sim.word(sim.lines(m,1))], "First-generation replay mismatch")
    return sim


def strings(seq):
    return ''.join(str(int(x)) for x in seq)


def describe_first(sample, seed):
    """A real trace for the first case of the interval, never chosen for its result."""
    sim = verify_sample(sample, seed)
    parents = sim.founders()
    children = sim.lines(3, 1)
    def life(L):
        return dict(start_p=strings(L.start.p), start_r=strings(L.start.r),
                    received=strings(L.inputs()), end_p=strings(L.end.p), end_r=strings(L.end.r),
                    end_s=list(L.end.s), last_four_s_at_recipient=[s.s[0] for s in L.states[-4:]],
                    act=L.act)
    return dict(group=sample['group'], k=sim.k, rule_key=sim.a, history_key=sim.b,
                P=strings(parents[0].marks), Q=strings(parents[1].marks),
                parent_states=[life(L) for L in parents], marks=strings(children[0].marks),
                treatment="both", generation=1, order=["PP","PQ","QP","QQ"],
                children=[life(L) for L in children])
