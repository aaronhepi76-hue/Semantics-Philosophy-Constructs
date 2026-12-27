"""Independent finite checks for the two reports. Python 3.10+, standard library.
No original study or learner is invoked. All rules below are explicit reconstructions.
Run with python3 -B check.py > replay.json.
"""
from itertools import product
from collections import defaultdict, Counter
import json


def require(truth, label):
    if not truth:
        raise AssertionError(label)


def sign(x):
    return (x > 0) - (x < 0)


def profile(cases, view, truth):
    """Measure information in the view separately from a rule's agreement with truth."""
    groups = defaultdict(Counter)
    for row in cases:
        groups[view(row)][truth(row)] += 1
    return dict(cases=sum(sum(c.values()) for c in groups.values()),
                distinct=len(groups),
                ambiguous=sum(len(c) > 1 for c in groups.values()),
                settled=sum(sum(c.values()) for c in groups.values() if len(c) == 1),
                most_agreements=sum(max(c.values()) for c in groups.values()))


def lamps():
    # Joints 1. The third variable, band2, enters neither channel.
    states = list(product(range(2), range(3), range(2)))

    def read(z, s=1, offset=0, extra=0):
        l, a, _ = z
        return offset+s*(2*l+a+extra), offset+s*a

    def raw(z):
        return read(z)

    def flip(z):
        return read(z, -1, 10)

    def diff(t):
        return t[0]-t[1]

    def fault(z):
        return read(z, extra=1)

    def lamp(z):
        return z[0]

    def cal(t, anchors):
        low, high = map(diff, anchors)
        return int(2*(diff(t)-low)/(high-low) >= 1)

    def anchors(f):
        return [f((l, 0, 0)) for l in (0, 1)]

    views = dict(first=lambda z: raw(z)[0],
                 threshold=lambda z: int(raw(z)[0] >= 2),
                 pair=raw, recoded=flip, plus_one=fault,
                 with_computed_bit=lambda z: (raw(z), int(diff(raw(z)) >= 1)))
    out = {k: profile(states, v, lamp) for k, v in views.items()}
    out["threshold_positive"] = sum(views["threshold"](z) for z in states)
    out["recoded_pairs_different"] = sum(raw(z) != flip(z) for z in states)
    out["unchanged_unadjusted_bits"] = sum((diff(raw(z)) >= 1) ==
                                           (diff(flip(z)) >= 1) for z in states)
    out["calibrated_stable"] = sum(cal(raw(z), anchors(raw)) ==
                                   cal(flip(z), anchors(flip)) == lamp(z) for z in states)
    out["false_positives_plus_one"] = sum(cal(fault(z), anchors(raw)) and not lamp(z)
                                         for z in states)
    out["fixed_absolute_difference_rule"] = sum(int(abs(diff(f(z))) >= 2) == lamp(z)
                                                for z in states for f in (raw, flip, fault))
    out["symmetry"] = {"positive_polarity": [0, 2], "negative_polarity": [0, -2],
                       "negative_plus_extra_two": [2, 0]}
    require(out["threshold_positive"] == 8 and out["pair"]["distinct"] == 6, 'lamp counts')
    require(out["pair"] == out["with_computed_bit"], 'redundant bit')
    require(all(out[k]["settled"] == 12 for k in ('pair','recoded','plus_one')), 'raw lamp')
    require([out[k] for k in ('recoded_pairs_different', 'unchanged_unadjusted_bits',
                              'calibrated_stable', 'false_positives_plus_one',
                              'fixed_absolute_difference_rule')] == [12, 6, 12, 6, 36], 'recoding')
    return out


# Fixed priors 1. Scale and common offset affect both channels. Add a unit to
# the first channel for the separate drift regime. This is an assumption.
REGIMES = dict(base=(1, 0, 0), flip=(-1, 0, 0), scale=(2, 10, 0), drift=(1, 0, 1))
TRANSITIONS = list(product(product(range(2), range(3)), repeat=2))


def episode_labels(hist):
    (l0, a0), (l1, a1) = hist
    return dict(static=l1, change=l1-l0, ambient=int(a0 != a1), both=(l0,l1))


def histories(hist, regime):
    s, o, b = regime
    raw = tuple((s*(2*l+a)+o+b, s*a+o) for l, a in hist)
    (x0,y0),(x1,y1) = raw
    d0,d1 = x0-y0,x1-y1
    motion = sign(d1-d0), sign(y1-y0)
    views = dict(raw=raw,
                 thresholds=tuple((int(x-y >= 1), int(y >= 1)) for x,y in raw),
                 signs=(sign(d0),sign(d1),*motion),
                 signs_of_channels=(sign(d0),sign(d1),sign(x1-x0),sign(y1-y0)),
                 graded=(d0,d1,*motion),
                 fixed_labels=(int(abs(d0) >= 2), int(abs(d1) >= 2), int(y0 != y1)))
    return views


