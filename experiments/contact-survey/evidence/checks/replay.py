"""Compare supplied records with local CPU replays. See README for scope."""
from pathlib import Path
from collections import Counter
from argparse import ArgumentParser
import gzip
import json
import ada_colab as ac
import one_list as live

ROOT = Path(__file__).resolve().parents[1] / 'records'


def get(name):
    data = (ROOT / name).read_bytes()
    return json.loads(gzip.decompress(data) if name.endswith('.gz') else data)


def compare(x, y, why):
    ac.insist(ac.serialize(x) == ac.serialize(y), why)


def check_reordering():
    # The two copies have the same values and different address orders.
    tested = []
    for order in ((1, 1, 3, 3), (1, 3, 1, 3)):
        reads = tuple((x, x, 1) for x in order)
        def allows(active):
            return live.possible(2, active, ((0, 1),), 1)[0]
        ac.insist(not allows(reads), "P and Q active")
        for j in range(4):
            ac.insist(not allows(reads[:j]+reads[j+1:]), "one remains of each")
        tested.append(allows(reads[2:]))
    compare(tested, [True, False], "withdrawing the first two")
    print('Two withdrawals separate the reordered records. No single withdrawal suffices.')


def cross_check(p, prep, exhaustive):
    n = p['m']
    wired = set(p['gates'])
    refusals, measured = live.calibration(p['k'], lambda i,j: (i,j) in wired)
    ac.insist(measured == 21, 'check all pairs')
    full = (1 << n) - 1
    samples = range(full+1) if exhaustive else [0, full] + [full ^ (1 << j) for j in range(n)]
    for mask in samples:
        evidence = tuple(e for j,e in enumerate(p['events']) if (mask >> j) & 1)
        for v in (0,1):
            predicted = bool((prep[1][v] >> mask) & 1)
            actual = live.possible(p['k'], evidence, refusals, v)[0]
            ac.insist(predicted == actual, f'One-list discrepancy {p["number"]} {mask} {v}')
    return len(samples)


def main(args):
    ac.torch.set_num_threads(min(4, ac.torch.get_num_threads()))
    check_reordering()
    compare(ac.quick_checks("cpu"), get("physical-check.json"), "physical fixture mismatch")
    compare(ac.worked_checks(), get("worked-contacts.json"), "worked contact mismatch")
    ac.insist(ac.restart_check("cpu"), "restart mismatch")
    rows = get('seven-controls-640.json.gz')
    ac.insist(len(rows) == 640, '640 records')
    checks = 0
    for n, saved in enumerate(rows):
        panel = ac.make_panel(n, 2801, (7,10), cycle=64)
        prepared = ac.prepare_panel(panel)
        computed = ac.audit_panel(prepared, ac.measured_hist(panel,'cpu',(16,1)))
        compare(computed, saved, f'Pilot row {n}')
        checks += cross_check(panel, prepared, args.all_lists)
        if (n+1) % 80 == 0:
            print(f'{n+1} whole small panels re-examined. {checks:,} lists checked individually.')
    compare(ac.add_rows(ac.empty_progress(), rows), get('seven-controls-summary.json'), "small totals")
    compare(live.check_single(), get('one-list.json'), "independent long records")
    print("Panel 73 and the 1,001-reading construction reproduced by single-list checks.")
    expected = get('large-summary.json')
    entries = get('large-panels.json.gz')
    ids = list(range(8))+[64,73,74]
    compare([r['id'] for r in entries], ids, "specified panels")
    compare(expected['selected_ids'], ids, "selection")
    total = Counter()
    for saved in entries:
        i = saved['id']
        p = ac.make_panel(i, 2801)
        compare(p, saved['input'], f'Large input {i}')
        prepared = ac.prepare_panel(p)
        compare(prepared[6], saved['joint_commitment'], f'Large precommitment {i}')
        if i == 73:
            all_lists = (1 << (1 << p['m'])) - 1
            excluded = (1 << p['core']) | (1 << ((1 << p['m'])-1))
            ac.insist(prepared[1] == (all_lists, all_lists ^ excluded), 'Panel 73')
        if i == 0 or args.large:
            row = ac.audit_panel(prepared, ac.measured_hist(p, 'cpu', (21,1)))
            compare(row, saved, f'Large complete replay {i}')
            print('Complete large replay', i)
        total.update(saved['counts'])
    compare(dict(total), expected['counts'], "large totals")
    print("All eleven large inputs, precommitments and recorded totals checked.")
    if not args.large:
        print("Use --large to recompute all eleven large state distributions from scratch.")
    print('CPU checks complete.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--large',action='store_true',help='recompute all 11 large distributions')
    parser.add_argument('--all-lists', action='store_true', help='use the single-list check on all 655,360 pilot subsets')
    main(parser.parse_args())
