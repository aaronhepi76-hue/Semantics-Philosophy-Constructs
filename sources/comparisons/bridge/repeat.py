"""Retrospective review of the recorded Fable studies. Run with CPython 3.12.
Only the seven identified outside files are used. All builder output, substitutions
and test copies live in a temporary directory. There is no new learner here.
"""
import argparse
import hashlib
import io
import itertools
import json
from collections import Counter
from dataclasses import replace
from fractions import Fraction as F
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

DIGESTS = {
    "Fable-Audit-and-Acceptance-Criteria.zip": "f80f15988f9bd998a411299bfc950c06971b2ac9d8c11ac7b4fb164a3e2f72de",
    "Fable-Chained-Middle-Bridge-E1-E3.zip": "c0ab16cf34a9297cfc79ec7890d808f19a7ac43812dde4ea39933b62f382bf0b",
    "Fable-Fixed-Priors-and-Comparison.zip": "51fde80684f4909337157f0e0ef28ee9d36bc5788d50eb65aaae85b7c49fc482",
    "Fable-Formal-Proof-of-Preconditions.zip": "b031cf5f2ac284989b98fa90d84dba9c7e539b2b03335ef2f97fb5e020f94b02",
    "Fable-Joints-Sensing-Observing-Perceiving.zip": "6c6c40d983d7a8a493041bb87893077395235388a6c3279814c013cd488562bb",
    "Fable-Preconditions-of-Perceiving.zip": "3c7b87c36c1ff55bb47a03ec1db2035c744db11f703ff5b22b118f994cae43e5",
    "Fable-Refined-SO-Preconditions.zip": "0eb3efe11fe5b64975b3d1cbc5deb029ee0e6c72c608711f6ae6d471438d9e07"
}
if not __debug__:
    raise SystemExit("Use Python with assertions enabled.")

def verified_inputs(directory):
    """Check all seven original files before running any of the studies."""
    inputs = {}
    for name, expected in DIGESTS.items():
        path = directory / name
        if not path.is_file():
            raise SystemExit(f"Missing original file: {path}")
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != expected:
            raise SystemExit(f"Unexpected SHA-256 for {path}")
        inputs[name] = data
    return inputs

def unpack(label, parent, inputs):
    matches = [name for name in DIGESTS if name.startswith("Fable-" + label)]
    name, = matches
    root = parent / label
    with ZipFile(io.BytesIO(inputs[name])) as z:
        assert z.testzip() is None
        for entry in z.namelist():
            assert not entry.startswith('/') and '..' not in Path(entry).parts
            z.extract(entry, root)
    folder, = root.iterdir()
    return folder

def row(n, lit):
    return tuple(int(cell in lit) for cell in range(n))

def lit(section):
    return [i for i,b in enumerate(section) if b]

def summarise(outs, trace):
    return {
        "cover_report": [list(o.occluded_cells) for o in outs],
        "possible_views": [[lit(sec) for sec in o.sections] for o in outs],
        "ordinary_predictions": trace["predicted_visible_by_tick"],
        "surprise_ticks": trace["surprise_ticks"],
        "branch_counts": trace["branch_counts"],
        "final_slots": trace["final_branches"],
    }

