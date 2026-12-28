"""Recover possible past questions from the unchanged worker's completed state.
This is an examiner's analysis. No answers or histories are given to Ada.
Run python3 -ISB reconstruct.py > new-reconstruction.json
"""
from copy import deepcopy
from hashlib import sha256
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import gzip
import json
import sys

HERE = Path(__file__).resolve().parent
# Reuse only the comparison of saved states and pinned archive identity.
sys.path.insert(0,str(HERE))
from history import full, ARCHIVE, DIGEST


def turn(start, k, row):
    if row[k] is not None:
        return None
    x = deepcopy(start)
    x.start(k, row[9])
    steps=[]
    while True:
        a=x.act()
        if a['ask'] is None:
            steps.append([a])
            break
        q=a['ask']
        if row[q] is None:
            return None
        assert q != k and q<9
        steps.append([a,row[q]])
        x.hear(row[q])
    if [x.read(0,x.r,c) for c in range(10)] != row:
        return None
    return x,[[k,row[9]],steps]


def original_state(Ada, record):
    pub, pages = record
    s=Ada(pub,'derive')
    for op, steps in pages:
        s.start(*op)
        for step in steps:
            a = s.act()
            assert json.loads(json.dumps(a))==step[0]
            if a['ask'] is not None:
                assert step[1] in (0,1)
                s.hear(step[1])
    return s


def possible(Ada, saved):
    # This part sees only the completed state. No device, question list or log.
    x=Ada(list(saved.public),'derive')
    series=[]
    for i in range(8,8+saved.pages):
        row=[saved.read(0,i,c) for c in range(10)]
        choices={}
        for k in range(9):
            v=turn(x,k,row)
            if v is not None:
                choices[k]=v
        assert choices
        x=next(iter(choices.values()))[0]
        # This check is what permits joining any compatible local choices.
        # No observed result from a later encounter is used in earlier acts.
        assert all(full(vars(y))==full(vars(x)) for y,_ in choices.values())
        series.append({k:op for k,(_,op) in choices.items()})
    assert full(vars(x)) == full(vars(saved))
    return series


def describe(candidates, questions):
    pieces=[]
    for j,k in enumerate(questions):
        info=candidates[j][k][1]
        pieces.append(dict(asked=[a['ask'] for a,_ in info[:-1]],
                           predicted=[a['predict'] for a,_ in info[:-1]],
                           heard=[v for _,v in info[:-1]],
                           forecast=[s[0]['forecast'] for s in info]))
    return pieces


def examine(root):
    sys.path[:0]=[str(root/'composite'),str(root/'tests')]
    from candidate import Ada
    import alternative
    with gzip.open(root/'results/cross-replay.jsonl.gz','rt') as f:
        raw=list(map(json.loads,f))
    raw.extend(json.loads((root/'validation/opportunity.json').read_text()))
    examples={(r['family'],r['index']):r['record'] for r in raw}
    assert len(examples)==8
    out=[]
    for (family,index),record in examples.items():
        original=original_state(Ada,record)
        choices=possible(Ada,original)
        possible_lists=list(product(*choices))
        original_questions=tuple(row[0][0] for row in record[1])
        assert original_questions in possible_lists and len(set(original_questions))==8
        distinct=[q for q in possible_lists if len(set(q))==len(q)]
        same_set=[q for q in distinct if set(q)==set(original_questions)]
        baseline=describe(choices,original_questions)
        change_of_path,change_of_probe,change_of_main=[],[],[]
        for q in possible_lists:
            trace=describe(choices,q)
            if [a['asked'] for a in trace] != [a['asked'] for a in baseline]:
                change_of_path.append(q)
            if [dict(zip(a['asked'],a['predicted'])) for a in trace] != [
                    dict(zip(a['asked'],a['predicted'])) for a in baseline]:
                change_of_probe.append(q)
            if [a['forecast'] for a in trace] != [a['forecast'] for a in baseline]:
                change_of_main.append(q)
            if q in distinct or q==original_questions:
                # Recheck these histories by replaying from scratch and
                # using the supplied independent list implementation too.
                log=json.loads(json.dumps([list(original.public),[choices[j][k] for j,k in enumerate(q)]]))
                actual=original_state(Ada,log)
                assert full(vars(actual))==full(vars(original))
                alternative.inspect(log,'derive')
        result=dict(family=family,index=index,recorded_questions=original_questions,
                    choices_by_piece=[list(c) for c in choices],
                    possible_question_lists=len(possible_lists),
                    without_repetitions=distinct,with_same_unordered_set=same_set,
                    different_request_orders=len(change_of_path),
                    different_probe_predictions=len(change_of_probe),
                    different_target_forecast_sequences_ignoring_name=len(change_of_main))
        if index==640:
            examples640=[]
            for seq in same_set:
                p=describe(choices,seq)[2]
                pos=p['asked'].index(2)
                step=choices[2][seq[2]][1][pos][0]
                examples640.append(dict(questions=seq,third_piece=p,
                    withheld_when_asking_Q=seq[2],target_forecast_when_asking_Q=p['forecast'][pos],
                    Q_prediction=p['predicted'][pos],Q_reply=p['heard'][pos],
                    target_proposals_when_asking_Q=step['grounds']))
            result['case640']=examples640
        out.append(result)
    return dict(archive=DIGEST, evidence='completed derive worker with one reply per request',cases=out)


if __name__=='__main__':
    if not __debug__ or sha256(ARCHIVE.read_bytes()).hexdigest() != DIGEST:
        raise SystemExit('Use the specified archive and normal Python checks.')
    with TemporaryDirectory() as d, ZipFile(ARCHIVE) as z:
        assert z.testzip() is None
        z.extractall(d)
        report=examine(Path(d)/'Ada-small-replay')
    print(json.dumps(report, sort_keys=True,indent=2))
