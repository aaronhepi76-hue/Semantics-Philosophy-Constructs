"""Check saved evidence without importing the model or running the studies.
Uses runs of identical received values, fixed exposure sets and direct counts.
"""
from pathlib import Path
from itertools import product, groupby, permutations
from hashlib import sha256
from collections import defaultdict
import csv
import json

if not __debug__:
    raise SystemExit("Please enable assertions.")
here=Path(__file__).resolve().parent
def get(name):
    return json.loads((here/(name+'.json')).read_text(encoding='utf-8'))

def record(bits):
    runs=[(k,len(list(g))) for k,g in groupby(bits)]
    level,age=runs[-1] if runs else (0,0)
    positions=[j for j in range(len(bits)) if bits[j]!=(bits[j-1] if j else 0)]
    rows=[]
    for i,j in enumerate(positions):
        start=positions[i-1] if i else 0
        gap=j-start if i else j+1
        rows.append([gap,[[0,bits[j],j-start]]])
    since=len(bits)-(positions[-1]+1 if positions else 0)
    return dict(ages=[age],states=[level],since=since,threshold=5,rows=rows)

def string(ls):
    return ''.join(map(str,ls))

def rows_for(f,a,b):
    return dict(Continue=[f,a|b],Block=[f,a|b],Lost=[f,b],Copy=[f,f,a|b],
                Fresh=[f,a,b],Erase=[f,b],Substitute=[f,f,b])

def check_study():
    stats=get('observations')
    m=stats['messages']
    assert m['light_sequences']==2**12 and m['runs']==7*2**12
    patterns={row['light']:row for row in m['block_patterns']}
    assert len(patterns)==len(m['block_patterns'])==8
    files=get('traces')
    logs={(rec['case'],rec['light']):rec['updates'] for rec in files}
    with (here/'messages.csv').open(encoding='utf-8',newline='') as f:
        cells=list(csv.DictReader(f))
    flat={(row['case'],row['F']+row['A']+row['B']):row for row in cells}
    assert len(files)==len(logs)==len(flat)==len(cells)==56
    for f,a,b in product((0,1),repeat=3):
        key=string((f,a,b))
        p=patterns[key]
        assert p['concrete_sequences']==15**(f+a+b)
        for case,arrived in rows_for(f,a,b).items():
            assert p['delivered'][case]==string(arrived)
            log=logs[case,key]
            assert len(log)==12
            read=case in ('Fresh','Lost','Substitute')
            clear=read or case=='Erase'
            request=read or case=='Block'
            block_lights=[f,a,(a if not clear else 0)|b]
            for t,item in enumerate(log,1):
                sector=(t-1)//4
                assert item['update']==t
                assert item['voltage']==9*[f,a,b][sector]*int(t%4==1)
                assert item['request']==(t in (4,12) or t==8 and request)
                assert item['connect']==(t!=8 or read)
                assert item['erase']==(t==8 and case=='Erase')
                expected=block_lights[sector] if t in (4,12) or t==8 and read else None
                assert item['read']==expected
                charge=0 if t in (4,12) or t==8 and clear else block_lights[sector]
                assert item['detector']==dict(charge=charge,output=expected,period=4,
                     threshold=5,kind='hold',life=2,phase=t%4,lever=block_lights[sector])
                by_time=dict(zip((4,8,12) if len(arrived)==3 else (4,12),arrived,strict=True))
                assert item['delivered']==by_time.get(t)
                assert item['recorder']==record([v for j,v in by_time.items() if j<=t])
            u=log[7]
            rec=flat[case,key]
            assert rec['requested_at_8']==str(request)
            for name in ('read','delivered'):
                assert rec[name+'_at_8']==('' if u[name] is None else str(u[name]))
            assert rec['mark_after_8']==str(u['detector']['charge'])
            assert rec['all_deliveries']==' '.join(map(str,arrived))
            for k in (8,12):
                s=log[k-1]['recorder']
                assert rec['age_after_'+str(k)]==str(s['ages'][0])
                assert rec['since_after_'+str(k)]==str(s['since'])
            assert json.loads(rec['rows_after_12'])==log[-1]['recorder']['rows']
    for group,fields in m['groups'].items():
        active=['000'] if group=='all_dark' else list(patterns)
        for name,partition in fields.items():
            sets={}
            for case in rows_for(0,0,0):
                vals=[]
                for k in active:
                    seq=logs[case,k]
                    value={'recorded_messages':patterns[k]['delivered'][case],
                           'first_component_at_8':seq[7]['detector'],
                           'recorder_at_8':seq[7]['recorder'],
                           'recorder_at_12':seq[-1]['recorder']}[name]
                    vals.append(value)
                sets.setdefault(json.dumps(vals,sort_keys=True),set()).add(case)
            assert {frozenset(x) for x in sets.values()}=={frozenset(x) for x in partition}
    levels=stats['levels']
    assert levels['input_sequences']==2**9-2 and levels['stretched_copies']==3*(2**9-2)
    for bits,result in levels['examples'].items():
        r=record(list(map(int,bits)))
        assert result['rows']==r['rows'] and result['remaining']==r['since']
        assert result['changes']==string(row[1][0][1] for row in r['rows'])
        assert result['rises']==('0'+bits).count('01')
    assert levels['initial_high_record_when_preceded_by']=={'None':'1','0':'1','1':''}
    assert [r['contact'] for r in levels['interruption']]==['01110','01010','01010']
    print('All 672 saved steps, 56 table rows, message groups and level examples agree.')