def cover_checks(lib, saved):
    grid = lib["run_spatial_grid_through_e1_e2"]
    track = lib["e3_track_occlusion_branches"]
    def play(study, stop, convention, fault=None):
        # Both studies include the additional first frame, position 0.
        extra = study=="B09"
        n = 7 if extra else 6
        end = 5 if extra else 4
        ambient = [F(x) for x in (8,8,11,7,9)][:end]
        loc = [0,1,2,2 if stop else 3,2 if stop else 4][:end]
        expected_cover = {
            "published": [(),(),(2,),(),()],
            "no_tag": [(),(),(),(),()],
            "stays": [(),(2,),(2,),(2,),(2,)],
            "lifts_before_3": [(),(2,),(2,),(),()],
            "lifts_before_4": [(),(2,),(2,),(2,),()],
        }[convention][:end]
        # For the two as-published views, input arrays are copied by value
        # from B08/B09. For the paired checks only, render the stated cover.
        def visible(t):
            if convention in ("published","no_tag"):
                return {5} if loc[t]==2 else {5,loc[t]}
            return {5,loc[t]}-set(expected_cover[t])
        frames = [row(n,visible(t)) for t in range(end)]
        masks = [[(1,1)]*(n-1) for _ in range(end)]
        if extra:
            masks[3][2:4] = [(1,0),(0,1)]
        seed = (23 if stop else 19) if extra else (13 if stop else 11)
        wires,outs = grid(frames,ambient,n,masks_by_tick=masks,occluded_by_tick=expected_cover,
                          noise_seed=seed,e1_lesion=fault)
        result = track(outs)
        record = summarise(outs,result)
        prefix = track(outs[:-1])
        record["slots_before_last_input"]=prefix["final_branches"]
        record["number_of_entries_in_prefix_prediction_log"]=len(prefix["predicted_visible_by_tick"])
        assert len(prefix["predicted_visible_by_tick"]) == end-1
        assert prefix["predicted_visible_by_tick"]==result["predicted_visible_by_tick"][:-1]
        return record,wires,outs
    records = {}
    for name in ("B08","B09"):
        records[name]={}
        for condition in ["published","no_tag","stays","lifts_before_3"] + (["lifts_before_4"] if name=="B09" else []):
            a,wa,oa = play(name,False,condition)
            b,wb,ob = play(name,True,condition)
            first = next((t for t in range(len(oa)) if oa[t]!=ob[t]),None)
            records[name][condition] = dict(moving=a,stopped=b,first_distinct_E2=first)
            if condition=="published":
                assert wa[:-1]==wb[:-1] and oa[:-1]==ob[:-1]
                assert a["ordinary_predictions"]==b["ordinary_predictions"]
                for tr,case in zip([a,b], ["episode_A_intact","episode_B_intact"] if name=="B08"
                                  else ["intact_move","intact_stop"]):
                    assert tr["branch_counts"]==saved[name][case]["branch_counts"]
                    assert tr["final_slots"]==saved[name][case]["final_branches"]
                if name=="B09":
                    flagged,wf,of=play(name,False,condition,"L1_silent_dropout")
                    assert wf==wa and of==oa and flagged==a
                    also_flagged,wf,of=play(name,True,condition,"L1_silent_dropout")
                    assert wf==wb and of==ob and also_flagged==b
                    before = saved[name]["lesion_silent_dropout"]["move_branch_counts"]
                    records[name][condition].update(
                        E1_fault_effect_on_all_records="identical",
                        moving_with_actual_E1_fault=flagged["branch_counts"],
                        stopped_with_actual_E1_fault=also_flagged["branch_counts"],
                        moving_with_E2_substitution=before,
                        moving_with_E2_forced_decision=saved[name]["lesion_forced_tiebreak"]["move_branch_counts"])
    return records

def study_code(root):
    return runpy.run_path(str(root/"build_bridge.py"))

def read_saved(root):
    return json.loads((root/"evidence/bridge_certificates.json").read_bytes())["certificates"]

def witness(fn, *args):
    try:
        return fn(*args)
    except (ValueError, AssertionError, IndexError) as error:
        return {"raised":type(error).__name__}

