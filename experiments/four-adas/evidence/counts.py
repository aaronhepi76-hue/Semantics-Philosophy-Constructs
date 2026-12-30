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
