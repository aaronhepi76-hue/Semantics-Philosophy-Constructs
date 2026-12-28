"""Independent truth tables, renamings, alternative histories and negative controls."""
import csv
import json
import sys
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from body import SETUPS, operate
from enquiry import QUESTIONS, LATER, show
from experiment import history
from observer import Practice, Question
from trials import digits


def read(name):
    with (ROOT / name).open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def all_tables(earlier):
    """Second derivation. No normalized pairs, lazy entries or Practice used.

    A column of bits across all 32 histories is one integer. For each of the
    15 partitions take every one of the 16 x 16 binary tables on pairs, and
    explicitly compose it with every one of the 256 possible final tables.
    """
    def column(rows):
        return sum(bit << i for i, bit in enumerate(rows))
    required = {x:y for x,_,y,_ in earlier}
    mask = column(x in required for x in SETUPS)
    want = column(required.get(x,0) for x in SETUPS)
    whole = (1<<32)-1
    examined = 0
    consistent = Counter()
    for k in range(5):
        other = set(range(5)) - {k}
        single = column(x[k] for x in SETUPS)
        for pair in combinations(sorted(other), 2):
            if min(other) not in pair:
                continue
            rest = tuple(sorted(other-set(pair)))
            def signs(group):
                i,j = group
                for op in product((0,1),repeat=4):
                    yield column(op[x[i]*2+x[j]] for x in SETUPS)
            for a,b in product(signs(pair), signs(rest)):
                result = [0]
                for u,v,w in product((a,whole^a),(b,whole^b),(single,whole^single)):
                    active = u & v & w
                    result = result + [previous | active for previous in result]
                examined += len(result)
                consistent.update(t for t in result if t & mask == want)
    assert examined == 15 * 16 * 16 * 256
    assert sorted(consistent.values()) == [4,4]
    return examined, {tuple((t>>i)&1 for i in range(32)) for t in consistent}


def full(practice, order=range(5)):
    return [tuple(a.expect(tuple(x[i] for i in order))[0] for x in SETUPS)
            for a in practice.accounts]


def names(diary, expected, usual, reversed_):
    # Change all five names and reverse exposure order. Neither a time of
    # arrival nor a physical name is input to an account.
    n = 0
    for order in permutations(range(5)):
        def renamed(x):
            return tuple(x[i] for i in order)
        for encounters in (diary, diary[::-1]):
            p = Practice.start()
            for x,_,y,_ in encounters:
                p = p.given(renamed(x),y)
            assert len(p.accounts) == 2 and set(full(p,order)) == expected
            for row, answer in (usual, reversed_):
                x,_,y,_ = row
                last = p.given(renamed(x), y)
                assert full(last, order) == [answer]
                assert not last.given(renamed(x),1-y).accounts
            n += 1
    return n


def counts(practice):
    results = Counter()
    for k in SETUPS:
        episode = operate(k)
        x, y = tuple(episode.probe.slots), episode.motion
        results['all_five_known'] += int(len(practice.before(x))==1)
        query = practice.consider((None,*x[1:]), y)
        for key, question in QUESTIONS.items():
            options = query.answers(question)
            assert options
            results[key] += int(len(options)==1)
    return results


