"""Human-chosen questions, each measured value read from an archived record.

No experiment module is imported. Paths name the public research edition.
"""
import csv
import hashlib
import json
import re
from pathlib import Path
from functools import lru_cache

ROOT=Path(__file__).resolve().parents[2]
FILES={}
CASES=[]
@lru_cache(None)
def source(path):
    p=ROOT/path
    assert p.resolve().is_relative_to(ROOT) and p.is_file()
    data=p.read_bytes()
    FILES[path]=hashlib.sha256(data).hexdigest()
    return data.decode('utf-8')

@lru_cache(None)
def doc(path):
    if path.endswith('.csv'):
        return list(csv.reader(source(path).splitlines()))
    return json.loads(source(path))

def cell(path,selector,feature=None):
    """Small source projection. Paths never come from the user."""
    raw=doc(path)
    for name in selector.split('/')[1:]:
        raw=raw[int(name)] if type(raw) is list else raw[name]
    out=raw
    if feature:
        if feature.startswith('char '):
            assert type(raw) is str
            out=raw[int(feature.split()[1])]
        elif feature=='count':
            assert type(raw) is list
            out=len(raw)
        elif feature=='any':
            assert type(raw) is list
            out=bool(raw)
        elif feature=='changed':
            assert type(raw) is list and len(raw)==2
            out=raw[0]!=raw[1]
        elif feature=='any nonzero':
            out=any(int(x)!=0 for x in raw)
        elif feature.startswith('directions '):
            slot=int(feature.split()[1])
            out=sorted(set(x[slot] for x in raw))
        elif feature=='includes WW':
            out='WW' in raw
        elif feature=='positive':
            assert type(raw) is int
            out=raw>0
        else:
            raise ValueError(feature)
    return dict(v=out,src=path,ptr=selector,op=feature or 'value',raw=raw)

def obs(key):
    path='experiments/'+key.split('/')[0]+'/evidence/'+key.split('/')[1]+'.json'
    return lambda loc,feature=None:cell(path,loc,feature)

def textref(path,start,end):
    lines=source(path).splitlines()
    assert 0<start<=end<=len(lines)
    return dict(src=path,ptr=f'L{start}–{end}',raw='\n'.join(lines[start-1:end]))

def add(key,study,title,about,who,grant,limit,columns,rows,view,target,ref,**meta):
    assert key not in {c['id'] for c in CASES}
    assert len(set(columns))==len(columns)<=12 and len(rows)>1
    assert all(len(cells)==len(columns) for _,cells in rows)
    assert set(view).issubset(columns) and target in columns and target not in view
    CASES.append(dict(id=key,study=study,title=title,about=about,who=who,grant=grant,
                      limit=limit,columns=columns,rows=[dict(name=n,cells=dict(zip(columns,x)))
                              for n,x in rows],view=view,target=target,ref=ref,**meta))

def pair():
    a=obs('two-adas/histories')
    base='/comparisons/adjacent/'
    rows=[]
    for k in range(2):
        def part(mode,field,op=None):
            return a(base+'modes/'+mode+'/'+str(k)+'/'+field,op)
        rows.append((a(base+'words/'+str(k))['v'],[
            part('apart','cut'),part('AtoB','cut'),part('BtoA','cut'),
            part('both','steps/5/old','char 0'),part('both','steps/5/incoming','char 0'),
            part('both','cut','char 0'),part('both','fresh/levels'),
            part('both','fresh/fetched','char 0')]))
    add('partners','two-adas','What did the partner make possible?',
        'A and B each received the same six marks. In one version they could signal to each other. In another they worked separately. After both wires were removed, could the two bits they kept separately tell us which side A used after working together?',
        'A acts from its own final bit. Only the examiner sees the other preparations.',
        'Both start low. Both fresh levels are fixed at 0 and 1. A low bit selects left, a high bit right. A missing peer supplies zero.',
        'A pair of histories can defeat one proposed replacement. A claim about every one-bit design needs the separate three-condition argument.',
        {'apart':'Both bits when apart','ab':'Only A sends','ba':'Only B sends',
         'old':'A before mark 6','back':'Return to A at 6','here':'A after mark 6',
         'fresh':'Fresh levels','act':'Side A used'},rows,['apart'],'act',
        textref('papers/what-a-partner-can-preserve.md',49,66))
    b=obs('two-adas/intervene')
    samples=[]
    for k in (0,1):
        head='/adjacent/'+str(k)
        word=b(head+'/word')['v']
        for tag,name in [('baseline','Ordinary'),('conditions/3/observed','Return flipped'),
                         ('conditions/12/observed','Outward flipped'),
                         ('restore_return_alone','Return restored')]:
            pos=head+'/'+tag+'/'
            samples.append((word+' · '+name,[
                b(pos+'out'),b(pos+'via','char 0'),b(pos+'back'),b(pos+'cut','char 0'),
                b(pos+'after_cut','char 0')]))
    add('return','two-adas','Which delivery mattered to A?',
        'Compare the ordinary route with a change to one bit on its way out, a change on the way back and a restoration.',
        'A at mark 6, then A acting privately after disconnection.',
        'The intervention is made by the examiner. Ongoing outside levels and marks are held fixed within each word.',
        'The stored bit is nearer the answer than the return. Its fit cannot tell us how it got there. Read the edited and restored rows.',
        {'out':'At B, mark 5','old':'A before mark 6','back':'At A, mark 6',
         'after':'A after mark 6','act':'Side A used'},samples,['out'],'act',
        textref('reports/two-adas/README.md',56,66))


