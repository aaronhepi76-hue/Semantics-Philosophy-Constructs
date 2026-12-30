"""Independent finite replay for agenda/reading-a-use/actual.md at 06bcb5d.

Run python3 -ISB independent.py. Only the examiner chooses a missing delivery
or edits a single gain. All ordinary contacts, including the completion, are
compiled before the histories. Signed inputs use the numerator (m+1)D.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import json


def pairs(group):
    return (a + b for a, b in combinations(sorted(group), 2))


def strings(values):
    return {k: str(v) for k, v in values.items()}


def bits(groups, site):
    return ''.join('1' if site in g else '0' for g in groups)


class Table:
    def __init__(self, recipients):
        self.R = recipients
        self.m = len(recipients)
        self.Q = dict.fromkeys(pairs('SC' + recipients), F(0))
        self.last = ''

    def fork(self):
        other = Table(self.R)
        other.Q = self.Q.copy()
        other.last = self.last
        return other

    def drive(self, i, arrivals):
        total = sum(q for edge, q in self.Q.items() if i in edge)
        received = [self.Q[''.join(sorted(i + j))] for j in arrivals if j != i]
        return len(received) * total - (self.m + 1) * sum(received)

    def contact(self, code, missed=None, *, require_pulse=True):
        high, _, test = code.partition('?')
        missed = missed or {}
        assert set(missed) <= set(test)
        assert not require_pulse or all(sender in self.last for sender in missed.values())
        inputs = {i: self.drive(i, set(self.last) - {missed.get(i)}) for i in test}
        active = high + ''.join(i for i in test if inputs[i] > 0)
        self.last = ''.join(sorted(active))
        for edge in pairs(active):
            self.Q[edge] += F(1, len(active) - 1)
        return inputs

    def run(self, contacts):
        pulses = []
        for code in contacts:
            self.contact(code)
            pulses.append(self.last)
        return pulses

    def cycle_to_cut(self, delivered, activities='', *, expect_send=True):
        self.run(['C', '?S'])
        assert self.last == ('S' if expect_send else '')
        # The same channels remain closed on a damaged copy even if S is silent.
        excluded = {i: 'S' for i in self.R if i not in delivered}
        self.contact('C?' + self.R, excluded, require_pulse=False)
        assert self.last == ''.join(sorted('C' + delivered))
        self.run(['S' + i for i in self.R])
        return [bits(self.run(['S', 'C?' + i] * (self.m - 1) + ['S', 'S?' + i])[1::2], i)
                for i in activities]

    def restore(self):
        self.run([self.R] * self.m + ['SC'])

    def delta(self, old):
        return {edge: q - old.Q[edge] for edge, q in self.Q.items()}

    def record(self):
        return dict(pulses=self.last, Q=strings(self.Q))


def history(recipients, cycles):
    t = Table(recipients)
    t.run(['S' + t.R] + [t.R] * t.m + [''])
    outcomes = []
    for k, (delivered, activities) in enumerate(cycles):
        if k:
            t.restore()
        outcomes.extend(t.cycle_to_cut(delivered, activities))
    return t, outcomes


class Word:
    """Indices here are zero-based. The JSON names positions I through IV."""
    def __init__(self, m):
        self.R = 'AJKLM'[:m]
        V = 'C' + self.R[1:]
        word = []

        def sequence(routes):
            reads = []
            cues = [(V, '?A'), ('S', '?A'), ('S', V + '?A'), (V, V + '?A')]
            for route, cue in zip(routes, cues, strict=True):
                word.extend(cue)
                reads.append(len(word))
                word.append('J?S' if route == 'J' else '?S')
                if route == 'K':
                    word.append('J?K')
            word.extend(['AS'] + ['AC'] * (m - 1) + ['SC'] * m)
            return reads

        earlier = [sequence('-K-K') for _ in range(m)]
        self.early_K = earlier[0][3] + 1
        self.mark = sequence('KJKJ')
        self.N = 4 * (m + 1)
        word.extend(['SJ'] * self.N + ['JC'] * ((m - 1) * self.N) + ['S'])
        self.first = len(word)
        word.extend(['S?J', 'JC', 'S', 'K?J', 'S', 'S?J'])
        self.reads = [self.first, self.first + 3, self.first + 5]
        self.before, self.tests = word[:self.first], word[self.first:]
        for _ in range(m):
            sequence('K-K-')
        sequence('J-J-')
        self.after = word[self.reads[-1] + 1:]
        self.core = len(word)

        # Fixed multiplicities from the proposed word, never from observed pulses.
        h = 2 * (m + 1)
        self.groups = Counter({V: 3*h, 'A'+V: h, 'AS': h, 'AC': (m-1)*h, 'CS': m*h,
                               'JS': self.N+2, 'JK': m+1, 'CJ': (m-1)*self.N+1})
        totals = dict.fromkeys(pairs('SC' + self.R), 0)
        self.finish = []
        for group, n in sorted(self.groups.items()):
            self.finish.extend([group] * ((len(group) - 2) * n))
            for edge in pairs(group):
                totals[edge] += n
        self.M = max(totals.values())
        for edge, value in totals.items():
            self.finish.extend([edge] * (self.M - value))

    def info(self):
        return dict(m=len(self.R), core=self.core, completion=len(self.finish),
                    contacts=self.core + len(self.finish), M=self.M, groups=self.groups)


class Trial:
    """Keep all physical pulses and a table just before and just after J's tests."""
    def __init__(self, w, cut, drop_A=None, drop_K=None, edit=None, shorten=False):
        t = cut.fork()
        self.edit = edit
        self.pulses, drives = [], []
        for i, code in enumerate(w.before):
            block = {'S': 'A'} if i == drop_A else {'K': 'S'} if i == drop_K else {}
            drives.append(t.contact(code, block))
            self.pulses.append(t.last)
            if edit and i == edit[0]:
                t.Q[edit[1]] += edit[2]
        self.before = t.fork()
        for k, code in enumerate(w.tests, start=w.first):
            drives.append(t.contact('S' if shorten and k == w.reads[-1] else code))
            self.pulses.append(t.last)
        self.after = t
        self.A = bits([self.pulses[k-1] for k in w.mark], 'A')
        self.S = bits([self.pulses[k] for k in w.mark], 'S')
        self.J = bits([self.pulses[k] for k in w.reads], 'J')
        self.S_in = [str(drives[k]['S']) for k in w.mark]
        self.J_in = [str(drives[k]['J']) for k in w.reads if 'J' in drives[k]]
        self.previous = [self.pulses[k-1] for k in w.reads]
        assert self.previous == ['S'] * 3
        # Extract the two variable gains from the actual loads.
        m = t.m
        changes = self.before.delta(cut)
        u = changes['JS'] - w.N
        v = changes['JK'] - (m+1) * (F(3, m-1) + F(1, m))
        assert u.denominator == v.denominator == 1
        self.uv = [int(u), int(v)]

    def summary(self):
        return dict(A=self.A, S=self.S, S_inputs=self.S_in, J=self.J, J_inputs=self.J_in,
                    previous=self.previous, uv=self.uv, before_J=self.before.record(),
                    last_after_J=self.after.last)

    def complete(self, w, cut):
        t = self.after.fork()
        pulses = self.pulses + t.run(w.after)
        assert len(pulses) == w.core
        gains = Counter(g for g in pulses if len(g) > 1)
        if self.edit:
            _, edge, change = self.edit
            gains[edge] += change
        assert gains == w.groups
        t.run(w.finish)
        assert set(t.delta(cut).values()) == {w.M}
        t.contact(t.R)
        return t


