"""Matched histories, intervention and restoration for the proposed examination."""
import sys
from copy import deepcopy
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dependence import acquisition, BITS, D, labels, named, written
from pause import E, R, OFFERS
from return_to_panel import Follow, initiate, look
from states import fields
from trials import output


def four():
    ordinary = None
    for fresh, unknown in product(BITS,repeat=2):
        taps, saved = acquisition(0,1,0,1 if fresh else None)
        face = {0:0,1:0,R:unknown,3:0,E:0}
        w,bank,prior,hearing,verdict,t = initiate(saved,D,face)
        state = fields(w,ordered=True),fields(bank,ordered=True)
        if ordinary is None:
            ordinary = state
        assert ordinary==state
        assert t==61 and hearing=={0:0,1:0,3:0,5:0} and verdict==0
        study = Follow(prior,D,hearing)
        assert study.before.changed == ((13,E),) and len(study.before.unknown)==5
        assert study.request(verdict) is None and study.request(None) is None
        zero,one = (study.alternatives(R,i) for i in BITS)
        assert sorted(len(next(iter(v))) for v in (zero,one))==[1,6]
        for late,accessible,condition in product(OFFERS,BITS,('fixed','changed','missing')):
            tap = deepcopy(taps)
            if not accessible:
                tap.taken.clear()
            source = study.before.after(late,tap.evidence)
            call = study.request(late)
            given = None
            left = study.alternatives()
            timing_assumed = left
            if late==1:
                assert call==R and tap.released==[(13,E)]
                assert source[13,E]==(fresh if accessible else None)
                present = {'fixed':unknown,'changed':1-unknown,'missing':None}[condition]
                given = look(bank,t+1,call,present)
                left = study.alternatives(call,given,stable=(condition=='fixed'))
                timing_assumed = study.alternatives(call,given)
            else:
                assert call is None and not source and not tap.released
            assert len(left)==(1 if late==1 and condition=='fixed' else 2)
            def amount(sets):
                return len(next(iter(sets))) if len(sets)==1 else 'open'
            truth = len(next(iter([zero,one][unknown])))
            if late==1 and condition=='changed':
                assert amount(timing_assumed)!=truth
            yield dict(fresh=fresh,earlier_R=unknown,late=late,prior_contact_tap=accessible,
                       later_display=condition,forecast=verdict,entry=prior[13][E],equal_state=1,
                       receipt_requested=int((13,E) in source),first_origin=source.get((13,E)),
                       contact=call,returned=given,dependent_entries=amount(left),
                       if_persistence_assumed=amount(timing_assumed),actual_entries=truth)


def pair():
    for d,b,new,C,other in product(BITS, repeat=5):
        _, original = acquisition(d,b,0,b if new else None)
        face = {1:0,2:0,3:C,4:1,E:other}
        models = {}
        changed = deepcopy(original)
        changed[0].rows[13][E] = 1-b
        back = deepcopy(changed)
        back[0].rows[13][E] = b
        assert fields(back,ordered=True)==fields(original,ordered=True)
        for name, current in (('original',original),('exchanged',changed),('restored',back)):
            w,bank,prior,hearing,v,t = initiate(current,0,face)
            assert list(hearing.items())==[(1,0),(2,0),(4,1)] and v==0
            study = Follow(prior,0,hearing)
            assert study.request(v) is None and study.request(None) is None
            assert study.unread==(3,5)
            requested = study.request(1-v)
            evidence = study.alternatives()
            if requested is not None:
                assert requested == E
                reply = look(bank,t+1,requested,face[requested])
                evidence = study.alternatives(requested,reply)
            assert len(evidence)==1
            models[name] = (requested,labels(next(iter(evidence))))
        base,swap,restored = (models[k] for k in ('original','exchanged','restored'))
        assert base==restored
        if d==0:
            assert {base[0],swap[0]}=={None,E}
            assert base[0]==(E if b else None)
            assert (base[1]==swap[1])==(other==0)
        else:
            assert base[0]==swap[0]==E and base[1]==swap[1]
        yield dict(early=d,original=b,repeated_on_request=new,C=C,E=other,
                   asked=written(hearing),received=written(hearing.values()),forecast=v,late=1-v,
                   need_original=base[0],need_exchanged=swap[0],need_restored=restored[0],
                   effects_original=base[1],effects_exchanged=swap[1],effects_restored=restored[1])


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    if len(sys.argv)==1:
        output(four())
    elif sys.argv[1:]==['--pair']:
        output(pair())
    else:
        sys.exit('python3 -ISB paired.py [--pair]')