def observations(lib, saved):
    clock = lib["e2_glue_fast_and_slow_phase"]
    slow = lib["run_slow_fading_consumer"]
    grid = lib["run_spatial_grid_through_e1_e2"]
    track = lib["e3_track_occlusion_branches"]
    read_pos = lib["e3_track_crossings"]
    support = lib["e3_signed_support_frame"]
    combine = lib["e2_glue_spatial_line"]
    Sensor = lib["E1PairSensor"]
    checks = {}

    # Count actual calls in the archived certificates, on an additional replay.
    # The wrapper records arguments and returns the original value unchanged.
    record = {}
    original = Sensor.observe
    calls = Counter()
    def spy(obj, *args, **kwargs):
        calls[obj.lesion or "ordinary"]+=1
        return original(obj,*args,**kwargs)
    try:
        Sensor.observe = spy
        for index in range(1,13):
            name = f"B{index:02d}"
            calls.clear()
            builder = lib['cert_'+name.lower()]
            computed = builder() if index<12 else builder(saved)
            assert json.loads(json.dumps(computed))==saved[name]
            record[name] = dict(calls)
    finally:
        Sensor.observe = original
    checks['published_calls_to_E1_observe'] = record

    # KT-1, B03. Same room as published. Here the actual E1 sensor receives
    # the physical wall input, rather than the auxiliary listener's packets.
    room_b = []
    for lesion in [None,"L1_silent_dropout"]:
        s = Sensor('B03',lesion=lesion)
        log = []
        for t,(a,lamp) in enumerate([(7,7),(8,0),(9,7)]):
            ok = int(t!=1)
            y = F(a+lamp) if ok else None
            rec=s.observe(t,y,y,F(a) if ok else None,port_mask=(ok,ok),wall_mask=ok)
            log.append(dict(t=t,bits=rec.port_bits,wall_bit=s.prev_q,status=rec.contact_status))
        room_b.append(dict(lesion=lesion,readings=log))
    checks["KT1_B03"] = dict(direct=room_b,
                  separate_packet_listener_final=saved["B03"]["dropout_witness"]["lesion_silent_dropout_room_B_final_decoded"])

    # KT-3. Loss of both local copies of cell 2. The loss really passes through E1.
    masks=[[(1,1),(1,0),(0,1),(1,1),(1,1)]]
    wires,frames=grid([row(6,[0,2,3])],[F(8)],6,masks_by_tick=masks)
    frame=frames[0]
    assert len(frame.sections)==2 and wires[0][2].port_bits[0]=='?'
    checks["KT3"] = dict(candidates=[lit(x) for x in frame.sections],
        crossings=witness(read_pos,frames),support=witness(support,frame,frame),
        clock=witness(clock,[wires[0][2]],slow([F(1)],0)))
    # KT-4. Distinguish failure to infer from a genuinely unresolved history.
    def moving(tracks):
        frames=[row(12,[x+t*v for x,v in tracks]) for t in range(4)]
        _,outs=grid(frames,[F(a) for a in (8,10,7,11)],12)
        return outs
    checks['KT4']={}
    for label,spec in [('early',[(2,2),(3,-1)]),('coincidence',[(0,1),(4,-1)])]:
        world = moving(spec)
        evidence=[lit(o.sections[0]) for o in world]
        assert len(evidence[0])==2
        allowed=[]
        # Analyst explicitly assumes two persistent constant-speed objects.
        for v0,v1 in itertools.product(range(-2,3),repeat=2):
            paths=[[evidence[0][j]+t*v for t in range(4)] for j,v in enumerate([v0,v1])]
            if all(sorted(set(x))==observed for x,observed in zip(zip(*paths),evidence)):
                allowed.append(paths)
        checks["KT4"][label]=dict(views=evidence,tracker=witness(read_pos,world),
                                 possible_pairs_of_paths=allowed)

    # KT-5. Match the history length in both arms. Test common raw inversion
    # separately from the archived reversal applied to already-decoded bits.
    matched={}
    for lesion in [None,"L1_first_wire_latch"]:
        errors=0
        for b0,b1,swap,flip,k in itertools.product((0,1),(0,1),(False,True),(False,True),range(11)):
            sensor=Sensor('fresh',lesion=lesion)
            rec=sensor.observe(0,F(8+8*b0),F(8+8*b1),F(8),wire_swap=swap,polarity_flip=flip,decoy_u=(5+k)%11)
            expected=tuple(int(b!=flip) for b in ((b1,b0) if swap else (b0,b1)))
            errors+=int(rec.port_bits!=expected or rec.same_diff!=('same' if b0==b1 else 'diff'))
        persistent=Sensor('reused',lesion=lesion)
        answers=[persistent.observe(t,F(8),F(16),F(8),wire_swap=bool(t)).port_bits for t in (0,1)]
        matched[lesion or "ordinary"]=dict(fresh_violations_of_176=errors,reused_sensor_on_swap=answers)
    checks["KT5"] = dict(matched=matched,
        external_negative=Sensor("inv").observe(0,F(-8),F(-16),F(-8)).port_bits,
        internal_bit_flip=Sensor("inv").observe(0,F(8),F(16),F(8),polarity_flip=True).port_bits)

    # KT-6. Separate conditions described together in the report.
    def single(n, occupied):
        return grid([row(n,occupied)],[F(8)],n)[1][0]
    def ordinary_track(cells):
        vals=[row(6,s) for s in cells]
        return track(grid(vals,[F(8)]*len(vals),6)[1])['branch_counts']
    checks['KT6']=dict(
        dark_first_at_16=Sensor('high').observe(0,F(16),F(16),F(16)).port_bits,
        dark_first_at_16_extra_error=Sensor('high').observe(0,F(16)+F(1,9),F(16)+F(1,9),F(16)).port_bits,
        dark_first_at_8_extra_error=Sensor('err').observe(0,F(8)+F(1,9),F(8)+F(1,9),F(8)).port_bits,
        speed_three=witness(read_pos,moving([(0,3)])),
        visible_stop=ordinary_track([[0],[1],[1]]),
        acceleration=ordinary_track([[0],[1],[3]]),
        grid_exit=ordinary_track([[4],[5],[]]),
        disjoint=support(single(10,[0,1]),single(10,[6,7,8])),
        multiple=witness(support,single(10,range(10)),single(10,[1,2,6,7])))
    # KT-7. Pairing a correct signal with the wrong footprint, as distinct
    # from relabelling the records and footprints together.
    feet=[(i,i+1) for i in range(5)]
    changed=feet[:]
    changed[1],changed[2]=changed[2],changed[1]
    counts=Counter()
    restored=0
    for i,pattern in enumerate(itertools.product((0,1),repeat=6)):
        wires,outs=grid([pattern],[F(8)],6,noise_seed=i)
        got=combine(wires[0],6,changed,0)
        counts[got.regime]+=1
        remap=wires[0][:]
        remap[1],remap[2]=remap[2],remap[1]
        restored+=int(combine(remap,6,changed,0)==outs[0])
    s=Sensor('gap')
    t0=s.observe(0,F(16),F(16),F(8))
    t1=s.observe(1,None,None,None,port_mask=(0,0),wall_mask=0)
    t2=s.observe(2,F(16),F(16),F(8))
    t3=s.observe(3,F(16),F(16),F(8))
    checks["KT7"] = dict(misassigned_footprints=dict(counts),joint_reordering_restored=restored,
        gap=[dict(bits=r.port_bits,contact=r.contact_status,net=r.net_change) for r in (t0,t1,t2,t3)])
    return checks