def case(w, x, P):
    m = len(w.R)
    cut, acts = history(w.R, [('J' if P else '', 'J')] * 2 + [('A' if x else '', '')])
    assert acts == [str(P) * m] * 2
    assert cut.drive('A', 'S') == x - F(1, m) and cut.drive('J', 'S') == -F(1, m)
    assert cut.drive('S', 'A') == 2*P - 1 - F(1, m)
    intact = Trial(w, cut)
    assert intact.A == ('0110' if x else '1001')
    index = {(0, 1): 0, (1, 1): 1, (1, 0): 2, (0, 0): 3}[x, P]
    pos = w.mark[index]
    alt = Trial(w, cut, drop_A=pos)
    other = next(k for k in w.mark if k != pos and 'A' in intact.pulses[k-1])
    inert = Trial(w, cut, drop_A=other)
    assert inert.pulses == intact.pulses and inert.after.Q == intact.after.Q
    assert intact.A == alt.A and intact.pulses[:pos] == alt.pulses[:pos]
    assert [k for k in range(4) if intact.S[k] != alt.S[k]] == [index]
    assert intact.S == {(0, 0): '0010', (0, 1): '1000', (1, 0): '0001', (1, 1): '0100'}[x, P]
    assert intact.S[index] == str(P)
    assert intact.J == ('011' if x else '100')
    assert alt.J == {(0, 0): '000', (0, 1): '011', (1, 0): '100', (1, 1): '111'}[x, P]
    for run in (intact, alt):
        u, v = run.uv
        assert F(run.J_in[0]) == v - m*u - F(1, m)
        second = F(run.J_in[0]) - m*int(run.J[0]) + 1
        assert list(map(F, run.J_in[1:])) == [second, second + int(run.J[1])]
    assert intact.after.Q == alt.after.Q  # The last J pulse can still differ here.

    # Silent and firing sides of the *selected* S read, including added pulses.
    on, off = (intact, alt) if P else (alt, intact)
    pair = 'JK' if index in (0, 2) else 'JS'
    when = pos + (pair == 'JK')
    assert on.pulses[when] == pair and off.pulses[when] == 'J'
    delta = on.before.delta(off.before)
    assert {k:v for k,v in delta.items() if v} == {pair: 1}
    controls = {}
    trials = [intact, alt, inert]
    for name, change, source, target in [('remove', -1, on, off), ('add', 1, off, on)]:
        run = Trial(w, cut, drop_A=pos if source is alt else None, edit=(when, pair, change))
        assert run.pulses[:w.first] == source.pulses[:w.first]
        assert run.before.record() == target.before.record() and run.J == target.J
        controls[name] = run.J
        trials.append(run)
    if pair == 'JK':
        blocked = Trial(w, cut, drop_A=pos if on is alt else None, drop_K=when)
        assert blocked.S == on.S and blocked.before.record() == off.before.record()
        assert blocked.J == off.J
        controls['block_S_at_K'] = blocked.J
        trials.append(blocked)

    restart = cut.fork()
    restart.contact(w.R)
    copies = [r.complete(w, cut) for r in trials]
    for t in copies:
        assert t.record() == copies[0].record()
        assert t.last == restart.last and set(t.delta(restart).values()) == {w.M}
    common = copies[0].record()
    for t in [restart] + copies:
        t.run([t.R] * (m-1) + ['SC'])
        next_uses = t.cycle_to_cut('', t.R)
        assert next_uses == [str(x)*m] + ['0'*m] * (m-1)
        t.restore()
    for t in copies:
        assert t.last == restart.last and set(t.delta(restart).values()) == {w.M}
    return dict(**w.info(), x=x, P=P, cut=cut.record(), position=('I','II','III','IV')[index],
                pair=pair, intact=intact.summary(), omission=alt.summary(),
                other_position=('I','II','III','IV')[w.mark.index(other)],
                other_J=inert.J, controls=controls, forced_restart=common,
                next_uses=dict(zip(w.R, next_uses, strict=True)))


