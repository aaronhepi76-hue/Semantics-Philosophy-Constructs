#!/usr/bin/env python3
"""Q2 r2. Run with python3 -ISB check.py STUDY_ROOT. No study imports."""
import ast
from collections import Counter, defaultdict
import gzip
from hashlib import sha256
from itertools import permutations, product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Assertions must be enabled')
root = Path(sys.argv[1])
files = root / 'records'
old = (root / 'history/sample_v1.py').read_text()
new = (root / 'sample.py').read_text()
assert old.split('def audit(')[0] == new.split('def audit(')[0]
assert old.split("if __name__")[1] == new.split("if __name__")[1]
# These guard the source order inspected by hand. They cannot date executions.
defs = {node.name: node for node in ast.parse(new).body if isinstance(node, ast.FunctionDef)}
def in_order(source, *markers):
    pos = 0
    for marker in markers:
        pos = source.index(marker, pos) + len(marker)
in_order(ast.get_source_segment(new, defs['hold']),
         'sample=Holding(original.piece,basic)', 'first=early(original,u,contact)',
         'complete.hear(first)', 'control.hear(first)', 'del original',
         'current=Holding(tapes[j],basic)', 'second=later(current,v,contact)',
         'precise=complete.join(second)', 'poorer=control.join(second)',
         'saved=(precise,grouped,poorer,precise)',
         'slots=(None,sample.expose(B,contact),current.expose(B,contact),sample.expose(B,contact))')
in_order(ast.get_source_segment(new, defs['freeze']), 'machine.hear(w,b)', 'build(tapes,',
         'shared=demonstrations(True,contact)', 'reverse=hold(', '==reverse',
         'stage(links,b,register,parts,frames)', "deposit('28-acts")
in_order(new.split('if __name__')[-1], '=freeze()', '=finish(', 'audit(')
print('Examiner change leaves preparation, composition, contact and main code unchanged.')

def verify(tag, rows, stream=True):
    if stream:
        name = '28-' + tag + '.jsonl.gz'
        raw = gzip.decompress((files / name).read_bytes())
        intended = ''.join(json.dumps(x, sort_keys=True, separators=(',', ':'))+'\n' for x in rows).encode()
    else:
        name = '28-' + tag + '.json'
        raw = (files / name).read_bytes()
        intended = (json.dumps(rows, sort_keys=True, indent=2)+'\n').encode()
    assert intended == raw, (name, 'payload differs')
    print(name, len(rows), sha256(raw).hexdigest()[:16])

def reduced(word, rules):
    while True:
        prior = word
        for rule in rules:
            word = word.replace(rule, '')
        if prior == word:
            return word

def balanced(word):
    opens = []
    for c in word:
        if c.islower():
            opens.append(c)
        elif not opens or opens.pop().upper() != c:
            return False
    return not opens

# Recreate 340 contacts from the granted law, without reading the earlier file.
stock = []
short = {''.join(w): balanced(w) for n in range(1,5) for w in product('abAB', repeat=n)}
for word, yes in short.items():
    if yes and reduced(word, stock):
        stock.append(word)
    assert yes == (not reduced(word, stock))
assert len(short) == 340 and set(stock) == {'aA', 'bB'}
parts = ('aaB', 'abA', 'baB', 'bbA')
assert tuple(reduced('aA'+p[0]+'bB'+p[1:]+'aA', stock) for p in parts) == parts
bits = tuple(product(range(2), repeat=2))
pairs = tuple(product(range(4), repeat=2))
columns = tuple(product(range(2), repeat=4))
def spelling(k, p):
    prefix = ''.join('ab'[(k >> n) & 1] for n in reversed(range(5)))
    return 'aaaaaaaaab'+prefix+'b'+p+'BBBBBBBBBB'
letters = [[spelling(k,p) for k in range(2,18)] for p in parts]
def law_replies(reg):
    # Generate the apparatus grammar and check that whole-word deletion
    # and the designated external truth table agree on all 72 settings.
    allcols = (*zip(*reg), *columns)
    table = {spelling(k,p): col[i] for k,col in enumerate(allcols) for i,p in enumerate(parts)}
    grammar = [*stock, *(w for w,b in table.items() if b)]
    assert len(table) == 72 and not (short.keys() & table.keys())
    assert all((not reduced(w,grammar)) == bit for w,bit in table.items())
    assert all((not reduced(w,grammar)) == bit for w,bit in short.items())
    return table

