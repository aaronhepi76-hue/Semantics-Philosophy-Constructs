"""Check the worked contrasts from deposited records. No agent data or model calls.

Use --history in the original Git checkout to check the public ordering of versions.
A file's presence in Git cannot date a private inference or an unrecorded run.
"""
import csv
import gzip
from itertools import product
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def file(study, path):
    return ROOT / 'experiments' / study / 'evidence' / path


def rows(study, name):
    with file(study, name + '.csv').open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f))


def record(study, name):
    return json.loads(file(study, name + '.json').read_text(encoding='utf8'))


def earlier():
    a, b = '0805', '0811'
    index = lambda rs: {r['episode']: r for r in rs}
    outside = index(rows('late-reading', 'records/outside'))
    signals = index(rows('late-reading', 'records/signals'))
    uses = index(r for r in rows('late-reading', 'records/prepared') if r['round'] == 'same')
    assert [outside[i]['source'] for i in (a,b)] == ['E','L']
    assert all(signals[a][k] == signals[b][k] for k in ('immediate','received','sent'))
    assert uses[a]['links'] == uses[b]['links'] == 'L'
    with gzip.open(file('what-changed', 'records/motion.jsonl.gz'), 'rt') as table:
        pairs = {n:json.loads(s) for n,s in enumerate(table, 1) if n in (5855,5796)}
    assert [pairs[n]['observations'][0][0][2:] for n in (5855,5796)] == [
        ['above','again'], ['below','new']]
    x = record('second-question','timed_comparison')['cases']
    assert [v['permission_at_end'] for v in x[:2]] == [True,False]
    assert x[2]['sample'] != x[6]['sample']
    for k in ('input_messages','last_answer'):
        assert x[2][k] == x[6][k]
    print('Earlier decisions checked against 0805/0811, 5855/5796 and X/Y 1,2,3,7.')


def shortcuts():
    # The main collection only. The matched pair was an independent control.
    data = rows('late-reading', 'pairs/later')
    calls = [('E' if row['received'].strip('.')[0] == '1' else 'L') for row in data]
    assert len(calls) == 5832 and calls == [row['source'] for row in data]
    # Knowing the outside sender does not tell us which records entered use.
    assert [(r['received'].strip('.')[0], r['source'], r['links']) for r in data[:3]] == [
        ('1','E','EL'), ('1','E','L'), ('1','E','-')]
    wt = [r for r in rows('late-reading', 'pairs/witness') if r['extra_d'] == '0']
    assert len(wt) == 2 and wt[0]['received'] == wt[1]['received']
    assert sorted(r['change_B_E'] == r['received'] for r in wt) == [False, True]
    assert all((r['change_B_E'] == r['received']) !=
               (r['change_B_L'] == r['received']) for r in wt)
    full = record('late-reading', 'pairs/items')
    assert full['tests'] == 5832*16 and full['checks']['shortcut_wrong'] == 5832*8
    case = record('count-together','operands')['three']
    u, v = [case['incoming'][n]['longer_prefix'] for n in ('035','025')]
    assert u[0] == v[0] and u[2] == v[2]
    assert dict(u[1],site=2) == v[1] and u[1]['site'] == 3
    f = case['same_prefix_034_025']
    assert [f[end]['uses'][0]['source']['site'] for end in ('014','013')] == [0,5]
    assert all(f['014']['views'][i][0] == f['013']['views'][i][0] for i in (0,1))
    trial = record('unpaired-pulses', 'sweep')['outer_changes']['break_upper']
    assert trial['wires'] == ['LA','RB','RD','CL','AB','CD']
    assert [trial[k][-1] for k in ('actual','shortcut')] == ['waiting','above']
    # Derive the route directly from the arrows, independent of the relay.
    for ab, cd, exit_ in product(('AB','BA'),('CD','DC'),('BR','RB')):
        routes = (ab=='AB' and exit_=='BR', cd=='DC')
        rule = (ab=='AB', cd=='DC')
        assert (routes != rule) == (ab=='AB' and exit_=='RB')
    print('Shortcut checks passed for the fixed grid, positions and relay.')


