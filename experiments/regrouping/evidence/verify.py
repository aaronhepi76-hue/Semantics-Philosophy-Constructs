"""Independent record checks, with no import of marks.py. Python 3.10+."""
from collections import Counter, defaultdict
from itertools import product, combinations, permutations
from pathlib import Path
import json
import sys

LETTERS = 'ABC'
CLOCKS = ((0,1,2,5),(0,3,4,5))
LABELS = ('archive','separate','pair','triple')
STRINGS = [''.join(x) for x in product(LETTERS,repeat=4)]
PAIRS = list(combinations(range(4),2))


def check(ok,message):
    if not ok:
        raise ValueError(message)


def fact(x,s):
    a,b = ((0,2),(1,3))[s]
    return (x[a],int(x[a]==x[b]))


def grouped(items,view,truth):
    bags = defaultdict(set)
    for r in items:
        bags[view(r)].add(truth(r))
    n = sum(len(b)==1 for b in bags.values())
    return {'records':len(bags),'settled':n,'open':len(bags)-n}


def code(x):
    names = {}
    return tuple(names.setdefault(ch,len(names)) for ch in x)


def equalities(x):
    return tuple(int(x[i]==x[j]) for i,j in PAIRS)


def returns(x):
    return tuple(fact(x,k)[1] for k in (0,1))


def saved(x,s):
    return x[s:s+3]


def memory_checks():
    # Each row is the indexed list of answers for all allowed later questions.
    tasks = {'first_group_return':lambda x:returns(x)[0],
             'either_return':returns,
             'either_first_and_return':lambda x:(fact(x,0),fact(x,1)),
             'any_pair':equalities, 'any_name':lambda x:tuple(x)}
    distinct = {k:len({f(x) for x in STRINGS}) for k,f in tasks.items()}
    check(distinct==dict(first_group_return=2,either_return=4,either_first_and_return=36,
                         any_pair=14,any_name=81),'answer counts')
    for s in (0,1):
        variants=defaultdict(set)
        richer=defaultdict(set)
        for x in STRINGS:
            kept = saved(x,s)
            outside = x[3] if s==0 else x[0]
            alternative = fact(x,1-s)[1]
            variants[kept].add(alternative)
            flag=int(outside==kept[1])
            richer[(kept,flag)].add(alternative)
            check(flag==alternative, 'extra comparison')
        check(len(variants)==27 and all(len(v)==2 for v in variants.values()), 'old group')
        check(len(richer)==54 and all(len(v)==1 for v in richer.values()), 'old group plus bit')
    for x in STRINGS:
        mapped=code(x)
        check(equalities(x)==equalities(mapped),'pattern preserves equality')
        renamings={x.translate(str.maketrans(LETTERS,''.join(pi)))
                   for pi in permutations(LETTERS)}
        check(renamings=={y for y in STRINGS if code(y)==mapped},'alphabet permutations')
        check(renamings=={y for y in STRINGS if equalities(x)==equalities(y)},
              'all equalities determine the pattern')
    return {'different_answer_lists':distinct,'selected_triples':27,
            'selected_triples_and_extra_bit':54,'permutations_per_string_checked':6}


