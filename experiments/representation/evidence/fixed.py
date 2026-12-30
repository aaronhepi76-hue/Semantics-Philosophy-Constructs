"""Replay the frozen masks, keeping separate copies and no adaptive calls."""
from collections import defaultdict
from hashlib import sha256
import json

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bench import State, all_middle, emit, frame, label, value
from comparison import O, generate, prepared
from protocol import MASKS, profile


def designs():
    # Reconstruct the two witnesses chosen in the examiner's search.
    # These recurrences merely specify the order of external contacts.
    x, sequence = 730, []
    for _ in range(330):
        x = (1664525*x + 1013904223) % 2**32
        sequence.append(MASKS[(x >> 8) % 129])
    x, ordered = 1742, MASKS.copy()
    for i in range(510, 0, -1):
        x = (1664525*x + 1013904223) % 2**32
        j = x % (i+1)
        ordered[i], ordered[j] = ordered[j], ordered[i]
    ordered.sort(key=int.bit_count)
    return {'fixed': sequence, 'ascending': MASKS, 'permuted': ordered}


def replay(s, pictures, mode='ordinary'):
    word = bytearray()
    for q in pictures:
        cue = frame(s, q)
        if mode == 'none':
            cue = State(q, s.loads)
        y = all_middle(cue)
        word.append(y.pulses >> O & 1)
        s = y if mode == 'ordinary' else State(y.pulses, cue.loads)
    return bytes(word)


def presence(base, first_mask):
    # A forced picture discards previous pulses, but those pulses are still
    # part of the field until that frame. Test both sides of the overwrite.
    all_sites = (1 << len(base.loads)) - 1
    off = [frame(frame(base, p, law='fixed'), medium=all_sites, law='fixed')
           for p in range(512)]
    late = [generate(base, p, 'late') for p in range(512)]

    def counts(states, law):
        return dict(states=len(set(states)), tables=len({s.loads for s in states}),
                    forced=len({frame(s, first_mask, law=law) for s in states}))

    stay = counts(off, 'fixed')
    subtract = counts(late, 'share')
    assert stay == dict(states=152, tables=1, forced=1)
    assert subtract == dict(states=44, tables=43, forced=43)
    signs = defaultdict(int)
    for s in off:
        signs[frame(s, medium=all_sites, law='fixed').pulses] += 1
    assert len(signs) == 4
    direct = [value(s, O) for s in off[:2]]
    assert direct == ['0', '1/2']
    assert late[0].loads == late[7].loads and [late[p].pulses for p in (0, 7)] == [0, 1 << O]
    contact = [frame(late[p], 1 << O, 1) for p in (0, 7)]
    assert [s.pulses for s in contact] == [1 << O, (1 << O) + 1]
    via = [value(frame(s, 1), O) for s in contact]
    assert via == ['1/12', '-5/6']
    return dict(first_forced_picture=label(first_mask), all_off=stay,
                all_off_next_positive_masks=dict(signs),
                all_off_blank_or_1_drive=direct, late=subtract,
                late_blank_or_123_drive_after_o_with_1_medium_then_1=via)


def measurement(starts, pictures, exact, controls=False):
    words, dig = defaultdict(list), sha256()
    for p, s in enumerate(starts):
        w = replay(s, pictures)
        dig.update(w)
        words[w].append(p)
    merged = sorted(group for group in words.values() if len(group) > 1)
    if exact:
        assert merged == [[1, 8, 64], [2, 16, 128], [4, 32, 256]]
    # Determine the prefix at which the final separation count was attained.
    # Neighbours in lexicographic order suffice to find the longest common prefix.
    seq = sorted(words)
    first = max(next(i+1 for i, pair in enumerate(zip(x, y)) if pair[0] != pair[1])
                for x, y in zip(seq, seq[1:]))
    result = {'length': len(pictures), 'distinct_masks': len(set(pictures)),
              'words': len(words), 'first_prefix_reaching_last_count': first,
              'mergers': [[label(p) for p in row] for row in merged],
              'sha256_row_major_reply_bytes': dig.hexdigest()}
    if controls:
        base = prepared()
        late, frozen = set(), set()
        for p, s in enumerate(starts):
            a = generate(base, p, 'late')
            late.add(replay(a, pictures))
            w = replay(s, pictures, 'frozen')
            assert w == bytes(profile(s.loads[O])[q] for q in pictures)
            frozen.add(w)
        # With all writes off even the first picture leaves the same loads.
        # Every subsequent forced frame overwrites the preceding pulses.
        blank = replay(base, pictures, 'none')
        assert blank == bytes(int(q != 0) for q in pictures)
        assert generate(base, 3, 'late') == generate(base, 17, 'late')
        assert len(frozen) == 43 and len(late) == 43
        result['words_late_deletion_frozen_no_writes'] = [len(late), len(frozen), 1]
        result['before_and_after_overwrite'] = presence(base, pictures[0])
    return result


if __name__ == '__main__':
    orders = json.loads(Path(__file__).with_name('sequence.json').read_text())
    assert orders == designs()
    assert sorted(orders['ascending']) == sorted(orders['permuted']) == list(range(1, 512))
    assert list(map(int.bit_count, orders['ascending'])) == list(map(int.bit_count, orders['permuted']))
    start = prepared()
    states = [generate(start, p) for p in range(512)]
    assert len(set(states)) == 506
    results = {name: measurement(states, masks, name != 'ascending', name == 'fixed')
               for name, masks in orders.items()}
    assert results['ascending']['words'] == 502
    emit(results)
