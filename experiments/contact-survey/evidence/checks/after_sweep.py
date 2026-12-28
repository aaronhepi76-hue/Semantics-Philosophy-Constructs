"""Independent examiner for after_refusal.py. Requires NumPy, no GPU or PyTorch."""
from collections import Counter, defaultdict
from hashlib import sha256
from concurrent.futures import ProcessPoolExecutor
import json
import gzip
import argparse
import numpy as np
from after_refusal import checked, require, RECORDS


def canonical(item):
    return json.dumps(item,sort_keys=True,separators=(',',':')).encode()


def full_truth(p):
    """Small panels. Build all assignments in a single array, no split halves."""
    k, m = p["k"], p["m"]
    require(k == 7 and m == 10, "pilot dimensions")
    num = np.arange(1 << (2*k), dtype=np.int32)
    controls = (num[:, None] >> np.arange(k)) & 1
    concealed = (num[:,None] >> (k+np.arange(k))) & 1
    values = np.zeros((len(num), 2*k), dtype=np.uint8)
    values[:, ::2] = concealed * (1-controls)
    values[:, 1::2] = concealed * controls
    supports = np.zeros(len(num), dtype=np.int32)
    for j,(a,b,v) in enumerate(p["events"]):
        supports += ((values[:,a] == v) | (values[:,b] == v)).astype(np.int32) << j
    ok = np.ones(len(num), dtype=bool)
    for i,j in p['gates']:
        ok &= controls[:,i] + controls[:,j] < 2
    altered = ok & (controls[:,p['hidden']].sum(axis=1)<3)
    cls = ok.astype(np.int32)+altered.astype(np.int32)
    h = np.bincount((cls<<m)+supports, minlength=3<<m).reshape(3,1<<m)
    mark = sha256(np.ascontiguousarray(h,dtype='<i8').tobytes()).hexdigest()
    on = np.empty_like(h,dtype=bool)
    for r in range(3):
        on[r] = h[r:].sum(axis=0) > 0
    for i in range(m):
        tmp = on.reshape(-1,2,1<<i)
        tmp[:,0] |= tmp[:,1]
    return on, mark


def panel_run(row):
    p = row['input']
    k,m = p['k'],p['m']
    pair = tuple(map(tuple,p['gates']))
    triple = tuple(p['hidden'])
    totals = [Counter(),Counter()]
    histories = [sha256(),sha256()]
    examined = []
    for mask in range(1<<m):
        events = tuple(e for j,e in enumerate(p['events']) if (mask >> j) & 1)
        got = []
        for d, wire in enumerate((pair,pair+(triple,))):
            r = checked(k, events, wire)
            got.append((r['zero'],r['one']))
            c = totals[d]
            c['lists'] += 1
            c['proposals'] += r['attempts']
            c['deletions'] += r['diagnostics']
            c['no_initial_candidate'] += not r['zero']
            c['one_possible'] += r['one']
            c['excluded_despite_consistency'] += r['zero'] and not r['one']
            c['proposal_failed'] += bool(r['groups'])
            c['failed_then_succeeded'] += bool(r['groups']) and r['one']
            c['triple_isolated'] += triple in r['groups']
            c['triple_isolated_then_succeeded'] += triple in r['groups'] and r['one']
            c['contacts'] += r['attempts'] + r['diagnostics']
            c['more_than_all_pairs'] += (r['attempts']+r['diagnostics']) > k*(k-1)//2
            histories[d].update(canonical([mask,r['zero'],r['one'],r['groups'],r['attempts'],r['diagnostics']]))
        examined.append(got)
    # Only the examiner sees this result and the original state-distribution fingerprint.
    flags, mark = full_truth(p)
    require(mark == row['distribution'], f'Wrong state distribution {row["id"]}')
    for mask, got in enumerate(examined):
        for d in range(2):
            expected = bool(flags[0,mask]), bool(flags[1+d,mask])
            require(got[d] == expected, f'Disagreement {row["id"]} {d} {mask}')
    require(totals[0]['one_possible']-totals[1]['one_possible'] == row['counts']['hidden_lost_one'],
            "endpoint difference")
    return dict(id=row['id'],family=p['family'],pair=dict(totals[0]),altered=dict(totals[1]),
                outcomes=[v.hexdigest() for v in histories],mismatches=0)


def large_truth(k, events, wiring):
    """Fresh full-list examination, enumerate the sources of positive readings.

    No need to assign a 1 where no positive reading relied on it. Removing
    additional 1s cannot spoil a zero. Every nonrequired control may be off
    because this device never cancels a refusal by adding another control.
    """
    choices = {0}
    zeros = []
    for a,b,v in events:
        if v:
            choices = {mask | (1<<x) for mask in choices for x in (a,b)}
        else:
            zeros.append((1<<a) | (1<<b))
    z = o = False
    for mask in choices:
        if any((mask & f) == f for f in zeros):
            continue
        if any(((mask >> (2*i)) & 3) == 3 for i in range(k)):
            continue
        z = True
        if all(any(not ((mask >> (2*i+1)) & 1) for i in group) for group in wiring):
            o = True
    return z,o


def big_run(saved):
    p = saved['input']
    gates = tuple(map(tuple,p['gates']))
    events = p['events']
    results = {}
    for name, wire in [('pair',gates),('altered',gates+(tuple(p['hidden']),))]:
        got = checked(p['k'], events, wire, trace=True)
        expected = large_truth(p['k'], events, wire)
        require((got['zero'],got['one']) == expected, f'Full list {saved["id"]} {name}')
        results[name] = got
    return dict(id=saved['id'],**results)


def study(workers):
    read = lambda name: json.loads(gzip.decompress((RECORDS / name).read_bytes()))
    pilot = read("seven-controls-640.json.gz")
    larger = read("large-panels.json.gz")
    require(len(pilot) == 640 and len(larger) == 11, "wrong panels")
    by_family = defaultdict(lambda:dict(pair=Counter(),altered=Counter()))
    counts = dict(pair=Counter(),altered=Counter())
    all_rows = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for idx,row in enumerate(pool.map(panel_run, pilot, chunksize=2)):
            require(idx == row['id'], 'missing row')
            for device in ('pair','altered'):
                counts[device].update(row[device])
                by_family[row['family']][device].update(row[device])
            all_rows.append(row)
            if (idx+1)%80 == 0:
                print(idx+1,"panels including both devices verified",flush=True)
    require(counts['altered']['lists'] == counts['pair']['lists'] == 655360,'incomplete')
    return dict(small=counts, By_family=by_family, large_full_lists=[big_run(r) for r in larger],
                row_sha256=sha256(canonical(all_rows)).hexdigest()),all_rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers',type=int,default=2,choices=(1,2,3,4))
    parser.add_argument('--save-new', type=str, help='write fresh files into this new directory instead of comparing')
    args = parser.parse_args()
    info, rows = study(args.workers)
    print(json.dumps(info['small'],indent=2))
    if args.save_new:
        from pathlib import Path
        dest = Path(args.save_new)
        dest.mkdir(exist_ok=False)
        (dest/'after-comparison.json').write_text(json.dumps(info,indent=2)+'\n')
        (dest/'after-rows.json.gz').write_bytes(gzip.compress(canonical(rows),mtime=0))
    else:
        require(canonical(info) == canonical(json.loads((RECORDS/'after-comparison.json').read_bytes())), "summary")
        require(canonical(rows) == gzip.decompress((RECORDS/'after-rows.json.gz').read_bytes()), "rows")
        print('Full follow-up reproduced, including every individual panel digest.')