def test():
    (initial,_,usual), (past,_,distinct) = history()
    reversed_ = history(True)
    other = reversed_[0][2]
    checked, options = all_tables(past)
    assert len(options) == 2 and options == set(full(initial))
    assert set(full(usual) + full(other)) == options
    result = dict(complete_tables_including_relabellings=checked,
                  surviving_functions=len(options), surviving_raw_tables=8)
    result['orders_and_names'] = names(past,options,(distinct,full(usual)[0]),
                                        (reversed_[1][2],full(other)[0]))
    crossed = []
    for k in LATER:
        ex = operate(k)
        marks = tuple(ex.probe.slots)
        left = initial.given(marks,ex.motion)
        assert len(left.accounts) == 2-marks[4]
        crossed.append(dict(marks=digits(marks),before=show(initial.before(marks)),
                            movement=ex.motion,accounts=len(left.accounts)))
    result['other_encounters'] = crossed
    # Impossible evidence must lead to no judgement and no request.
    x,_,y,_ = distinct
    conflict = usual.given(x,1-y).consider((None,)*5,0)
    assert not conflict.ways
    for q in QUESTIONS.values():
        assert show(conflict.answers(q))=='conflict' and not conflict.requests(q,{0,2})
    # A fresh unstructured account asked for an unseen value must allow either.
    free,_,extra = history(unrestricted=True)[0]
    result['determinate_settings_of_32'] = dict(prior_24=counts(initial),
        with_extra=counts(usual),unrestricted_24=counts(free),unrestricted_25=counts(extra))
    body = read('body.csv')
    cases = read('cases.csv')
    assert len(body)==len(cases)==128
    for trial, obs in zip(body,cases,strict=True):
        assert (trial['values'],trial['setting']) == (obs['values'],obs['setting'])
        u,g,v,h,m = map(int, trial['indications'])
        # Independently calculate the exact necessity conditions from the two
        # contributions that remain when the first opportunity is held fresh.
        remaining = int(not v and h) + m
        determined = bool(g and remaining == 1)
        assert obs['first_new'] == (str(u) if determined else 'open')
        assert obs['fresh_first'] == str(int(remaining == 2))
        assert trial['moved'] == str(int(remaining + (1-u)*g >= 2))
    cases = [r for r in cases if r['values']=='01']
    result['first_new'] = Counter(r['first_new'] for r in cases)
    result['fresh_first'] = Counter(r['fresh_first'] for r in cases)
    exchange = read('exchange.csv')
    assert len(exchange)==64
    repeat = sum(int(row['actual_replay']) != int(row['wires']=='usual') for row in exchange)
    assert repeat == 32
    assert all(r['sought']!=r['donor_sought'] and r['after_read']==r['actual_replay']
               and r['other_mark']=='open' and r['inaccessible']=='open' for r in exchange)
    result['exchange'] = dict(rows=len(exchange),repeat_previous_disagrees=repeat,
                                repeat_current_disagrees=sum(int(r['actual_replay']) for r in exchange),
                                changed_answer_with_other_account=sum(
                                     r['after_read']!=r['donor_answer'] for r in exchange))
    faults = read('fault.csv')
    result['undisclosed_reversal'] = Counter(r['status'] for r in faults)
    assert all(r['possible_exchange'] in (r['first_really_new'],'open') for r in faults)
    rev = read('revision.csv')
    assert len(rev)==256
    result['after_conflict'] = {}
    for name in ('first_new','fresh_first'):
        group = [r for r in rev if r['question']==name and r['start_crossed']=='0']
        result['after_conflict'][name] = dict(
            effects=Counter(r['effect'] for r in group),
            wrong_using_later_alone=sum(r['later_rule_alone'] in ('0','1') and
                                     r['later_rule_alone']!=r['actual'] for r in group),
            unsettled_with_mark=sum(r['with_mark']=='open' for r in group),
            unsettled_with_test=sum(r['with_calibration']=='open' for r in group))
    reopening = read('reopen.csv')
    assert len(reopening)==1024
    focal = [r for r in reopening if (r['values'],r['start_crossed'],r['marks'],r['moved'])
                   ==('01','0','?1001','1')]
    assert len(focal)==6
    for r in focal:
        assert r['before_call']=='-' and r['after_conflict']=='open'
        assert r['sought']==('test' if r['question']=='fresh_first' else 'receipt')
        assert r['after']==r['replay']
    result['reopened'] = dict(total=len(reopening), sought=Counter(r['sought'] for r in reopening),
                                requested_with_unasked_also_decisive=sum(
                                    r['sought']!='-' and r['other_only']!='open' for r in reopening))
    current = read('current.csv')
    actual = read('answers.csv')
    assert len(current)==972 and len(actual)==162
    samples = [x for x in current if x['dup']=='0' and x['wait']=='0' and x['captured']=='1']
    result['gap_after_one'] = Counter(x['latest'] + x['unbroken'] for x in samples)
    checked = {(r['original'],r['gap']):r for r in actual}
    for r in current:
        if r['captured']!='':
            verifier = checked[r['captured'],r['gap']]
            assert all(r[k]==verifier[k] for k in ('latest','unbroken'))
    return result


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    print(json.dumps(test(),indent=2,sort_keys=True))
