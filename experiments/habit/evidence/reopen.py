"""A new use for records from before a conflict. The questions are specified."""
import sys
from itertools import product
from pathlib import Path
from functools import lru_cache

sys.path.insert(0, str(Path(__file__).resolve().parent))
from body import SETUPS, VALUES, operate
from observer import Question
from enquiry import QUESTIONS, show, inspect
from experiment import FURTHER, history, reflect
from revision import reconsider
from trials import output, digits

PROPOSALS = {
    'fresh_first': QUESTIONS['fresh_first'],
    'two_early_changes': Question(set_to=((1,1), (3,1), (4,0))),
}
RECORDS = ('receipt', 'test')


class Review:
    """No access to either record or to the external construction.

    The observer can go back to two previously viable accounts. Reconsideration
    is triggered by a directly contradictory return to complete indications.
    """
    def __init__(self, pool, first, middle, question):
        self.pool, self.first, self.middle = pool, first, middle
        self.question = question
        self.current = pool.given(*first)
        self.work = self.current.consider(*middle)

    def reply(self):
        return show(self.work.answers(self.question))

    def witness(self, complete):
        if self.current.given(*complete).accounts:
            return False
        self.current = reconsider(self.pool, self.first, complete)
        self.work = self.current.consider(*self.middle)
        return True

    def plan(self, test_marks):
        """Only an available record with two possible and decisive replies qualifies."""
        outcomes = []
        for marks, account in self.work.ways:
            for result in account.expect(test_marks):
                for forecast in self.question.replies(marks, account):
                    outcomes.append((marks[0], result, forecast))
        self.outcomes = outcomes
        self.consequences = {}
        for i, record in enumerate(RECORDS):
            self.consequences[record] = tuple(show(y for *pair,y in outcomes if pair[i]==x)
                                              for x in (0,1))
        if self.reply() != 'open':
            return '-'
        useful = [name for name, values in self.consequences.items() if set(values)=={'0','1'}]
        return useful[0] if len(useful) == 1 else '-'

    def use(self, record, value):
        assert value in (0,1)
        return self.consequences[record][value]


class Keeper:
    def __init__(self, received, tested):
        self.values = {'receipt':received, 'test':tested}
        self.opened = []

    def read(self, request):
        assert not self.opened and request in RECORDS
        self.opened.append(request)
        return self.values[request]


@lru_cache(None)
def witness(wire, values):
    run = operate(reflect(FURTHER, wire), values, reversed_wires=wire)
    return tuple(run.probe.slots), run.motion


@lru_cache(None)
def outside(key, wire, values, name):
    u, g, v, h, m = key
    changed = {'fresh_first': (1,g,v,h,m), 'two_early_changes': (u,0,v,0,1)}
    return operate(changed[name], values, reversed_wires=wire).motion


def examine():
    pool = history()[0][0]
    for start, values in product((False,True), VALUES):
        first = witness(start, (0,0))
        old = pool.given(*first)
        pending = []
        for wire,k in product((False,True), SETUPS):
            # The keeper holds the five-report exposure's movement separately.
            # The review has no access to its return until the selected opening.
            probe, _, _ = inspect(old, k, wires=wire, values=values, sealed=(0,))
            marks = tuple(probe.slots)
            test_marks, test_result = witness(wire, values)
            assert test_marks == first[0]
            for name, question in PROPOSALS.items():
                keeper = Keeper(probe.enclosed[0],test_result)
                review = Review(pool, first, (marks,probe.act), question)
                initial = review.reply()
                # No contradictory complete encounter on the control branch.
                control = Review(pool, first, (marks,probe.act), question)
                assert not control.witness(first) and control.reply()==initial
                before_call = control.plan(test_marks)
                # The late evidence cannot be seen when the first answer is made.
                latest = witness(not start, (0,0))
                assert review.witness(latest)
                current = review.reply()
                request = review.plan(test_marks)
                # A repeat after the later change has the same expected answers
                # for every middle possibility. It cannot distinguish them.
                later_possibilities = pool.given(*latest).before(test_marks)
                assert len(later_possibilities) == 1
                assert not keeper.opened
                if request == '-':
                    proposed = ('-', '-')
                    outcome, alternative, value = current, current, '-'
                else:
                    proposed = review.consequences[request]
                    value = keeper.read(request)
                    outcome = review.use(request,value)
                    # A fresh experimental copy receives only the other mark.
                    wrong, = (i for i in RECORDS if i != request)
                    copy = Keeper(probe.enclosed[0],test_result)
                    alternative = review.use(wrong,copy.read(wrong))
                pending.append(dict(values=digits(values), start_crossed=int(start), middle_crossed=int(wire),
                    setting=digits(k), marks=digits(marks), moved=probe.act,
                    receipt=probe.enclosed[0], test=test_result, question=name,
                    before=initial, before_call=before_call, conflict_at_repeat=1,
                    after_conflict=current, sought=request, if_zero=proposed[0], if_one=proposed[1],
                    read=value, after=outcome, other_only=alternative, withheld=current,
                    repeat_now=current))
        # Independent outcome check across every matching history. Confirm also
        # that a request can be inferred using only the visible information.
        for row in pending:
            key = tuple(map(int,row['setting']))
            result = outside(key,bool(row['middle_crossed']),values,row['question'])
            row['replay'] = result
        for r in pending:
            same = [s for s in pending if all(s[k] == r[k] for k in ('marks','moved','question'))]
            possible = show(s['replay'] for s in same)
            assert r['after_conflict'] == r['repeat_now'] == possible
            assert all(s['sought']==r['sought'] for s in same)
            cap = {}
            for record in RECORDS:
                cap[record] = tuple(show(s['replay'] for s in same if s[record]==v) for v in (0,1))
            good = [k for k in cap if set(cap[k])=={'0','1'}]
            assert r['sought'] == (good[0] if len(good)==1 else '-')
            if r['sought'] != '-':
                assert r['after'] == str(r['replay'])
                assert (r['if_zero'],r['if_one']) == cap[r['sought']]
            yield r


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    output(examine())