def screen():
    a=obs('ada-detail/one_place')
    rows=[]
    for tag,label in [('scrambled','Shuffled'),('continuous','Smooth')]:
        d='/'+tag+'/individual/0/'
        for j,v in enumerate(['A','B']):
            p='/'+tag+'/original/'+str(j)+'/'
            r=d+'receiver_S/'+str(j)+'/'
            rows.append((label+' '+v,[a(d+'receive_tick'),a(r+'direct'),a(r+'incoming'),
                  a(r+'drive'),a(r+'fired'),a(r+'added/1'),a(p+'last'),
                  a(p+'loads/1'),a(p+'drive_N'),a(p+'after/2')]))
    add('arrival','ada-detail','Can the last pulses tell us what survived?',
        'At (818,538), the only unequal wire input in each pair reached South. After darkness, with wires removed, South was lit and North received intermediate light.',
        'One centre in two HD films, smooth and reordered. N, E, S and W mark sites. A dash means silence.',
        'Only within a given order were all local light values matched across A and B. H, I and L mean high, intermediate and low. Strengths are in sixths.',
        'A later answer can differ at identical last pulses. The intervention record is needed to attribute an effect to a particular arrival.',
        {'tick':'Step of arrival','light':'Local light','incoming':'Incoming pulses',
         'drive':'Examiner’s value for S','firing':'Sites firing','write':'Added to NS',
         'last':'Last pulses','strength':'Final NS','later':'Later comparison at N',
         'answer':'North after South'},rows,['last'],'answer',
        textref('reports/detailed-video/README.md',15,35))
    b=obs('ada-detail/witness')
    rows=[]
    for name,title in [('normal','Ordinary'),('frozen','Stop after priming'),
                       ('last_only','Prime then last visit'),('cut','Wire cut'),('zero','No writes at all')]:
        start='/propagation/outcomes_in_A_B_order_at_every_d/'+name+'/'
        for i in range(2):
            rows.append((title+' · '+'AB'[i],[b(start+k+'/'+str(i)) for k in
                                     ('final_visit','SW','W_drive','W_after_dark_S')]))
    add('write','ada-detail','Does a response leave a usable change?',
        'A disturbance can travel as a pulse. A stronger claim says the same event changes a response after the wires are removed and the pulses cleared.',
        'A and B are histories. One control prevents new writes after the initial preparation. A separate control prevents every write, including the preparation.',
        'The recorded columns 1, 2, 5 and 12 lie 2, 3, 6 and 13 pixels from the changed pixel. Strengths are in sixths.',
        'After priming, SW strength can separate the original answers. Without the primer the same SW value can accompany opposite answers. Try removing just the two unprimed rows.',
        {'fired':'Last visit','load':'SW strength','drive':'Comparison at W',
         'answer':'West after South'},rows,['fired'],'answer',
         textref('papers/where-the-picture-can-matter.md',34,40))
    a=obs('video-arrivals/matched_camera')
    rows=[]
    for kind,inds in [('one',range(4)),('four',range(91))]:
        for i in inds:
            d='/'+kind+'/addresses/'+str(i)+'/'
            assert a(d+'available')['v']==4
            rows.append(('('+str(a(d+'x')['v'])+', '+str(a(d+'y')['v'])+')',[
                a('/'+kind+'/spacing'),a(d+'changed_deliveries','positive'),
                a(d+'exposed','positive'),a(d+'different_firing_times','positive'),
                a(d+'changed_last'),a(d+'final_change_sixths','any nonzero'),
                a(d+'final_change_sixths'),a(d+'usable'),
                a(d+'changed_immediate_bits','positive')]))
    add('camera','video-arrivals','Can a physical change be unusable?',
        'For the NASA clip and its reversal the four brightness categories agree at each chosen centre. The recorded numbers themselves can differ.',
        'An examiner comparing two histories at the same address. Each row is a comparison. The two optical distances have different addresses. Usable after dark is calculated from site availability and the six strength changes. All 95 have four available sites.',
        'All 95 locations with matching categories and a changed delivery in these two comparisons. The five-row extract deliberately keeps only the immediate difference at spacing four.',
        'A uniform change in all six strengths cancels from every local comparison once the pulses clear. These centres do not estimate how often this happens in other films.',
        {'spacing':'Pixel spacing','arrived':'Arrival differed','exposed':'On intermediate light',
         'fire':'Firing differed','end':'Last pulses differed','weight':'Any strength changed',
         'shift':'Six strength changes','possible':'Usable after dark','now':'Short test changed'},
        rows,['weight'],'possible',textref('reports/detailed-video/arrivals.md',38,49))

def rail():
    a=obs('private-inlets/movement')
    rows=[]
    for name,title in [('open','Two alternatives'),('conflicting','None fit'),
                       ('first','Ordinary, first'),('selection','Edited selection'),
                       ('second','Ordinary, second'),('restored','Restored')]:
        here='/'+name+'/'
        rows.append((title,[a(here+'result'),a(here+'supplied_to_selection'),
           a(here+'rail_receives/3'),a(here+'destinations/0'),a(here+'destinations/1')]))
    add('rail','private-inlets','What did the rail lose?',
        'The comparator supplies a list to a selector. The rail receives at most one reference. Could its register recover the list actually put to the selector?',
        'The rail gets positions, sign, amount and the reference. Positions, sign and amount agree throughout these six records.',
        'In these six records deliberate changes are made before selection. Transfer is faithful. The offer and reference are both displayed with positions numbered from one. An empty list means no fit. A missing reference and a held destination are recorded values.',
        'A null reference can be enough for holding movement. Explaining why it was held would require more. These fields belong to different stages.',
        {'computed':'Originally computed','given':'Given to selector','register':'Reference at rail',
         'out':'First destination','back':'Second destination'},rows,['register'],'given',
        textref('machine/README.md',12,19))


def packet():
    a=obs('private-inlets/movement')
    rows=[]
    for name,label in [('first','Unaltered'),('sealed','Edit delivery'),
                       ('selection','Edit offer'),('stored','Edit slot before use'),
                       ('between','Edit slot between uses'),('restored','Unaltered again')]:
        p='/'+name+'/'
        rows.append((label,[a(p+n) for n in ['supplied_to_selection','sent/3','rail_receives/3',
                   'use/first/value','destinations/0','use/last/value','destinations/1']]))
    add('packet','private-inlets','Is the received message the one that was sent?',
        'The sender can always send the same entry and yet the receiver can get a different one. Even when the same entry is reused, what it contains can change.',
        'The investigator can alter the offer, change a sealed transmission or replace the value held at a particular position. These are separate interventions.',
        'All seven positions, sign and amount agree in the original packets. Position numbers begin at one. The motor uses an outward destination then a return destination.',
        'The reference identifies a position. Holding that reference fixed does not freeze the value at that position.',
        {'given':'List offered','sent':'Reference sent','received':'Reference received',
         'first':'First value read','out':'First destination','again':'Second value read','back':'Second destination'},
         rows,['sent'],'received',textref('experiments/private-inlets/evidence/movement.py',38,60))


