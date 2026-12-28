"""Optional receiver check of new schedules. Load only five identified source files."""
import sys
import json
import tempfile
from collections import Counter
from copy import deepcopy
from hashlib import sha256
from itertools import product
from pathlib import Path
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from crosscheck import DIGEST
from next_use import condition, next_job
from pause import PLACES, E, OFFERS, run
from relevance import BITS, DISPLAYS, BLANKS, script
from states import fields

FILES = {
    'source_trace.py': '700840f6f53f6ff218aac6bde223c10320325769e9eecf39f445298d0f6fbfb4',
    'stroke.py': '83a1ca6004107836dc5696081e8b0ee6d247eeefe14a41112f33e9806f722f30',
    'organ.py': 'b184d99937f071e6f001511fb6fe0765ebea389ca3fbbf82717d3adb87bae36f',
    'candidate.py': 'd9640936935808a3a46b8b67e322a4ae765634404804110b5275709918c1d5a9',
    'plastic.py': 'fb44738d60edefb9c5c9af32eff91204138eee7a6fb53ccd98bddebb6f8b7ae9',
}
WIDE = (240,172,204,204,204,204,0,0,0,255)


def load(path):
    if sha256(Path(path).read_bytes()).hexdigest() != DIGEST:
        raise ValueError('Expected the exact original archive.')
    with ZipFile(path) as z, tempfile.TemporaryDirectory() as place:
        for name, expected in FILES.items():
            source = z.read('Before-the-next-question/receiver/' + name)
            if sha256(source).hexdigest() != expected:
                raise ValueError(name)
            Path(place,name).write_bytes(source)
        sys.path.insert(0,place)
        try:
            from source_trace import ViaSample
        finally:
            sys.path.pop(0)
    return ViaSample


def step(receiver, job, panel):
    ready = receiver.act(None if job is None else (job,1))
    contact = tuple(panel.get(i) if i in ready['strokes'] else None for i in PLACES)
    return receiver.contact(contact)


def forward(receiver, tape):
    return json.loads(json.dumps([step(receiver,*w) for w in tape]))


def sixth(make):
    totals = Counter()
    for d,b in product(BITS,repeat=2):
        body = make(WIDE)
        initial = script(d,b,BLANKS,None,DISPLAYS[0])[:35]
        assert forward(body,initial) == [s['event'] for s in run(6,initial)]
        assert body.b.read(0,body.b.r,E) is None and body.bits[E]==b
        totals['prefixes'] += 1
        for display in DISPLAYS:
            predicted = {z:[s['event'] for s in run(6,script(d,b,BLANKS,z,display))[35:]]
                         for z in OFFERS}
            for gap in product(OFFERS,repeat=4):
                last = [b, *(x for x in gap if x is not None)][-1]
                for current in (None,last):
                    worker = deepcopy(body)
                    trail = forward(worker,script(d,b,gap,current,display)[35:])
                    assert trail == predicted[current]
                    assert worker.b.read(0,worker.b.r-1,E) is None
                    assert worker.b.read(0,worker.b.r,E) == (b if current is None else current)
                    totals['six_step_continuations'] += 1
                    totals['six_step_events'] += len(trail)
    return totals


def seventh(make):
    totals = Counter()
    for d,b,r in product(BITS,repeat=3):
        display = (0,0,r,1-r)
        held = []
        for mark in OFFERS:
            ref, written = condition(d,b,display,mark)
            actual = make(WIDE)
            log = forward(actual,script(d,b,(0,0,0,0),mark,display)+[(None,{})]*16)
            assert log == [s['event'] for s in written]
            totals['full_prefixes'] += 1
            held.append(fields(actual,ordered=True))
            if mark is None:
                assert held[-1] == held[b]
                totals['old_and_fresh_equal_after_gap'] += 1
                continue
            for target in range(6):
                other = [j for j in range(6) if j!=target]
                for marks in product(BITS,repeat=5):
                    face = dict(zip(other,marks,strict=True))
                    control = deepcopy(actual)
                    events = []
                    for i in range(7):
                        events.append(step(control,target if i==0 else None,face))
                        if events[-1]['request'] is None:
                            break
                    assert json.loads(json.dumps(events)) == next_job(ref,target,face)
                    totals['later_jobs'] += 1
                    totals['later_job_events'] += len(events)
    return totals


if __name__ == '__main__':
    if not __debug__ or len(sys.argv)!=2:
        sys.exit('python3 -ISB original_use.py PATH/TO/Before-the-next-question.zip')
    receiver = load(sys.argv[1])
    print(json.dumps(dict(source_sha256=DIGEST, checks=sixth(receiver)+seventh(receiver)),
                     indent=2,sort_keys=True))