def check_renewal():
    data=get('renewal')
    for field in ['ordinary','changed_first_delivery','ordinary_third_high']:
        by_pattern=data[field] if field!='ordinary_third_high' else {'001':data[field]}
        for pat,paths in by_pattern.items():
            for name,series in paths.items():
                assert len(series)==len(pat)
                seen=[]
                for i,period in enumerate(series):
                    prefix=list(map(int,pat[:i+1]))
                    source={'Either':max(prefix),'Both':min(prefix)}.get(name,prefix[-1])
                    assert period['source']==source and period['light']==prefix[-1]
                    sends=(i==0 or name in ('Every','Either','Both')
                           or (name=='Changes' and prefix[-1]!=prefix[-2]))
                    assert period['enabled']==sends
                    if sends:
                        flip=i==0 and field=='changed_first_delivery'
                        seen.append(source^int(flip))
                    assert period['delivered']==(seen[-1] if sends else None)
                    assert period['held']==seen[-1]
                    r=record(seen)
                    assert period['age']==r['ages'][0]
                    assert period['record']==[r['rows'],r['since']]
                    if field=='changed_first_delivery':
                        normal=data['ordinary'][pat][name][i]
                        assert normal['detector_steps']==period['detector_steps']
    assert data['ordinary_sequences_checked_by_length']=={str(i):2**i for i in range(1,9)}
    print('The renewal comparisons agree with the five stated connections.')

def check_counts():
    # Independently count acceptable families of reports avoiding every
    # containment of one response list in another, by inclusion and exclusion.
    for size,row in get('reports')['exhaustive'].items():
        n=int(size)
        m=2**n-1
        assert row['families']==2**m
        assert row['one_run_vs_two']==row['all_run_counts']==9*2**(m-n-2)
        assert row['every_independent_count']==2**(m-n)
        # Each failure forbids the inclusion of any field touching i but not j.
        forbidden=[{z for z in range(1,m+1) if z&(1<<i) and not z&(1<<j)}
                   for i,j in permutations(range(n),2)]
        count=0
        for removed in product((False,True),repeat=len(forbidden)):
            excludes=set().union(*(s for s,flag in zip(forbidden,removed) if flag))
            count+=(-1)**sum(removed)*2**(m-len(excludes))
        assert count==row['one_independent_event_vs_two']
    print('Independent counts of the qualifying families agree for three and four positions.')