def regime_test():
    table, reuse = {}, {}
    reads = {name: [(hist, histories(hist,r)) for hist in TRANSITIONS]
             for name,r in REGIMES.items()}
    keys = list(reads['base'][0][1])
    def check(rows):
        return {k:{u:profile(rows, lambda v:v[1][k],lambda v:episode_labels(v[0])[u])
                   for u in ('static','change','ambient','both')} for k in keys}
    for name, rows in reads.items():
        table[name] = check(rows)
    combined = sum(reads.values(), [])
    table['undisclosed_regime'] = check(combined)
    for k in keys:
        base_inputs = {v[k] for _,v in reads['base']}
        reuse[k] = dict(equal_to_own_baseline=sum(a[k] == b[k] for (_,a),(_,b) in
                                                  zip(reads['base'],reads['scale'])),
                        has_baseline_entry=sum(v[k] in base_inputs for _,v in reads['scale']))
    accepted = 0
    for hist,v in combined:
        l0,l1,ac = v['fixed_labels']
        got = dict(static=l1, change=l1-l0, ambient=ac,both=(l0,l1))
        require(got == episode_labels(hist), f'uniform decoder {hist!r}')
        accepted += 1
    require(accepted == 144, 'all regimes')
    require([reuse[k]['has_baseline_entry'] for k in ('raw','signs','graded')] ==
            [0,36,9], 'input lookup')
    base = table['base']['thresholds']['ambient']
    require((base['settled'], base['most_agreements']) == (20,28), 'ambient threshold')
    drift = table['drift']['signs']['static']
    require((drift['ambiguous'],drift['settled'],drift['most_agreements']) ==
            (3,18,27), 'signs')
    # Failure beyond scope. A differential bias of 2 when off and no bias
    # when on yield the same pair even before recoding.
    off = histories(((0,0),(0,0)), (1,0,2))['raw']
    on = histories(((1,0),(1,0)), REGIMES['base'])['raw']
    require(off == on, 'collision beyond the four regimes')
    return dict(regimes=REGIMES, evidence=table, scale_reuse=reuse,
                common_decoder_all_answers=accepted, outside_scope_equal_readings=off)


def brightness():
    rows = list(product((2,6,12,18), repeat=2))
    def fixed(z):
        return tuple(min(x,10) for x in z)

    def gain(z):
        return 0.5 if fixed(z)[0] == 10 else 1

    def adaptive(z):
        return fixed(z)[0], min(10,z[1]*gain(z))

    def with_gain(z):
        return adaptive(z) + (gain(z),)

    def with_flag(z):
        a,b = adaptive(z)
        return a,b,a==10,b==10

    def second_probe(i):
        return i*0.5 if min(i,10) == 10 else i

    def unsteered(z):
        return tuple(min(10,i*0.5) for i in z)

    def recover(z):
        return tuple(2*second_probe(i) if min(i,10) == 10 else second_probe(i) for i in z)

    out = dict()
    for name,view in [('fixed',fixed),('second_reading_only',lambda z:adaptive(z)[1]),
                      ('adaptive',adaptive),('adaptive_with_gain',with_gain),
                      ('adaptive_with_flags',with_flag),
                      ('repeat_if_clipped',recover), ('fixed_half',unsteered)]:
        out[name] = dict(first=profile(rows,view,lambda z:z[0]),
                         second=profile(rows,view,lambda z:z[1]),
                         dim=profile(rows,view,lambda z:z[1]<z[0]))
    for name,method in [('fixed',fixed),('adaptive_naive',adaptive),
                        ('adaptive_inverse',lambda z:(adaptive(z)[0],adaptive(z)[1]/gain(z))),
                        ('repeat_if_clipped',recover),
                        ('fixed_half_inverse',lambda z: tuple(2*i for i in unsteered(z)))]:
        readings = [(z, method(z)) for z in rows]
        out[name+'_rule'] = dict(correct_second=sum(z[1] == y[1] for z,y in readings),
                                 correct_dim=sum((z[1] < z[0]) == (y[1] < y[0]) for z,y in readings),
                                 dim_errors=[z for z,y in readings if (z[1]<z[0]) != (y[1]<y[0])])
    require(out['adaptive'] == out['adaptive_with_gain'] ==
            out['adaptive_with_flags'], 'deterministic copies')
    require(out['adaptive']['dim']['settled'] == 14, 'ambiguous dimming')
    require(out['adaptive']['second']['settled'] == 12, 'ambiguous second level')
    require(adaptive((12,12)) == adaptive((18,12)) == (10,6), 'dimming collision')
    require(out['adaptive_naive_rule']['correct_second'] == 4 and
            out['adaptive_naive_rule']['correct_dim'] == 13,'naive rule')
    require(out['adaptive_inverse_rule']['dim_errors'] == [(18,12)],'gain error')
    require(out['fixed_rule']['correct_second'] == 8 and
            out['fixed_rule']['correct_dim'] == 15, 'fixed rule')
    require(all(recover(z) == tuple(2*y for y in unsteered(z)) == z for z in rows),
            'two successful ways')
    # In a changing scene a later repeat cannot reveal an already lost first value.
    require((min(12,10),0.5*6)==(min(18,10),0.5*6), 'probe after change')
    return out


