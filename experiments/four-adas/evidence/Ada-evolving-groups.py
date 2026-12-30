#@title When the copies agree  ·  4 to 64 Adas  ·  64 generations
# Select a GPU, run this one cell and approve your Drive mount.
# 0 hours keeps using your GPU until interrupted or disconnected. Use Stop to pause.
# Run this same cell again to resume. Only one writer per folder, please.
# Read-only sharing of the run folder or Ada-live.json is enough for a first look.
# Files go under MyDrive/Fable-Emergence/. No other project files are required.
# If CuPy is missing, this cell installs the matching package in the Colab runtime.
# One case runs both parent histories, four ways of inheriting the two settings,
# and four conditions for 64 generations. Every group gets the same opportunities.
# Nothing is rewarded. A changed first act can be gained, lost or return.
SESSION_HOURS = 0.0 #@param {type:"number"}
CHECKPOINT_SECONDS = 60 #@param {type:"number"}
RUN_LABEL = "copies" #@param {type:"string"}
SEED = 230237 #@param {type:"integer"}
VERIFY_ENTIRE_ARCHIVE = False #@param {type:"boolean"}
# Leave label and seed unchanged to continue this survey. A new label gives a new folder.
# Below are the reference, comparisons, storage and accelerator in this same cell.

# reference
"""Independent scalar reference and contact replays for the four-acts record."""
from collections import namedtuple as _four_tuple
from operator import index as _four_index


def _four_mix(z):
    z &= 0xffffffff
    z ^= z >> 16
    z = (z * 0x7feb352d) & 0xffffffff
    z ^= z >> 15
    z = (z * 0x846ca68b) & 0xffffffff
    return z ^ (z >> 16)


def _four_pack(bits):
    return sum(int(value) << bit for bit, value in enumerate(bits))


def _four_same(values):
    it = iter(values)
    first = next(it)
    return all(v == first for v in it)


def _four_counts(state):
    counts = [0, 0, 0, 0]
    for p, r in zip(state.p, state.r):
        counts[2*p + r] += 1
    return tuple(counts)


FourState = _four_tuple("FourState", "s p r")


class FourLife(_four_tuple("_FourLife", "start end act marks states incoming pulses d")):
    """For a traced life, states[t] and pulses[t] precede update t. Index 64 is final."""
    __slots__ = ()

    def inputs(self, i=0):
        if not self.incoming:
            raise ValueError("Site inputs require a traced life")
        return tuple(row[i] for row in self.incoming)

    def offer(self, left, right, i=0):
        return (left, right)[self.end.s[i] >> (self.d - 1)]


