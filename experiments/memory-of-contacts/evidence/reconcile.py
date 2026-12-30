"""Compare common reported quantities. This is separate from both calculations."""
import json
from pathlib import Path


def data(name):
    return json.loads(Path(__file__).with_name(name + '.json').read_text())


def ordinary():
    a,b = data('ordinary'),data('ordinary_reference')
    table = a['through_ten']
    totals = b['all_nonempty_13_15_words_through_10']
    for i,item in enumerate(('words','distinct_complete_boundaries',
                             'distinct_pulse_histories_and_picture_counts'),1):
        assert sum(row[i] for row in table)==totals[item]
    nexts = a['one_15_at_equal_age']
    arrivals = b['second_response_on_common_13_future']
    for early,ref in zip(nexts,arrivals,strict=True):
        assert early['states']==ref['distinct_delays'] and early['past_length']==ref['age']
        assert early['first_positive_future_blocks']==list(
            range(ref['first_delay'],ref['last_delay']+1,ref['step']))
    lookup = {item['T']:item['after_low4_by_n'] for item in b['changed_G_before_low4']}
    shared=set()
    for T,n,value,eff,delay in a['changed_G']:
        if T in lookup:
            answer = lookup[T][str(n)]
            assert (value,eff,delay)==(answer['raw_b'],answer['effective_b'],answer['delay_blocks'])
            shared.add((T,n))
    assert shared=={(T,int(n)) for T,rows in lookup.items() for n in rows}
    assert len(shared)==9 and {T for T,_ in shared}=={3,8}
    pictures=0
    for item in b['terminal_37_on_fresh_copies']['probes']:
        ref=a['terminal_37_after_low_4_and_after_15'].get(str(item['n']))
        if ref:
            window = [] if len(ref)==1 else [ref[1][0],ref[2][0]-1]
            assert (item['silent_interval'] or [])==window
            pictures+=1
    assert pictures>1
    return {'words':totals['words'],'changed_G_shared_cases':sorted(shared),'terminal_37_histories':pictures,
            'common_future_delays':sum(x['distinct_delays'] for x in arrivals)}


def membership():
    # The prefix-to-state map is recorded separately from the counts.
    a,b=data('ordinary'),data('classes')
    for t,total,states,histories,modes in a['through_ten']:
        prefixes=b['all_prefixes'][str(t)]
        info=b['partitions'][str(t)]
        where=prefixes['boundary_by_picture_word']
        assert info['counts'][:2]==[total,states]
        assert prefixes['records']==histories and len(where)==total
        assert set(where)==set(range(states))
        breakdown={}
        for i,row in enumerate(info['membership']):
            n,z,mass,p,g,joint=row
            assert mass==where.count(i)
            label='ordinary' if n==t else 'protected' if n==0 else 'lost'
            breakdown[label]=breakdown.get(label,0)+mass
        assert modes==breakdown
    return {'lengths':len(a['through_ten']),'at_ten':b['partitions']['10']['counts']}


def order():
    a,b = data('order'),data('order_reference')
    small=a['small']
    ref=b['hand']
    assert small['identical_contacts_at_j_before_last_picture']==ref['equal_j_contacts']
    assert small['different_strengths_before_final_block']==ref['Q_high_minus_low_at_8_and_15']
    for name,edge,value,sent,pulse in ref['transfers']:
        choices=small['final_transfers'][{'high':'higher','low':'lower'}[name]]
        key='unchanged' if edge=='-' else edge.replace('+',' ')
        d,signals,_,p,_=choices[key]
        assert (d,signals,int('j' in p))==(value,sent,pulse)
    matches=0
    for side,site,seen,d4,dj,p,g in ref['deliveries']:
        if side=='high':
            r=small['local_inputs_on_higher']['cut at '+site]
            assert (r[0],r[1],int('j' in r[2]))==(d4,int(dj),p)
            matches+=1
    assert matches==2
    histories=pairs=0
    for ref in b['family']:
        field = a['family'][str(ref['h'])]
        assert field['blocks']==ref['age'] and field['suffix_length']==ref['suffix_length']
        rows=field['last_success_and_first_silence']
        assert [row[1] for row in rows]==ref['w_by_d']
        assert [row[2] for row in rows]==ref['L_by_d']
        histories+=len(rows)
        pairs+=len(rows)*(len(rows)-1)//2
    return {'transfers':len(b['hand']['transfers']),'recipient_cuts':matches,
            'histories':histories,'pairs_with_distinct_breaks':pairs}


def interval():
    a,b=data('interval'),data('interval_reference')
    assert list(map(int,b['l']['all_ones_left_at_counts_0_to_3']))==[3,2,1,0]
    for n in ('1','2'):
        test=b['n'+n]
        assert a['h_sixth']['six_from_onset'][n][-1][2]==test['h_sixth_d_received_masked_restored'][0]
        assert [r[3] for r in a['l_after_onset'][n][:6]]==test['l_changes'][-6:]
        assert [r[3] for r in a['h_sixth']['six_from_onset'][n]]==test['h_changes'][-6:]
    for case,(c,d) in zip(('late','early'),b['time_controls']['block11_c_d_masking_9_10_then_3_4'],strict=True):
        actual=a['h_count_and_age_matched'][case]
        assert (actual[-2][4],actual[-1][2])==(c,d)
    for first,other in zip(a['h_equal_age'],b['h_equal_age'],strict=True):
        assert first['age']==other['age']
        assert [row[2:] for row in first['by_r']]==other['c_after_age_and_first_miss']
        assert first['common_inputs_x12_and_counts'][0][1]==other['shared_c_entering_latest_first_miss']
        assert [row[0] for row in first['common_inputs_x12_and_counts'][:5]]==b['h_cycle_d_from_first_miss']
    for r,onset,c,first in b['h_r_onset_prior_c_first_miss']:
        row=a['h_participation'][str(r)]['always']
        assert row[:2]==[c,first] and first-onset+1==len(row[2])
    return {'first_misses_at_equal_ages':sum(len(row['by_r']) for row in a['h_equal_age']),
            'matched_block_11_orderings':2,'further_delays':len(b['h_r_onset_prior_c_first_miss'])}


if __name__=='__main__':
    print(json.dumps({'ordinary':ordinary(),'order':order(),'interval':interval(),
                      'membership':membership()},
                     indent=2,sort_keys=True))