def wall_comparison(lib, saved):
    """Retrospective comparisons only. All stages are the published ones."""
    grid = lib['run_spatial_grid_through_e1_e2']
    track = lib['e3_track_occlusion_branches']
    results = {}
    for name,ambient in [('published',[8,8,11,7,9]),('rising',[8,8,6,10,14])]:
        assert all(0<=v<=16 and abs(v-u)<=4 for u,v in zip([8]+ambient,ambient))
        frames = [row(7,occupied) for occupied in [[0,5],[1,5],[5],[3,5],[4,5]]]
        targets = [[(1,1)]*6 for _ in range(5)]
        targets[3][2:4]=[(1,0),(0,1)]
        results[name] = {"ambient":ambient}
        for gap,stale in itertools.product([False,True],repeat=2):
            walls=[[1]*6 for _ in range(5)]
            if gap:
                walls[3][3]=0     # Pair covering positions 3,4
            defect="L1_silent_dropout" if stale else None
            records,outs=grid(frames,list(map(F,ambient)),7,
                              masks_by_tick=targets,wall_masks_by_tick=walls,
                              occluded_by_tick=[(),(),(2,),(),()],
                              e1_lesion=defect,noise_seed=19)
            tr=track(outs)
            key=("missing_wall" if gap else "wall_present")+("_stale" if stale else "_ordinary")
            results[name][key]=dict(e1=[[r.port_bits for r in frame] for frame in records],
                                   e2=[x.regime for x in outs],
                                   e2_views=[[lit(sec) for sec in o.sections] for o in outs],
                                   e3_counts=tr['branch_counts'],final_slots=tr['final_branches'])
            if name=="rising" and gap and stale:
                assert tr['branch_counts']==[1,1,1,2,0] and outs[-1].regime=="GLUING_OBSTRUCTION"
            else:
                assert tr['branch_counts']==[1,1,1,2,1]
                assert tr['final_branches']==saved['B09']['intact_move']['final_branches']
    # A smaller case with all target contacts live and no occlusion at all.
    simple = {}
    for defect in (None,'L1_silent_dropout'):
        recs,outs=grid([(1,0,0,0)]*3,[F(6),F(10),F(14)],4,
                       wall_masks_by_tick=[[1,1,1],[1,0,1],[1,1,1]],e1_lesion=defect)
        simple[defect or "ordinary"]=dict(e1=[[r.port_bits for r in frame] for frame in recs],
                    e2=[x.regime for x in outs],e3_counts=track(outs)['branch_counts'])
    results['four_cells_only']=simple
    return results