class FourReplay:
    """Scalar ring. Cached rule rows, marks and masks are pure functions of the case."""

    def __init__(self, k, n, d, family, seed=230237):
        self.k, self.n, self.d, self.family, self.seed = map(
            _four_index, (k, n, d, family, seed))
        if not 0 <= self.k < 2**64 or self.family not in (0, 1):
            raise ValueError("Expected an unsigned 64-bit case and family 0 or 1")
        if self.n not in (4, 8, 16, 32, 64) or self.d not in (2, 4, 8, 16):
            raise ValueError("Unsupported ring or store size")
        self.a = _four_mix((self.k & 0xffffffff) ^ self.seed)
        self.b = _four_mix((self.k >> 32) ^ self.a ^ 0x9e3779b9)
        self.q = 1 << self.d
        self._site = tuple((i & (self.q - 1)) if self.family == 0 else int(i == 0)
                           for i in range(self.n))
        self.blank = FourState((self.q - 1,) * self.n, (0,) * self.n, (0,) * self.n)
        self._rows = [None] * (4 * self.q)
        self._marks, self._masks, self._founders = {}, {}, {}

    def marks(self, g, parent="P"):
        if parent not in ("P", "Q"):
            raise ValueError("Founder history must be P or Q")
        key = (g, parent if g == 0 else None)
        if key not in self._marks:
            values = [1] + [_four_mix(self.b ^ (g * 0x85ebca6b) ^ (t * 0xc2b2ae35)) & 1
                            for t in range(1, 64)]
            if g == 0:
                values[16:18] = (1, 0) if parent == "P" else (0, 1)
            self._marks[key] = tuple(values)
        return self._marks[key]

    def birth(self, g, source, vary=False):
        """Reset ordinary stores and optionally apply the generation's common flips."""
        p, r = source.p, source.r
        if vary:
            if g not in self._masks:
                values = [_four_mix(self.b ^ 0xa511e9b3 ^ (g * 0x9e3779b9) ^ (i * 0x7f4a7c15))
                          for i in range(self.n)]
                self._masks[g] = (tuple(int((v & 63) == 0) for v in values),
                                  tuple(int(((v >> 6) & 63) == 0) for v in values))
            dp, dr = self._masks[g]
            p = tuple(x ^ y for x, y in zip(p, dp))
            r = tuple(x ^ y for x, y in zip(r, dr))
        return FourState(self.blank.s, p, r)

    def life(self, g, start=None, *, change=True, mode="ring", parent="P",
             trace=True, clamp=None, inputs=None, marks=None, offers=(0, 1)):
        """Use the supplied start as is, after any birth variation.

        clamp is a schedule such as another life.states. Only its p and r are
        imposed, immediately before each read. inputs maps site numbers to
        replacement sequences of 64 received pulses. No clamp follows update 63.
        """
        n, shift, mask = self.n, self.d - 1, self.q - 1
        if mode not in ("ring", "zero", "self"):
            raise ValueError("Expected ring, zero or self")
        s, p, r = self.blank if start is None else FourState(*map(tuple, start))
        if any(len(row) != n for row in (s, p, r)):
            raise ValueError("All state vectors must match the ring size")
        marks = self.marks(g, parent) if marks is None else tuple(marks)
        if len(marks) != 64 or any(x not in (0, 1) for x in marks):
            raise ValueError("Expected 64 binary marks")
        if clamp is not None and len(clamp) < 64:
            raise ValueError("A schedule must cover all 64 contacts")
        if inputs:
            for i, seq in inputs.items():
                if not 0 <= i < n or len(seq) != 64 or any(m not in (0, 1) for m in seq):
                    raise ValueError("Expected 64 binary inputs for each specified site")

        rows, site = self._rows, self._site
        states, incoming, pulses = [], [], []
        for t, x in enumerate(marks):
            if clamp is not None:
                p, r = tuple(clamp[t].p), tuple(clamp[t].r)
            if t == 0:
                initial = FourState(s, p, r)
            out = tuple(value >> shift for value in s)
            if mode == "ring":
                received = [out[(i - 1 - p[i]) % n] for i in range(n)]
            elif mode == "self":
                received = list(out)
            else:
                received = [0] * n
            if inputs:
                for i, seq in inputs.items():
                    received[i] = seq[t]
            if trace:
                states.append(FourState(s, p, r))
                pulses.append(out)
                incoming.append(tuple(received))

            new_s = [0] * n
            if change:
                new_p, new_r = list(p), list(r)
            for i, m in enumerate(received):
                index = 4 * s[i] + 2 * x + m
                row = rows[index]
                if row is None:
                    h = _four_mix(self.a ^ (index * 0x27d4eb2d))
                    row = (h & mask, int(((h >> 16) & 7) == 0), int(((h >> 19) & 7) == 0))
                    rows[index] = row
                value, dp, dr = row
                if s[i] == mask and x == m == 1:
                    value ^= site[i]
                new_s[i] = value ^ (r[i] & m)
                if change:
                    new_p[i] ^= dp
                    new_r[i] ^= dr
            s = tuple(new_s)
            if change:
                p, r = tuple(new_p), tuple(new_r)

        final = FourState(s, p, r)
        if trace:
            states.append(final)
            pulses.append(tuple(value >> shift for value in s))
        return FourLife(initial, final, offers[s[0] >> shift], marks, tuple(states),
                        tuple(incoming), tuple(pulses), self.d)

    def founders(self, mode="ring", change=True, trace=True):
        key = (mode, change, trace)
        if key not in self._founders:
            self._founders[key] = tuple(self.life(0, mode=mode, change=change, parent=h,
                                                  trace=trace) for h in ("P", "Q"))
        return self._founders[key]

    def cross(self, parents):
        """PP, PQ, QP, QQ before variation. The first letter supplies connections."""
        return tuple(FourState(self.blank.s, a.end.p, b.end.r)
                     for a in parents for b in parents)

    def path(self, condition, age=64, *, parents=None, reset=False, trace_ages=()):
        """Yield all generations through age. reset erases both maps at every birth."""
        if condition not in range(4) or age < 1:
            raise ValueError("Expected condition 0..3 and positive age")
        if parents is None:
            parents = self.founders()
        sources = self.cross(parents)
        for g in range(1, age + 1):
            lives = tuple(self.life(g, self.birth(g, self.blank if reset else source,
                                                  vary=bool(condition & 2)),
                                    change=bool(condition & 1), trace=g in trace_ages)
                          for source in sources)
            yield lives
            sources = tuple(life.end for life in lives)

    def lines(self, condition, age, *, parents=None, reset=False, trace=True):
        """Replay every generation, returning only the four lives at age."""
        for lives in self.path(condition, age, parents=parents, reset=reset,
                               trace_ages=(age,) if trace else ()):
            pass
        return lives

    def founder_word(self):
        u, v = self.founders("zero")
        f, h = self.founders(change=False)
        a, b = self.founders()
        p, q = a.end, b.end
        return _four_pack([
            u.act, v.act, f.act, h.act, a.act, b.act,
            u.end.s == v.end.s, p.p != q.p, p.r != q.r,
            p.p[0] != q.p[0], p.r[0] != q.r[0],
            sum(p.p) == sum(q.p), sum(p.r) == sum(q.r),
            p.s == q.s, _four_counts(p) == _four_counts(q), f.end.s == h.end.s,
            _four_same(_four_counts(x) for x in self.cross((a, b))),
            u.end.p == v.end.p and u.end.r == v.end.r,
        ])

    @staticmethod
    def word(lines):
        """Encode one generation from four traced lives."""
        if len(lines) != 4 or any(not life.pulses for life in lines):
            raise ValueError("A generation word requires four traced lives")
        return _four_pack([
            *(life.act for life in lines),
            _four_same(life.pulses for life in lines),
            _four_same(life.end.s for life in lines),
            _four_same(life.end.p for life in lines),
            _four_same(life.end.r for life in lines),
            _four_same((life.start.p[0], life.start.r[0]) for life in lines),
            not _four_same(life.inputs() for life in lines),
        ])


def reference(k, n, d, family, seed=230237):
    """Four rows in condition order. Columns are founders and ages 1, 4, 16, 64."""
    sim = FourReplay(k, n, d, family, seed)
    initial = sim.founder_word()
    ages = (1, 4, 16, 64)
    result = []
    for condition in range(4):
        row = [initial]
        for g, lives in enumerate(sim.path(condition, trace_ages=ages), 1):
            if g in ages:
                row.append(sim.word(lives))
        result.append(row)
    return result


# counts
"""Interpret the complete four-line records outside the simulated recipients."""
import numpy as np

AGES = (1, 4, 16, 64)
TREATMENTS = ("held", "life", "birth", "both")
PARENT_FIELDS = ("isolated_s_equal", "isolated_all_equal", "maps_differ", "local_equal",
                 "matched_totals", "matched_inventory", "connected_full_s_equal")
