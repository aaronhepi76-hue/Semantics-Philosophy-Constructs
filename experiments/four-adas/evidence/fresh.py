"""The fresh four-site comparison and three explicit eight-site rings.

Run with python3 -ISB fresh.py >fresh.json beside reference.py. All four
rings use family 0, two ordinary bits, condition 3 and seed 230237.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reference import FourReplay, FourState

AGES = (1, 4, 16, 64)
RINGS = ('four', 'repeated', 'normal', 'rotated')
TRIALS = ('normal', 'rotated')
CATEGORIES = ('neither', 'repeated_only', 'trial_only', 'both')


def bits(row):
    return ''.join(map(str, row))


def local(state):
    return tuple(row[0] for row in state)


def maps(lines):
    return tuple(life.end[1:] for life in lines)


def split(lines):
    return lines[0].act != lines[3].act


class CopyRing(FourReplay):
    """Move both birth toggles together. In the rotated half 7 goes to 4."""
    def __init__(self, k, rotate):
        super().__init__(k, 8, 2, 0)
        self.second = (3, 0, 1, 2) if rotate else (0, 1, 2, 3)

    def birth(self, g, source, vary=False):
        if not vary:
            return super().birth(g, source)
        mask = super().birth(g, self.blank, vary=True)
        def flip(row, change):
            order = (0, 1, 2, 3) + self.second
            return tuple(x ^ change[i] for x, i in zip(row, order))
        return FourState(self.blank.s, flip(source.p, mask.p), flip(source.r, mask.r))


def imposed(before, after):
    """Read back the actual pair of changes at each site from the two cuts."""
    return tuple((p ^ u, r ^ v) for p, r, u, v in zip(before.p, before.r, after.p, after.r))


def check_copy(small, repeated):
    for a, b in zip(small, repeated):
        assert a.marks == b.marks and a.act == b.act
        assert all((s+s, p+p, r+r) == y for (s, p, r), y in zip(a.states, b.states))
        assert all(x+x == y for x, y in zip(a.incoming, b.incoming))
        assert all(x+x == y for x, y in zip(a.pulses, b.pulses))


def arrival(g, a, b):
    """First unequal receipt at site zero in this life, in argument order."""
    for t, (x, y) in enumerate(zip(a.incoming, b.incoming)):
        if x[0] != y[0]:
            pair = [a.states[t], b.states[t]]
            if local(a.start) == local(b.start):
                assert local(pair[0]) == local(pair[1])
            return dict(g=g, t=t, incoming=[x[0], y[0]], sender=[7-z.p[0] for z in pair],
                        before=[local(z) for z in pair])
    if local(a.start) == local(b.start):
        assert local(a.end) == local(b.end) and a.act == b.act
    return None


def exchange(sim, a, b):
    """Replay a with b's delivered sequence. Leave a's start and marks fixed."""
    assert a.marks == b.marks
    own = sim.life(64, a.start, marks=a.marks, inputs={0: a.inputs()})
    other = sim.life(64, a.start, marks=a.marks, inputs={0: b.inputs()})
    assert own == a and other.start == a.start and other.inputs() == b.inputs()
    if local(a.start) == local(b.start):
        assert all(local(s) == local(t) for s, t in zip(other.states, b.states))
        assert other.act == b.act
    if a.inputs() == b.inputs():
        assert other == a
    return other.act


def actual(sim, at16, at64):
    p, q = pair = (at64[0], at64[3])
    return dict(end_maps_16=[[bits(row) for row in at16[i].end[1:]] for i in (0, 3)],
                start_maps_64=[[bits(row) for row in life.start[1:]] for life in pair],
                local_start_64=[local(life.start) for life in pair],
                incoming_64=[bits(life.inputs()) for life in pair],
                first_unequal_64=arrival(64, p, q), acts_64=[p.act, q.act],
                exchanged_64=[exchange(sim, p, q), exchange(sim, q, p)])


def compare(k, result):
    sims = dict(four=FourReplay(k, 4, 2, 0), repeated=CopyRing(k, False),
                normal=FourReplay(k, 8, 2, 0), rotated=CopyRing(k, True))
    parents = {name: sim.founders() for name, sim in sims.items()}
    for name in RINGS[1:]:
        check_copy(parents['four'], parents[name])
    previous = {name: sims[name].cross(pair) for name, pair in parents.items()}
    paths = [sim.path(3, trace_ages=range(1, 65)) for sim in sims.values()]
    merger, checkpoints, words = {}, {}, {}
    first_mask = dict.fromkeys(TRIALS)
    first_arrival = {name: [None, None] for name in TRIALS}

    for g, batch in enumerate(zip(*paths, strict=True), 1):
        lives = dict(zip(RINGS, batch))
        control = lives['repeated']
        check_copy(lives['four'], control)
        masks = {}
        for name, lines in lives.items():
            if name in merger:
                assert all(a == lines[0] for a in lines)
            if len(set(maps(lines))) == 1:
                merger.setdefault(name, g)
            for old, life in zip(previous[name], lines):
                assert life.marks == control[0].marks and life.start.s == sims[name].blank.s
                mask = imposed(old, life.start)
                assert masks.setdefault(name, mask) == mask
                assert (life.offer(0, 1), life.offer(1, 0), life.offer(0, 0), life.offer(1, 1)) == (
                    life.act, 1-life.act, 0, 1)
            previous[name] = tuple(life.end for life in lines)

        base = masks['four']
        assert masks['repeated'] == base + base
        assert masks['normal'][:4] == masks['rotated'][:4] == base
        assert all(masks['rotated'][4+(i+1)%4] == base[i] for i in range(4))
        assert sorted(masks['rotated']) == sorted(masks['repeated'])
        for name in TRIALS:
            if masks[name] != masks['repeated'] and first_mask[name] is None:
                first_mask[name] = dict(g=g, repeated=masks['repeated'][4:], trial=masks[name][4:])
            for j, i in enumerate((0, 3)):
                if first_arrival[name][j] is None:
                    a, b = control[i], lives[name][i]
                    assert local(a.start) == local(b.start)
                    event = arrival(g, a, b)
                    if event:
                        assert first_mask[name] and first_mask[name]['g'] <= g
                        first_arrival[name][j] = event

        if g in AGES:
            checkpoints[g] = lives
            words[g] = {name: FourReplay.word(lines) for name, lines in lives.items()}
            assert words[g]['four'] == words[g]['repeated']
            for name, w in words[g].items():
                assert (w & 192 == 192) == (name in merger)
                assert bool((w ^ (w >> 3)) & 1) == split(lives[name])
                result['patterns'][name][g][w & 15] += 1
            for name in TRIALS:
                category = int(split(control)) + 2*int(split(lives[name]))
                result['matched'][name][g][CATEGORIES[category]] += 1

    result['words'].append([k] + [words[g][name] for name in RINGS for g in (16, 64)])
    by16 = merger.get('repeated', 65) <= 16
    result['repeated_merged_by_16'] += int(by16)
    for name in TRIALS:
        trial = lives[name]
        for j, i in enumerate((0, 3)):
            if control[i].act != trial[i].act:
                assert first_arrival[name][j]
        if not (by16 and split(trial)):
            continue
        assert not split(control) and maps(checkpoints[16][name])[0] != maps(checkpoints[16][name])[3]
        result['qualifying'][name].append(dict(
            k=k, repeated_merger=merger['repeated'], first_changed_mask=first_mask[name],
            first_arrival_vs_repeated=first_arrival[name], marks_64=bits(trial[0].marks),
            repeated=actual(sims['repeated'], checkpoints[16]['repeated'], control),
            trial=actual(sims[name], checkpoints[16][name], trial),
            trial_with_repeated_inputs_64=[exchange(sims[name], trial[i], control[i]) for i in (0, 3)],
            repeated_with_trial_inputs_64=[exchange(sims['repeated'], control[i], trial[i]) for i in (0, 3)]))


def run():
    result = dict(first=256, end_exclusive=512, family=0, ordinary_bits=2, condition=3, seed=230237,
                  word_columns=['k'] + [f'{name}_{g}' for name in RINGS for g in (16, 64)],
                  words=[], repeated_merged_by_16=0,
                  patterns={n: {g: [0]*16 for g in AGES} for n in RINGS},
                  matched={n: {g: dict.fromkeys(CATEGORIES, 0) for g in AGES} for n in TRIALS},
                  qualifying={n: [] for n in TRIALS})
    for k in range(256, 512):
        compare(k, result)
    for name in TRIALS:
        assert all(sum(table.values()) == 256 for table in result['matched'][name].values())
    standard = result['matched']['normal'][64]
    hits = result['qualifying']
    # A failed prediction is a result. Only consistency failures raise errors.
    result['predictions'] = dict(
        normal_only_exceeds_repeated_only=standard['trial_only'] > standard['repeated_only'],
        normal_split_after_repeated_merger=bool(hits['normal']),
        rotated_split_after_repeated_merger=bool(hits['rotated']))
    result['qualifying_counts'] = {name: len(rows) for name, rows in hits.items()}
    return result


if __name__ == '__main__':
    print(json.dumps(run(), separators=(',', ':')))