def check_shutter():
    d=get('shutter')
    for name,case in d['examples'].items():
        assert min(r['lamp'].count(0) for r in case['histories'])==case['least_off']
        assert case['least_off']==int(name in ('One_continuous_read','Complete'))
        for r in case['histories']:
            assert all(r['registered'][t-1]==0 for t in case['light_origins'])
            assert sum(r['shutter'][t-1] for t in case['shutter_origins'])==1
            assert r['registered']==[x*y for x,y in zip(r['lamp'],r['shutter'],strict=True)]
    for key,study in d['partial'].items():
        n=int(key)
        expected={}
        for dark,flash,open_,closed in product(range(n+1),repeat=4):
            if max(dark+flash,closed+open_,flash+closed)>n:
                continue
            expected[','.join(map(str,(dark,flash,open_,closed)))]=list(
                range(max(0,dark+open_-n),n-flash+1))
        assert expected==study['possible_off_by_d_f_o_c']
        assert len(expected)==study['feasible_count_patterns']
        assert study['history_and_subset_cases']==16**n
    for n,sizes in d['common'].items():
        for s,item in sizes.items():
            assert item['families']==2**(int(n)*int(s))
            assert item['size_tuples']==(int(n)+1)**int(s)
    print('All shutter examples and every saved set of possible off counts agree with the proof.')

def check_again():
    d=get('again')
    def readings(word):
        return [list(map(int,pair)) for pair in word.split()]
    for key,comparison in d['examples'].items():
        for which in ('first','other'):
            note=comparison[which]
            history=readings(note['prior'])
            new=readings(note['input'])
            assert note['earlier_stretches']==('0'+string(v[0] for v in history)).count('01')
            # Determine all changes as positions, independently per contact.
            for h,last in ((history,'live'),(history+new,'after')):
                tracks=list(zip(*h))
                individual=[record(list(stream)) for stream in tracks]
                final_levels=[q['states'][0] for q in individual]
                lengths=[q['ages'][0] for q in individual]
                since=min(q['since'] for q in individual)
                assert note[last]==[final_levels,lengths,since,5]
                previous=0
                changes=[]
                for j,frame in enumerate(h,1):
                    before=h[j-2] if j>1 else [0]*len(frame)
                    differences=[[i,x,record(list(tracks[i][:j-1]))['ages'][0]]
                                for i,x in enumerate(frame) if x!=before[i]]
                    if differences:
                        changes.append([j-previous,differences])
                        previous=j
                assert changes==note['previous']+([] if last=='live' else note['written'])
        assert comparison['same_active']==(comparison['first']['live']==comparison['other']['live'])
        assert comparison['same_entry']==(comparison['first']['written']==comparison['other']['written'])
    for name,groups in d['externally_defined_questions'].items():
        def classify(h):
            count=('0'+h).count('01')
            high=h.endswith('1')
            if name=='rise':return high
            if name=='returned':return count>0,high
            if name=='at_least_two':return (2,False) if count>=2 else (count,high)
            return (3,False) if count>2 else (count,high)
        reference=defaultdict(set)
        for n in range(6):
            for word in product((0,1),repeat=n):
                x=string(word)
                reference[classify(x)].add(x)
        assert {frozenset(g) for g in groups}=={frozenset(g) for g in reference.values()}
    s=get('several')
    for w,group in s['exhaustive'].items():
        # All input vectors have a common age origin. For a selected low
        # contact of maximal age m the other contacts may have either level
        # with ages 1...m, apart from the single all-low equal-age case.
        w=int(w)
        bound=group['largest_current_length_in_groupings']
        assert group['input_histories']==sum(2**(w*n) for n in range(bound+2))
        longest=sum((2*m)**(w-1) for m in range(1,bound+1))
        expected={'always_low':w*(bound+1),
                  'previously_high':w*(bound+bound*(2*bound)**(w-1)-longest)}
        if w>1:
            expected['either']=w*(longest-bound)
        assert expected==group['low_contact_cases']
    print('Return examples, required distinctions and independent case counts agree.')

if __name__=='__main__':
    assert sha256((here/'original/sense.py').read_bytes()).hexdigest()==(
        'e3dc102ad23c10add13317c261960c5f9c79ce05c5dbff7b53885a595ebaa287')
    check_study()
    check_renewal()
    check_counts()
    check_shutter()
    check_again()