OBS_FIELDS = ("split", "reversal", "same_local", "split_same_local",
              "reversal_same_local", "reversal_equal_founder_totals", "reversal_equal_inventory_at_cross",
              "quiet", "quiet_then_split", "quiet_then_new_output", "quiet_different_input",
              "silent_and_maps_differ", "reversal_same_local_at_cross_and_birth_equal_founder_totals",
              "split_complete_isolation_and_local", "same_local_different_input",
              "split_after_first_reads_agreed", "return_after_missing_at_4")
WITNESS_NAMES = ("example", "fixed_gain", "fixed_loss", "changing_gain", "changing_loss",
                 "descendant_without_local", "reversal", "reversal_without_local",
                 "equal_founder_totals", "equal_inventory_at_cross", "quiet_split", "quiet_deliveries",
                 "joint_only", "return")
# State counts use actual private acts, not a count of different world rows.


def check_records(z):
    if z.ndim != 3 or z.shape[1:] != (4, 5) or not len(z) or z.dtype != np.uint32:
        raise ValueError("Expected a positive number of four-condition uint32 records")
    par = z[:, 0, 0]
    w = z[:, :, 1:]
    if np.any(z[:, :, 0] != par[:, None]) or par.max() >= 2**18 or w.max() >= 1024:
        raise ValueError("Malformed founder or birth record")
    def impossible(x, warning):
        if np.any(x):
            raise ArithmeticError(warning)
    def test(a, bit):
        return (a & (1 << bit)) != 0
    def differs(bits):
        return ((par >> bits) ^ (par >> (bits+1))) & 1 != 0
    for flag, act in ((6, 0), (15, 2), (13, 4)):
        impossible(test(par, flag) & differs(act), "Equal state but unequal acts")
    impossible(test(par, 16) & ~test(par, 14), "Inventory discrepancy")
    impossible(test(par, 14) & ~(test(par, 11) & test(par, 12)), "Counts discrepancy")
    for diff, site, count in ((7, 9, 11), (8, 10, 12)):
        impossible(~test(par, diff) & (test(par, site) | ~test(par, count)),
                   "Identical maps with unequal local setting or total")
    acts = w & 15
    differing = (acts != 0) & (acts != 15)
    impossible((~test(par, 7))[:, None, None] & ((acts & 3) != acts >> 2),
               "Identical p must preserve PP=QP and PQ=QQ")
    impossible((~test(par, 8))[:, None, None] & ((acts & 5) != ((acts >> 1) & 5)),
               "Identical r must preserve PP=PQ and QP=QQ")
    impossible((test(w, 4) | test(w, 5) | (test(w, 8) & ~test(w, 9))) & differing,
               "Inconsistent agreement at cut or impossible input")
    local = ((par & 1536) == 0)
    impossible(test(w[:, :, 0], 8) != local[:, None], "Local birth mismatch")
    for bit, parent in ((6, 7), (7, 8)):
        impossible(test(w[:, ::2, :], bit) == test(par, parent)[:, None, None],
                   "Matched masks do not change map differences")
    impossible(test(w[:, ::2], 8) != local[:, None, None], "Birth mask mismatch")
    together = (w & 192) == 192
    inherited = ((par & 384) == 0)[:, None, None]
    prior = np.concatenate((np.broadcast_to(inherited, w[:, :, :1].shape), together[:, :, :-1]), axis=2)
    impossible(prior & ((w & 1008) != 496), "Equal inheritance failed to remain equal")


def classifications(z):
    """All predicates below are examiner-side contrasts on a single case."""
    p = z[:, 0, 0]
    w = z[:, :, 1:]
    a = w & 15
    iso, fixed, changing = [(((p >> j) ^ (p >> (j+1))) & 1).astype(bool) for j in (0, 2, 4)]
    iso_all = (p & 131136) == 131136
    maps = (p & 384) == 384
    local = (p & 1536) == 0
    counts = (p & 6144) == 6144
    joint = (p & 65536) != 0
    parents = [(p & 64) != 0, iso_all, maps, local, counts, joint, (p & 8192) != 0]
    split = ((a ^ (a >> 3)) & 1) != 0
    rev = (a == 6) | (a == 9)
    here = (w & 256) != 0
    arrival = (w & 512) != 0
    quiet = (w & 16) != 0
    varying = (a != 0) & (a != 15)
    starts_quiet = quiet[:, :, :1]
    no_local = here & local[:, None, None]
    returned = split & split[:, :, :1] & ~split[:, :, 1:2]
    returned[:, :, :2] = False
    observables = [split, rev, here, split & here, rev & here, rev & counts[:, None, None],
                   rev & joint[:, None, None], quiet, starts_quiet & split,
                   starts_quiet & varying, quiet & arrival, quiet & ((w & 192) != 192),
                   rev & no_local & counts[:, None, None], split & no_local & iso_all[:, None, None],
                   here & arrival, split & ~split[:, :, :1], returned]
    both_only = split[:, 3, :] & ~split[:, :3, :].any(axis=1)
    examples = [np.ones(len(p), dtype=bool), fixed & ~iso, iso & ~fixed,
                changing & ~fixed, fixed & ~changing,
                split & no_local & iso_all[:, None, None] & ~changing[:, None, None],
                rev, rev & no_local, rev & no_local & counts[:, None, None],
                rev & joint[:, None, None], starts_quiet & split, quiet & arrival,
                both_only, returned]
    return (iso*1 + fixed*2 + changing*4), parents, a, observables, examples