def possibilities(reg, first, second, shared):
    # Existential elimination of switch values, independent of visits.
    a,s = first
    b,t = second
    def may(x,y):
        if s > x or t > y:
            return False
        if shared:
            return not (s and t) and bool(s or t or not (x and y))
        return True
    return tuple((i,j) for i,j in pairs if reg[i][0]==a and reg[j][1]==b
                 and may(reg[i][1],reg[j][0]))

def group(edges):
    # The two projections can be multiplied here only if all edges touch
    # one connected component. Check this separately for each observed set.
    component = {edges[0]}
    while True:
        touched = {e for e in edges if any(e[0]==a or e[1]==b for a,b in component)}
        if touched == component:
            break
        component = touched
    assert component == set(edges)
    return tuple(sorted(product({a for a,b in edges},{b for a,b in edges})))

cal, history, heard, programs = [], [], [], []
tables = []
catalogue = {}
hits = defaultdict(set)
for s,reg in enumerate(permutations(bits)):
    table = law_replies(reg)
    tables.append(table)
    actual = [tuple(table[spelling(k,p)] for k in (0,1)) for p in parts]
    assert tuple(actual) == reg
    for kind in ('shared','free'):
        shared = kind == 'shared'
        settings = ((0,0),(1,1)) if shared else bits
        visits = []
        trials = []
        for i,j in pairs:
            a,x = actual[i]
            y,b = actual[j]
            for u,v in settings:
                first,second = (a,x*u),(b,y*(1-v))
                trials.append((i,j,u,v,first,second))
                hits[s,kind,first,second].add((i,j))
                visits.append((i,j,first,second))
            if shared:
                visits.extend(visits[-2:])
        assert len(visits)==64
        cal.append(dict(kind=kind,law=s,parts=parts,register=actual,visits=visits))
        for i,j,u,v,first,second in trials:
            exact = possibilities(reg,first,second,shared)
            limited = possibilities(reg,first,second,True)
            assert (i,j) in exact and set(exact)==hits[s,kind,first,second]
            for panel,answer in ((visits,exact),(cal[2*s]['visits'],limited)):
                for order in (panel,reversed(panel)):
                    prefix = [(a,b,g) for a,b,f,g in order if f==first]
                    assert {(a,b) for a,b,g in prefix if g==second}==set(answer)
            if first[1]==second[1]==0:
                assert {(reg[a][1],reg[b][0]) for a,b in exact} == set(bits[:3] if shared else bits)
            alternatives = exact,group(exact),limited,exact
            slots = None,actual[i][1],actual[j][1],actual[i][1]
            history.append((s,kind,i,j,u,v))
            heard.append(dict(first=first, second=second, saved=alternatives, slots=slots))
            row = []
            for candidate in alternatives:
                choices = []
                for late in slots:
                    edges = tuple((a,b) for a,b in candidate if late in (None,reg[a][1]))
                    choices.append(catalogue.setdefault(edges,len(catalogue)))
                assert choices[1]==choices[3]
                row.append(choices)
            assert row[0]==row[3]
            programs.append(row)
assert len(history)==2304
words = [[(letters[i],letters[j]) for i,j in edges] for edges in catalogue]
for label,data in [('calibration',cal),('conditions',history),('received',heard),
                   ('words',words),('acts',programs)]:
    verify(label,data)

# Each expression's truth mask across 16x16 settings is a 256-bit integer.
def mask_for(i,j):
    return sum(1 << (16*a+b) for a,left in enumerate(columns)
               for b,right in enumerate(columns) if left[i]==right[j])
masks = {p:mask_for(*p) for p in pairs}
def profile(edges):
    one = zero = 0
    for edge in edges:
        one |= masks[edge]
        zero |= ~masks[edge]
    return ''.join('!10?'[((one >> k)&1) + 2*((zero >> k)&1)] for k in range(256))
profiles = [profile(edges) for edges in catalogue]
contacts = []
for s,table in enumerate(tables):
    used = {word for row in programs[96*s:96*(s+1)] for handoff in row for code in handoff
            for comparison in words[code] for side in comparison for word in side}
    assert len(used)==64 and used==set().union(*letters)
    contacts.append(sorted((word,table[word]) for word in used))
    for i,side in enumerate(letters):
        assert tuple(table[w] for w in side)==tuple(col[i] for col in columns)