def extra_examples(lib):
    S=lib["E1PairSensor"]
    diagnostics={}
    # Hold the actual E1 reports fixed. Suppressing just one field is
    # an intervention at E2, never a claim about a natural E1 failure.
    edges=[(0,1),(1,2),(0,2)]
    compare={}
    for p in itertools.product((0,1),repeat=3):
        records=[S(f'e_{k}').observe(0,F(8+8*p[i]),F(8+8*p[j]),F(8))
                 for k,(i,j) in enumerate(edges)]
        cases={'full':records,
               'hide_agreement':[replace(r,same_diff='?') for r in records],
               'hide_individual_answers':[replace(r,port_bits=('?','?')) for r in records]}
        results={}
        for key,rows in cases.items():
            spatial=lib['e2_glue_spatial_line'](rows,3,edges,0)
            relations=lib['e2_check_odd_triangle_presheaf'](rows)
            results[key]=[len(spatial.sections),relations['global_sol_size']]
            assert p in spatial.sections
        assert results=={'full':[1,2],'hide_agreement':[1,8],'hide_individual_answers':[8,2]}
        compare[''.join(map(str,p))]=dict(local_relations=[r.same_diff for r in records],
                                          counts_spatial_then_relational=results)
    diagnostics['use_of_agreement']=compare
    readings=[]
    for a,left,right in [(4,8,0),(4,8,8),(12,0,0),(12,0,8)]:
        y0,y1=a+left,a+right
        assert y0==12
        for ok in (0,1):
            rec=S("pair").observe(0,F(y0),F(y1),F(a) if ok else None,wall_mask=ok)
            assert rec.port_bits==((int(left>0),int(right>0)) if ok else ("?","?"))
            readings.append(dict(background=a,additions=[left,right],wall_available=bool(ok),
                                 targets=[y0,y1],E1_bits=rec.port_bits,
                                 E1_relation=rec.same_diff,status=rec.contact_status))
    # These three inequalities are a reviewer's deductions. No rule is
    # substituted into E1. Here we also check finite endpoints as a sanity check.
    e=F(1,16)
    levels=[F(0),F(7),F(8),F(9)]
    count=0
    for a,b,c,ep,eq,ew in itertools.product(range(17),levels,levels,[-e,0,e],[-e,0,e],[-e,0,e]):
        y,z,w=a+b+ep,a+c+eq,a+ew
        assert (abs(y-w)>F(7,2))==(b!=0)
        assert (abs(y-z)>F(7,2))==((b==0)!=(c==0))
        if (b==0)!=(c==0):
            assert (y>z)==(b!=0)
        count+=1
    diagnostics['raw_pairs'] = dict(fixed_first_target=readings,
          finite_examples_checked=count,reference_dark_max=str(2*e),
          same_lamp_status_max=str(2+2*e),different_lamp_status_min=str(7-2*e))

    # B03 Room A and Room B differ in the location of the omitted packet.
    for name,room,lost in [('A',[(10,0),(14,0),(16,0)],0),('B',[(7,7),(8,0),(9,7)],1)]:
        pair=[]
        for fault in (None,"L1_silent_dropout"):
            s=S("room",lesion=fault)
            log=[]
            for i,(a,lamp) in enumerate(room):
                ok=int(i!=lost)
                y=F(a+lamp) if ok else None
                out=s.observe(i,y,y,F(a) if ok else None,port_mask=(ok,ok),wall_mask=ok)
                log.append(dict(bits=out.port_bits,prev_q_after=s.prev_q,status=out.contact_status))
            pair.append(dict(fault=fault,log=log))
        diagnostics["direct_"+name]=pair

    # Can the clock have shifted while its exact offset is still unresolved?
    seq=(1,0,0,0)*10
    s=S('fast')
    fast=[s.observe(t,F(8+9*b),F(8),F(8)) for t,b in enumerate(seq)]
    samples=[F(1+8*b) for b in seq]
    slow=[lib['run_slow_fading_consumer'](samples,k) for k in range(4)]
    result=lib['e2_glue_fast_and_slow_phase'](fast,slow[2])
    assert result.recovered_phases==(2,3)
    diagnostics['two_offsets']=dict(fast_first_port=seq,slow_reads_by_offset=[x.reads for x in slow],
        actual_offset=2,returned_regime=result.regime,remaining_offsets=result.recovered_phases,
        number_of_fast_sections=len(result.sections))
    return diagnostics