def catalogue():
    CASES.clear()
    pair()
    screen()
    rail()
    packet()
    more()
    wires()
    timetable()
    age_comparison()
    for c in CASES:
        if 'modes' not in c:
            context(c)
            for m in c['permissions'].values():
                for col in m['later']+m['outside']+m['permitted']:
                    assert col in c['columns']
        annotate(c)
        alphabets(c)
    index=json.loads((ROOT/'memory/studies.json').read_bytes())
    for x in CASES:
        assert x['study'] in index
    return CASES


def more():
    def table(path,row,col):
        return cell(path,'/'+str(row)+'/'+str(col))
    rows=[]
    for h,tag in enumerate(('saved-saved','saved-fresh','fresh-saved','fresh-fresh')):
        p='experiments/sampling/evidence/steps.csv'
        def at(t,f):
            idx=1+h*56+t
            assert doc(p)[idx][:2]==[tag,str(t)]
            return table(p,idx,f)
        rows.append((tag.replace('-',' · '),[at(28,8),at(37,8),at(28,9),at(37,9),
                     at(49,10),at(49,11),at(49,6),at(52,8)]))
    add('sample','sampling','Can identical replies change later sampling?',
        'A register reported zero and then one in each history. Later the device could collect a fresh signal before it was asked for one.',
        'The comparison worker got replies. The collector used a different record. Dates of origin are visible to the examiner.',
        'Each item in a row label says whether the reply was held from an earlier visit or freshly obtained. Fields labelled none are actual absences.',
        'A history of contact can alter a disposition without leaving the occasion legible to the recipient.',
        {'v1':'Reply at 28','v2':'Reply at 37','t1':'Origin of zero','t2':'Origin of one',
         'strength':'Strength at 49','input':'Input at 49','took':'Collected at 49','reply':'Reply at 52'},
        rows,['v1','v2'],'took',textref('experiments/sampling/README.md',11,20))
    rows=[]
    for n in (805,811,809):
        def data(f,col):
            p='experiments/late-reading/evidence/records/'+f+'.csv'
            line=1+n*(3 if f=='prepared' else 1)
            assert doc(p)[line][0]==f'{n:04}' and (f!='prepared' or doc(p)[line][1]=='same')
            return table(p,line,col)
        rows.append((f'Opening record {n:04}',[data('signals',1),data('signals',2),
             data('signals',6),data('prepared',3),data('prepared',4),data('outside',4)]))
    add('sender','late-reading','Does selecting an opening identify the source?',
        'Two openings occur. A reading from one reaches Ada after both. She uses a supplied timing relationship. E is earlier and L is later.',
        'Only the examiner has the outside record of the actual source. The receiver uses the signals and the length of a later test.',
        'These are three specific records from the same calibration condition. Each dot is a quiet tick. The expression was assembled for use.',
        'An operational assignment can be wrong by the examiner’s criterion. The machine need not have asserted which opening was the true source.',
        {'first':'Immediate signal','late':'Received signal','duration':'Test length',
         'picked':'Opening selected','expr':'Expression formed','source':'Actual source'},
        rows,['first','late','duration'],'source',textref('reports/late-reading/README.md',7,23))
    rows=[]
    path='experiments/four-adas/return/quiet.json'
    for name in ('P','Q'):
        def pick(field,op=None):
            return cell(path,'/'+name+'/'+field,op)
        rows.append(('Family '+name,[pick('original/sender_17'),pick('original/local_before_17/0'),
            pick('original/local_before_17/2'),pick('original/act'),pick('changed/act'),
            pick('elsewhere','any'),pick('changed_inheritance','any')]))
    add('family','four-adas','How far did a changed receipt matter?',
        'Only the signal reaching member 1 at step 17 was reversed within each family. Can a matching sender and memory value tell us whether another member was affected?',
        'The examiner compares two histories inside each of two prepared families of eight. The families themselves differ in more than one respect.',
        'The receiver has a storage value and two settings. The mark sequence and rule number are fixed in this comparison. Settings, unlike ordinary memory, can pass to descendants.',
        'Correlations between these two families do not isolate the causal effect of one setting. The changed receipt is the intervention within a family.',
        {'sender':'Sender at 17','memory':'Memory before 17','rule':'Response setting',
         'base':'Original final act','edit':'Edited final act','other':'Other receipts differed',
         'heir':'Inheritance changed'},rows,['sender','memory'],'other',
         textref('reports/ada-parts/README.md',26,34))
    a=obs('shared-motion/bypass')
    rows=[]
    for i,name in enumerate(('Extra at (3,0)','Extra at (2,1)')):
        start='/separate_lists/'+str(i)+'/'
        rows.append((name,[a(start+'options','directions 0'),a(start+'options','directions 1'),
                          a(start+'extra'),a(start+'options'),a(start+'options','includes WW')]))
    add('movement','shared-motion','Can both have moved west?',
        'The first destination can have received North or West, the second South or West. Are the two lists enough to decide which movements can occur together?',
        'The two local lists are calculated here from saved combinations. They are a proposed summary. A person reading both is given access to both lists.',
        'The cross-frame contacts are supplied. Each pair of letters records a permitted combination at the two designated destinations.',
        'A summary sufficient for one local use need not be sufficient for a joint use. This does not show Ada extracting object boundaries from raw light.',
        {'one':'First list','two':'Second list','extra':'Extra location','pairs':'Allowed pairs',
         'ww':'Both west possible'},rows,['one','two'],'ww',textref('reports/common-motion/README.md',48,52))
    trace_file='experiments/wait-placement/evidence/placement.json'
    # See placed() and other_use() in the archived source. The two
    # continuations share row positions only under these labels.
    placement=doc(trace_file)
    try:
        strict=placement['comparisons'][0]['name']=='strict'
    except (KeyError,IndexError,TypeError):
        strict=False
    try:
        other=placement['other_use']
        aligned=(strict and other['order']==['intact','blocked_at_B']
                 and other['word']==['BC','AB','?B'] and len(other['inputs'])==2
                 and all(type(row) is list and len(row)==2 for row in other['inputs']))
    except (KeyError,IndexError,TypeError):
        aligned=False
    def a(ptr,feature=None):
        # A missing projection is neither a zero nor an observed null. Keep
        # the row and its address available for the named project review.
        try:
            item=cell(trace_file,ptr)
        except (KeyError,IndexError,TypeError,ValueError):
            item=dict(v=None,raw=None,src=trace_file,ptr=ptr,op='value',
                      issue='Missing record at the stated location')
        if feature or '/received/' in ptr:
            raw=item['raw']
            item['op']=feature or 'value'
            if not isinstance(raw,str) or not re.fullmatch('[01]{5,}',raw):
                item['v']=None
                item['issue']=item.get('issue','Expected a binary sequence through round five')
            elif feature:
                assert feature=='char 4'
                item['v']=raw[4]
        return item
    rows=[]
    for i in range(2):
        head='/comparisons/0/sides/'+str(i)+'/'
        retention=a(head+'retained')
        controls=[a('/other_use/inputs/'+str(i)+'/'+str(j)) for j in range(2)]
        if not strict:
            retention['issue']='The named strict comparison is unavailable.'
        if not aligned:
            for control in controls:
                control['issue']='The other continuation requires the strict orders, BC AB ?B and intact followed by blocked at B.'
        rows.append(('Order '+'AB'[i],[retention,a(head+'received/AB/b'),
            a(head+'received/A/b'),a(head+'b_effect','char 4'),*controls]))
    add('waits','wait-placement','Can identical responses hide different dependencies?',
        'Two orders give the same intact sequence at B. Blocking a particular earlier delivery changes which later responses depend on it.',
        'An examiner contrasts intact and blocked histories. The ordinary recipient cannot inspect the comparison.',
        'At round five use the fifth bit, starting from the left. A different closing sequence gives the separate comparisons in the last two columns. Positive values fire.',
        'The sign of a comparison under the changed sequence and the observed effect under the original sequence answer different questions.',
        {'retained':'Four retained values','intact':'Intact B sequence','blocked':'Blocked B sequence',
         'effect':'Changed at round 5','normal':'Other use, intact','edit':'Other use, blocked'},
        rows,['intact'],'effect',textref('reports/return-after-time/README.md',5,16))