def limits(w):
    cut, _ = history(w.R, [('A', '')])
    ordinary, early = Trial(w, cut), Trial(w, cut, drop_K=w.early_K)
    assert ordinary.J_in[0] == '-1/3' and early.J_in[0] == '-4/3'
    activities, sender_inputs = [], []
    for run in (ordinary, Trial(w, cut, shorten=True)):
        t = run.after.fork()
        t.run(w.after + w.finish)
        diffs = {k:v-w.M for k,v in t.delta(cut).items() if v != w.M}
        assert diffs == ({} if run is ordinary else {'JS': -1})
        t.restore()
        sender_inputs.append(str(t.drive('S', 'C')))
        activities += t.cycle_to_cut('', 'J', expect_send=run is ordinary)
    assert sender_inputs == ['1', '0']
    assert activities == ['000', '111']
    empty, _ = history(w.R, [('', '')])
    baseline = empty.fork()
    baseline.restore()
    baseline_K = baseline.cycle_to_cut('', 'K')
    t = Trial(w, empty).after.fork()
    t.run(w.after)
    gain = t.drive('K', 'S') - empty.drive('K', 'S')
    t.restore()
    empty_send = t.drive('S', 'C')
    K = t.cycle_to_cut('', 'K', expect_send=False)
    assert empty_send == -45
    assert gain == 36 and baseline_K == ['000'] and K == ['111']
    unused, _ = history(w.R, [('AJ', '')])
    extra = Trial(w, unused)
    assert extra.J_in[0] == '2/3' and extra.J[0] == '1'
    return dict(m=3, first_J=[ordinary.J_in[0], early.J_in[0]],
                next_J_full_then_short=activities, next_sender_full_then_short=sender_inputs,
                unfinished_K_gain=str(gain), unfinished_sender=str(empty_send),
                baseline_next_K=baseline_K[0], unfinished_next_K=K[0],
                one_left_at_J=extra.J_in[0])


def main():
    words = [Word(m) for m in (3, 4, 5)]
    panel = [case(w, x, P) for w in words for x, P in product((0, 1), repeat=2)]
    print(json.dumps(dict(panel=panel, limits=limits(words[0])), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