def opposite_directions(lib):
    """Separate the effect of different histories from that of a hidden stop."""
    grid=lib['run_spatial_grid_through_e1_e2']
    track=lib['e3_track_occlusion_branches']
    cases={}
    for name,positions in [('increasing',[0,1,2,3]),('decreasing',[4,3,2,1])]:
        cover=[(),(2,),(2,),(2,)]
        frames=[row(6,{p,5}-set(mask)) for p,mask in zip(positions,cover)]
        cases[name]=grid(frames,list(map(F,[8,8,11,7])),6,occluded_by_tick=cover,noise_seed=11)[1]
    assert cases['increasing'][2]==cases['decreasing'][2]
    summaries={}
    for name,out in cases.items():
        record=summarise(out,track(out))
        record['prefix_slots']=track(out[:-1])['final_branches']
        record['without_extra_start_frame']=track(out[1:])['branch_counts']
        record['published_no_persistence_last_projection']=track(out,'L3_no_persistence')['trace'][-1]['predicted']
        other=next(c for n,c in cases.items() if n!=name)
        switch=track(out[:-1]+[other[-1]])
        assert switch['predicted_visible_by_tick']==record['ordinary_predictions']
        record['opposite_last_view_projection']=switch['predicted_visible_by_tick'][-1]
        record['opposite_last_view_surprise']=switch['surprise_ticks']
        summaries[name]=record
    return summaries

def all_two_object_cases(lib):
    """Finite extension of B10 with distinct starts, no label swaps or edits."""
    counts=Counter()
    grid=lib['run_spatial_grid_through_e1_e2']
    histories=Counter()
    for x,y in itertools.combinations(range(12),2):
        for u,v in itertools.product(range(-2,3),repeat=2):
            paths=[[x+t*u for t in range(4)],[y+t*v for t in range(4)]]
            if any(p<0 or p>=12 for path in paths for p in path):
                continue
            frames=tuple(row(12,both) for both in zip(*paths))
            _,out=grid(frames,list(map(F,[8,10,7,11])),12,noise_seed=32)
            assert all(o.sections==(f,) for o,f in zip(out,frames))
            histories[frames]+=1
            res=witness(lib['e3_track_crossings'],out)
            if any(sum(f)==1 for f in frames):
                group='coincide_at_a_reading'
            elif x+u>y+v:
                group='disjoint_first_order_reverses'
            else:
                group='disjoint_first_order_preserved'
            outcome=res.get('raised','exact' if res.get('trajectories')==paths else 'other_paths')
            counts[group+' / '+outcome]+=1
    assert max(histories.values())==1
    assert sum(counts.values())==len(histories)==807
    return dict(distinct_histories=len(histories),maximum_pairs_per_full_history=max(histories.values()),
                distinct_prefixes=[len({h[:t] for h in histories}) for t in range(1,5)],
                observations=dict(counts))