def context(c):
    """Permissions for a specified decision, never inferred from row order."""
    spec={
      'partners':('before the fresh private act','here fresh','apart ab ba old back','',
                  'The isolated bits belong to a proposed replacement. The mark-6 deliveries are already past. A uses the linked bit and fresh levels.'),
      'return':('before A acts after disconnection','after','out old back','',
                'A receives the return before this point. No copy of the return is fed directly to the later outlet.'),
      'arrival':('at the post-dark North response','strength later','tick light incoming drive firing write last','',
                 'The strength is one term in the later comparison. The comparison itself is already a calculation inside North. Neither one represents an independent copy of the movie.'),
      'write':('when West responds after dark','load drive','fired','',
               'The earlier firing has cleared. Only the table contributes history to the test. The comparison is a derived quantity.'),
      'camera':('at comparison of two completed playbacks','','spacing arrived exposed fire end weight shift now','',
                'The examiner calculated both flags. At these 95 fully available centres usable means exactly a nonuniform shift. The short test is also calculated from the completed films. A fit using the shift recovers a definition.'),
      'rail':('as the rail accepts a reference','register','computed','out back',
              'The selector’s list precedes the delivery. The rail does not receive that list. Neither destination has been visited yet.'),
      'uses':('at the two later attachments','kept ageE ageL','','usedL',
              'The receiver has its set and both ages. The edits are later comparisons. Keep asks a new question about hypothetical reports.'),
      'access':('in the examiner’s proposed order of reading','','sent first again','',
                'These three entries occur at different stages. The reader is examining saved records. Keeping the sent entry past release requires a surviving copy. Try the Plan tab with and without this permission.'),
      'packet':('after the transmission but before release','','given sent','first out again back',
                'The examiner compares the two ends of a delivery. The sender cannot consult a later intervention on the sealed message.'),
      'sample':('as the collector responds on step 49','strength input','v1 v2 t1 t2','reply',
                'Earlier replies belong to the comparison worker. The dates come from the examiner. No later reply was available to the collector.'),
      'sender':('at the receiver after the reading','duration picked expr','first late','',
                'The two streams were received over time. An entire replay is a generous examiner grant. Measured duration, selected entry and expression belong to successive operations, not a source report.'),
      'family':('in a comparison of the two lives','','sender memory rule','base edit heir',
                'The examiner sees both lives. Opposite final acts need not establish a changed delivery anywhere else.'),
      'movement':('in a proposed summary before joint use','one two','extra pairs','',
                  'These two lists are deliberately granted to a single proposed reader. The original movement procedure need not store them.'),
      'waits':('in a comparison of round five','','retained intact blocked normal edit','',
               'The examiner has the intact and blocked histories and the rival use. A recipient in a single history lacks their contrast.'),
    }
    label,local,other,late,detail=spec[c['id']]
    c['access']=dict(at=label,permitted=local.split(),outside=other.split(),later=late.split(),note=detail)
    checks=[*local.split(),*other.split(),*late.split(),c['target']]
    assert set(checks)==set(c['columns']) and len(checks)==len(c['columns'])
    c['permissions']={c['target']:c.pop('access')}
    if c['id']=='rail':
        c['permissions']['out']=dict(at='at the first rail release',permitted=['register'],
                outside=['given','computed'],later=['back'],
                note='The packet also carries a fixed set of positions, direction and amount. The return trip is later.')
        c['permissions']['register']=dict(at='when the rail receives a faithfully transferred reference',permitted=['given'],
                outside=['computed'],later=['out','back'],
                note='The selector takes the offered list. These six entries assume an unchanged transfer. See the separate packet comparison for an edit after selection.')
    if c['id']=='packet':
        c['permissions']['sent']=dict(at='when the offer reaches the selector',permitted=['given'],
            outside=[],later=['received','first','out','again','back'],
            note='The selector sends the sole entry of the offered list in these rows.')
        c['permissions']['out']=dict(at='on the first release',permitted=['received','first'],
            outside=['given','sent'],later=['again','back'],
            note='The scalar value read on release is a result of following the reference. The original packet supplies the fixed offset.')
        c['permissions']['back']=dict(at='across the rail on its second release',permitted=['received','again','out'],
            outside=['given','sent','first'],later=[],
            note='The reference and the current slot value reach different parts. The motor starts at the first destination and reads that position when it receives the next target. Its position can affect the route. The new target comes from the second read. The original read is not separately retained here.')
        c['motor']=textref('experiments/private-inlets/evidence/wider.py',54,67)
        for row in c['rows']:
            x=row['cells']['out']
            motor=cell(x['src'],'/'+x['ptr'].split('/')[1]+'/use/last/route/2')
            assert motor['v']['part']=='motor' and int(motor['v']['symbol'])==x['v']
    if c['id']=='sender':
        c['permissions']['picked']=dict(at='while the timing rule selects an entry',permitted=['duration'],
              outside=['first','late','source'],later=['expr'],
              note='The timing relation and two ages are held fixed here. Neither the true source nor a future expression is supplied to the rule.')
    if c['id']=='arrival':
        c['permissions']['firing']=dict(at='in the step with a changed arrival',permitted=['light','incoming'],
              outside=['tick','drive'],later=['write','last','strength','later','answer'],
              note='Direct light and incoming pulses are local. The archived value for South was calculated separately by the examiner. High light or an incoming pulse at intermediate light bypasses that comparison in the scalar procedure. The earlier internal state is omitted here.')
    if c['id']=='camera':
        c['sample']=[0,1,2,3,11]
        assert c['rows'][11]['name']=='(510, 458)'


