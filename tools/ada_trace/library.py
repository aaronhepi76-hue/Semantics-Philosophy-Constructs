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
    for kind,inds in [('one',range(4)),('four',[7])]:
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
        'All four matched locations with a changed delivery at spacing one and the only immediate difference among 91 at spacing four. The list is deliberately selective.',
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
    for x in CASES:
        assert x['study'] in doc('memory/studies.json')
    return CASES