def controls():
    reg = record('late-reading','records/registration')['counts']
    assert [reg['immediate_changed_in_' + k + '_copy'] for k in ('old','new')] == [0,3840]
    edit = rows('after-use','edits')
    association = {r['step']:r['deposit1'] for r in edit if r['series']=='association'}
    assert [association[k] for k in ('before','after C','restore earlier table entry',
                                      'restore later table entry')] == ['1','-','1','-']
    live = record('unpaired-pulses','distinguish')['active_source']
    assert len(live) == 12
    for row in live:
        changed = row['change']=='before' or (row['change']=='after' and row['kind']=='permission')
        assert row['used']['amount'] == row['change_to' if changed else 'start']
    isolated = record('one-or-two','uses')['isolated'][0]
    assert [isolated[k][0] for k in ('isolated','lifted_untouched','erasure_lifted',
                                     'lifted_after_change')] == [[3],[1,3],[3],[3,3]]
    r = record('one-or-two','repairs')
    assert r['rivals']['matched_at_131'] == 128
    cut, = [s for s in r['copies']['hold'] if s['held']==3]
    assert [cut[k][0] for k in ('joint','rival','restored')] == [[],[1,1],[1,3]]
    assert any(v['joint'][0] == [1,3] and v['twice_first'][0] == [1,1]
               for v in r['copies']['vary_each'])
    t = record('one-or-two','table')
    assert sum(b['rules']['share']['checked'] for b in t['backgrounds']) == 9872
    a,b = t['controls']['share_13'][:2]
    assert a['share_stretches'] == b['share_stretches']
    assert a['shortcut'] and b['shortcut'] and a['actual'] and not b['actual']
    print('Source edits, untouched recovery, duplicate contribution and later restriction checked.')


def history():
    versions = (
        '5363fec a60d006 a447d35 67e50c6 5a8b280 e635b7a',
        'e836a4d fe08207 615ce6a a742bfc c017813',
        'a3de648 7af9132 cf2e4e7',
        '63e4a32 bc238d6 ba20604 79d5721 16a5a96 227e8e6 3badefa',
        '957637f 22a7b5b e7b535e 146a6c3 ae35202 db46af8',
        'db46af8 aaa7d2a 16e2f70 32c196d a708c31 c04084c 13747cb a250849 42f1792',
        '42f1792 45e004d c4a13e0 2962875 dd3d0f7',
    )
    for series in versions:
        parts = series.split()
        for a,b in zip(parts,parts[1:]):
            subprocess.run(['git','merge-base','--is-ancestor',a,b], cwd=ROOT, check=True)
    def git(*args):
        return subprocess.check_output(['git',*args], cwd=ROOT, text=True)

    # Limit the claim to the dated public folders in the chosen local edition.
    for folder, rev in [('about-an-opening','bc238d6'), ('one-selection','ba20604'),
                        ('a-missing-occasion','79d5721')]:
        hs = git('log','--format=%H','dd3d0f7','--','reports/'+folder+'/').split()
        assert len(hs) == 1 and hs[0].startswith(rev)
    cases = [
        ('16a5a96','227e8e6','3badefa','count-together','the whole 034 to 025 prefix',
         'count-together/evidence/operands.json','same_prefix_034_025'),
        ('957637f','22a7b5b','e7b535e','before-a-row','four-row shortcut',
         'before-a-row/evidence/sweep.json','break_upper'),
        ('16e2f70','32c196d','c04084c','one-or-two','Recover before replacing',
         'one-or-two/evidence/uses.json','lifted_untouched')]
    for first, amended, end, study, change, record_path, field in cases:
        path = 'agenda/' + study + '.md'
        assert change not in git('show',first + ':' + path)
        assert change in git('show',amended + ':' + path)
        assert field in git('show',end + ':experiments/' + record_path)
    print('Seven chains, three single report commits and three plan revisions checked.')


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in ([], ['--history']):
        sys.exit('Use python3 -ISB tools/check_workflow.py [--history]')
    earlier()
    shortcuts()
    controls()
    if '--history' in sys.argv:
        history()