def summary_of(z, group, k, position, wanted=WITNESS_NAMES):
    """Summarise complete cases only. Patterns are retained even when no witness is saved."""
    check_records(z)
    bins, parents, a, obs, masks = classifications(z)
    h = np.bincount(bins, minlength=8)
    offsets = np.arange(16, dtype=np.int32).reshape(1, 4, 4)*16
    patterns = np.bincount((a+offsets).ravel(), minlength=256)
    # Paired effects. Each of the 16 bins gives which conditions split PP from QQ.
    split = obs[0]
    mi = np.sum(split * np.array([1, 2, 4, 8], dtype=np.int32)[None, :, None], axis=1)
    combinations = np.bincount((mi+np.arange(4)[None, :]*16).ravel(), minlength=64)
    assert len(parents) == len(PARENT_FIELDS) and len(obs) == len(OBS_FIELDS)
    assert len(masks) == len(WITNESS_NAMES)
    dynamic = np.array([f.sum(axis=0) for f in obs]).transpose(1, 2, 0)
    stats = np.concatenate(([len(z)], h, [int(f.sum()) for f in parents],
                            patterns, combinations, dynamic.ravel())).astype(np.int64)
    found = {}
    for name, mask in zip(WITNESS_NAMES, masks):
        if name not in wanted or not mask.any():
            continue
        ix = np.unravel_index(mask.argmax(), mask.shape)
        j = int(ix[0])
        mode = None if len(ix)==1 else 3 if len(ix)==2 else int(ix[1])
        age = None if len(ix)==1 else AGES[ix[-1]]
        found[name] = dict(index=int(position+j), group=group, k=int(k+j),
                           condition=mode, generation=age, words=z[j].tolist())
    return stats, found


PREFIX = 9+len(PARENT_FIELDS)
WIDTH = PREFIX+256+64+16*len(OBS_FIELDS)


def unpack(counts):
    a = np.asarray(counts, dtype=np.int64)
    if a.shape != (WIDTH,):
        raise ValueError("Wrong statistics width")
    return (a[1:9], a[9:PREFIX], a[PREFIX:PREFIX+256].reshape(4, 4, 16),
            a[PREFIX+256:PREFIX+320].reshape(4, 16),
            a[PREFIX+320:].reshape(4, 4, len(OBS_FIELDS)))


def validate_counts(counts, size):
    h, meta, patterns, combos, extra = unpack(counts)
    if (counts[0] != size or h.sum() != size or not (patterns.sum(axis=2)==size).all()
            or not (combos.sum(axis=1)==size).all()
            or any(i < 0 or i > size for i in counts)):
        raise ValueError("Count or coverage inconsistency")
    bits = np.arange(16)
    if (not np.array_equal(extra[:, :, 1], patterns[:, :, 6]+patterns[:, :, 9]) or
            not np.array_equal(extra[:, :, 0],
                               patterns[:, :, ((bits ^ (bits >> 3)) & 1) != 0].sum(axis=2)) or
            not np.array_equal(extra[:, :, 0],
                               np.array([combos[:, bits & (1<<m) != 0].sum(axis=1)
                                         for m in range(4)]))):
        raise ValueError("Outcome totals disagree")
    if (extra[:, :, 1] > meta[2]).any():
        raise ValueError("Reversal without two distinct components")


def highlights(counts):
    h, meta, pats, combos, x = unpack(counts)
    # The "both" fields concern the treatment with life changes and birth variation.
    return [int(i) for i in (counts[0], h[[2, 6]].sum(), h[[1, 5]].sum(),
            h[[4, 5]].sum(), h[[2, 3]].sum(), meta[2], meta[5], x[3, 0, 0],
            x[3, 3, 0], x[3, 3, 1], x[3, 3, 4], x[3, 3, 8], combos[3, 8],
            x[3, 3, 16])]


HIGHLIGHTS = ("cases", "fixed_gains_over_isolation", "fixed_losses_to_isolation",
              "changing_gains_over_fixed", "changing_losses_to_fixed", "both_maps_differ",
              "all_inventories_equal_before_first_variation", "both_split_g1", "both_split_g64",
              "both_reversal_g64", "both_reversal_same_local_at_g64",
              "both_split_g64_after_quiet_g1", "only_both_split_g64",
              "both_split_g1_miss_g4_split_g64")


# series
"""Coverage and complete comparison counts in stable, reproducible order."""
import hashlib
import json
import gzip
from pathlib import Path
import numpy as np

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


# ledger
"""One writer. Content-labelled checkpoints. Readers never need the running process."""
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


# gpu
"""GPU preflight and two-buffer collection. No simulation ever falls back silently."""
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


# runner
"""Run the survey. An interrupted batch never advances the durable position."""
from time import perf_counter


def duration_limit(hours, interval):
    need(type(hours) in (int,float) and math.isfinite(hours) and 0 <= hours <= 100000,
         "Use nonnegative session hours. Zero runs until interruption.")
    need(type(interval) in (int,float) and math.isfinite(interval) and 10 <= interval <= 3600,
         "Choose a checkpoint target between 10 and 3600 seconds")