def lifecycle(root):
    """KT-8 and its controls, in a fresh temporary extraction of each study."""
    builder,=[p for p in root.glob("*.py") if not p.name.startswith("verify")]
    verifier,=root.glob("verify*.py")
    def execute(p,ok=True):
        proc=subprocess.run([sys.executable,"-ISB",p.name],cwd=root,
                            capture_output=True,text=True,timeout=180)
        assert (proc.returncode==0)==ok,(p.name,proc.returncode,proc.stdout[-500:],proc.stderr[-500:])
        return proc.returncode
    def collect():
        return {p.name:p.read_bytes() for p in sorted((root/'evidence').glob("*.json"))}
    data = collect()
    assert data
    record = dict(builder=builder.name,verifier=verifier.name,initial_verification=execute(verifier))
    old=root/"saved_json"
    old.mkdir()
    def park_files():
        for name in data:
            (root/'evidence'/name).replace(old/name)
    park_files()
    assert not collect()
    record['fresh_run']=execute(builder)
    record['fresh_verification']=execute(verifier)
    assert data==collect()
    record['identical_files_sha256']={name:hashlib.sha256(x).hexdigest() for name,x in data.items()}

    original=builder.read_text()
    # Does asking the verifier to check the work require a working builder?
    marker='from __future__ import annotations\n'
    assert original.count(marker)==1
    builder.write_text(original.replace(marker,marker+"raise RuntimeError('retrospective control')\n"))
    record['disabled_builder_execution']=execute(builder,False)
    record['verification_with_disabled_builder']=execute(verifier)
    # A second control replaces the main action with replay of a frozen record.
    # The ordinary definitions (including the two reviewed float calls) remain.
    split='if __name__ == "__main__":'
    assert original.count(split)==1
    builder.write_text(original.partition(split)[0]+split+'\n    from pathlib import Path\n    data = '+
                       repr(data)+'\n    for name, payload in data.items():\n'+
                       '        (Path("evidence") / name).write_bytes(payload)\n')
    park_files()
    assert not collect()
    record['replay_execution']=execute(builder)
    assert data==collect()
    record['verification_after_frozen_replay']=execute(verifier)
    builder.write_text(original)
    if builder.name=="build_bridge.py":
        f=root/'evidence'/'bridge_certificates.json'
        def edit_record(key,value,expect_success):
            revised=json.loads(data[f.name])
            episode=revised['certificates']['B08']['episode_B_intact']
            before=episode[key]
            assert before!=value
            episode[key]=value
            f.write_text(json.dumps(revised,sort_keys=True,indent=2)+'\n')
            result=execute(verifier,expect_success)
            f.write_bytes(data[f.name])
            return dict(key=key,original=before,replacement=value,verifier_exit=result)
        record['B08_changed_projection']=edit_record('predicted_visible_by_tick',[[],[],[[5]],[[0]]],True)
        record['B08_changed_surprise']=edit_record('surprise_ticks',[],False)
    assert data==collect() and builder.read_text()==original
    return record

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sources', required=True, type=Path,
                        help='Folder containing the seven exact original archives')
    parser.add_argument('--check', action='store_true',
                        help='Compare the new report with the saved report instead of printing it')
    options = parser.parse_args()
    inputs = verified_inputs(options.sources)
    if sys.version_info[:2]!=(3,12):
        print("Reference execution used CPython 3.12. A floating-point control depends on the Python version.",file=sys.stderr)
    results={}
    with TemporaryDirectory() as tmp:
        root=Path(tmp)
        audit=unpack('Audit',root,inputs)
        results['contents_of_audit']=[x.name for x in sorted(audit.rglob('*')) if x.is_file()]
        results['KT8']={}
        for num,name in [(1,'Joints'),(2,'Fixed'),(3,'Preconditions'),(4,'Formal'),(5,'Refined'),(7,'Chained')]:
            study=unpack(name,root,inputs)
            results['KT8'][str(num)]=lifecycle(study)
            if num==7:
                lib=study_code(study)
                saved=read_saved(study)
                results['KT1_and_KT2_cover']=cover_checks(lib,saved)
                results['KT1_and_KT3_to_KT7']=observations(lib,saved)
                results['changed_wall_cases']=wall_comparison(lib,saved)
                results['further_comparisons']=extra_examples(lib)
                results['B08_opposite_directions']=opposite_directions(lib)
                results['B10_two_objects']=all_two_object_cases(lib)
    report = json.dumps(results,indent=2,sort_keys=True) + '\n'
    if options.check:
        saved_report = Path(__file__).resolve().parent / 'records' / 'replay.json'
        if report.encode('utf-8') != saved_report.read_bytes():
            raise SystemExit("The replay differs from records/replay.json.")
        print("Verified seven inputs and reproduced the saved bridge report.")
    else:
        sys.stdout.buffer.write(report.encode('utf-8'))

if __name__=='__main__':
    main()
