"""Produce the short inspection copy from the saved records. No new trial."""
from pathlib import Path
import json
p=Path(__file__).resolve().parent
def read(f):return json.loads((p/(f+'.json')).read_bytes())
def show(x):return '  '.join(str(v) for v in x)
def place(i):return 'ABCD'[i]
def name(v):return {0:'quiet',1:'active',None:'unknown'}[v]
def arrive(h):
    for group in h:yield ' '.join(group)
print('COMPUTATIONAL SEMANTICS AND FABLE INQUIRY                  U137')
print('SELECTED RECORDS\n')
print('The headings and descriptions are mine. Each line of results below')
print('is prepared from the deposited records by evidence/selected.py.\n')
q=read('three')
print('1   After each delivery, in the three-record case\n')
print('    Arrived       Value     Held together       Waiting')
for k,v,x in q['main']['steps']:
    print('    %-13s %-9s %-19s %s'%(k,('yes' if v else 'no') if k=='C first' else name(v),
                  ' | '.join(arrive(x['formed'])),', '.join(x['waiting']) or 'none'))
print('\n    The letters on different sides of | have separate accounts.')
print('    Before the next word, fresh values were given to A, B and C.')
print('    The next case has A at one, B at zero and C at one.\n')
point=next(x for x in q['use'] if x['new']=={'A':1,'B':0,'C':1})
print('    Condition                Used       Word      Expected a third')
for k in ('as formed','interrupted','substitute','restore'):
    x=point['before'][k]
    print('    %-24s %-10s %-9s %s'%(k,', '.join(x['used']) or 'none',''.join(map(str,x['word'])) if x['word'] else 'open',
          {0:'no',1:'yes',None:'open'}[x['expectation']]))
print('    Then on the original connection a third occurred.\n' if point['actual'] else '    No third.\n')
print('2   A return to the earlier work without asking for a pair\n')
r=read('later_use')
for z in r['matched']:
    b=z['steps'][0]['prepared']
    if z['orders']!=['PYM','MPY'] or z['access']!='everyone' or b['focus']!=3:continue
    print('    Sheet',b['live']+1,'   A B C D =',' '.join(map(str,z['sheets'][b['live']])))
    for x in z['steps']:
        yf=x['prepared']
        if yf['request'] is not None:
            print('    Prepared a request. Did',place(z['fields'][yf['request']][0]),'come first?')
            print('    Later reply',('yes' if x['reply'] else 'no'))
        else:print('    Expected a third comparison?',('yes' if yf['forecast'] else 'no'))
    print('    Did it occur?',('yes' if z['result'] else 'no')+'\n')
print('3   Crossing two M connections after the original trials\n')
t=read('old_trials')['examples'][3]
print('    Original M at C’s trial   ',place(t['actual_m']))
print('    Reconstructed companion  ',place(t['final']['companion']))
print('    Judgement on old work    ',t['final']['state'])
print('    Old trial actually       ',t['did'])
print('    Old signs opened         ',show([place(k)+' '+name(v) for k,v in t['final']['read']]))
print('\n    Now a separate critic. Different trials may go differently.\n')
def log(rows):
    for item in rows:
        h=item['judgement']
        if h['prospect']:
            r,v=h['prospect']
            print('    Considered',', '.join(place(k)+' '+name(x) for k,x in v),'('+r+')')
            print('    Requested',place(h['request']))
            print('    Then received',name(item['reply']))
        else:
            print('    Judgement on the claim   ',h['state'])
            print('    Remaining M places for C ',show(map(place,h['possible'])))
            print('    What happened at C       ',h['old'])
for k in (18,21):
    row=read('review')['cases'][k]
    print('    One further report at a time' if row['single'] else '    A joint prospect is available')
    log(row['review']);print()
print('    One report at a time, checking the conclusion of stopping')
x=next(s for s in read('consequence')['cases'] if s['B']==s['D']==1 and
       not s['reversed'] and s['single'] and not s['objection_only'] and s['claim']=='consequence')
log(x['record']['log'])
print('\n4   The P fact came separately\n')
print('    F says a P came first. D is a second quiet P report.')
print('    Prior means F must follow a report of its own P.')
print('    Same means the same trial. Open means either is possible.\n')
print('    Receipt order   Prior    Bound    C with F    A with F    A with C')
for t in read('delivery')['examples'][:9]:
    h=t['results']
    print('    %-15s %-8s %-8s %-11s %-11s %s'%(' '.join(t['sequence']),
                 'yes' if t['requires_prior'] else 'no',t['bound'],h['CF'],h['AF'],h['AC']))
