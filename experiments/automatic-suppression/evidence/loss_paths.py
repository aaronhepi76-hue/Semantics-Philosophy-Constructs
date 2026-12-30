"""What can be protected after a single missed joint increase?
Trial plan agenda/automatic-suppression/second-loss.md.
"""
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from paths import (F, active, base, card, d, emit, put, q, send, twelve, who,
                   widths)
from perturb import (W, block, cases, contacts)
from destination import signature

CHOICES = ('', 'early', 'late')


def state_at(s, k, t):
    # Read the actual row, then reconstruct how much each route has added.
    r = q(s,'4j') - 5 - k
    m = q(s,'6j') - 6 - F(t,3)
    assert 0 <= r <= t and 0 <= m <= t and r.denominator == m.denominator == 1
    r, m = int(r), int(m)
    return (k + r + m - t, 1 + t - 2*(k+r) + m), (r,m)


def pulse(s):
    return int(active(send(contacts(s),'','4j'),'j'))


def compare(s, a, b, t):
    dr = widths(s)
    assert dr[3] == 4*(a+1) and dr[2] == 3*(a-t-14)
    assert pulse(s) == (a>=0)
    w = send(s,W)
    assert twelve(w,'j') == 4*b


def full_range(s):
    # Only on fresh copies. No change from these copies reaches the next use.
    assert not any(cases(s)), (card(s),cases(s))
    assert all(jj==u for _,_,offers,_,_,_ in signature(s,True)
               for n,(_,jj) in enumerate(offers) for u in (n%2,))
    assert d(contacts(s),'4') > 0


def positions(s, rec, loss):
    receipt, prev, group, post, f, a, end = rec
    raw = send(group,'6','j')
    assert post == (put(raw,'4j',q(s,'4j')) if loss=='late' else raw)
    return (s, send(s,'13'),contacts(s),receipt,prev,group,raw,post,f,a,end)


def exhaustive(k, n=8):
    # A physical state remains the key. Do not predict by merging equal (a,b).
    # Preserve how many words, starting with which intervention, led to it.
    current = {(base(2,k),None):1}
    counts = Counter()
    levels = []
    for t in range(n):
        another = Counter()
        totals = Counter()
        seen = set()
        for (s,first), mult in current.items():
            (a,b),(r,m) = state_at(s,k,t)
            compare(s,a,b,t)
            assert (a>=0 and b>=3) == (k==0 and first=='early')
            for loss in CHOICES:
                end, actual, rows = block(s,loss=loss)
                v = first if t else loss
                after, stored = state_at(end,k,t+1)
                e = int(a >= 0 and loss != 'early')
                p = int(a >= 0 and not loss)
                g = int(b > 2*e)
                assert actual['read'] == 4*(a+1)
                assert actual['joint'] == (a>=0) and actual['retain']==p
                assert actual['guard']==4*(b-2*e) and actual['j6']==g
                assert after == (a+p+g-1, b+1-2*p+g)
                assert stored == (r+p,m+g)
                A,B = after
                compare(end,A,B,t+1)
                protected = (k==0 and v=='early')
                assert (A>=0 and B>=3)==protected
                if protected:
                    assert stored[1] == t+1 and A == stored[0]
                    full_range(end)
                    if t:
                        for copy in positions(s,rows,loss):
                            if copy not in seen:
                                full_range(copy)
                                seen.add(copy)
                                counts['protected_positions'] += 1
                else:
                    assert (A>=0) == (t+1-stored[0]<=k)
                    if A>=0:
                        assert not stored[1]
                    elif a>=0:
                        assert t+1-stored[0]==k+1
                    if a<0:
                        assert A<0
                totals['words'] += mult
                if A>=0:
                    totals['scheduled_pulse'] += mult
                if protected:
                    totals['protected'] += mult
                if loss and a<0:
                    totals['inactive_requests_this_step'] += mult
                if loss and a>=0:
                    totals['actual_omissions_this_step'] += mult
                another[(end,v)] += mult
                counts['distinct_transitions_checked'] += 1
        levels.append({'length':t+1,'distinct_complete_states':len(set(s for s,_ in another)),
                       'counts':dict(totals)})
        assert totals['words'] == 3**(t+1)
        assert totals['protected'] == (3**t if not k else 0)
        current = another
    return {'levels':levels,'distinct_checks':dict(counts)}


def selected(s, t):
    ab,rm = state_at(s,0,t)
    return {'a,b':ab,'r,m':rm,'offered_at_j_x12':list(map(int,widths(s))),
            'next_response':pulse(s),'incorrect':cases(s)[1]}