def collect_run(writer, device, hours, interval, *, end=LIMIT, clock=perf_counter, print_fn=print):
    duration_limit(hours, interval)
    device.seed = writer.spec["seed"]
    initial_count = writer.state["hi"]
    need(initial_count <= end <= LIMIT, "End precedes recovery point")
    start = clock()
    deadline = start + hours*3600 if hours else float("inf")
    position = initial_count
    next_save = start+min(interval,10)
    kernel_seconds = 0.0
    prior_write = 0.0
    batch = Interval(position)
    active = False
    def stats(status):
        elapsed = max(1.e-6,clock()-start)
        qty = batch.hi - initial_count
        return dict(mode=status, device=device.info, session_start=initial_count,
                    hours=hours, checkpoint_target_s=interval,
                    elapsed_before_current_write_s=round(elapsed,3),
                    previous_write_s=round(prior_write,3), cases_this_session=qty,
                    cases_per_s=round(qty/elapsed,3),
                    timed_kernel_s=round(kernel_seconds,4),
                    kernel_elapsed_fraction=round(kernel_seconds/elapsed,4))

    def save(status):
        nonlocal batch, prior_write, next_save, active
        active = True
        t = clock()
        if batch.lo < batch.hi:
            state = writer.commit(batch,stats(status))
        else:
            state = writer.publish(stats(status))
        prior_write = clock()-t
        a = state["cumulative"]
        both = a["both_split_g64"]
        print_fn(f"{state['published_utc']}  saved #{state['checkpoint']:,}   {state['end']:,} comparisons   "
                 f"{both:,} original lines split at 64 with both changes   "
                 f"{state['status']['cases_per_s']:,.1f} cases/s   save {prior_write:.2f}s   "
                 f"kernel time {100*state['status']['kernel_elapsed_fraction']:.1f}%   {status}",
                 flush=True)
        batch = Interval(batch.hi)
        next_save = max(t+interval, clock()+.1)
        active = False

    def consume(job):
        nonlocal kernel_seconds
        offset, collect = job
        data, control, elapsed = collect()
        batch.add(offset,data,control)
        kernel_seconds += elapsed

    pending = None
    try:
        writer.publish(stats("running"))
        slot = 0
        while position < end and clock() < deadline:
            # Queue the next device work while the CPU checks the preceding buffer.
            qty,finish = device.submit(position,slot,end-position)
            need(0 < qty <= end-position, "Failed to advance")
            if pending is not None:
                consume(pending)
            pending = (position,finish)
            slot ^= 1
            position += qty
            if (writer.state["seq"]==0 or clock()>=next_save) and position<end:
                consume(pending)
                pending = None
                save("running")
        if pending is not None:
            consume(pending)
        device.sync()
        save("complete" if position==end else "session limit")
    except KeyboardInterrupt:
        # A ready archive block has priority over a stale view. Rerun to inspect it.
        if active:
            print_fn("Interrupted while saving. Rerun the same cell to recover.",flush=True)
            return
        device.sync()
        if batch.hi > batch.lo:
            # A signal may have interrupted a statistics merge. Check it before committing.
            check_rows(batch.rows,batch.lo,batch.hi)
            check_samples(batch.samples,batch.lo,batch.hi)
        save("stopped")
        print_fn("Stopped. Work beyond that verified boundary will be repeated.",flush=True)


def run_colab(source, fixtures, code_id, seed, label, hours, interval, full_recovery):
    duration_limit(hours, interval)
    need(type(label) is str and re.fullmatch(r"[A-Za-z0-9_-]{1,40}", label),
         "Use letters, digits, underscores or hyphens in the run label.")
    spec = signature(code_id, seed)
    print("Runs until interrupted or disconnected." if not hours else f"Session target {hours:g} hours.",
          "The survey uses your selected Colab GPU. Run only one writer per folder.",flush=True)
    cp = load_cupy()
    device = Device(cp, source)
    from google.colab import drive
    drive.mount("/content/drive")
    folder = Path("/content/drive/MyDrive/Fable-Emergence") / f"{label}-{seed}-{code_id[:10]}"
    writer = Writer(folder, spec, full=full_recovery)
    print(f"Share the run folder read-only or send {folder}/Ada-live.json",flush=True)
    print("Verified through",writer.state['hi'],"comparisons in",writer.state['seq'],
          "checkpoints. Next group and key",locate(writer.state['hi'])[:2],flush=True)
    print("Drive and device calls can extend the target interval.",flush=True)
    writer.publish(dict(mode="checking", device=device.info))
    try:
        device.preflight(fixtures,seed)
        device.tune(seed)
    except Exception:
        writer.publish(dict(mode="preflight failed", device=device.info))
        raise
    collect_run(writer,device,hours,interval)


