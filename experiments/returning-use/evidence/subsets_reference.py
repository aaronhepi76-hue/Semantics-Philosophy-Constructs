"""Independent four-site replay of every-receipt, joint-effect and split, 8f83f78.

Supply the preparation, one receipt manipulation, a fixed word and any named
diagnostic interruption. Only previous pulses and current pair weights enter
the field. Test exact reads, tables, restoration and future signs, including
the rival possibility that intact activity at 14 suffices for B's change.
Predictions below are never used as inputs to the field.
"""
import json
from fractions import Fraction
from itertools import combinations, product

sites = 'ABCS'
edges = [''.join(p) for p in combinations(sites, 2)]
subsets = ['-', 'A', 'B', 'AB']
zero = (0,)*6
# Sixth-units are exact for response groups of sizes 2, 3 and 4.
def show(xs):
    return [str(Fraction(k, 6)) for k in xs]

def pair(q, a, b):
    return q[edges.index(''.join(sorted((a,b))))]

def total(q, a):
    return sum(k for e,k in zip(edges,q) if a in e)

def d(q, a, cue):
    return sum(total(q,a) - 3*pair(q,a,b) for b in cue if b != a)

def xza(q):
    return (d(q,'B','C'), d(q,'B','A'), d(q,'A','C'))

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))

