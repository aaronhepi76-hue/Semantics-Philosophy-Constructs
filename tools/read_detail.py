"""Produce the self-contained display from the optically replayed target."""
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
E=ROOT/'experiments/ada-detail/evidence'
sys.path.insert(0,str(E))
from one_place import (P,X,Y,IN_CUT,FULL,POST,POST_LIGHTS,make_films,play,
                       detail_cases,loads,word,field)

OUT=ROOT/'reports/detailed-video/One-arrival.html'


def record(h,after):
    direct,incoming,prior,state=h[:4]
    return dict(pulse=word(state.pulses),inbound=bool(incoming&4),
                opt=list(direct),ns=loads(state)[1],drive=field.drive(prior,0),phase=after)


def collect():
    result={}
    truth=json.loads((E/'one_place.json').read_text())
    for label,index in (('continuous',0),('scrambled',9)):
        truth_row=truth[label]
        key=truth_row['individual'][0]['receive_tick']
        base,plan,raw,films=make_films(detail_cases('First look')[index])
        made=dict(tick=key,source=truth_row['source_frames'],variants=[])
        for v in range(2):
            actual,sender,end=play(films[v])
            changed,_,alternative=play(films[v],IN_CUT,only_at=key)
            assert json.loads(json.dumps(end))==truth_row['original'][v]
            assert json.loads(json.dumps(alternative))==truth_row['individual'][0]['live_incoming_cut_for_one_tick'][v]
            assert end['last']==alternative['last']=='ES'
            def series(history,expected):
                rows=[record(a,0) for a in history]
                prev=history[-1][3]
                for j,direct in enumerate(POST_LIGHTS):
                    nxt=field.step(prev,direct)
                    rows.append(record((direct,0,prev,nxt),j+1))
                    prev=nxt
                assert rows[-1]['pulse']==expected['after'][-1]
                assert rows[-1]['drive']==expected['drive_N']
                return rows
            pictures=[]
            for frame in raw[v]+[{p:[0,128,255][b+1] for p,b in cut.items()} for cut in POST]:
                pictures.append([frame.get((x,y),0) for y in range(Y-3,Y+5)
                                  for x in range(X-5,X+6)])
            made['variants'].append(dict(images=pictures,
                ordinary=series(actual,end),cut=series(changed,alternative),
                origin=[bool(row[3].pulses&1) for row in sender]))
        for i in range(36):
            a,b=made['variants']
            assert a['ordinary'][i]['opt']==b['ordinary'][i]['opt']
            assert a['cut'][i]==b['cut'][i]
            for site in [27,39,49,37]:
                assert a['images'][i][site]==b['images'][i][site]
        result[label]=made
    return result


def render(data):
    source=(Path(__file__).with_name('detail.html')).read_text()
    return source.replace('@@MOVIE@@',json.dumps(data,separators=(',',':')))


if __name__=='__main__':
    OUT.write_text(render(collect()))
    print(OUT.name,OUT.stat().st_size)