CUDA_SOURCE = r'''
// One ring per (case, condition), W = min(N,32) consecutive threads.
// Launch ceil(count * 4 * W / blockDim.x) blocks of a multiple of 32.
// Four low bits at a site mean fixed P,Q and changing P,Q in the founders,
// then PP,PQ,QP,QQ. All arithmetic in the dynamics is unsigned 32-bit.
typedef unsigned U;
typedef unsigned long long Wide;
#define DEVICE __device__ __forceinline__

DEVICE U mix(U z) {
    z ^= z >> 16;
    z *= 0x7feb352du;
    z ^= z >> 15;
    z *= 0x846ca68bu;
    return z ^ (z >> 16);
}

struct Ring {
    U active, members, prev, prev2, offers;

    // Only at a private cut. Bit zero supplies the left offer, bit one the right.
    template<int L>
    DEVICE U take(U selectors) const {
        U result = 0;
        #pragma unroll
        for (int j = 0; j < L; ++j)
            result |= ((offers >> ((selectors >> j) & 1u)) & 1u) << j;
        return result;
    }

    // All still-live lanes perform each collective. Only this ring contributes
    // to its results, even in a partially used final warp.
    DEVICE U where(bool pred) const {
        return __ballot_sync(active, pred) & members;
    }
};

struct Site {
    U s[4], p, r;

    DEVICE void reset(U mask) {
        s[0] = s[1] = s[2] = s[3] = mask;
    }
    DEVICE U pulses(U top) const {
        return (s[0] >> top) | ((s[1] >> top) << 1) |
              ((s[2] >> top) << 2) | ((s[3] >> top) << 3);
    }
    DEVICE void cross() {
        p = ((p & 4u) ? 3u : 0u) | ((p & 8u) ? 12u : 0u);
        r = ((r & 4u) ? 5u : 0u) | ((r & 8u) ? 10u : 0u);
    }
    DEVICE void advance(U a, U mask, U label, U x, U m, U changing) {
        U dp = 0, dr = 0;
        #pragma unroll
        for (int j = 0; j < 4; ++j) {
            U incoming = (m >> j) & 1u;
            U row = 4u * s[j] + 2u * ((x >> j) & 1u) + incoming;
            U h = mix(a ^ (row * 0x27d4eb2du));
            U exceptional = (row == 4u * mask + 3u) ? label : 0u;
            s[j] = (h ^ exceptional ^ ((r >> j) & incoming)) & mask;
            dp |= U((h & 0x00070000u) == 0) << j;
            dr |= U((h & 0x00380000u) == 0) << j;
        }
        p ^= dp & changing;
        r ^= dr & changing;
    }
};

// With m=0 the site label and rule bit never affect ordinary storage.
// Thus each history needs one isolated representative, including both settings.
struct Isolated {
    U s, p, r;
    DEVICE void advance(U a, U mask, U x) {
        U h = mix(a ^ ((4u * s + 2u * x) * 0x27d4eb2du));
        s = h & mask;
        p ^= (h & 0x00070000u) == 0;
        r ^= (h & 0x00380000u) == 0;
    }
};

// K=1 has one site per thread. K=2 has sites 2i and 2i+1 in thread i.
template<int K>
DEVICE U pack(const Site (&site)[K], U top) {
    U bits = 0;
    #pragma unroll
    for (int l = 0; l < K; ++l) bits |= site[l].pulses(top) << (4*l);
    return bits;
}

template<int K>
DEVICE U contact(Site (&site)[K], const U (&label)[K], const Ring &ring,
                 U a, U mask, U x, U old, U changing) {
    U previous = __shfl_sync(ring.active, old, ring.prev);
    // For adjacent pairs, the second predecessor is the same position
    // in the previous pair. The closer predecessor straddles two pairs.
    U farBits = (K == 2) ? previous : __shfl_sync(ring.active, old, ring.prev2);
    U nearBits = (K == 2) ? ((previous >> 4) | (old << 4)) : previous;
    U received = 0;
    #pragma unroll
    for (int l = 0; l < K; ++l) {
        U nearPulse = nearBits >> (4*l), farPulse = farBits >> (4*l);
        U m = (nearPulse ^ ((nearPulse ^ farPulse) & site[l].p)) & 15u;
        if (l == 0) received = m;
        site[l].advance(a, mask, label[l], x, m, changing);
    }
    return received;  // site zero in the reporting lane
}

// Adjacent line differences within each nibble, never across sites.
DEVICE U differences(U bits) {
    return (bits ^ (bits >> 1)) & 0x77u;
}

template<int K>
DEVICE U foundingRecord(const Site (&site)[K], const Ring &ring, U top,
                        const Isolated &ip, const Isolated &iq) {
    Wide pp = 0, pq = 0, rp = 0, rq = 0;
    bool fixedEqual = true, changingEqual = true;
    #pragma unroll
    for (int l = 0; l < K; ++l) {
        // Each site's bit position is the same in all four sets. Their
        // order is irrelevant to equality, intersections and counts.
        pp |= Wide(ring.where(site[l].p & 4u)) << (32*l);
        pq |= Wide(ring.where(site[l].p & 8u)) << (32*l);
        rp |= Wide(ring.where(site[l].r & 4u)) << (32*l);
        rq |= Wide(ring.where(site[l].r & 8u)) << (32*l);
        fixedEqual &= site[l].s[0] == site[l].s[1];
        changingEqual &= site[l].s[2] == site[l].s[3];
    }
    bool allFixed = !ring.where(!fixedEqual);
    bool allChanging = !ring.where(!changingEqual);
    bool sameP = __popcll(pp) == __popcll(pq);
    bool sameR = __popcll(rp) == __popcll(rq);
    // The two marginals and count of (1,1) determine the whole 2x2 table.
    int both = __popcll(pp & rp);
    bool joint = sameP && sameR && both == __popcll(pq & rq);
    bool allJoint = joint && both == __popcll(pp & rq) && both == __popcll(pq & rp);
    return ring.take<6>((ip.s >> top) | ((iq.s >> top) << 1) | (site[0].pulses(top) << 2))
        | (U(ip.s == iq.s) << 6) | (U(pp != pq) << 7) | (U(rp != rq) << 8)
        | ((((site[0].p >> 2) ^ (site[0].p >> 3)) & 1u) << 9)
        | ((((site[0].r >> 2) ^ (site[0].r >> 3)) & 1u) << 10)
        | (U(sameP) << 11) | (U(sameR) << 12) | (U(allChanging) << 13)
        | (U(joint) << 14) | (U(allFixed) << 15) | (U(allJoint) << 16)
        | (U(ip.p == iq.p && ip.r == iq.r) << 17);
}

template<int K>
DEVICE U descendantRecord(const Site (&site)[K], const Ring &ring, U top,
                          U emittedDiff, U receivedDiff, bool sameStart) {
    U finalPulses = pack(site, top);
    emittedDiff |= differences(finalPulses);
    bool sameState = true, sameP = true, sameR = true;
    #pragma unroll
    for (int l = 0; l < K; ++l) {
        const Site &v = site[l];
        sameState &= (v.s[0] == v.s[1] && v.s[0] == v.s[2] && v.s[0] == v.s[3]);
        sameP &= !differences(v.p);
        sameR &= !differences(v.r);
    }
    U silent = !ring.where(emittedDiff != 0);
    U allS = !ring.where(!sameState);
    U allP = !ring.where(!sameP);
    U allR = !ring.where(!sameR);
    return ring.take<4>(finalPulses) | (silent << 4) | (allS << 5) | (allP << 6)
        | (allR << 7) | (U(sameStart) << 8) | (U(receivedDiff != 0) << 9);
}

template<int K>
DEVICE void simulate(const Ring &ring, U lane, Wide key, U seed, U d,
                     U family, U mode, U *row) {
    U a = mix(U(key) ^ seed);
    U b = mix(U(key >> 32) ^ a ^ 0x9e3779b9u);
    U mask = (1u << d) - 1u, top = d - 1u;
    Site site[K];
    U label[K];
    #pragma unroll
    for (int l = 0; l < K; ++l) {
        U i = K * lane + l;
        label[l] = (family ? U(i == 0) : i) & mask;
        site[l].p = site[l].r = 0;
        site[l].reset(mask);
    }
    Isolated ip = {mask, 0, 0}, iq = {mask, 0, 0};
    #pragma unroll 1
    for (U t = 0; t < 64; ++t) {
        U x = (t == 0 || (mix(b ^ (t * 0xc2b2ae35u)) & 1u)) ? 15u : 0u;
        if (t == 16) x = 5u;
        if (t == 17) x = 10u;
        ip.advance(a, mask, x & 1u);
        iq.advance(a, mask, (x >> 1) & 1u);
        contact(site, label, ring, a, mask, x, pack(site, top), 12u);
    }
    U word = foundingRecord(site, ring, top, ip, iq);
    if (lane == 0) row[0] = word;
    #pragma unroll
    for (int l = 0; l < K; ++l) site[l].cross();

    U changing = (mode & 1u) ? 15u : 0u;
    U inspect = 1, index = 1;
    #pragma unroll 1
    for (U g = 1; g <= 64; ++g) {
        #pragma unroll
        for (int l = 0; l < K; ++l) {
            U i = K * lane + l;
            site[l].reset(mask);
            if (mode & 2u) {
                U v = mix(b ^ 0xa511e9b3u ^ (g * 0x9e3779b9u) ^ (i * 0x7f4a7c15u));
                if ((v & 63u) == 0) site[l].p ^= 15u;
                if ((v & 4032u) == 0) site[l].r ^= 15u;
            }
        }
        bool sameStart = !(differences(site[0].p) | differences(site[0].r));
        U emittedDiff = 0, receivedDiff = 0;
        U history = b ^ (g * 0x85ebca6bu);
        #pragma unroll 1
        for (U t = 0; t < 64; ++t) {
            U x = (t == 0 || (mix(history ^ (t * 0xc2b2ae35u)) & 1u)) ? 15u : 0u;
            U old = pack(site, top);
            U received = contact(site, label, ring, a, mask, x, old, changing);
            emittedDiff |= differences(old);
            receivedDiff |= differences(received);
        }
        if (g == inspect) {
            word = descendantRecord(site, ring, top, emittedDiff, receivedDiff, sameStart);
            if (lane == 0) row[index] = word;
            ++index;
            inspect *= 4u;
        }
    }
}

extern "C" __global__ void survey(unsigned long long first, unsigned count,
                                   unsigned seed, unsigned n, unsigned d,
                                   unsigned family, unsigned offers, unsigned *out) {
    U width = n < 32u ? n : 32u;
    Wide tid = Wide(blockIdx.x) * blockDim.x + threadIdx.x;
    Wide slot = tid / width;
    bool valid = slot < Wide(count) * 4u;
    U active = __ballot_sync(0xffffffffu, valid);
    if (!valid) return;  // always a whole number of rings
    U lane = threadIdx.x & (width - 1u);
    U base = threadIdx.x & (32u - width);
    Ring ring = {active, (0xffffffffu >> (32u - width)) << base,
                 base | ((lane - 1u) & (width - 1u)),
                 base | ((lane - 2u) & (width - 1u)), offers};
    Wide key = first + (slot >> 2);
    U mode = U(slot) & 3u;
    U *row = out + slot * 5u;
    if (n == 64u) simulate<2>(ring, lane, key, seed, d, family, mode, row);
    else simulate<1>(ring, lane, key, seed, d, family, mode, row);
}
#undef DEVICE
'''


