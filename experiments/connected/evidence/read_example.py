"""Read the two decisive comparisons from disk without importing a study module."""
from pathlib import Path
import gzip, json

HERE = Path(__file__).resolve().parent / 'records'

def rows(name):
    with gzip.open(HERE / (name+'.jsonl.gz'),'rt',encoding='utf-8') as data:
        return [json.loads(line) for line in data]

def pair(values):
    return ''.join(map(str,values))

conditions = rows('24-conditions')
formed = rows('24-formed')
after = rows('24-after')
print('Report pages 1 and 2. Each pair of digits describes one piece.')
assert formed[0] == formed[6]
for k in (0,6):
    assignments,i,j = conditions[k]
    used = formed[k]['members']['fixed']
    selection = after[k]['selected']
    print('Row',k,' | earlier',pair(assignments[i]),' | later',pair(assignments[j]),
          ' | received',pair(formed[k]['report']),' | used',used[0],
          'described by',pair(assignments[selection]))
    assert after[k]['outlets']['fixed']==after[0]['outlets']['fixed']
print('The entire formed records agree. The earlier pieces differ.\n')

print('Report page 6. Here each pair lists the two missing values x and y.')
saved = rows('27-saved')
staged = rows('27-acts')
results = rows('27-uses')
# In this calibration, frame 5 is the earlier second bit, frame 3 the later first.
position = 16*5 + 3
meaning={'?':'open','1':'agree','0':'differ','!':'inconsistent'}
for mask in (7,15):
    k = mask - 1
    r = saved[k]
    assert r['report']==[0,0] and r['mask']==mask
    pairs = [pair((assignments[i][1],assignments[j][0])) for i,j in r['saved']['exact']]
    print('Possible pairs',', '.join(pairs))
    for index in (3*k,3*k+2):
        assert staged[index]['index']==k
        value = staged[index]['receipt']
        assert value is None or value==1
        print('  ', 'no extra reading' if value is None else 'x = 1',
              ' | kept pairs', meaning[results[index]['exact'][position]],
              ' | earlier grouping', meaning[results[index]['grouped'][position]])
assert results[18]['exact']==results[42]['exact']
assert results[20]['exact'][position]=='0' and results[44]['exact'][position]=='?'
assert results[20]['grouped'][position]=='?'
print('Before delivery all 256 equality comparisons agree across the two cases.')
print('After delivery one case rules out agreement. The earlier grouping misses it.')

print('\nReport page 7. A sample retained over the second occasion.')
cases = {r['index']:r for r in json.loads((HERE/'28-cases.json').read_text())}
for k in (8,48,2,10,57):
    r = cases[k]
    _,kind,i,j,u,v = r['origin']
    lead = pair(r['row']['first'])
    tail = pair(r['row']['second'])
    before,old,new,restored = r['equality'][0]
    assert old==restored
    print('Row',k,kind,pair(assignments[i]),'then',pair(assignments[j]),
          ' | received',lead,tail,' | no sample',meaning[before],
          ' | old sample',meaning[old],' | current as old',meaning[new])
assert cases[2]['programs'][0][2]==cases[10]['programs'][0][1]
assert cases[8]['programs'][0][1]==cases[57]['programs'][2][1]
print('In row 2, using the current sample triggers the same acts as an intact row 10.')
print('In row 57, withholding some examples triggers the same acts as intact row 8.')