# Each event is (state after contact, conditional records). State = (q,pulses).
def contact(state, text, n, block='', silence='', omit=''):
    q,p = state
    high,_,mid = text.partition('?')
    assert set(high).isdisjoint(mid) and set(high+mid) <= set(sites)
    active = set(high)
    reads = []
    for a in mid:
        r = d(q, a, '' if a in block else p)  # block all arrivals locally
        yes = r > 0 and a not in silence
        reads.append([n,a,str(Fraction(r,6)),int(yes)])
        if yes:
            active.add(a)
    m = len(active)
    pulse = ''.join(sorted(active))
    after = tuple(k + (6//(m-1) if a in active and b in active and a+b != omit else 0)
                  for (a,b),k in zip(edges,q))
    return (after,pulse), reads

def run(start, word, edits=None, first=1):
    events = []
    state = start
    for n,text in enumerate(word.split(), first):
        event = contact(state,text,n,**(edits or {}).get(n,{}))
        events.append(event)
        state = event[0]
    return events

def reads(events):
    return [r for _,rr in events for r in rr]

def pack(events):
    (q,p),_ = events[-1]
    return dict(q=show(q), p=p, xza=show(xza(q)), reads=reads(events),
                pulses=' '.join(pulse or '-' for (_,pulse),_ in events))

def alter(word, changes):
    w = word.split()
    for n,part in changes.items():
        w[n-1] = part
    return ' '.join(w)

prep = 'ABC SC A ?S S?AB'
ordinary = 'C C?B C S?A BC SAB A S?B SAB AC'
long = 'C S?B C C?B C S?A C C?S B C?A S C?A C B?A AS S?B AB BC'
short = 'C C?B C S?A BC AC?S SAB A S?B A AB?S'
cross = {'7':{7:'S'}, '9':{9:'C'}, '7+9':{7:'S',9:'C'},
         '8':{8:'C'}, '14':{14:'C?A'}, '8+14':{8:'C',14:'C?A'}}
words = {'regular':ordinary,'18':long,'11':short,
         **{k:alter(long,v) for k,v in cross.items()}}
diagnostics = {
    'mute8':(long,{8:dict(silence='S')}),
    'noCS':(long,{8:dict(omit='CS')}),
    'mute14':(long,{14:dict(silence='A')}),
    'block14':(long,{14:dict(block='A')}),
    'noAB':(long,{14:dict(omit='AB')}),
    'noAB_low16':(alter(long,{16:'S'}),{14:dict(omit='AB')}),
    'high16':(alter(long,{16:'SB'}),{}),
    'probe_CS':(alter(long,{9:'AC?S',10:'?B'}),{}),
    'probe_noCS':(alter(long,{9:'AC?S',10:'?B'}),{8:dict(omit='CS')}),
}
# Examiner's expectations in half-units. First word only.
pred18 = {2:[-1,-1,1,1], 4:[-1,-1,3,3], 6:[-1,1,-1,1], 8:[-4,0,0,2],
          10:[-1,3,-1,0], 12:[2,-4,2,-3], 14:[-5,-1,-5,3], 16:[1,1,1,-1]}
pred11 = {2:[-1,-1,1,1], 4:[-1,1,-1,1], 6:[-2,6,-4,3], 9:[0,0,4,1],
          11:[1,-8,5,-3]}
failed = []
def check(label,value,want):
    if value != want:
        failed.append([label,value,want])

def expected(word, nums):
    return [[n,s,str(Fraction(nums[n],2)),int(nums[n]>0)]
            for n,t in enumerate(word.split(),1) for s in t.partition('?')[2]]

def predict(name,h,word):
    col = subsets.index(h)
    i,j = int('A' in h),int('B' in h)
    if name == 'regular':
        return expected(word,{2:2*j-1,4:2*i-1,8:4*j-3*i*j})
    m = {n:values[col] for n,values in (pred11 if name=='11' else pred18).items()}
    if name in ('7','7+9'):
        m[8] = 0
    if name in ('9','7+9'):
        m.update({10:4*i-1,12:2-6*i+3*i*j,14:4*i-5,16:1})
    if name in ('14','8+14','mute14','block14','noAB'):
        m[16] = 1
    if name == 'block14':
        m[14] = 0
    if name == 'probe_CS':
        m.update({9:-2,10:1,12:-1,14:-1,16:1})
    if name == 'probe_noCS':
        m.update({9:2,10:0,12:-4,14:2,16:-1})
    r = expected(word,m)
    for row in r:
        if name == 'mute'+str(row[0]):
            row[-1] = 0
    return r

def planned_gain(name,h):
    i,j = int('A' in h),int('B' in h)
    base = tuple(6*x for x in (1,1,1+i,1+j,1+j,0))
    t = (3*i if name=='11' else 6*i*j if name in ('18','7','8') else 0)
    cs = 6*i*j*(int(name in ('9','14'))-int(name in ('7','8')))
    return add(base,(t,-t,0,0,-t,t+cs))

diag_triples = {'mute8':[-1,-4,9],'noCS':[-1,-4,9],
                'mute14':[-1,2,7],'block14':[-1,2,7],'noAB':[-1,2,7],
                'noAB_low16':[-3,0,7],'high16':[1,-2,9]}
# Difference from the joint intact 18-contact table, in whole units.
diag_delta = {'mute8':(0,0,0,0,0,-1),'noCS':(0,0,0,0,0,-1),
              'mute14':(-1,0,0,0,1,0),'block14':(-1,0,0,0,1,0),
              'noAB':(-1,0,0,0,1,0),'noAB_low16':(-1,0,0,0,0,0),
              'high16':(0,0,0,0,1,0),
              'probe_CS':(-1,1,0,0,1,0),
              'probe_noCS':(0,Fraction(1,2),Fraction(1,2),0,0,Fraction(-1,2))}
diag_delta = {k:tuple(x*6 for x in r) for k,r in diag_delta.items()}

def certify(rounds):
    # First step of the common word is forced C. For each conditional input,
    # its drift under another copy of a proposed period must preserve its sign.
    for first in range(1,len(rounds)):
        for length in (1,2):
            if first+2*length > len(rounds):
                continue
            q = rounds[first-1][-1][0][0]
            m = sub(rounds[first+length-1][-1][0][0],q)
            if min(m)<0 or any([state[1] for state,_ in rounds[k]] !=
                   [state[1] for state,_ in rounds[k+length]]
                   for k in range(first,len(rounds)-length)):
                continue
            slopes = []
            for events in rounds[first:first+length]:
                for n,a,r,bit in reads(events):
                    drift = d(m,a,events[n-2][0][1])
                    slopes.append(drift)
            bits = [row[3] for events in rounds[first:first+length] for row in reads(events)]
            if all(delta >= 0 if bit else delta <= 0 for delta,bit in zip(slopes,bits)):
                return dict(first=first+1,length=length,gain=show(m),slopes=show(slopes))
    return None

def trajectory(start,word,edits=None):
    rounds = [run(start,word,edits)]
    for _ in range(11):
        rounds.append(run(rounds[-1][-1][0],ordinary))
    return rounds

def examine(name,h,start,word,rounds):
    key = name+'/'+h
    q,p = rounds[0][-1][0]
    if h in subsets:
        check(key+'/reads',reads(rounds[0]),predict(name,h,word))
        if name in words:
            gain = planned_gain(name,h)
            check(key+'/last pulses',p,('AC' if name=='regular' else
                        ('AB' if 'A' in h else 'ABS') if name=='11' else 'BC'))
        else:
            gain = add(planned_gain('18',h),diag_delta[name])
            if name in diag_triples:
                check(key+'/xza',show(xza(q)),show(3*v for v in diag_triples[name]))
        check(key+'/gain',show(sub(q,start[0])),show(gain))
    x,z,a = xza(q)
    for n,events in enumerate(rounds[1:],2):
        b,u = int(x>0),int(a>0)
        late = z+6*b+3
        g = int(late>0)
        check(key+'/read'+str(n),reads(events),expected(ordinary,{2:Fraction(x,3),
              4:Fraction(a,3),8:Fraction(late,3)}))
        if name in words and h in subsets:
            awake = ('B' in h and (h!='AB' or name in ('regular','9','14','7+9','8+14')))
            check(key+'/bits'+str(n),[b,u,g],[int(awake and n%2),int('A' in h),int(awake)])
        x,z,a = x-12*b+6*g,z+6*(b+g),a+6*u
        check(key+'/next'+str(n),show(xza(events[-1][0][0])),show((x,z,a)))
    proof = certify(rounds)
    check(key+'/certificate',proof is not None,True)
    return dict(rounds=[pack(r) for r in rounds[:5]],period=proof)

initial = {}
starts = {}
low_starts = {}
for h in subsets:
    withheld = ''.join(s for s in 'AB' if s not in h)
    history = run((zero,''),prep,{5:dict(block=withheld)})
    low = run((zero,''),alter(prep,{5:'S?'+h.strip('-')}))
    starts[h] = history[-1][0]
    low_starts[h] = low[-1][0]
    check('low/'+h,starts[h]==low[-1][0],True)
    check('prep/'+h,reads(history),[[4,'S','1',1]]+
          [[5,a,str(int(a in h)),int(a in h)] for a in 'AB'])
    initial[h] = dict(block=pack(history),low=pack(low))
silent = run((zero,''),'ABC ? A ?S S?AB')
check('silent',reads(silent),[[4,'S','0',0],[5,'A','0',0],[5,'B','0',0]])
initial['silent'] = pack(silent)

cases = {}
raw = {}
for name,word in words.items():
    cases[name] = {}
    for h,start in starts.items():
        rr = trajectory(start,word)
        check(name+'/'+h+'/low',trajectory(low_starts[h],word)==rr,True)
        raw[name,h] = rr
        cases[name][h] = examine(name,h,start,word,rr)
        baseline = raw['regular',h]
        q,p = rr[0][-1][0]
        ref = baseline[0][-1][0][0]
        same = q == ref
        check(name+'/'+h+'/forced C',rr[1][0][0]==baseline[1][0][0],same)
        check(name+'/'+h+'/entire boundary',rr[0][-1][0]==baseline[0][-1][0],name=='regular')
        check(name+'/'+h+'/x',xza(q)[0],xza(ref)[0])
        if name in ('18','11','7+9','8+14'):
            check(name+'/'+h+'/rows',[total(q,a) for a in sites],[total(ref,a) for a in sites])
        if same:
            check(name+'/'+h+'/future',rr[1:]==baseline[1:],True)
        cases[name][h]['change'] = show(sub(q,ref))
        cases[name][h]['after_C'] = rr[1][0][0]==baseline[1][0][0]
        cases[name][h]['totals'] = show(total(q,a) for a in sites)
for h in subsets:
    check('both words, same later pulses/'+h,
          [[s[1] for s,_ in r] for r in raw['18',h][1:]],
          [[s[1] for s,_ in r] for r in raw['11',h][1:]])
    check('both words, same later numbers/'+h,
          [reads(r) for r in raw['18',h][1:]]==[reads(r) for r in raw['11',h][1:]],'A' not in h)
negative = {name:examine(name,'silent',silent[-1][0],word,trajectory(silent[-1][0],word))
            for name,word in words.items() if name in ('regular','18','11')}

edits_out = {}
for name,(word,edits) in diagnostics.items():
    rr = trajectory(starts['AB'],word,edits)
    raw[name,'AB'] = rr
    edits_out[name] = dict(word=word,edit=edits,**examine(name,'AB',starts['AB'],word,rr))
    if name in diag_triples:
        onset = next((n for n,r in enumerate(rr[1:],2) if reads(r)[0][3]),None)
        check(name+'/onset',onset,{'mute8':None,'noCS':None,'noAB_low16':4,'high16':2}.get(name,3))
        edits_out[name]['first_B2'] = onset

def joint(name):
    return raw[name,'AB']

# Cancel response or gain separately, then restore the missed increment or
# reinstate the contact from its identical prefix. Confirm all suffix states.
restores = {}
for n,omission,loss in [(8,'noCS','mute8'),(14,'noAB','mute14'),(14,'noAB','block14')]:
    ref,off,quiet = (joint(k)[0] for k in ('18',omission,loss))
    q,p = off[n-1][0]
    qr,pr = ref[n-1][0]
    check(loss+'/same table',q==quiet[n-1][0][0],True)
    check(loss+'/different pulse',p!=quiet[n-1][0][1],True)
    check(loss+'/flushed',quiet[n:]==off[n:] and joint(loss)[1:]==joint(omission)[1:],True)
    gap = sub(qr,q)
    check(loss+'/unit',gap,tuple(6*int(e==('CS' if n==8 else 'AB')) for e in edges))
    reinstated = run(quiet[n-2][0],' '.join(long.split()[n-1:]),first=n)
    repaired = run((add(q,gap),p),' '.join(long.split()[n:]),first=n+1)
    check(loss+'/response restored',reinstated==ref[n-1:],True)
    check(loss+'/gain restored',repaired==ref[n:],True)
    restored = trajectory(repaired[-1][0],ordinary)
    check(loss+'/later',restored[:11]==joint('18')[1:],True)
    restores[loss] = dict(step=n,pulse=[pr,quiet[n-1][0][1],p],unit=show(gap),
                          merged_at=n+1,merged_q=show(off[n][0][0]),merged_p=off[n][0][1],
                          replay_matches=reinstated==ref[n-1:],repair_matches=repaired==ref[n:])
for loss in ('mute8','noCS'):
    check(loss+'/later reads',[reads(r) for r in joint(loss)[1:]]==[reads(r) for r in joint('18')[1:]],True)
    check(loss+'/later first',reads(joint(loss)[0])[4:]==reads(joint('18')[0])[4:],True)
# Restoring one manipulation at a time in the 14/16 square.
for word,edits,target in [(alter(long,{16:'S'}),{},'18'),
                          (alter(long,{16:'SB'}),{14:dict(omit='AB')},'noAB')]:
    rr = trajectory(starts['AB'],word,edits)
    check(target+'/one change',rr[0][-1][0]==joint(target)[0][-1][0] and rr[1:]==joint(target)[1:],True)

probes = {}
for word,want in [('BC A ?B',[1,-2]),('A ?C',[-1,2]),('B ?A',[3,0])]:
    probes[word] = {}
    for name,value in zip(('18','11'),want):
        start = raw[name,'A'][0][-1][0]
        result = run(start,word)
        check(name+'/'+word,reads(result),expected(word,{len(word.split()):value}))
        check(name+'/'+word+'/flushed',run((start[0],''),word)==result,True)
        probes[word][name] = pack(result)

# Hypothetical boundary changes only. Enumerate on the allowed half-grid,
# without choosing a different ordinary contact sequence within a field run.
admissible = []
for changes in product((0,3,6),repeat=4):
    ok = True
    for h,t in zip(subsets,changes):
        q,p = raw['regular',h][0][-1][0]
        q = add(q,(t,-t,0,0,-t,t))
        one = run((q,p),ordinary)
        two = run(one[-1][0],ordinary)
        b = int(h=='B')
        ok &= [r[-1] for r in reads(one)+reads(two)] == [0,int('A' in h),b,b,int('A' in h),b]
    if ok:
        admissible.append(show(changes))
check('assignments',len(admissible),6)
print(json.dumps(dict(source='8f83f78',edges=edges,sites=sites,subsets=subsets,words=words,
                      initial=initial,cases=cases,negative=negative,diagnostics=edits_out,
                      restored=restores,probes=probes,admissible=admissible,failures=failed),
                 separators=(',',':')))
