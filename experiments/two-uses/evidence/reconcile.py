"""Compare independently calculated consequences. No shared transition imports."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fractions import Fraction as F
import json


def source(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_text())


def vector(x):
    return tuple(map(F,x))


def recipients():
    refs=source('recipient_reference')
    base=source('four')['cases']['coupled']
    moved=source('moving')
    later=source('further')['cases']
    names=dict(intact='both',absent='without',cut_A='no-A',cut_B='no-B',
               cut_AB='neither',low_B='no-B',low_B_cut_A='neither',
               low_B_absent='without',delete_AC='drop-A',delete_BC='drop-B',
               delete_AC_BC='drop-both',delete_AB='drop-shared')
    rows=timing=interventions=orders=controls=0
    for row in refs['receipt'][1:]:
        case=names[row[0]]
        receipt=base[case][0]
        assert F(receipt[0])==F(row[1])
        assert vector(receipt[-1])==vector(row[8])
        assert vector(receipt[3].get(k,0) for k in ('AB','AC','BC'))==vector(row[6])
        assert [int(F(v)>0) for v in row[8]]==row[-1]
        rows+=1
    for ref,num,op,read,change,values,response in refs['moved_K'][1:]:
        case=names[ref]
        if op=='ordinary':
            sample=moved['timing'][case][2-num]
            assert vector(read)==vector(sample[2]) and vector(values)==vector(sample[3])
            suffix=sample[4][0]
            timing+=1
        else:
            data=moved['intervention'].get(case+' with '+str(num))
            if not data:
                continue
            what={'drop_BC':'one','drop_group':'erase','write_AC_unit':'replace'}[op]
            got,end,suffix=data[what]
            assert vector(read)==vector(got) and vector(values)==vector(end)
            interventions+=1
        assert [x[2] for x in suffix]==response
    recoveries=0
    for ref,normal,changed,full,shifted,later_normal,later_shifted in refs['temporary_loss'][1:]:
        # Ordinary controls put B first or last. In complete activities
        # the readings agree by recipient and occurrence number.
        a,b,u,v=moved['temporary'][names[ref]]
        assert [r[0] for r in a+b]==['RB','RA','RA','RA','RA','RB']
        assert [vector(r[1:]) for r in a]==[vector(r) for r in changed]
        assert [vector(r[1:]) for r in (b[2],b[0],b[1])]==[vector(r) for r in normal]
        for readings,end,bits in [(u,shifted,later_shifted),(v,full,later_normal)]:
            assert vector(r[0] for r in readings[::-1])==vector(end)
            assert [r[1] for r in readings[::-1]]==bits
        recoveries+=1
    for row in refs['order'][1:]:
        case=names[row[0]]
        word=row[1]
        pre,extra,immediate,final,ops=later[case][word]
        assert vector(pre[0][1:]+pre[0][:1])==vector(row[6])
        assert F(pre[1])==F(row[7]) and vector(pre[2])==vector(row[8])
        assert vector(pre[-2:])==vector(row[13])
        assert vector(extra)==vector(row[15:20])
        assert [r[1] for r in final]==row[-1]
        assert vector(row[9])==vector(later[case][{'P':'Q','Q':'P'}[word]][0][2])
        orders+=1
    for row in refs['controls'][1:]:
        if row[2] not in ('force_high','force_low','cut_S_at_B'):
            continue
        how={'force_high':'force','force_low':'low','cut_S_at_B':'block'}[row[2]]
        op=later[names[row[0]]][row[1]][4][how]
        assert vector(op[1])==vector(row[7:12])
        controls+=1
    return dict(preparation=rows,moved=timing,changes=interventions,ordered=orders,controls=controls,temporary=recoveries)


def domains():
    refs=source('postponed_reference')
    defer=source('defer')
    many=source('many')
    for result,ref in zip(defer['m2_mixed'],refs['four_cycles_m2_call_lengths_0_to_3'],strict=True):
        assert [ref[k] for k in ('k','histories','states','distinct_totals',
                'totals_with_several_vectors','vectors')]==result
    count=0
    for m,ref in refs['sizes'].items():
        assert [vector(r) for r in many['other_use'][m]['cue_on_first_site']]==[
            vector(r) for r in ref['after_reset']['A_cue_after_A_or_B']]
        assert ref['disclosure']['distinct_disclosures']==4**int(m)
        if m in ('2','3','4'):
            assert ref['disclosure']['distinct_disclosures']==defer['no_call_histories'][m][2][-1]
        for word in ('same','different'):
            items=ref['matched_totals' if word=='same' else 'shorter_totals']['histories']
            for q,x in zip(defer['matched'][m][word],items,strict=True):
                assert vector(q[3][1:-1]+q[3][:1]+q[3][-1:])==vector(x['totals'])
                assert vector(q[4])==vector(x['counts'])
                assert F(q[5])==F(x['first_d_A']) and q[6]==x['responses']
                count+=1
        lost=[row[-1] for row in defer['delayed'][m][2] if row[1]]
        assert lost==ref['interrupted']['next_A_successes_by_extra_calls']
        assert defer['one_cue'][m][0][-1]==ref['interrupted']['after_lost_C_next_two_full']
    return dict(mixed_levels=4,matched_total_histories=count,sizes=sorted(refs['sizes']))


def pairing():
    refs=source('pairing_reference')
    pairs=source('pairs')
    small=source('smaller')
    for m,data in refs['m_plus_one'].items():
        for name,field in [('immediate_S_high','high'),('immediate_S_low','low'),('extra_read','extra')]:
            u,v=data[name],small[m][field]
            assert u['table_classes']==v['classes']
            assert u['distinct_reply_strings']==v['different_replies']
            if field=='extra' and v['replies']:
                # The smaller bench reuses C as its last recipient. Match by role.
                rename=str.maketrans('ABDEF'[:int(m)],v['recipients'])
                assert {k.translate(rename) or '-':r for k,r in u['common_test'].items()}==v['replies']
    r=refs['six_sites']
    assert vector(pairs['common_totals'])==vector(r['at_end_of_two']['totals'][i] for i in pairs['order'])
    assert sum(r['substitutions']['copies_by_edges_moved'].values())==pairs['transplants']
    for key,sub in r['substitutions']['examples'].items():
        for edges,(t,n,pulses) in sub.items():
            assert vector(pairs['selected'][key][edges])==(F(t),F(n),int('A' in pulses))
    for key,trial in pairs['trials'].items():
        assert F(trial['read'][0][2])==F(r['orders_at_B'][key])
        test=r['probes']['together' if 'AB' in key else 'apart']
        for cmd,word in [('?A','read'),('C?A','write')]:
            t=test['trials'][cmd]
            sample=trial[word]
            assert vector(sample[0][:3])==vector(test[k] for k in ('T_A','AB','d_A_B'))
            assert sample[0][3]==int('A' in t['pulses'])
            for i,site in enumerate('ABDE'):
                assert t['cycle_4_pulses'][site]==str(sample[2][i])*4
    return dict(orders=len(pairs['trials']),sizes=sorted(refs['m_plus_one']))


if __name__=='__main__':
    print(json.dumps(dict(coupled=recipients(),counts=domains(),extra=pairing()),indent=2,sort_keys=True))