def two():
    s = base(2,0)
    intact = block(s)[0]
    early = block(s,loss='early')[0]
    late = block(s,loss='late')[0]
    assert all(state_at(v,0,1)[0]==k for v,k in (
        (intact,(0,0)),(early,(0,3)),(late,(-1,2))))
    assert early != intact and widths(early)==widths(intact)
    assert cases(early)==cases(intact)==[[],[],[]]
    choices = {'intact':intact,'early':early,'late':late}
    saved = {}
    for first, state in choices.items():
        saved[first or 'intact'] = {}
        for second in CHOICES:
            end, m, _ = block(state,loss=second)
            saved[first][second or 'intact'] = [m,selected(end,2)]
            if second != 'early' and first != 'late':
                assert m['guard'] == (-8 if first=='intact' else 4)
                assert widths(end)[3]==4*((1 if first=='intact' else 2)-int(bool(second)))

    good,m,rows = block(early,loss='late')
    no_change,om,alternative = block(early,loss='late',omit6=True)
    assert rows[3].pulses == alternative[3].pulses
    assert m['j6']==om['j6']==1 and m['added']==1 and om['added']==0
    assert not pulse(no_change)
    assert put(no_change,'j6',q(no_change,'j6')+1) == good
    ordinary, m0, _ = block(intact,loss='late')
    assert not pulse(ordinary) and pulse(good)
    output = {'ordinary':selected(ordinary,2),'early':selected(good,2),
              'early_without_second_j6_write':selected(no_change,2)}
    assert state_at(no_change,0,2)[0] == (-1,4)
    for temporary in ('6','9'):
        back, m, _ = block(intact,loss='late',moved=1,helper=temporary)
        assert m['guard']==4 and m['j6']==1
        assert back==put(ordinary,'j6',q(ordinary,'j6')+1)
        assert widths(back)==widths(good)
        assert state_at(back,0,2)[0] == (0,2)
        output['transfer_to_'+temporary] = selected(back,2)
    later = {}
    for state,label in ((back,'temporary'),(good,'early')):
        later[label] = {}
        for what in ('early','late'):
            result, read, _ = block(state,loss=what)
            later[label][what] = [read,selected(result,3)]
            assert pulse(result)==(what=='early' or label=='early')
            if what=='late':
                assert read['guard'] == (0 if label=='temporary' else 12)
    delayed = block(early)[0]
    # An ordinary intervening use makes the disputed extra write dispensable here.
    lost, _, _ = block(delayed,loss='late',omit6=True)
    assert state_at(lost,0,3)[0][0] == 0 and pulse(lost)
    return {'two_blocks':saved,'isolate_the_second_change':output,
            'third_omission':later,'delayed_double_omission':selected(lost,3)}


def later_gap(n):
    s = base(2,0)
    for j in range(n):
        s = block(s)[0]
    # One late omission following n intact blocks.
    s = block(s,loss='late')[0]
    changes, picks = [], {}
    previous = None
    for t in range(n+1,max(80,3*n+8)):
        (a,b),(r,m)=state_at(s,0,t)
        assert r==n and m==max(0,t-max(n+1,2*n))
        assert not pulse(s)
        p = []
        for pic in ('37','67'):
            cue = send(s,pic)
            assert 60*d(cue,'2') == 32-10*t
            before = contacts(s,pic)
            assert active(before,'o')
            if t >= 4:
                assert who(before)=='58o'
                assert twelve(before,'j')==18+3*n-2*t+3*m
            p.append(active(send(before,'','4j'),'j'))
        assert p[0]==p[1]
        if p[0] != previous:
            changes.append([t,p[0]])
            previous = p[0]
        if t in {n+1,3,4,35,36,37,53,54,60,72,73}:
            picks[t]=[a,b,int(widths(s)[1]),p[0],len(cases(s)[1])]
        s = block(s)[0]
    if n==18:
        assert changes==[[19,1],[36,0],[37,1]]
    if n==30:
        assert changes==[[31,1],[54,0],[73,1]]
    return {'changes_on_37_and_67':changes, 'snapshots':picks}


def delays():
    out = {}
    for n in (1,2,5,10,30):
        t = base(2,0)
        left, right = block(t)[0], block(t,loss='early')[0]
        for _ in range(n-1):
            left,right = block(left)[0], block(right)[0]
        left,right = [block(v,loss='late')[0] for v in (left,right)]
        assert not pulse(left) and pulse(right)
        out[n] = [selected(left,n+1),selected(right,n+1)]
    return out


if __name__ == '__main__':
    emit({'units':'Signed responses at j are in twelfths, ordered 58,58o,258,258o.',
          'exhaustive':{k:exhaustive(k) for k in (0,1,2)},
          'separate_disruptions':two(),'earlier_blocks_then_one_late':delays(),
          'gap_columns':['a','b','58o in twelfths','response on 37 and 67','incorrect at j'],
          'ordinary_after_late':{n:later_gap(n) for n in (0,1,2,5,10,17,18,19,30)}})
