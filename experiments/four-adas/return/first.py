"""Recreate the fixed panel. No connection to a running survey."""
import hashlib
import json
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'evidence'))
from local import LocalCases
from series import batch_stats, FIRST, STRIDE, PAIR_FIELDS, pair_stats


def split(z, mode):
    a = z[:, mode, 4]
    return ((a ^ (a >> 3)) & 1) != 0


def merged(z, mode):
    # Agreement of both maps across all four lines at the end of generation 16.
    return (z[:, mode, 3] & 192) == 192


def digest(z):
    return hashlib.sha256(z.astype('<u4').tobytes()).hexdigest()


def compute():
    cpu = LocalCases(parallel=True)
    output = {}
    for name, n, f in (('four', 4, 0), ('ordinary', 8, 0), ('repeated', 8, 2), ('moved', 8, 3)):
        output[name] = cpu(FIRST, STRIDE, n, 2, f)
    return output


def make_record(data):
    assert (FIRST, STRIDE) == (1024, 32768)
    small, ordinary, control, moved = [data[k] for k in ('four','ordinary','repeated','moved')]
    for z in (small, ordinary, control, moved):
        assert z.shape == (STRIDE, 4, 5)
        assert np.array_equal(small[:, :2], z[:, :2])
        assert np.array_equal(small[:, :, 0], z[:, :, 0])
    assert np.array_equal(small, control)
    result = dict(first=FIRST, end_exclusive=FIRST+STRIDE, seed=230237, family=0,
                  bits=2, exact_word_repeat=True, digests={k:digest(z) for k,z in data.items()},
                  survey_rows={i:row for i,row,_ in
                               [batch_stats(0,small), batch_stats(2*STRIDE,ordinary,small)]})
    for name, x in [('ordinary', ordinary), ('moved', moved)]:
        counts, _ = pair_stats(x, small)
        result[name] = {}
        for mode in (2,3):
            j = 6*(mode-2)
            rec = dict(zip(PAIR_FIELDS, counts[j:j+6], strict=True))
            c, t = merged(control,mode), merged(x,mode)
            a, b = split(control,mode), split(x,mode)
            assert not np.any(c & a) and not np.any(t & b)
            assert int((c & b).sum()) == rec['departures_only_after_merger']
            if mode == 2:
                assert np.array_equal(c,t)
                assert not (c & b).any()
            rec.update(trial_merged_by_16=int(t.sum()),
                       copies_only_after_trial_merger=int((a&t).sum()),
                       both_merged_by_16=int((c&t).sum()),
                       neither_merged_by_16=int((~c&~t).sum()),
                       trial_split_after_copies_merger_all_local=int((c&b&((x[:,mode,4]&256)!=0)).sum()))
            result[name]['birth' if mode == 2 else 'both'] = rec
    return result


if __name__ == '__main__':
    arrays = compute()
    rec = make_record(arrays)
    if len(sys.argv) == 2:
        np.savez(sys.argv[1], **arrays)
    print(json.dumps(rec, separators=(',',':')))
