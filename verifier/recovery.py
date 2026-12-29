"""Check reconstruction on all motion reports and compare independent walks.

Run python3 -ISB verifier/recovery.py. The associations supplied to the
recorder come from actual permitted reports, before any loss. The proposed
reader has only the two sets and, where specified, a supplementary mark.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kernel as k
import records as r
import walk_relations

FRAMES = ['first','second','third','fourth']
BOTH = ['signs','visits']


def local_read(signs, visits, association):
    """Decode with just the two sets and the chosen local relation."""
    if len(signs)==1 or len(visits)==1:
        k.need(association==[], 'no mark expected in a forced product')
        return r.sorted_set([[x,y] for x,y in product(signs,visits)])
    k.need(len(visits)==2 and len(signs)==2, 'outside the two-list hypotheses')
    site = next(i for i in range(2) if visits[0][i]!=visits[1][i])
    k.need(signs[0][site]!=signs[1][site], 'comparison uninformative at selected site')
    reports = []
    for place, count, sign, visit in association:
        x, = [a for a in signs if a[site]==[place,count,sign]]
        y, = [b for b in visits if b[site]==[place,count,visit]]
        reports.append([x,y])
    return r.sorted_set(reports)


def check_local(rows):
    # The recorder uses a local association. It does not consult the answer
    # field when assigning the mark. The encoding table is specific to this file.
    choices = defaultdict(set)
    for row in rows:
        v = row['view']
        choices[k.key(k.project(row,BOTH))].add(k.key(v['selected']))
    alphabet = max(map(len,choices.values()))
    tables = {name:sorted(associations) for name, associations in choices.items()}
    use = Counter()
    examples = {}
    for row in rows:
        name = k.key(k.project(row,BOTH))
        v = row['view']
        mark = tables[name].index(k.key(v['selected']))
        decoded = local_read(v['signs'],v['visits'],k.parse(tables[name][mark]))
        k.need(decoded==row['answers']['joint'][0], 'local recovery failed at '+row['id'])
        if not v['selected']:
            site = 'unneeded'
        else:
            site = 'lower' if v['selected']==v['lower'] else 'upper'
        use[site]+=1
        if len(tables[name])==alphabet and name not in examples:
            examples[name] = {}
        if name in examples:
            examples[name].setdefault(mark,row)
    first = next(iter(examples.values()))
    k.need(alphabet>1 and len(first)==alphabet, 'need a complete conflicting group')
    group = [first[i] for i in range(alphabet)]
    # A new row contains exactly the two sets and the small surviving mark.
    def receive(marks):
        reduced = [dict(t,view=dict(k.project(t,BOTH),mark=i)) for t,i in zip(group,marks,strict=True)]
        return k.check(r.dataset('hypothetical joint reader','after recording','one widest group',reduced),
                       {'op':'possible','from':BOTH+['mark'],'want':'joint'})
    marks = list(range(alphabet))
    actual = receive(marks)
    forced = receive([0,0]+marks[2:])
    restored = receive(marks)
    k.need(actual['finding']=='holds_on_rows' and forced['finding']=='counterexample'
           and actual==restored, 'failed mark control')
    return dict(alphabet=alphabet, reconstructed=len(rows), selection=dict(use),
                example_lines=[int(t['id']) for t in group],
                forced_collision=[int(t['id']) for t in forced['witness']['cases']],
                restored=restored['finding'])


def check():
    rows = r.relations(r.Sources())['rows']
    direct = walk_relations.check()
    cases = {row['id']: row for row in rows}
    k.need(len(rows)==len(cases)==6441, 'expected every full input')
    # Cache exact field keys for the nineteen comparisons. Reproduce the
    # counts from the raw file by grouping, independently of the walks.
    views = [{f:k.key(v) for f,v in row['view'].items()} for row in rows]
    answers = [{f:k.key(vals[0]) for f,vals in row['answers'].items()} for row in rows]

    def compare(names,want,expected,indices):
        groups = defaultdict(set)
        for v,t in zip(views,answers,strict=True):
            groups[tuple(v[n] for n in names)].add(t[want])
        hist = Counter(map(len,groups.values()))
        result = dict(groups=len(groups),conflicting=len(groups)-hist[1],width=max(hist),
                      histogram={str(n):hist[n] for n in sorted(hist)})
        k.need(result==expected, 'walk disagreement '+str((names,want)))
        example = [cases[str(i)] for i in indices]
        k.need(len(example)==max(hist), 'witness length')
        k.need(len({k.key(k.project(t,names)) for t in example})==1, 'inconsistent witness view')
        k.need(len({k.key(t['answers'][want]) for t in example})==max(hist), 'witness repeats')
        return result

    frames, witnesses = {},direct['witnesses']
    for n in range(5):
        for positions in combinations(range(4),n):
            label = ''.join(str(x+1) for x in positions)
            names = BOTH+[FRAMES[i] for i in positions]
            frames[label] = compare(names,'joint',direct['frames'][label],witnesses['frames'][label])
    minimal = []
    for tag, item in frames.items():
        if item['width']==1 and not any(set(s)<=set(tag) for s in minimal):
            minimal.append(tag)
    result = dict(frames=frames,minimal=minimal)
    for name, additional, target in [('count',['count'],'joint'),('flag',['free'],'joint'),
                                     ('harmless',[],'harmless')]:
        result[name] = compare(BOTH+additional,target,direct[name],witnesses[name])
    for i, v in enumerate(views):
        k.need(v['free']==answers[i]['harmless'], 'flag and target disagree')
    for tag in ('','1','2','3','12','13','23','123'):
        k.need(frames[tag]==frames[tag+'4'], 'fourth frame changed the counts')
    result['local'] = check_local(rows)
    k.need(result['local']['alphabet']==frames['']['width'], 'local encoding misses the bound')
    return result


if __name__ == '__main__':
    print(json.dumps(check(),indent=2,sort_keys=True))
