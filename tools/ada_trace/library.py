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
        'A and B received the same marks as each other. Both wires were removed before a fresh act. Can the two memories kept in isolation determine which side A used after partnership?',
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
         'drive':'Comparison at S','firing':'Sites firing','write':'Added to NS',
         'last':'Last pulses','strength':'Final NS','later':'Later comparison at N',
         'answer':'North after South'},rows,['last'],'answer',
        textref('reports/detailed-video/README.md',15,35))
    b=obs('ada-detail/witness')
    rows=[]
    for name,title in [('normal','Ordinary'),('frozen','No writes'),
                       ('last_only','Last write only'),('cut','Wire cut')]:
        start='/propagation/outcomes_in_A_B_order_at_every_d/'+name+'/'
        for i in range(2):
            rows.append((title+' · '+'AB'[i],[b(start+k+'/'+str(i)) for k in
                                     ('final_visit','SW','W_drive','W_after_dark_S')]))
    add('write','ada-detail','Does a response leave a usable change?',
        'A disturbance can travel as a pulse. A stronger claim says the same event changes a response after the wires are removed and the pulses cleared.',
        'The downstream Ada. A and B are histories. The controls alter permission to write or remove a route.',
        'These rows give the shared outcomes for the selected distances 1, 2, 5 and 12. Strengths are in sixths.',
        'A single number can separate these cases without being the only thing used. The last-write control concerns this preparation.',
        {'fired':'Last visit','load':'SW strength','drive':'Comparison at W',
         'answer':'West after South'},rows,['fired'],'answer',
         textref('papers/where-the-picture-can-matter.md',34,40))
    a=obs('video-arrivals/matched_camera')
    rows=[]
    for kind,inds in [('one',range(4)),('four',range(91))]:
        for i in inds:
            d='/'+kind+'/addresses/'+str(i)+'/'
            rows.append(('('+str(a(d+'x')['v'])+', '+str(a(d+'y')['v'])+')',[
                a('/'+kind+'/spacing'),a(d+'changed_deliveries','positive'),
                a(d+'exposed','positive'),a(d+'different_firing_times','positive'),
                a(d+'changed_last'),a(d+'final_change_sixths','any nonzero'),
                a(d+'final_change_sixths'),a(d+'usable'),
                a(d+'changed_immediate_bits','positive')]))
    add('camera','video-arrivals','Can a physical change be unusable?',
        'For the NASA clip and its reversal the four brightness categories agree at each chosen centre. The recorded numbers themselves can differ.',
        'An examiner comparing two histories at the same address. Each row is a comparison. The two optical distances have different addresses.',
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
        'These include deliberate changes before selection. An empty list means no fit. A missing reference and a held destination are recorded values.',
        'A null reference can be enough for holding movement. Explaining why it was held would require more. These fields belong to different stages.',
        {'computed':'Originally computed','given':'Given to selector','register':'Reference at rail',
         'out':'First destination','back':'Second destination'},rows,['register'],'given',
        textref('machine/README.md',12,19))


def catalogue():
    CASES.clear()
    pair()
    screen()
    rail()
    more()
    wires()
    for c in CASES:
        if 'modes' not in c:
            context(c)
            for m in c['permissions'].values():
                for col in m['later']+m['outside']+m['permitted']:
                    assert col in c['columns']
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
    a=obs('wait-placement/placement')
    rows=[]
    for i in range(2):
        head='/comparisons/0/sides/'+str(i)+'/'
        rows.append(('Order '+'AB'[i],[a(head+'retained'),a(head+'received/AB/b'),
            a(head+'received/A/b'),a(head+'b_effect','char 4'),
            a('/other_use/inputs/'+str(i)+'/0'),a('/other_use/inputs/'+str(i)+'/1')]))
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
      'camera':('at comparison of two completed playbacks','','spacing arrived exposed fire end weight shift','now',
                'Relative changes between copies are available to the examiner alone. A short-test difference is a consequence of a usable difference.'),
      'rail':('as the rail accepts a reference','register','computed','out back',
              'The selector’s list precedes the delivery. The rail does not receive that list. Neither destination has been visited yet.'),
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
        c['permissions']['register']=dict(at='when a selector emits its reference',permitted=['given'],
                outside=['computed'],later=['out','back'],
                note='In the edited cases the selector uses a substituted list. The original computation may survive only in the examiner’s record.')
    if c['id']=='sender':
        c['permissions']['picked']=dict(at='while the timing rule selects an entry',permitted=['duration'],
              outside=['first','late','source'],later=['expr'],
              note='The timing relation and two ages are held fixed here. Neither the true source nor a future expression is supplied to the rule.')
    if c['id']=='arrival':
        c['permissions']['firing']=dict(at='in the step with a changed arrival',permitted=['light','incoming','drive'],
              outside=['tick'],later=['write','last','strength','later','answer'],
              note='These fields cover the light, deliveries and South’s internal comparison, not the other three internal comparisons.')
    if c['id']=='camera':
        c['sample']=[0,1,2,3,11]
        assert c['rows'][11]['name']=='(510, 458)'


def wires():
    # These are logical premises from the printed task, not measurements.
    path='papers/acting-together.md'
    raw=source(path).splitlines()
    rows=[]
    for i in range(4):
        line=15+i
        low,high,job=[x.strip() for x in raw[line-1].strip('|').split('|')]
        assert (low,high)==(('Low','High')[i//2],('Low','High')[i%2])
        def item(val,op):
            return dict(v=val,src=path,ptr='L'+str(line),op=op,raw=raw[line-1])
        x,y=int(low=='High'),int(high=='High')
        rows.append((low+' · '+high,[item(x,'Mark, high = 1'),item(y,'Word, high = 1'),
                     item(int('must differ' in job),'Required setting difference'),
                     item(int(x!=y),'Inequality of the inputs per line 9')]))
    add('switches','one-machine','Can two parts do what one reader can?',
        'One switch sees a mark. Another hears a word. A detector points right when their settings differ. Can it go right exactly when both readings are high?',
        'These four cases are the stated requirements of the earlier proof. They are not recordings of a trial.',
        '0 means low or left. 1 means high or right. Each part must use one fixed table of its private inputs. One part cannot hear the other unless the wiring explicitly permits it.',
        'A possible rule is an examiner’s construction. The earlier impossibility concerns independent commitments and the stated physical way the settings combine.',
        {'mark':'Mark','word':'Word','both':'Right for two highs','differ':'Right for unequal'},
        rows,['mark','word'],'both',textref(path,7,20),permissions={},
        modes={'split':dict(label='Two private switches',groups=[['mark'],['word']]),
               'shared':dict(label='Mark also reaches switch 2',groups=[['mark'],['word','mark']]),
               'pooled':dict(label='One reader gets both',groups=[['mark','word']])},
        jobs=['both','differ'])

