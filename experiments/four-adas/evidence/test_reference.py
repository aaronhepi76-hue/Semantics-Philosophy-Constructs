"""Dry range only. Check independent site tuples, record bits, interventions and symmetry."""
from collections import Counter
from unittest import TestCase, main
from reference import reference, FourReplay, FourState


def mix32(z):
    for power, coefficient in ((16, 0x7feb352d), (15, 0x846ca68b), (16, 1)):
        z %= 2**32
        z = (z ^ (z//(2**power))) * coefficient
    return z


def literal(k, n, d, family, seed=230237):
    assert 512 <= k <= 1023
    q = 2**d
    a = mix32(k ^ seed)
    b = mix32(a ^ 0x9e3779b9)
    empty = [(q-1, 0, 0)]*n
    def play(cells, g, changing, parent=0, isolated=False):
        xes = [1] + [mix32(b ^ (g * 0x85ebca6b) ^ (t * 0xc2b2ae35)) % 2 for t in range(1,64)]
        if not g:
            xes[16], xes[17] = 1-parent, parent
        sent, heard = [], []
        for x in xes:
            sent.append([int(s >= q//2) for s,p,r in cells])
            nxt = []
            for i, (s,p,r) in enumerate(cells):
                m = 0 if isolated else sent[-1][i-p-1]
                if i == 0:
                    heard.append(m)
                y = mix32(a ^ (((s*2+x)*2+m) * 0x27d4eb2d))
                new = y % q
                if m:
                    new ^= r
                    if x and s==q-1:
                        new ^= (1 if i == 0 else 0) if family else i
                if changing and y & 0x70000 == 0:
                    p = 1-p
                if changing and y & 0x380000 == 0:
                    r = 1-r
                nxt.append((new % q,p,r))
            cells = nxt
        sent.append([int(s >= q//2) for s,p,r in cells])
        return cells, sent, heard

    def same(rows):
        return all(x == y for x,y in zip(rows,rows[1:]))
    def component(cells,j):
        return [c[j] for c in cells]
    def joint(cells):
        return Counter(c[1:] for c in cells)
    def cross(x,y):
        return [(q-1, l[1], r[2]) for l,r in zip(x,y)]

    w = 0
    for i in range(2):
        u, us, _ = play(empty,0,True,i,True)
        f, fs, _ = play(empty,0,False,i)
        m, ms, _ = play(empty,0,True,i)
        w |= us[-1][0] << i | fs[-1][0] << (i+2) | ms[-1][0] << (i+4)
        if not i:
            u0,f0,m0 = u,f,m
    crossed = [cross(m0,m0),cross(m0,m),cross(m,m0),cross(m,m)]
    if component(u,0) == component(u0,0): w |= 64
    if component(m,1) != component(m0,1): w |= 128
    if component(m,2) != component(m0,2): w |= 256
    if m[0][1] != m0[0][1]: w |= 512
    if m[0][2] != m0[0][2]: w |= 1024
    if sum(component(m,1)) == sum(component(m0,1)): w |= 2048
    if sum(component(m,2)) == sum(component(m0,2)): w |= 4096
    if component(m,0) == component(m0,0): w |= 8192
    if joint(m0) == joint(m): w |= 16384
    if component(f0,0) == component(f,0): w |= 32768
    if same(list(map(joint, crossed))): w |= 65536
    if [x[1:] for x in u0] == [x[1:] for x in u]: w |= 131072

    answer = []
    for mode in range(4):
        line = crossed
        words = [w]
        for g in range(1,65):
            firsts, sent, heard, line2 = [], [], [], []
            for old in line:
                initial = []
                for i,(s,p,r) in enumerate(old):
                    if mode >= 2:
                        v = mix32(b ^ 0xa511e9b3 ^ (g*0x9e3779b9) ^ (i*0x7f4a7c15))
                        if v % 64 == 0: p = 1-p
                        if v // 64 % 64 == 0: r = 1-r
                    initial.append((q-1,p,r))
                firsts.append(initial[0])
                cells, outgoing, incoming = play(initial,g,mode % 2)
                sent.append(outgoing)
                heard.append(incoming)
                line2.append(cells)
            line = line2
            if g in [1,4,16,64]:
                word = int(''.join(str(bits[-1][0]) for bits in reversed(sent)), 2)
                if same(sent): word |= 16
                for j in range(3):
                    if same([component(cells,j) for cells in line]): word |= 32 << j
                if same(firsts): word |= 256
                if not same(heard): word |= 512
                words.append(word)
        answer.append(words)
    return answer


class Tests(TestCase):
    def test_direct(self):
        for case in ((512,4,2,0),(513,16,4,0),(714,8,8,1,0xfee1ffff),(1023,64,16,1)):
            with self.subTest(case=case):
                got = reference(*case)
                self.assertEqual(got, literal(*case))
                self.assertTrue(all(type(x) is int for row in got for x in row))
                self.assertTrue(all(row[0] < (1 << 18) and max(row[1:]) < 1024 for row in got))

    def test_founders(self):
        for family in (0,1):
            for n in (4,8,16,32,64):
                for d in (2,4,8,16):
                    case = FourReplay(631,n,d,family)
                    p,q = case.founders()
                    self.assertEqual([i for i in range(64) if p.marks[i]!=q.marks[i]], [16,17])
                    self.assertEqual(p.marks[16:18],(1,0))
                    self.assertEqual(p.states[:17],q.states[:17])
                    for i,s in enumerate(p.states[1].s):
                        if family:
                            self.assertEqual(s ^ p.states[1].s[1], int(i==0))
                        else:
                            self.assertEqual(s ^ p.states[1].s[0], i % case.q)
                    for life in case.founders("zero"):
                        for state in life.states:
                            self.assertTrue(all(len(set(row)) == 1 for row in state))
                        self.assertEqual(life.incoming, ((0,)*n,)*64)
                    for life in case.founders("self"):
                        self.assertEqual(life.incoming, life.pulses[:-1])
                    for life in case.founders(change=False):
                        self.assertTrue(all(state[1:] == case.blank[1:] for state in life.states))

    def test_controls(self):
        for family in range(2):
            case = FourReplay(701,8,4,family)
            for cond in range(4):
                for parents in (case.founders(),case.founders("zero")):
                    for lives in case.path(cond, 4, parents=parents, reset=True, trace_ages=(1,4)):
                        self.assertEqual(len(set(lives)),1)
                    frozen = case.lines(0, 4, parents=parents)
                    for old, life in zip(case.cross(parents), frozen):
                        self.assertEqual(old,life.start)
                        self.assertEqual(old[1:],life.end[1:])
                histories = list(case.path(cond,4,trace_ages=(1,2,3,4)))
                self.assertEqual(histories[-1],case.lines(cond,4))
                for g,lives in enumerate(histories,1):
                    for life,other in zip(lives,reversed(lives)):
                        self.assertEqual(life.act,life.pulses[-1][0])
                        self.assertEqual(life.offer(9,9),9)
                        self.assertEqual(life.offer(0,1),life.act)
                        self.assertEqual(life.offer(1,0),1-life.act)
                        self.assertEqual(life.states[0],life.start)
                        self.assertEqual(life.states[-1],life.end)
                        self.assertEqual(len(life.incoming),64)
                        self.assertEqual(len(life.pulses),65)
                        self.assertEqual(len(life.states),65)
                        for t in range(64):
                            for i in range(case.n):
                                want = life.pulses[t][i-1-life.states[t].p[i]]
                                self.assertEqual(life.inputs(i)[t], want)
                        params = dict(change=bool(cond & 1))
                        self.assertEqual(case.life(g,life.start,clamp=life.states,**params),life)
                        self.assertEqual(case.life(g,life.start,clamp=other.states,**params),other)
                        self.assertEqual(case.life(g,life.start,inputs={0:life.inputs()},**params),life)
                        source = life.start._replace(
                            p=(other.start.p[0],)+life.start.p[1:],
                            r=(other.start.r[0],)+life.start.r[1:])
                        replay = case.life(g,source,inputs={0: other.inputs()},**params)
                        def site0(l):
                            return [tuple(row[0] for row in state) for state in l.states]
                        self.assertEqual(site0(replay),site0(other))
                        self.assertEqual(replay.act,other.act)

    def test_symmetry(self):
        for d in (2,4):
            small = reference(582,1<<d,d,0)
            for n in ((1<<d)*2,64):
                larger = reference(582,n,d,0)
                self.assertEqual(small[:2],larger[:2])

    def test_local_necessity(self):
        sim = FourReplay(962,8,4,1)
        for cond in range(4):
            merged = False
            for lives in sim.path(cond,64,trace_ages=range(1,65)):
                w = sim.word(lives)
                if merged or w & 32 or (w & (256+512) == 256):
                    self.assertIn(w & 15, (0,15))
                if merged:
                    self.assertEqual(len(set(lives)),1)
                merged = merged or w & 224 == 224


if __name__ == '__main__':
    main()