def movement():
    cases = list(product((1,2),repeat=4))
    def rel(z):
        p0,p1,a0,a1 = z
        return p0-a0, p1-a1
    def delta(z):
        return z[1]-z[0]
    def step(z):
        return z[3]-z[2]
    out = dict(relative=profile(cases,rel,delta),
               plus_actual_step=profile(cases,lambda z:(rel(z),step(z)),delta))
    require((out['relative']['distinct'],out['relative']['ambiguous']) == (9,5),
            'relative motion')
    require(all(delta(z) == rel(z)[1]-rel(z)[0]+step(z) for z in cases),
            'motion identity')
    require(rel((2,2,2,1)) == rel((1,2,1,1)) == (0,1), 'motion collision')
    time_pairs = list(product(range(4),repeat=2))
    out['two_contacts'] = profile(time_pairs, lambda t:t, lambda t:sign(t[1]-t[0]))
    require(out['two_contacts']['settled']==16, 'contact pairs')
    # W1-W4. "Active" means luminous at the patch, not physical existence of a lamp.
    # An opaque patch masks that cell. Removing the original source prevents
    # later travel but has no effect on independently timed lamps elsewhere.
    cells = list(product(range(5),range(3)))
    points = {(1,0),(2,1),(3,2)}
    worlds = {'W1':(True,False),'W2':(False,False),'W3':(True,True),'W4':(False,True)}
    def active(w):
        return points - ({(2,1)} if w=='W4' else set())
    def visible(w):
        _,occ = worlds[w]
        return tuple('mask' if occ and xy==(2,1) else int(xy in active(w)) for xy in cells)
    def after(w):
        return int(not worlds[w][0])
    out['visible_pairs'] = [[w,v] for w,v in (('W1','W2'),('W3','W4'))
                            if visible(w)==visible(v)]
    out['visible_to_mover'] = profile(worlds,visible,lambda w:worlds[w][0])
    out['visible_to_middle'] = profile(worlds,visible,lambda w:int((2,1) in active(w)))
    out['final_light_after_source_removal'] = {w:after(w) for w in worlds}
    out['middle_given_mover_bound'] = [x for x in range(5) if abs(x-1)<=1 and abs(3-x)<=1]
    out['endpoint_given_only_start_and_bound'] = sorted({x2 for x1,x2 in product(range(5),repeat=2)
                                                         if abs(x1-1)<=1 and abs(x2-x1)<=1})
    out['endpoint_if_middle_known_to_be_two'] = [x for x in range(5) if abs(x-2)<=1]
    require(len(out['visible_pairs'])==2 and out['visible_to_mover']['settled']==0,
            'complete visible histories')
    require(out['middle_given_mover_bound']==[2], 'conditional uniqueness')
    return out


def notifications():
    # A simple finite trace model. All cells initially agree. A write copies
    # only to a disagreeing neighbour. 'E' emits before copying, 'R' on return.
    def record(old,origin,phases):
        other = 'R' if origin=='L' else 'L'
        if old==0:
            return [(origin,0,0)]
        early = phases[0 if origin=='L' else 1]=='E'
        return ([(origin,0,old),(other,0,0)] if early
                else [(other,0,0),(origin,0,0)])
    traces = {ph:{port:record(9,port,ph) for port in 'LR'} for ph in ('EE','ER','RE','RR')}
    output = dict(changes=traces, unchanged_left=record(0,'L','RR'),
                  changed_right=record(1,'R','RR'))
    mixed = traces['ER']
    require([e[:2] for e in mixed['L']] == [e[:2] for e in mixed['R']], 'mixed order')
    require((mixed['L'][0][2],mixed['R'][0][2])==(9,0), 'other value')
    require(output['unchanged_left']==output['changed_right'][:1] and
            len(output['changed_right'])==2, 'prefix')
    return output