verify('contact',contacts)
answers = [[[profiles[code] for code in block] for block in row] for row in programs]
verify('answers',answers)

counts = defaultdict(Counter)
local = defaultdict(Counter)
examples = []
old_failures = []
fixed = 16*5 + 3
regs = list(permutations(bits))
positions = set()
for n,(s,kind,i,j,u,v) in enumerate(history):
    reg = regs[s]
    x,y = reg[i][1],reg[j][0]
    indices = tuple(columns.index(tuple(c[q] for c in reg)) for q in (1,0))
    positions.add(indices)
    at = indices[0]*16 + indices[1]
    truth = str(int(x==y))
    precise,coarse,limited,restored = answers[n]
    assert precise==restored and precise[0]==coarse[0]
    for block in answers[n]:
        assert block[1]==block[3]
    for k in (0,1):
        # Check every forced value against the realized history.
        assert all(symbol in ('?',str((masks[i,j]>>idx)&1)) for idx,symbol in enumerate(precise[k]))
        assert precise[k][at] in ('?',truth)
        if precise[k][fixed] not in ('?',truth):
            old_failures.append((n,s,indices,k,precise[k][fixed],truth))
    if (x,y,u,v)==(1,0,0,0):
        assert precise[0][at]==coarse[1][at]=='?'
        assert precise[1][at]==('0' if kind=='shared' else '?')
    stats = Counter({'cases':1,'different immediate acts':int(programs[n][0][0]!=programs[n][1][0]),
                     'grouped changed late result':int(precise[1]!=coarse[1]),
                     'grouped lost equality':int(precise[1][at]!=coarse[1][at])})
    if precise[1][at]!=coarse[1][at]:
        assert precise[1][at]=='0' and coarse[1][at]=='?'
    for tag,answer in [('new sample',precise[2]),('limited visits',limited[1])]:
        stats[tag+' changed profile'] = int(answer!=precise[1])
        stats[tag+' contradiction'] = int(answer[at]=='!')
        stats[tag+' wrong forced equality'] = int(answer[at] in '01' and answer[at]!=truth)
    counts[kind].update(stats)
    local[s,kind].update(stats)
    if s==0 and (i,j,u,v) in {(1,0,0,0),(0,1,0,0),(1,1,0,0),(1,2,0,1)}:
        examples.append(dict(index=n,origin=history[n],row=heard[n],programs=programs[n],
                             equality=[''.join(answer[at] for answer in block) for block in answers[n]]))
assert len(positions)==24 and old_failures[0][:3]==(112,1,(6,3))
for s in range(24):
    for kind,expected in [('shared',(4,8,4,0,0)),('free',(0,6,8,4,4))]:
        t=local[s,kind]
        assert tuple(t[x] for x in ('grouped lost equality','new sample wrong forced equality',
                                    'new sample contradiction','limited visits wrong forced equality',
                                    'limited visits contradiction'))==expected
    for i,j in pairs:
        for u,v in ((0,0),(1,1)):
            a,b = [history.index((s,k,i,j,u,v)) for k in ('shared','free')]
            assert all(heard[a][q]==heard[b][q] for q in ('first','second','slots'))
            if (regs[s][i][1],regs[s][j][0],u,v)==(1,0,0,0):
                assert heard[a]['saved'][1]==heard[b]['saved'][0]
                assert programs[a][1]==programs[b][0]
    # The wrong and intact inputs can coincide under every recoding.
    p,q = [regs[s].index(z) for z in ((0,0),(0,1))]
    a,b = [history.index((s,'shared',i,q,0,0)) for i in (p,q)]
    assert all(heard[a][k]==heard[b][k] for k in ('first','second','saved'))
    assert heard[a]['slots'][2]==heard[b]['slots'][1]==1
    assert programs[a][0][2]==programs[b][0][1]
    assert answers[a][0][2]==answers[b][0][1]
verify('cases',examples,False)
verify('totals',counts,False)
print('First wrong-column failure (row, assignment, columns, intervention, answer, truth):',old_failures[0])
print(len(positions),'column pairs,',len(history)*16,'profiles,',len(history)*16*256,'statuses checked')
print('Per assignment (group losses, misroute wrong and conflict, restricted wrong and conflict)')
print('shared 4 8 4 0 0, free 0 6 8 4 4')
