"""Change one contribution at its time of action. Exact ordinary contact updates."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from itertools import product
from paths import (F, EXPECTED, GRID, PRIOR, G, H, State, active, base, begin, card, d,
                   emit, inputs, ix, mask, offer, profile_witness, put, q, send,
                   series, twelve, who, widths, word)
from destination import signature

W, OLD, FIX = '134h', '1349', '456'


def contacts(s, cue='13'):
    return series(s, cue, ('58','2o'))


def cases(s, i=2):
    rows = signature(s, True)
    return [[p for p, ideal, (b,u,resp,ch,_,_) in zip(GRID, EXPECTED[i], rows)
             if (u, resp[2*b+u][1], ch[2*b+u])[z] != ideal] for z in range(3)]


def read(s, u=None, b=None):
    inp = inputs(s, active(s,'2') if b is None else b,
                 active(s,'o') if u is None else u)
    out = send(inp, '', '4j')
    return [str(twelve(inp,'4')),str(twelve(inp,'j')),who(out),
            int(q(out,'4j')-q(s,'4j'))]


def transfer_to(s, j, e, dest='9'):
    # Change the strength read from 4, compensating through an absent site.
    assert j == 'j' and '4' in who(s) and dest not in who(s)
    moved = put(put(s,'j4',q(s,'j4')-e), j+dest, q(s,j+dest)+e)
    assert sum(moved.loads[ix(j)]) == sum(s.loads[ix(j)])
    return moved


def local_delivery():
    # Independent input masks at the two recipients. Final fallback follows
    # field.step for the same actual pulses by forcing the observed response.
    def with_masks(s, to4, toj):
        m4, mj = offer(s, 'o', to4), offer(s, 'o', toj)
        pulses = ('4' if active(send(m4, '', '4'),'4') else '') + (
                  'j' if active(send(mj, '', 'j'),'j') else '')
        out = send(s, pulses)
        if to4 == toj:
            assert out == send(m4, '', '4j')
        return [str(d(m4,'4')), str(d(mj,'j')), who(out),
                int(q(out,'4j')-q(s,'4j'))]

    v = {}
    for name, i, p in [('A13',0,'13'),('B15',1,'15')]:
        s = contacts(base(i,0),p)
        v[name] = {f'{a}{b}':with_masks(s,a,b) for a,b in product((0,1),repeat=2)}
    assert v['A13']['01'] == ['-3/10','3/2','j',0]
    assert v['A13']['11'][2:] == ['4j',1]
    assert v['B15']['00'][3] == 0 and v['B15']['11'][3] == 1
    return v


def cue_or_response():
    s = begin('H',1,0,3)
    first = send(s,'12')
    assert 60*d(first,'2') == 1
    senders = contacts(s,'12')
    assert who(senders) == '258o' and d(senders,'j') == -F(2,3)
    assert d(offer(senders,'2',0),'j') == 1
    expected = {'intact':[-49,-39], 'cue':[6,16], 'sender':[-54,-44], 'both':[1,11]}
    branches = {}
    for drop_cue, drop_sender in product((False,True),repeat=2):
        key = ('intact','sender','cue','both')[2*int(drop_cue)+int(drop_sender)]
        cue = State(first.pulses,s.loads) if drop_cue else first
        joint = send(cue,'58','2o')
        assert joint.pulses == senders.pulses
        now = State(joint.pulses,cue.loads) if drop_sender else joint
        after = send(now,'','4j')
        assert who(after) == '4'
        rows = []
        for ng in (0,2):
            start = series(after,*([G]*ng))
            other = send(start,'12')
            moved = send(other,'58','2o')
            value = 60*d(other,'2')
            assert value == expected[key][ng//2]
            assert active(moved,'2') == drop_cue
            assert who(send(moved,'','4j')) == ('4' if drop_cue else '4j')
            rows.append({'G':ng,'60D2':int(value),'senders':who(moved),
                         'ordinary':read(moved), 'restore_2':read(moved,b=1),
                         'intercept_2':read(moved,b=0)})
        branches[key] = rows
    a = series(s,'12',('58','2o'),('','4j'),G,G)
    b = series(a,'12',('58','2o'),('','4j'),G,G)
    following = [contacts(t) for t in (a,b)]
    assert [d(send(t,'13'),'o') for t in (a,b)] == [F(1,6),F(1,3)]
    assert active(send(offer(following[0],'2',0),'','4j'),'4')
    return {'first':profile_witness(s,'12'),'first_without_2':read(senders,b=0),
            'omitted_increases':branches,
            'next_13':[profile_witness(t,'13') for t in (a,b)],
            'next_13_without_2':[read(p,b=0) for p in following]}


def block(s, *, w=W, loss='', forced=None, moved=0, helper='9',
          omit6=False, fix=FIX):
    """Time-ordered steps on one copy. No dependence on intended outcome.
    loss removes an actual 4j addition before or after the W decision.
    moved transfers an excess at the W read only. forced changes activation.
    omit6 removes only the change with 6, keeping the pulse.
    """
    pair = contacts(s)
    receipt = send(pair,'','4j')
    new = int(q(receipt,'4j')-q(s,'4j'))
    old_j4 = q(s,'4j')
    before = put(receipt,'4j',old_j4) if loss == 'early' else receipt
    group = send(before,w)
    sensed = transfer_to(group,'j',moved,helper) if moved else group
    conditional = send(sensed,'6','j')
    if forced is not None:
        conditional = send(sensed,'6j' if forced else '6')
    added = int(active(conditional,'j'))
    post = conditional
    if moved:
        # Restore the row used to decide. Retain the joint increase itself.
        post = put(put(post,'j4',q(group,'j4')),'j'+helper,q(group,'j'+helper)+
                   (added if helper == '6' else 0))
        assert post == send(group,'6j' if added else '6')
    if loss == 'late':
        post = put(post,'4j',old_j4)
    if omit6:
        post = put(post,'6j',q(s,'6j'))
    stage_f = send(post,fix)
    first_g = send(stage_f,G)
    end = send(first_g,G)
    assert q(end,'4j') == old_j4 + new*(not loss)
    assert q(end,'j6') == q(s,'j6') + added*(not omit6) + F(1,3)
    return end, {'read':int(twelve(pair,'j')), 'pulses':who(receipt),
                 'joint':new, 'retain':new*int(not loss),
                 'guard':int(twelve(sensed,'j')), 'guard_without_edit':int(twelve(group,'j')),
                 'j6':added, 'added':added*int(not omit6)}, (
                     receipt,before,group,post,stage_f,first_g,end)


def small_examples():
    res = {}
    for w in (OLD,W):
        res[w] = {}
        for i in range(3):
            s = base(i,0)
            a,meas,_ = block(s,w=w)
            assert meas['guard'] == 4-60*(w==OLD)-8*(i==2)
            res[w]['ABC'[i]] = [meas, [int(x) for x in widths(a)]]
    late = {}
    for t in (1,3,9,15,16,27,28,40):
        s = begin('first',1,0,t)
        f = contacts(s,'15')
        if t>=15:
            assert widths(s)[3] == -56 and widths(s)[1] == t-27
        late[t] = {'without_2_and_with_o':int(widths(s)[1]),
                   '258o':int(widths(s)[3]),'j_incorrect':cases(s,1)[1],
                   'ordinary_15':read(f)}
    # Original contacts H (no W) have no such late increase.
    assert widths(begin('H',1,0,28))[1] == -38
    return {'first':res,'failed_B_continuation':late}


def replacement():
    s = base(2,0)
    changes = {}
    # One omission. No change is made in any later block.
    for name in ('','early','late'):
        t = s
        lst = []
        for n in range(61):
            z,m,_ = block(t,loss=name if not n else '')
            if n:
                expected = {'':(4,-4-4*n,0),'early':(4*n,4,1),'late':(0,8*n,1)}
                assert (m['read'],m['guard'],m['j6']) == expected[name]
            else:
                assert m['guard'] == (4 if name == 'early' else -4)
            eo, ej, _ = cases(z)
            assert not eo
            if name == 'late':
                assert len(ej) == (9 if n < 3 else 7), (n,ej)
            else:
                assert not ej
            if n in (0,1,2,3,4,9,29,59):
                lst.append([n+1,m, [int(x) for x in widths(z)],ej])
            t = z
        changes[name or 'intact'] = lst
    early = block(s,loss='early')[0]
    assert widths(early) == widths(block(s)[0])
    assert widths(block(s,loss='early',omit6=True)[0])[3] == 0
    assert block(block(s)[0],loss='early')[1]['guard'] == 0
    # Reinstatement before the decision must recover the ordinary state.
    out = series(s,*H)
    removed = put(out,'4j',q(s,'4j'))
    reinstated = put(removed,'4j',q(s,'4j')+1)
    assert reinstated == out and series(reinstated,*word('conditional')[3:]) == block(s)[0]
    # Six common writes still pass when the last increase is removed.
    x = begin('six',2,0,1)
    shortened = put(x,'4j',q(x,'4j')-1)
    assert widths(shortened)[3] == 4 and widths(x)[3] == 8
    cutoff = {}
    for k in (0,1,2,13,15):
        z = base(2,k)
        values = []
        for t in range(2*k+4):
            z, m, _ = block(z,loss='early')
            assert m['j6'] == int(t>=2*k)
            if k == 1 and t >= 2:
                assert m['joint'] == 0 and block(z)[0] == block(z,loss='early')[0]
            values.append([m['joint'],m['j6']])
        cutoff[k] = {'actual_joint_and_alternative':values,
                     'performed':sum(x for x,_ in values),
                     'ineffective_requests':sum(1-x for x,_ in values)}
    return {'one_omission':changes, 'repeated_requests':cutoff,
            'early_without_substitution_next_258o':0,
            'six_without_most_recent_first_258o':int(widths(shortened)[3])}


def remove_from_view():
    observations = {}
    for k in (0,1,2,12,13,14,15,30,60):
        observations[k] = {}
        for cond in ('ordinary','every','never','all','older','newer'):
            s = base(2,k)
            fires = 0
            series_w = []
            for t in range(k+4):
                move = {'all':k+t+1,'older':k,'newer':t+1}.get(cond,0)
                s, m, _ = block(s,moved=move,forced={'every':True,'never':False}.get(cond))
                assert m['joint'] == 1
                if cond == 'all':
                    assert m['guard'] == 8+4*k+12*t
                if cond == 'older':
                    assert m['guard'] == 4*(k-1-t+fires)
                if cond == 'newer':
                    assert m['guard'] == 8+8*t-8*k+4*fires
                ex = {'ordinary':False,'every':True,'never':False,'all':True,
                      'older':k>=2,'newer':t>=k}[cond]
                assert m['j6'] == ex
                fires += m['added']
                assert widths(s)[2] == 3*(k-14-t-1+fires)
                if t in {0,k-1,k,k+3}:
                    series_w.append([t+1,m['guard'],fires,int(widths(s)[2]),len(cases(s)[1])])
            observations[k][cond] = series_w
    s = base(1,0)
    no_f = block(block(s,fix='')[0],fix='')[0]
    no_w,m,_ = block(s,w='')
    assert m['j6'] == 0
    assert d(offer(contacts(no_f),'2',0),'4') > 0
    assert d(contacts(no_w),'4') < 0
    z,_,_ = block(s,forced=False)
    assert widths(z)[3] == 0
    return {'columns':['block','W x 12','new j6 through block','258 x 12','j errors'],
            'measured':observations,
            'B_no_F_drive_on_58_after_two':str(d(offer(contacts(no_f),'2',0),'4')),
            'B_no_W_drive_on_258_after_one':str(d(contacts(no_w),'4'))}


def one_more():
    records = {}
    for k in (1,12,13,14,15):
        s = base(2,k)
        for t in range(k-1):
            s = block(s,forced=True)[0]
        a, m, seq = block(s)
        b, _, alt = block(s,forced=True)
        assert m['guard'] == -4-8*k and m['j6'] == 0
        restored = put(a,'6j',q(a,'6j')+1)
        assert restored == b
        assert widths(a)[2] == 3*(k-15) and widths(b)[2] == 3*(k-14)
        if k == 13:
            assert not cases(seq[3])[1] and len(cases(alt[3])[1]) == 18
            assert not cases(alt[5])[1]
            z = a
            for _ in range(10):
                z, _, probes = block(z,forced=True)
                assert all(not cases(t)[1] for t in probes)
        if k == 15:
            assert not cases(a)[1] and len(cases(b)[1]) == 18
            assert widths(block(a)[2][0])[2] == 3
            assert widths(begin('conditional',2,k,k))[2] == -42
        records[k] = {'W_x12':m['guard']}
        for key, v in [('ordinary',seq),('forced',alt)]:
            probes = (v[3],v[4],v[5],v[6],block(v[6])[2][0])
            records[k][key] = [[int(widths(t)[2]),len(cases(t)[1]),who(send(contacts(t,'12'),'','4j'))]
                               for t in probes]
    return {'columns':['258 drive x12','j errors out of 27','receivers on 12'],
            'rows':['after conditional','F','G','G again','after next first read'],
            'last_choice_after_forced_prefix':records}


if __name__ == '__main__':
    emit({'drives':'In twelfths unless stated. Reads list D4, Dj, pulses, 4j change.',
          'separate_inputs_fractional_drives':local_delivery(),
          'picture_or_sender':cue_or_response(), 'two_W_groups':small_examples(),
          'replacement':replacement(), 'which_part':remove_from_view(),
          'one_increase':one_more()})