# Exact assertions from one four-row table, indexed by their position.
# An unfamiliar sentence leaves the reading open.
SWITCH_ASSERTIONS=(
    {'The low response of the first part equals the low response of the second':0},
    {'That same first response equals the high response of the second':0},
    {'The high response of the first equals the low response of the second':0},
    {'The two high responses must differ':1,
     'The two high responses must be unequal':1,
     'The two high responses must agree':0,
     'The two high responses must be equal':0,
     'It is false that the two high responses must differ. They must agree.':0})

def wires():
    # These are logical premises from the printed task, not measurements.
    path='papers/acting-together.md'
    raw=source(path).splitlines()
    rows=[]
    for i in range(4):
        line=15+i
        low,high=('Low','High')[i//2],('Low','High')[i%2]
        text=raw[line-1] if line<=len(raw) else ''
        parts=[x.strip() for x in text.strip().split('|')]
        located=len(parts)==5 and parts[0]==parts[-1]=='' and parts[1:3]==[low,high]
        def item(val,op):
            entry=dict(v=val,src=path,ptr='L'+str(line),op=op,raw=text)
            if not located:
                entry.update(v=None,issue='Could not identify the expected switch row')
            elif val is None:
                entry['issue']='Unrecognised requirement in this row'
            return entry
        x,y=int(low=='High'),int(high=='High')
        setting=SWITCH_ASSERTIONS[i].get(parts[3]) if located else None
        rows.append((low+' · '+high,[item(x,'Mark, high = 1'),item(y,'Word, high = 1'),
                     item(setting,'Required setting difference'),
                     item(int(x!=y),'Inequality of the inputs per line 9')]))
    add('switches','one-machine','Can two parts do what one reader can?',
        'One switch sees a mark. Another hears a word. A detector points right when their settings differ. Can it go right exactly when both readings are high?',
        'These four cases are the stated requirements of the earlier proof. They are not recordings of a trial.',
        '0 means low or left. 1 means high or right. Each part must use one fixed table of its private inputs. One part cannot hear the other unless the wiring explicitly permits it.',
        'A possible rule is an examiner’s construction. The earlier impossibility concerns independent commitments and the stated physical way the settings combine.',
        {'mark':'Mark','word':'Word','both':'Right for two highs','differ':'Right for unequal'},
        rows,['mark','word'],'both',dict(src=path,ptr='L7–20',raw='\n'.join(raw[6:20])),permissions={},
        modes={'split':dict(label='Two private switches',groups=[['mark'],['word']]),
               'shared':dict(label='Mark also reaches switch 2',groups=[['mark'],['word','mark']]),
               'pooled':dict(label='One reader gets both',groups=[['mark','word']])},
        jobs=['both','differ'])


def annotate(c):
    """A small declared argument comes with each question. We check only its
    data premises. Narrative interpretations and scope are open to criticism.
    """
    case=c['id']
    c['extras']={}
    c['checks']=[]
    def extra(k,label,evidence):
        c['extras'][k]=dict(label=label,cell=evidence)
    def step(label,explanation,*clauses):
        # A clause compares two measured values or one value with a literal.
        # A check is a conjunction of its clauses.
        c['checks'].append(dict(label=label,note=explanation,tests=[list(x) for x in clauses]))
    def compare(lhs,rhs,op='='):
        return (op,lhs,rhs)
    def eq(a,b):return compare(a,b)
    def ne(a,b):return compare(a,b,'≠')
    def val(a,b):return ('is',a,b)
    if case=='partners':
        step('Both isolated records agree','Even a reader given both of these surviving bits would get the same pair twice.',
             eq('0.apart','1.apart'),eq('0.fresh','1.fresh'))
        step('A receives different returns in the same local condition',
             'The last mark is low in each word. Compare A before it arrives and then the bits sent by B.',
             eq('0.old','1.old'),ne('0.back','1.back'))
        step('The next private acts differ','By this time both links are gone. The earlier connection changed what A retained.',
             ne('0.here','1.here'),ne('0.act','1.act'))
        step('Neither original one-way preparation preserves this difference',
             'This compares these rules on these two histories. A redesigned one-way arrangement has different permissions.',
             eq('0.ab','1.ab'),eq('0.ba','1.ba'))
        c['see']='return'
    if case=='return':
        for k,t in [(0,'100110'),(4,'101010')]:
            def loc(j,f):return str(k+j)+'.'+f
            step(t+' · Reverse only the return',
                 'The earlier delivery and A’s old bit stay fixed. The private act changes.',
                 eq(loc(0,'out'),loc(1,'out')),eq(loc(0,'old'),loc(1,'old')),
                 ne(loc(0,'back'),loc(1,'back')),ne(loc(0,'act'),loc(1,'act')))
            step(t+' · Restore just the return after changing the outward delivery',
                 'The changed outward delivery remains. Restoring the return restores the act.',
                 ne(loc(0,'out'),loc(2,'out')),ne(loc(0,'act'),loc(2,'act')),
                 eq(loc(2,'out'),loc(3,'out')),ne(loc(2,'back'),loc(3,'back')),eq(loc(0,'back'),loc(3,'back')),
                 eq(loc(0,'act'),loc(3,'act')))
        c['see']='partners'
    if case=='arrival':
        c['derived']=textref('experiments/ada-detail/evidence/one_place.py',103,107)
        c['firingRule']=textref('experiments/sensing-reorganised/evidence/field.py',50,54)
        c['promotion']=textref('experiments/ada-detail/evidence/witness.py',51,54)
        a=obs('ada-detail/one_place')
        for t,key in [('scrambled','shuffled'),('continuous','smooth')]:
            h='/'+t+'/'
            extra(key+'light',key+' · Matching brightness values',a(h+'identical_direct_bytes'))
            extra(key+'bit',key+' · Unequal incoming bits',a(h+'differing_arrival_bits'))
            extra(key+'ok',key+' · Restored histories',a(h+'restored_both_histories'))
            for j in ('0','1'):
                for name,field in [('swap','single_incoming_bit_swapped'),('cut','live_incoming_cut_for_one_tick')]:
                    extra(key+name+j,key+' · '+name+' · '+'AB'[int(j)],
                          a(h+'individual/0/'+field+'/'+j+'/after/2'))
        step('One changed delivery, equal local light',
             'This address was chosen after viewing earlier results. There are four sites and 33 pictures in each movie.',
             val('@shuffledlight',132),val('@shuffledbit',1),ne('0.incoming','1.incoming'),
             eq('0.light','1.light'),eq('0.drive','1.drive'))
        step('The change survived the last identical pulses',
             'On the reordered pair the North–South link and the disconnected later response differ.',
             ne('0.firing','1.firing'),ne('0.write','1.write'),ne('0.strength','1.strength'),
             eq('0.last','1.last'),ne('0.answer','1.answer'))
        step('Exchanging the one delivery exchanged the answers',
             'The stored intervention exchanges the unequal incoming bit. A and B are compared with their opposite partners.',
             ne('0.answer','1.answer'),eq('0.answer','@shuffledswap1'),eq('1.answer','@shuffledswap0'))
        step('Cut and restoration agree with that route',
             'On a single-tick cut both answers agree with A. After reopening the recorded histories return.',
             eq('@shuffledcut0','0.answer'),eq('@shuffledcut1','0.answer'),
             ne('0.answer','1.answer'),val('@shuffledok',True))
        step('In smooth playback a changed receipt leaves firing unchanged',
             'South was forced high. One arrival can matter under one set of conditions and have no effect under another.',
             val('@smoothlight',132),val('@smoothbit',1),eq('2.light','3.light'),
             ne('2.incoming','3.incoming'),eq('2.firing','3.firing'),eq('2.answer','3.answer'))
        c['see']='write'
    if case=='write':
        c['derived']=textref('experiments/ada-detail/evidence/witness.py',212,221)
        for col in [1,2,5,12]:
            extra('distance'+str(col),'Column '+str(col)+' · distance',obs('ada-detail/witness')('/propagation/normal/'+str(col)+'/distance'))
        step('Which columns were recorded?','The altered pixel lies one step further away than the column number.',
             *(val('@distance'+str(col),col+1) for col in [1,2,5,12]))
        step('The ordinary histories separate','The last visit writes different amounts and a later answer differs.',
             ne('0.fired','1.fired'),ne('0.load','1.load'),ne('0.answer','1.answer'))
        step('Prevent further writing after priming','The same difference in current firing no longer produces different later answers.',
             eq('0.fired','2.fired'),eq('1.fired','3.fired'),ne('2.fired','3.fired'),
             ne('0.load','1.load'),ne('0.answer','1.answer'),
             eq('2.load','3.load'),eq('2.answer','3.answer'))
        step('Allow the last write after the same priming','The later distinction returns.',
             eq('2.answer','3.answer'),eq('2.fired','4.fired'),eq('3.fired','5.fired'),
             eq('2.load','3.load'),ne('4.load','5.load'),eq('4.answer','0.answer'),
             eq('5.answer','1.answer'),ne('4.answer','5.answer'))
        step('Break the route','This cut removes the last-visit distinction as well.',
             ne('0.fired','1.fired'),ne('0.answer','1.answer'),
             eq('6.fired','7.fired'),eq('6.answer','7.answer'))
        step('Drop even the priming writes','The same zero strength can now lead to a different answer.',
             val('3.load',0),eq('3.load','9.load'),ne('3.drive','9.drive'),ne('3.answer','9.answer'))
        c['see']='arrival'
    if case=='rail':
        step('Different alternatives, same reference',
             'Two possible entries and no possible entry both lead to an empty reference.',
             val('0.given',[4,7]),val('1.given',[]),val('0.register',None),val('1.register',None))
        step('Holding is possible in either case',
             'The recorded absence of a destination is an outcome, not a missing data cell.',
             val('0.out',None),val('1.out',None),val('0.back',None),val('1.back',None))
        step('Changing only the offered list changes the destination',
             'The comparison still returned the original list. The supplied replacement reached the selector.',
             eq('2.computed','3.computed'),ne('2.given','3.given'),ne('2.register','3.register'),ne('2.out','3.out'))
        step('Restoration recovers the earlier use','The original first and second destinations return.',
             ne('2.given','3.given'),ne('2.out','3.out'),ne('2.back','3.back'),
             eq('2.given','5.given'),eq('2.out','5.out'),eq('2.back','5.back'))
        for i,name in enumerate(['open','conflicting','first','selection','second','restored']):
            extra('sent'+str(i),'Reference sent · '+c['rows'][i]['name'],obs('private-inlets/movement')('/'+name+'/sent/3'))
        step('All six references arrived as sent','Transfer is faithful in these six cases. An edited transmission belongs to the next case.',
             *(eq('@sent'+str(i),str(i)+'.register') for i in range(6)))
        c['see']='packet'
    if case=='uses':
        step('Four retained sets meet one pair of ages',
             'The responses to changing the two entries exhibit all four combinations. A report of either use on demand would need four messages in these rows alone.',
             *(eq('0.'+k,str(i)+'.'+k) for k in ['ageE','ageL'] for i in [1,2,3]),
             *(ne(str(i)+'.kept',str(j)+'.kept') for j in range(4) for i in range(j)),
             *(val(str(i)+'.used'+k,v) for i,pair in enumerate([(False,False),(True,True),(False,True),(True,False)])
                         for k,v in zip('EL',pair)))
        step('The retained preparation does not by itself settle either use',
             'Changing the age of L can change its use with E’s age fixed. Changing the age of E can change its use with L’s age fixed.',
             eq('1.kept','5.kept'),eq('1.ageE','5.ageE'),ne('1.ageL','5.ageL'),ne('1.usedL','5.usedL'),
             eq('1.kept','9.kept'),eq('1.ageL','9.ageL'),ne('1.ageE','9.ageE'),ne('1.usedE','9.usedE'))
        c['see']='sender'
    if case=='access':
        step('What can distinguish the two changed messages?',
             'The two reads agree between an edit to the delivery and an edit to the offer. What was sent distinguishes them.',
             eq('1.first','2.first'),eq('1.again','2.again'),ne('1.sent','2.sent'),ne('1.kind','2.kind'))
        step('The first read is needed for one pair',
             'Changing the slot before or between uses produces a different first value.',
             eq('3.sent','4.sent'),eq('3.again','4.again'),ne('3.first','4.first'),ne('3.kind','4.kind'))
        step('The second read is needed for another pair',
             'An edit between uses can change just the second of the two readings.',
             eq('0.sent','4.sent'),eq('0.first','4.first'),ne('0.again','4.again'),ne('0.kind','4.kind'))
        step('Check the cases beyond the original six',
             'A different ordinary preparation and a change to its unused slot both give the same triple as the earlier altered offer. An opposite change to the offer recovers the first ordinary triple.',
             *(eq(str(i)+'.'+k,str(j)+'.'+k) for i,j in [(2,6),(2,7),(0,8)] for k in ['sent','first','again']),
             ne('2.kind','6.kind'),ne('2.kind','7.kind'),ne('0.kind','8.kind'))
        c['see']='packet'
    if case=='packet':
        step('An edit between sending and receiving',
             'The same offer produced the same transmission. The two receipts differ, as do the first destinations.',
             eq('0.given','1.given'),eq('0.sent','1.sent'),ne('0.received','1.received'),ne('0.out','1.out'))
        step('The same receipt reached by a different route',
             'The edited offer and the edited transmission lead to the same receipt. The two transmissions differ.',
             ne('1.given','2.given'),ne('1.sent','2.sent'),eq('1.received','2.received'),eq('1.out','2.out'),eq('1.back','2.back'))
        step('The same reference can reach a different value',
             'With an edit between uses the first act agrees and the second differs.',
             eq('0.received','4.received'),eq('0.first','4.first'),eq('0.out','4.out'),
             ne('0.again','4.again'),ne('0.back','4.back'))
        step('An edit before the first use changes both reads',
             'Changing slot 4 before both uses changes both destinations at the same reference.',
             val('0.received',4),eq('0.received','3.received'),ne('0.first','3.first'),
             ne('0.again','3.again'),ne('0.out','3.out'),ne('0.back','3.back'))
        c['see']='rail'
    if case=='movement':
        step('Both individual lists agree','The entries are the separate projections of each complete list of pairs.',
             eq('0.one','1.one'),eq('0.two','1.two'))
        step('The joint possibilities differ','One combination is allowed in only one drawing.',
             ne('0.pairs','1.pairs'),ne('0.ww','1.ww'))
        c['see']='switches'
    if case=='sender':
        step('Same received record, different source','The origin differs in the outside account while the selected entry and expression agree.',
             eq('0.first','1.first'),eq('0.late','1.late'),eq('0.duration','1.duration'),
             ne('0.source','1.source'),eq('0.picked','1.picked'),eq('0.expr','1.expr'))
        step('The timing change changes the use','The sender remains fixed while the later duration changes.',
             eq('0.source','2.source'),ne('0.duration','2.duration'),ne('0.picked','2.picked'),ne('0.expr','2.expr'))
        c['see']='rail'
    if case=='family':
        step('A changed act in each family','The ordinary and edited acts differ in both pairs.',
             ne('0.base','0.edit'),ne('1.base','1.edit'))
        step('The later consequences differ','Only one family shows other changed deliveries and altered inheritance.',
             val('0.other',False),val('1.other',True),val('0.heir',False),val('1.heir',True))
        c['see']='partners'
    if case=='sample':
        step('The answers to both requests agree','The first two histories differ in when the second answer was collected.',
             eq('0.v1','1.v1'),eq('0.v2','1.v2'),ne('0.t2','1.t2'))
        step('What is collected next differs','The connection and the next act at 49 differ before the later reply.',
             ne('0.strength','1.strength'),ne('0.took','1.took'),ne('0.reply','1.reply'))
        step('The strength alone need not give the history','Two different histories agree on the retained value and subsequent sampling.',
             ne('1.t1','2.t1'),ne('1.t2','2.t2'),eq('1.strength','2.strength'),eq('1.took','2.took'))
        c['see']='arrival'
    if case=='waits':
        step('The intact records match','The order of retention differs, but the entire observed sequence agrees.',
             ne('0.retained','1.retained'),eq('0.intact','1.intact'))
        step('An intervention separates the routes','The fifth responses depend differently on the earlier delivery.',
             eq('0.intact','1.intact'),ne('0.blocked','1.blocked'),val('0.effect','0'),val('1.effect','1'))
        step('A different continuation reverses the verdict','Only the first order crosses zero on this second use.',
             eq('0.intact','1.intact'),ne('0.blocked','1.blocked'),val('0.effect','0'),val('1.effect','1'),
             val('0.normal','1/420'),val('0.edit','-1/210'),val('1.normal','1/420'),val('1.edit','22/105'))
        c['see']='write'
    if case=='camera':
        c['derived']=textref('experiments/video-arrivals/evidence/matched_camera.py',87,92)
        active=next(i for i,r in enumerate(c['rows']) if r['name']=='(504, 455)')
        other=next(i for i,r in enumerate(c['rows']) if r['name']=='(506, 457)')
        a,b=str(active)+'.',str(other)+'.'
        step('A uniform change can leave no usable difference',
             'At (381,525) the final change is the same on all six links.',
             val('0.shift',[-24]*6),val('0.weight',True),val('0.possible',False))
        step('The same spacing can admit opposite answers',
             'Two records omitted from the five-row extract defeat the simple spacing rule.',
             eq(a+'spacing',b+'spacing'),ne(a+'possible',b+'possible'))
        step('One short test can miss a usable change','At (504,455), even the set of short tests missed the local difference.',
             val(a+'possible',True),val(a+'now',False))
        c['see']='arrival'
    if case=='switches':
        c['see']='movement'


def alphabets(c):
    """Explicit ranges admitted for gaps, never inferred from hidden values."""
    texts=['0','1']
    bit=[0,1]
    yes=[False,True]
    tags={
        'partners':dict(apart=['00','01','10','11'],ab=['00','01','10','11'],
                        ba=['00','01','10','11'],old=texts,back=texts,here=texts,act=['L','R']),
        'return':dict(out=bit,old=texts,back=bit,after=texts,act=['L','R']),
        'camera':dict(spacing=[1,4],arrived=yes,exposed=yes,fire=yes,end=yes,weight=yes,possible=yes,now=yes),
        'arrival':dict(answer=['N','-']),
        'write':dict(answer=bit),
        'sender':dict(source=['E','L'],picked=['E','L']),
        'movement':dict(ww=yes),
        'waits':dict(effect=texts),
        'family':dict(base=bit,edit=bit,rule=bit,other=yes,heir=yes),
        'sample':dict(v1=texts,v2=texts),
        'rail':dict(register=[None,*range(1,8)])}
    if c['id'] not in tags:
        return
    c['domains']=tags[c['id']]
    for name,values in c['domains'].items():
        assert all('issue' in row['cells'][name] or any(type(v) is type(row['cells'][name]['v']) and v==row['cells'][name]['v']
                   for v in values) for row in c['rows'])
    if c['id']=='rail':
        c['gapsource']=textref('experiments/private-inlets/evidence/recipient.py',87,95)
        c['gaprange']=textref('experiments/private-inlets/evidence/wider.py',86,92)
        c['numbering']=textref('experiments/private-inlets/evidence/movement.py',10,11)
        assert all(len(row['cells']['given']['v'])<=2 and
                   set(row['cells']['given']['v']).issubset({4,7}) for row in c['rows'])
        assert all(len(doc(row['cells']['register']['src'])[row['cells']['register']['ptr'].split('/')[1]]
                            ['rail_receives'][0])==7 for row in c['rows'])

def timetable():
    a=obs('private-inlets/movement')
    path='experiments/private-inlets/evidence/movement.py'
    rows=[]
    for i,(name,line,label,where) in enumerate([
        ('first',65,'Ordinary','No change'),
        ('sealed',74,'Delivery edited','Message edited before receipt'),
        ('selection',75,'Offer edited','Offer edited before transmission'),
        ('stored',71,'Slot edited early','Slot edited before first release'),
        ('between',73,'Slot edited later','Slot edited between releases'),
        ('restored',87,'Ordinary again','No change'),
        ('second',66,'Other preparation','No change'),
        ('stored_other',72,'Slot edited on other preparation','Slot edited before first release'),
        ('reverse_selection',76,'Offer edited on other preparation','Offer edited before transmission')]):
        case=textref(path,line,line)
        assert '("'+name+'",' in case['raw']
        case.update(v=where,op='Investigator’s category of the supplied edit')
        rows.append((label,[a('/'+name+'/'+key) for key in
                     ['sent/3','use/first/value','use/last/value']]+[case]))
    add('access','private-inlets','Which reading can wait?',
        'Five kinds of preparation left three records each. A reader can inspect two of them. Could seeing the first answer change which other record it needs? Open Plan.',
        'The examiner uses the five instruction categories to design a reader. When consulted it cannot see which row it is in or the answer. The fields come from three stages.',
        'The first case and the restoration count as one kind. The original six records leave out three alternative preparations shown under Records. Adding even one of them can defeat the original plan.',
        'The two-reading result concerns just the original six records and requires continued access to what was sent. The larger set contains opposite demands for identical triples. The rail did not have the examiner’s information.',
        {'sent':'Entry sent','first':'First value read','again':'Second value read','kind':'Which operation was altered'},
        rows,['sent','first','again'],'kind',textref(path,63,88),initialSkip=[6,7,8])

def age_comparison():
    path='experiments/late-reading/evidence/pairs/later.csv'
    data=doc(path)
    assert data[0][6:13]==['immediate','received','sent','links','words','edit_E','edit_L']
    def read(line):
        row=data[line-1]
        immediate,received,_,links,words,edit_e,edit_l=row[6:13]
        ticks=lambda s:[i for i,x in enumerate(s) if x!='.']
        e,l=ticks(immediate)
        arrival,returned=ticks(received)
        assert returned-arrival==4 and e<l<arrival
        used=words!=edit_e,words!=edit_l
        assert ('E' in links,'L' in links)==used
        return row[2],arrival-e,arrival-l,*used
    # Preserve the list of all matching lines, including duplicate traces.
    groups={}
    for line in range(2,len(data)+1):
        groups.setdefault(read(line),[]).append(line)
    assert len(data)-1==5832 and len(groups)==345
    whole=[[*k,v] for k,v in groups.items()]
    rows=[]
    for off in (0,6,8,13):
        for first in (40,688,1012,1660):
            line=first+off
            kept,a,b,e,l=read(line)
            def projected(cols,feature,value):
                raw=[data[line-1][i] for i in cols]
                return dict(src=path,ptr=f'/{line-1}/'+','.join(str(x) for x in cols),
                            raw=raw,op=feature,v=value)
            prefix='Tick of first delayed reply minus tick of '
            cells=[cell(path,f'/{line-1}/2'),
                   projected((6,7),prefix+'first opening',a),
                   projected((6,7),prefix+'second opening',b),
                   projected((10,11),'Expression list changed on editing the first entry',e),
                   projected((10,12),'Expression list changed on editing the second entry',l)]
            assert cells[0]['v']==kept
            rows.append((f'Line {line}',cells))
    add('uses','late-reading','What if we learn the use only later?',
        'A delayed value meets two entries. Editing each entry separately shows which affected the expression. In Keep, compare a known use with preserving the ability to report either one.',
        'The recipient kept the ages shared across two earlier examples. Later it attached entries and formed expressions. The separate edits and the request for a report belong to the examiner.',
        'E is the first opening and L the second in the later episode. Each age counts ticks until receipt. “–” in the retained set denotes no common age. All pulse journeys here take four ticks.',
        'The report concerns use of an entry. Neither a retained age nor a change to an expression identifies the true outside source. Keep also offers the full restricted grid.',
        {'kept':'Ages kept','ageE':'Age of E','ageL':'Age of L','usedE':'Did E matter?','usedL':'Did L matter?'},
        rows,['kept','ageE','ageL'],'usedE',
        textref('experiments/late-reading/README.md',67,81),
        defaults=dict(before=['kept'],after=['ageE','ageL'],uses=['usedE','usedL'],budget=1,full=False),
        whole=whole,derived=textref('experiments/late-reading/evidence/two_openings.py',45,57),
        promotion=textref('experiments/late-reading/evidence/two_openings.py',89,111),
        firingRule=textref('experiments/late-reading/evidence/receiver.py',30,46))
