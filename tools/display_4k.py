"""Build a small self-contained reader for the two film 06 comparisons."""
import base64
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
E=ROOT/'experiments/video-arrivals/evidence'
sys.path.insert(0,str(E))
import movies
OUT=ROOT/'reports/detailed-video/Screen-06.html'


def data():
    band=json.loads((E/'band.json').read_text())
    d=movies.detail_cases('First look',3840)[6]
    assert d==band['film'] and d['ticks']==73
    samples=movies.detail_texture(2160,d)
    plan=movies.detail_plan(d)
    assert samples.shape==(2160,9)
    assert samples.dtype==movies.np.uint8
    for t,line in enumerate(plan.tolist()):
        for v,(a,b) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
            assert line[v]==[[t*a,0,1,0],[t*b,0,1,0]]
    for example in band['examples']:
        for pair,value in zip(example['pair'],example['south_byte_tick_8']):
            assert samples[1079,(example['x']-(8 if pair[0]=='+' else -8))%8]==value
    return dict(texture=base64.b64encode(samples).decode('ascii'),examples=band['examples'])


def render():
    return Path(__file__).with_name('screen_4k.html').read_text().replace(
        '@@MATERIAL@@',json.dumps(data(),separators=(',',':')))


if __name__=='__main__':
    OUT.write_text(render())
    print(OUT.name,OUT.stat().st_size)