REFERENCE_ROWS = [[512,[4,2,0],230237,[[96335,496,496,496,496],[96335,496,496,496,496],[96335,496,496,496,496],[96335,496,496,496,511]]],[523,[4,2,1],230237,[[174451,832,847,832,837],[174451,847,847,496,511],[174451,832,847,832,837],[174451,847,847,496,496]]],[534,[8,2,0],230237,[[132548,517,513,518,513],[132548,513,523,521,511],[132548,517,512,518,512],[132548,513,517,527,776]]],[545,[8,2,1],230237,[[1999,512,514,514,521],[1999,523,512,513,191],[1999,512,513,525,526],[1999,523,517,512,527]]],[556,[16,2,0],230237,[[165359,512,517,517,512],[165359,527,897,928,496],[165359,512,517,517,518],[165359,527,897,517,516]]],[567,[16,2,1],230237,[[133060,512,514,517,520],[133060,512,513,521,513],[133060,512,518,515,512],[133060,512,524,524,512]]],[578,[32,2,0],230237,[[252131,911,899,908,908],[252131,768,511,511,511],[252131,899,911,899,896],[252131,783,515,524,783]]],[589,[32,2,1],230237,[[132063,512,521,527,514],[132063,522,527,527,512],[132063,512,521,527,526],[132063,522,527,519,527]]],[600,[64,2,0],230237,[[169980,517,512,527,517],[169980,525,514,709,496],[169980,519,513,523,523],[169980,522,520,515,526]]],[611,[64,2,1],230237,[[132588,520,526,524,514],[132588,512,517,521,514],[132588,512,513,515,513],[132588,512,519,516,520]]],[622,[4,4,0],230237,[[133119,514,516,513,518],[133119,513,526,520,511],[133119,514,516,526,522],[133119,513,526,518,655]]],[633,[4,4,1],230237,[[980,527,515,524,519],[980,521,516,526,518],[980,527,515,520,513],[980,521,516,516,519]]],[644,[8,4,0],230237,[[3035,523,514,527,513],[3035,520,521,524,527],[3035,523,512,525,515],[3035,520,527,518,527]]],[655,[8,4,1],230237,[[134644,514,515,523,525],[134644,525,512,522,524],[134644,514,522,527,512],[134644,525,525,524,512]]],[666,[16,4,0],230237,[[132032,526,523,517,516],[132032,515,524,516,526],[132032,526,527,524,513],[132032,515,514,514,774]]],[677,[16,4,1],230237,[[4587,776,777,773,783],[4587,774,526,526,519],[4587,776,769,779,781],[4587,781,526,520,512]]],[688,[32,4,0],230237,[[2019,514,517,512,520],[2019,515,517,518,773],[2019,514,517,517,513],[2019,515,513,512,512]]],[699,[32,4,1],230237,[[120959,511,511,511,511],[120959,511,511,511,511],[120959,511,511,511,511],[120959,511,511,511,511]]],[710,[64,4,0],230237,[[1008,518,512,515,516],[1008,522,525,517,521],[1008,524,527,521,525],[1008,525,523,519,527]]],[721,[64,4,1],230237,[[131568,271,256,271,271],[131568,256,512,526,525],[131568,271,271,783,783],[131568,783,514,519,526]]],[732,[4,8,0],230237,[[5035,526,512,513,515],[5035,514,516,776,511],[5035,526,520,518,516],[5035,514,516,514,518]]],[743,[4,8,1],230237,[[131475,781,772,780,782],[131475,782,513,527,527],[131475,781,781,769,776],[131475,782,517,522,519]]],[754,[8,8,0],230237,[[136097,512,516,521,513],[136097,525,520,512,514],[136097,512,516,521,513],[136097,525,520,512,512]]],[765,[8,8,1],230237,[[3987,516,522,527,523],[3987,522,520,522,515],[3987,527,525,527,525],[3987,522,523,526,527]]],[776,[16,8,0],230237,[[920,514,514,525,518],[920,517,519,512,527],[920,514,522,515,523],[920,517,526,514,519]]],[787,[16,8,1],230237,[[1974,515,516,525,514],[1974,518,518,519,518],[1974,515,516,523,524],[1974,518,527,518,514]]],[798,[32,8,0],230237,[[133108,526,519,516,526],[133108,520,521,516,524],[133108,526,513,521,526],[133108,520,516,516,519]]],[809,[32,8,1],230237,[[907,513,517,512,518],[907,525,521,516,525],[907,513,515,521,526],[907,525,512,525,517]]],[820,[64,8,0],230237,[[1442,514,513,521,525],[1442,522,516,517,513],[1442,514,519,513,519],[1442,522,523,518,522]]],[831,[64,8,1],230237,[[131484,773,777,779,776],[131484,782,518,520,523],[131484,769,778,770,782],[131484,783,521,525,515]]],[842,[4,16,0],230237,[[2326,335,335,320,320],[2326,768,522,512,517],[2326,335,335,320,320],[2326,768,522,517,512]]],[853,[4,16,1],230237,[[5566,516,519,516,525],[5566,517,518,526,512],[5566,516,519,516,526],[5566,517,518,526,778]]],[864,[8,16,0],230237,[[1462,522,522,520,516],[1462,523,519,518,517],[1462,522,522,513,517],[1462,523,519,512,515]]],[875,[8,16,1],230237,[[1945,523,513,527,516],[1945,514,515,513,522],[1945,523,521,525,521],[1945,514,515,522,516]]],[886,[16,16,0],230237,[[909,521,515,513,518],[909,527,516,780,522],[909,521,523,526,518],[909,527,517,520,516]]],[897,[16,16,1],230237,[[132998,512,519,521,520],[132998,519,520,516,513],[132998,512,518,512,513],[132998,519,515,517,526]]],[908,[32,16,0],230237,[[950,522,525,512,523],[950,527,523,522,521],[950,522,525,514,524],[950,527,523,520,527]]],[919,[32,16,1],230237,[[1956,522,515,514,514],[1956,522,519,518,520],[1956,514,524,524,523],[1956,526,518,521,520]]],[930,[64,16,0],230237,[[1415,512,525,515,514],[1415,516,525,515,526],[1415,512,514,514,525],[1415,516,518,512,519]]],[941,[64,16,1],230237,[[1924,514,521,526,517],[1924,517,512,525,516],[1924,514,524,515,524],[1924,517,515,521,515]]],[4294967295,[4,2,1],0,[[142323,512,559,520,521],[142323,512,511,496,511],[142323,512,559,520,527],[142323,512,511,496,511]]],[4294967296,[8,4,0],4294967295,[[135155,521,525,527,526],[135155,512,519,521,527],[135155,521,523,527,527],[135155,512,518,525,526]]],[18446744073709551615,[4,16,1],17,[[1438,527,526,521,522],[1438,524,513,527,911],[1438,527,514,521,521],[1438,524,512,513,527]]]]

CODE_ID = '936e688f175531e21f83304f20979af4b5acc86fd7b0f9359ee803a8081d317d'

if __name__ == "__main__":
    run_colab(CUDA_SOURCE, REFERENCE_ROWS, CODE_ID, SEED, RUN_LABEL,
               SESSION_HOURS, CHECKPOINT_SECONDS, VERIFY_ENTIRE_ARCHIVE)