def verify(path):
    seen=set()
    visible={}
    meta=[]
    with path.open(encoding='utf-8') as stream:
        for number,line in enumerate(stream,1):
            row=json.loads(line)
            check([ev[0] for ev in row]==['arrivals',*LABELS,'later_reader','examiner'],
                  ('stage order',number))
            times=tuple(e[1] for e in row[0][1])
            x=''.join(e[0] for e in row[0][1])
            check(times in CLOCKS and x in STRINGS, ('input',number))
            # Index 0 selects the first three. Check timing by a table
            # independent of the interval calculation in the running procedure.
            side = CLOCKS.index(times)
            _,trio,extra,actual,correct=row[-1]
            check(actual in (0,1) and trio==saved(x,actual) and
                  extra==x[(3,0)[actual]] and tuple(correct)==fact(x,actual),'emission record')
            key=(x,side,actual)
            check(key not in seen,'duplicate world')
            seen.add(key)
            # No result or diagnostic trace should reveal a hidden assignment.
            key=(x,side)
            check(visible.setdefault(key,row[:-1])==row[:-1],'hidden source affected response')
            meta.append((x,side,actual))
            later=row[-2][1]
            check(set(later)==set(LABELS),'later reader designs')
            for kind,plain,flip,edited in row[1:5]:
                check(len(edited)==3,'all substitutions')
                for test,trial in enumerate([plain,flip,*edited]):
                    made,received,route,idx,prior,store,reads,answer=trial
                    routed=1-side if test==1 and kind!='archive' else side
                    expected_source='times_again' if kind=='archive' else 'report'
                    check((made,received,route,idx)==(side,1-side if test==1 else side,
                          expected_source,routed),('route',number,kind,test))
                    a,b,c=saved(x,routed)
                    intended={'first':a,'last':c}
                    if kind=='separate':
                        intended['again']=a
                    elif kind=='triple':
                        intended['middle']=b
                    check(prior==intended,'storage before edit')
                    use_first = LETTERS[test-2] if test>=2 else a
                    intended['first']=use_first
                    check(store==intended,'storage after edit')
                    left = a if kind=='separate' else use_first
                    check(answer==[use_first,int(left==c)],'two results')
                    check(reads==['first','again' if kind=='separate' else 'first','last'],
                          'actual lookups')
                check(later[kind]==([x[side+1],int(x[side]==x[side+1])]
                                if kind=='triple' else None),'later read')
    check(seen==set(product(STRINGS,(0,1),(0,1))),'complete grid')
    views=lambda r:(r[0],r[1])
    measures={'source_order':lambda r:r[2], 'first':lambda r:fact(r[0],r[2])[0],
              'return':lambda r:fact(r[0],r[2])[1],
              'both':lambda r:fact(r[0],r[2])}
    by_scope={}
    for situation,rows in [('regular',[r for r in meta if r[1]==r[2]]),('wide',meta)]:
        by_scope[situation]={n:grouped(rows,views,f) for n,f in measures.items()}
        by_scope[situation]['gap_without_time']=grouped(rows,lambda r:r[0],lambda r:r[1])
    check([by_scope['wide'][n]['settled'] for n in measures]==[0,54,90,30], 'wider scope')
    check(all(by_scope['regular'][n]['settled']==162 for n in measures), 'reliable scope')
    check(all(s['gap_without_time']['settled']==0 for s in by_scope.values()), 'missing times')
    check(len(visible)==162,'full records')
    for (x,s),record in visible.items():
        aligned=list(zip(x,CLOCKS[s]))
        check([tuple(k) for k in record[0][1]]==aligned, 'two ordered inputs')
    edits={}
    for pos,k in enumerate(LABELS,1):
        totals=Counter()
        for row in visible.values():
            _,plain,flip,changed=row[pos]
            totals['report_flip_changes_any']+=int(plain[-1]!=flip[-1])
            totals['report_flip_changes_return']+=int(plain[-1][1]!=flip[-1][1])
            for variant in changed:
                totals['first_replacements']+=1
                totals['first_value_changes']+=int(variant[-1][0]!=plain[-1][0])
                totals['first_edit_changes_return']+=int(variant[-1][1]!=plain[-1][1])
        edits[k]=dict(totals)
    for k,z in edits.items():
        check(z['report_flip_changes_any']==(0 if k=='archive' else 132),'report effect')
        check(z['report_flip_changes_return']==(0 if k=='archive' else 72),'report, return')
        check(z['first_edit_changes_return']==(0 if k=='separate' else 216),'first effect')
        check(z['first_value_changes']==324 and z['first_replacements']==486, 'edits')
    check(edits['pair']==edits['triple'],'same limited results')
    return dict(worlds=len(meta),distinct_arrivals=len(visible),agreement_by_scope=by_scope,
                edits_per_162_arrivals=edits,retention=memory_checks())


if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('Records.jsonl')
    print(json.dumps(verify(path),indent=2,sort_keys=True))
