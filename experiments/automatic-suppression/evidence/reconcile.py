"""Compare overlapping, independently generated observations.
The two computations for each comparison run without this file or its inputs.
Run after verifying those records. Do not infer agreement of unreported fields.
"""
from fractions import Fraction as F
import json
from pathlib import Path


def load(name):
    return json.loads(Path(__file__).with_name(name + '.json').read_text())


def covers(window, t):
    if window == '-':
        return False
    if window.endswith('+'):
        return int(window[:-1]) <= t
    a, b = map(int, window.split('-'))
    return a <= t <= b


def destination():
    first = load('destination')['ordinary_boundary_results']
    second = load('destination_reference')
    n = 0
    for s, key in zip(('K', 'H', 'four', 'six', 'first', 'conditional'),
                      ('K RR GG', 'H', 'four', 'six', '1349', '134h')):
        for j, (k, end) in enumerate(zip(second['k'], second['last_t'], strict=True)):
            a = first[s][str(k)]
            assert a['through_t'] >= end
            for t in range(end+1):
                begin, source, dest, full, joint, always = max(
                    x for x in a['changes'] if x[0] <= t)
                o, r, m, joint_test = (covers(second[key][role].split()[j], t)
                                       for role in ('o', 'j', 'transfer', 'all'))
                assert (source, dest, full) == (o, r, o and m), (s, k, t)
                assert (source and dest and full) == joint_test, (s, k, t)
                n += 1
    assert n*3*27 == second['pictures_in_scan']
    for s in 'AB':
        for t, lost in [('27', 9), ('28', 2), ('30', 2)]:
            q = first['first']['0']['examples'][t][s]['errors'][1]
            assert len(q) == lost and (lost != 2 or q == ['12', '24'])
    return {'boundaries_across_three_preparations': n,
            'ordinary_pictures_in_matching_summary_windows': 3*27*n}


def omissions():
    a, b = load('perturb'), load('omission_reference')
    p, r = a['picture_or_sender'], b['B_t3']
    assert F(p['first']['D2'])*60 == r['first_60D2']
    assert [12*F(p['first']['Dj']), F(p['first_without_2'][1])] == r['first_12Dj_with_and_without_2']
    assert [60*F(v['Do']) for v in p['next_13']] == r['60Do_on_13_after_one_and_two_intact']
    for k, label in zip(('cue', 'sender', 'both', 'intact'), ('cue', 'senders', 'cue+senders', 'neither')):
        result = p['omitted_increases'][k]
        assert [x['60D2'] for x in result] == r['second_60D2_immediate_and_two_G_by_omission'][label]
    for mode, rows in a['replacement']['one_omission'].items():
        by_age = {t: (meas, drives, lost) for t, meas, drives, lost in rows}
        for t, q, drive, pulses, guard, added, missing in b['C_k0'][mode]:
            _, drives, lost = by_age[t]
            assert (drives[2], drives[3], len(lost)) == (3*q, drive, missing)
            if t+1 in by_age:
                x = by_age[t+1][0]
                assert (x['read'], x['pulses'], x['guard'], x['j6']) == (drive, pulses, guard, added)
    for k in ('13','15'):
        obs = a['one_increase']['last_choice_after_forced_prefix'][k]
        ref = b['C_last_j6']['k'+k+'_forced_prefix']
        assert obs['W_x12'] == ref['12Dj_on_W']
        for method, label in [('forced', 'inserted'), ('ordinary', 'absent')]:
            selected = [obs[method][i] for i in (0, 2, 3, 4)]
            assert [x[0] for x in selected] == [3*q for q in ref[label]['q']]
            assert ''.join(str(int('j' in x[2])) for x in selected) == ref[label]['j_on_12']
    return {'B_after_three_changed_contributions': 4, 'C_profiles_compared': 9,
            'last_opportunity_forced_prefixes': [13, 15]}


def context():
    a, b = load('context'), load('context_reference')
    count = 0
    for n in ('five', 'thirteen'):
        results = a[n]['histories']
        ref = b[n]
        assert a[n]['drives_multiplied_by'] == ref['drive_multiplier']
        for t, when in enumerate(('first', 'second', 'third') if n=='five' else ('first','second'), 1):
            for pair, row in zip(b['rows'], ref[when], strict=True):
                data = results[pair]['joint_history'][str(t)]
                assert data['four_drives'] == row[:4]
                if pair == '11' and t <= 2:
                    assert data['without_B'] == ref['R_edits_first_second']['11 omit B'][t-1]
                count += 4
        for pair in ('10', '11'):
            data = results[pair]['early_omissions']
            check = ref['earlier_edits'][pair]
            assert data['block first A at R']['first_drive'] == check['first_R_without_A_arrival']
            assert data['omit AR']['next_drives'][-1] == check['second_R_without_first_AR']
            assert data['normal']['next_drives'][-1] == check['second_R_restored_AR']
    a = a['thirteen']['histories']
    by_change = b['thirteen']['changes_after_real_separate_use']
    for p, ind, col, key in [('10',0,3,'10 after 1 joint, insert U, read UV'),
                              ('11',1,1,'11 after 1 joint, insert V, read U')]:
        assert a[p]['use_for_real_after_one'][ind]['next_drives'][col] == by_change[key][2]
    return {'four_way_drive_values': count, 'prior_omission_rows': 4, 'real_switches': 2}


def twice(xs):
    return [x*2 for x in xs]


def crossed():
    a, b = load('crossed'), load('crossed_reference')
    assert a['trials_per_state'] == b['admission_order']
    assert b['units'] == 'eighths'
    count = 0
    for pair, group in b['ordinary'].items():
        snapshots = a['earlier_histories'][pair]['samples_at_boundary']
        for t, row in zip(b['boundary_drives_after'], group['boundary_drives'], strict=True):
            assert twice(snapshots[str(t)]['four_drives_x4']) == row
            count += 4
    x, y = a['controls'], b['controls']
    for pair, record in x['without_X_only_at_first_final_receipt'].items():
        later = record['next']
        assert [2*record['first_drive_x4'], twice(later['weights_at_R_x4']),
                twice(later['four_drives_x4'])] == y['cut_X_on_first_read'][pair]
    for name, target in [('after_joint_then_X_on_11','only_X_after_joint_11'),
                         ('after_only_Y_on_11','only_Y_on_opening_11'),
                         ('read_after_first_final_R_change_omitted','no_first_RX_RY_at_five')]:
        assert twice(x[name]) == y[target][2]
    for method, key in [('intact','joint'),('R','no_third_RX_RY'),
                        ('XY','no_third_XY'),('all','no_third_write')]:
        assert 2*x['early_omission_on_second_11'][method]['drive_x4'] == y['second_11'][key][1]
    return {'four_way_drive_values': count, 'first_omission_rows': 4, 'broken_sequences': 3,
            'second_prior_changes': 4}


if __name__ == '__main__':
    print(json.dumps({'destination': destination(), 'selected_omissions': omissions(),
                      'context': context(), 'crossed': crossed()},
                     sort_keys=True, indent=2))
