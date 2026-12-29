"""Check the study cases only. No reviewer information is used or stored."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from editions import edition, identities


def rows(work):
    text = (HERE/'studies'/(work+'.md')).read_text(encoding='utf8')
    return [[s.strip() for s in line.strip('|').split('|')]
            for line in text.splitlines() if line.startswith('|') and '---' not in line]


def subsets(seq):
    for size in range(len(seq)+1):
        yield from combinations(seq, size)


def check_tables():
    """Any one allowed response vs reporting the full set of responses."""
    values = (0, 1, 2)
    sets = list(map(frozenset, subsets(values)))
    n = any_one = whole = pair_mistakes = 0
    for view in product((0, 1), repeat=3):
        for goals in product(sets, repeat=3):
            n += 1
            groups = [[g for g,v in zip(goals,view) if v == x] for x in set(view)]
            compatible = all(frozenset.intersection(*g) for g in groups)
            exact = all(len(set(g)) == 1 for g in groups)
            any_rule = any(all(rule[v] in g for g,v in zip(goals,view))
                           for rule in product(values,repeat=2))
            full_rule = any(all(rule[v] == g for g,v in zip(goals,view))
                            for rule in product(sets,repeat=2))
            assert (compatible, exact) == (any_rule, full_rule)
            any_one += compatible
            whole += exact
            pairwise = all(goals) and all(a & b for group in groups
                                           for a,b in combinations(group,2))
            pair_mistakes += pairwise and not compatible
    # A common answer per view need not be implementable by one constant.
    goals = ({0}, {1})
    assert all(goals) and not set.intersection(*goals)
    return dict(cases=n, any_one=any_one, full_sets=whole,
                false_permissions_pairwise=pair_mistakes, constant_rule_fails=True)

def cut_in_order(lengths):
    remaining = list(lengths)
    made = 0
    while True:
        for wanted in (6, 4):
            piece = min((x for x in remaining if x >= wanted), default=None)
            if piece is None:
                return made
            remaining.remove(piece)
            remaining.append(piece - wanted)
        made += 1


@lru_cache(None)
def optimal(lengths):
    """Allocate short and long ties simultaneously, independently per end."""
    totals = {(0,0)}
    for piece in lengths:
        allowed = [(i,j) for i in range(piece//6+1) for j in range(piece//4+1)
                   if 6*i+4*j <= piece]
        totals = {(a+i,b+j) for a,b in totals for i,j in allowed}
    return max(min(l,s) for l,s in totals)


def dots(bag):
    return tuple(sum(x >= n for n in (4,6,10)) for x in sorted(bag))


def tie_summary(bag):
    return dict(lengths=bag,total=sum(bag),dots=dots(bag),actual=cut_in_order(bag),
                maximum=optimal(bag))

def ties():
    by_dots, by_length = defaultdict(set), defaultdict(set)
    bags = list(combinations_with_replacement(range(1,13),3))
    errors, over = [], []
    counts = Counter()
    for bag in bags:
        d = dots(bag)
        n, made = optimal(bag), cut_in_order(bag)
        counts[n] += 1
        assert (n > 0) == (d[2] == 3 or (d[2] >= 2 and d[1] >= 1))
        assert made <= n
        by_dots[(sum(bag),d)].add(n)
        by_length[(sum(bag),max(bag))].add(n > 0)
        if made != n:
            errors.append(bag)
        if n == 0 and sum(bag)>=10 and max(bag)>=6:
            over.append(bag)
    friday = {}
    for name, numbers, result in rows('ties')[1:]:
        bag = tuple(sorted(map(int,numbers.split(','))))
        assert cut_in_order(bag) == int(result) == optimal(bag)
        friday[name] = tie_summary(bag)
    assert len(by_length[(12,7)]) == 2
    assert by_dots[(21,(2,2,2))] == {1,2}
    assert by_dots[(22,(2,2,2))] == {2}
    return dict(bags=len(bags), suboptimal=len(errors), friday=friday,
                overpromises=len(over), yields=dict(counts),
                summary_types=len(by_dots), ambiguous=sum(len(x)>1 for x in by_dots.values()),
                examples=[tie_summary(b) for b in [(6,7,8),(7,7,7),(6,7,9),(4,4,12),(4,5,11)]])

def poems():
    grid = rows('poems')
    names = [line[0] for line in grid[6:12]]
    assert len(names)==6 and grid[12][0]=='Sunday club'
    press = {poem.strip()[0]: name for name, pair in grid[1:5]
             for poem in pair.split(',')}
    choices = [a+b for a,b in combinations(sorted(press),2) if press[a]!=press[b]]
    previous = {line[0]:line[1:] for line in grid[6:13]}
    def sheets(stops):
        return [[pair for pair in choices if all(previous[s][column] not in pair for s in stops)]
                for column in range(4)]
    all_stops = list(subsets(names))
    full = sheets(names)
    impossible = [group for group in all_stops if not all(sheets(group))]
    assert impossible == [tuple(names)]
    samples = {}
    for label,*proof in grid[14:]:
        omitted = label.split()[-1]
        allowed = sheets([school for school in names if school!=omitted])
        assert all(''.join(sorted(sheet)) in row for sheet,row in zip(proof,allowed,strict=True))
        samples[omitted] = proof
    assert len(samples)==2
    # With separate copies allowed just for March older, the other plates suffice.
    reused = {s: 'CH' if s == 'Alder' else 'BF' for s in names}
    assert all(reused[s] in sheets([s])[3] for s in names)
    assert 'BG' in sheets(['Bishop'])[2] and full[2] == ['DG']
    assert full == [['BF'], ['CH'], ['DG'], []]
    return dict(reuse_march_older=reused, licensed=len(press), all_pairs=len(choices), subset_count=len(all_stops),
                failures=impossible, allowed=full, checked_proofs=samples,
                with_club=sheets(names+['Sunday club']))

def drawer(v):
    a,b,c,d = v
    return (a+b,b+c,c+d),("Blue" if a>b else "Grey","Yes" if b==c else "No")


def tiles():
    groups = defaultdict(set)
    ordinary = 0
    for v in product(range(3),repeat=4):
        totals, answers = drawer(v)
        groups[totals].add(answers)
        p,q,r = totals
        if v[0]==v[3]:
            ordinary += 1
            a = (p-q+r)//2
            assert v == (a,p-a,r-a,a)
    for fill, sums, color, equality in rows("tiles")[1:]:
        assert drawer(tuple(map(int,fill))) == (tuple(map(int,sums)), (color,equality))
    ambiguity = Counter()
    for answers in groups.values():
        var = tuple(len(set(x))>1 for x in zip(*answers))
        ambiguity[{(False,False):'neither',(True,False):'slip',
                   (False,True):'equality',(True,True):'both'}[var]] += 1
    assert groups[(1,2,2)] == {('Grey','Yes'),('Blue','No')}
    return dict(unrestricted=3**4, ordinary=ordinary, views=len(groups), varying=dict(ambiguity))

def boat():
    """Logical completion of the two readings. No model of understanding."""
    def choose(named_when_authorised, named_in_coat):
        return dict(name=2, office=2 if named_when_authorised else 1,
                    costume=2 if named_in_coat else 1)
    # Four stories, two performances of each, on one offer and a default.
    original = [choose(t,t) for _ in range(4) for t in (True,False)]
    assert all(x['office']==x['costume'] for x in original)
    assert sum(x['name']!=x['office'] for x in original) == 4
    return dict(original_pair=original[:2], pairs=4,
                office_gone_coat_kept=choose(False,True),
                coat_gone_office_kept=choose(True,False))

def control_checks():
    # An exact cut plan with the first long tie confined to the 8 in (1,8,12)
    # must take all the remaining ties from 12. They would need 6+4+4=14.
    a = (1,8,12)
    b = (2,7,12)
    assert (sum(a),dots(a),max(a)) == (sum(b),dots(b),max(b))
    assert optimal(a) == 2 and optimal(b) == 1 and cut_in_order(a)==1
    assert 6+4+4 > 12 and max(1,8-6)<4
    assert cut_in_order((4,4,12)) == 2 and cut_in_order((4,5,11)) == 1
    assert dots((4,4,12)) == dots((4,5,11))
    assert 2*10 == sum((6,6,8)) == sum((6,7,7))
    assert optimal((6,6,8)) == 2 and optimal((6,7,7)) == 1
    assert optimal((7,7,8)) == 2 and cut_in_order((7,7,8)) == 1
    # Check which marks suffice if recording each end separately and the total.
    def failures(marks):
        groups = defaultdict(set)
        for bag in combinations_with_replacement(range(1,13), 3):
            record = sum(bag), tuple(sum(x >= m for m in marks) for x in bag)
            groups[record].add(optimal(bag))
        return sorted(k for k,v in groups.items() if len(v)>1)
    lack8 = failures([4,6,10,12])
    lack12 = failures([4,6,8,10])
    assert not failures([4,6,8,10,12]) and lack8 and lack12
    assert min(k[0] for k in failures([4,6,10])) == 20
    assert (20,(2,2,2)) in lack8 and (20,(1,1,4)) in lack12
    return dict(same_longest=[tie_summary(a),tie_summary(b)],
                greedy_misses_known_maximum=tie_summary((7,7,8)),
                ambiguity_without_eight=lack8, ambiguity_without_twelve=lack12)

def main():
    checks = check_tables()
    # All one view or one singleton and one pair. Inclusion-exclusion over
    # the three permitted response values counts the nonempty intersections.
    common = lambda n: 3*4**n - 3*2**n + 1
    assert checks['any_one']==2*common(3)+6*7*common(2)
    assert checks['full_sets']==2*8+6*8**2
    assert checks['false_permissions_pairwise'] == 12
    studies = {p.stem:sha256(p.read_bytes()).hexdigest()
               for p in sorted((HERE/'studies').glob('*.md'))}
    assert set(studies)=={'boat','ties','tiles','poems'}
    assert edition(True)['references/checks.md'].replace(
        (HERE/'addition.md').read_text().strip()+'\n\n',''
    )==edition(False)['references/checks.md']
    print(json.dumps(dict(input_files=studies,
                          versions={'1.1a':identities(False),'1.1b-test':identities(True)},
                          tables=checks,ties=ties(),poems=poems(),tiles=tiles(),
                          theatre=boat(),extra=control_checks()),
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