def comparison():
    scenes = dict(A=(2,1,1), B=(2,3,1), C=(2,1,0), D=(5,1,1))
    fields = ['brightness','position','velocity']
    def compare(k):
        return [sign(x-y) for x,y in zip(scenes['A'],scenes[k])]
    def differs(k,field):
        return int(compare(k)[fields.index(field)] != 0)

    matches = {f:[k for k in scenes if not differs(k,f)] for f in fields}
    out = dict(matching=matches, full_comparison={k:compare(k) for k in scenes},
               unseen=[sign(x-y) for x,y in [(7,9),(7,7),(9,7)]])
    checks = [('A','D','brightness','velocity'),('A','C','velocity','brightness'),
              ('B','D','brightness','position'),('C','D','brightness','velocity')]
    out['AT'] = []
    for x0,x1,on,off in checks:
        a,b,c,d = (differs(k,f) for f in (off,on) for k in (x0,x1))
        out['AT'].append(dict(cases=[x0,x1,on,off],vector=[a,b,c,d],result=(d-c)-(b-a)))
    require([r['result'] for r in out['AT']] == [1,1,2,2], 'attention contrast')
    require(matches=={'brightness':list('ABC'),'position':list('ACD'),'velocity':list('ABD')},
            'groups')
    require(len(set(tuple(compare(k)) for k in scenes))==4,'comparison vectors')
    return out


def other_walls():
    scenes = {'A':(2,0), 'B':(0,2), 'C':(2,2)}
    vis = {k:(v,0) for k,(v,u) in scenes.items()}
    strip = {k:(v,sign(v+u-v)) for k,(v,u) in scenes.items()}
    fixed = {k: v+2*u for k,(v,u) in scenes.items()}
    require(vis['A']==vis['C'] and len(set(fixed.values())) ==
            len(set(strip.values()))==3, 'ultraviolet')
    histories = [(1,2), (2,1)]
    lists = lambda h: ((1,)*len(h),(1,)*sum(h))
    marks = lambda h: tuple(c for n in h for c in [1]*n+[0])
    require(lists(histories[0])==lists(histories[1]) and
            marks(histories[0])!=marks(histories[1]), 'timing')
    out = dict(visible=vis,strip=strip,weighted_fixed=fixed,unmatched=lists(histories[0]),
               fixed_delimiter=[marks(h) for h in histories])
    speeds = (-1,0,1)
    def valid(v):
        return [x for x in range(5) if x+2*v in range(5)]
    examined = 0
    velocities = []
    for v,w in product(speeds, repeat=2):
        count = 0
        for x,y in product(valid(v),valid(w)):
            if x==y:
                continue
            # Input to reader: starting and ending coordinates only.
            a,b = x+2*v,y+2*w
            d,e = a-x,b-y
            require((d==e, d*e<0, d==-e) == (v==w, v*w<0, v==-w),
                    'velocity comparison')
            count += 1
        require(count>0, 'shifted start example')
        examined += count
        velocities.append([v,w,count])
    out['shifted_velocities'] = velocities
    out['shifted_start_instances'] = examined
    out['always_different_agrees'] = sum(v!=w for v,w in product(speeds, repeat=2))
    # No independent one-bit summary of a three-valued speed can retain
    # all distinctions needed to compare two episodes. Try every pair of maps.
    codes = list(product((0,1), repeat=3))
    for test in (lambda p:p[0]==p[1], lambda p:p[0]*p[1]<0,lambda p:p[0]==-p[1]):
        for a,b in product(codes, repeat=2):
            v = lambda p:(a[p[0]+1],b[p[1]+1])
            z = profile(list(product(speeds,repeat=2)), v, test)
            require(z['ambiguous']>0, 'two independent one-bit summaries')
    out['one_bit_maps_tested_per_question'] = len(codes)**2
    return out


def representation_witness():
    # Illustrates ONE possible declared scope, not a reconstruction of an
    # unknown program. One component per organization, no background,
    # identity edit only. Boundary changes cover every baseline pair.
    states = list(product(range(2), range(3), range(2)))
    out = {}
    for raw in (True,False):
        def carrier(l,a,swapped):
            x = l ^ swapped
            return (2*x+a,a) if raw else x

        def reader(t):
            return int(t[0]-t[1] >= 1) if raw else t

        def translate_boundary(boundary):
            l,a,_ = boundary
            return l

        matches = []
        for opposite in (0,1):
            same = []
            for state in states:
                l,a,_ = state
                value = carrier(l,a,opposite)
                same.append(reader(value)==l)
                if not opposite:
                    local_and_global = {reader(y) for y in {value}}
                    require(local_and_global == {translate_boundary(state)},
                            'single component map')
            matches.append(sum(same))
        require(matches == [12,0], 'reversed pairing')
        out['raw' if raw else 'bit'] = matches
    # No count supplies the missing production and retention history.
    return out


def main():
    result = dict(lamp=lamps(),regimes=regime_test(), brightness=brightness(),
                  movement=movement(),cells=notifications(),comparison=comparison(),
                  other_walls=other_walls(),single_component_example=representation_witness())
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__ == '__main__':
    main()
