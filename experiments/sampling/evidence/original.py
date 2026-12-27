"""Optional comparison with the exact supplied receiver in What-did-Ada-keep.zip."""
import json
import sys
import tempfile
import zipfile
from hashlib import sha256
from pathlib import Path
from itertools import permutations

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reconstruct import PLACES, schedule, run
from states import fields, compare
from followup import run_checks

ARCHIVE = '32871c93e5d3b16ca1cdf4a6711d15a297a9334a843bef9ce48ba8286b205695'
SOURCES = {
    'source_trace.py': '700840f6f53f6ff218aac6bde223c10320325769e9eecf39f445298d0f6fbfb4',
    'stroke.py': '83a1ca6004107836dc5696081e8b0ee6d247eeefe14a41112f33e9806f722f30',
    'organ.py': 'b184d99937f071e6f001511fb6fe0765ebea389ca3fbbf82717d3adb87bae36f',
    'prior/candidate.py': 'd9640936935808a3a46b8b67e322a4ae765634404804110b5275709918c1d5a9',
    'prior/plastic.py': 'fb44738d60edefb9c5c9af32eff91204138eee7a6fb53ccd98bddebb6f8b7ae9',
}


def load(archive):
    if sha256(Path(archive).read_bytes()).hexdigest() != ARCHIVE:
        raise ValueError('This check needs the exact edition described in the study.')
    with tempfile.TemporaryDirectory() as folder, zipfile.ZipFile(archive) as z:
        for filename, checksum in SOURCES.items():
            data = z.read('What-did-Ada-keep/' + filename)
            if sha256(data).hexdigest() != checksum:
                raise ValueError(filename)
            Path(folder, Path(filename).name).write_bytes(data)
        sys.path.insert(0, folder)
        try:
            from source_trace import ViaSample
        finally:
            sys.path.pop(0)
    return ViaSample


def state_reader(receiver):
    def read(profile, bits, dups):
        a = receiver((240, 172, 204, 204, 204, 0, 0, 0, 0, 255),
                     width=6 if profile == 'short' else 12, route='sample')
        snapshots, sampled_at, used = {}, {}, []
        for t, (job, display) in enumerate(schedule(profile, bits, dups, 1)):
            a.act(None if job is None else (job, 1))
            reply = a.contact(tuple(display.get(i) for i in PLACES))
            for j, value in reply['sampled']:
                sampled_at[j] = t
            if t in (28, 37):
                assert reply['request'] == 1 and reply['heard'] == bits[len(used)]
                used.append(sampled_at[1])
            if 24 <= t <= 48:
                # Retain dictionary order as well as every value in the supplied receiver.
                snapshots[t] = fields(a.b, ordered=True), fields(a, ordered=True)
            if t == 48:
                break
        return snapshots, used
    return read



def check_orders(receiver):
    total = 0
    for layout in permutations(range(5)):
        public = [0] * 9 + [255]
        for position, mask in zip(layout, (240, 172, 204, 204, 204), strict=True):
            public[position] = mask
        for d in (9, 10):
            a = receiver(tuple(public), width=6, route='sample')
            fresh = run(layout=layout, duplicates=(9, d))
            inputs = schedule('short', (0, 1), (9, d), 1, layout=layout)
            for t, ((job, bits), expected) in enumerate(zip(inputs, fresh, strict=True)):
                a.act(None if job is None else (job, 1))
                response = a.contact(tuple(bits.get(i) for i in PLACES))
                assert json.loads(json.dumps(response)) == expected['activity'], (layout, d, t)
                assert a.q == expected['q']
                assert a.bits == [None if c == '.' else int(c) for c in expected['stored']]
                total += 1
    assert total == 120 * 2 * 56
    return total


if __name__ == '__main__':
    if len(sys.argv) != 2 or not __debug__:
        sys.exit('Use python3 -ISB original.py PATH/TO/What-did-Ada-keep.zip')
    receiver = load(sys.argv[1])
    actual = compare(state_reader(receiver))
    assert actual == compare()
    followup = list(run_checks(receiver))
    assert len(followup) == 80 and followup == list(run_checks())
    print(json.dumps(dict(order_steps=check_orders(receiver), paired_states=actual,
                          followup_steps=len(followup) * 56), indent=2))
