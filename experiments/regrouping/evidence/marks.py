"""Produce the finite record. Python 3.10+, standard library. Run with -ISB.
Only the examiner has a source record. The recipient's permitted arguments
are the arrivals, supplied design and experimental override (if any).
"""
import itertools
import json
from typing import NamedTuple

LETTERS = 'ABC'
TIMES = ((0, 1, 2, 5), (0, 3, 4, 5))
DESIGNS = ('archive', 'separate', 'pair', 'triple')


class Receipt(NamedTuple):
    kind: str
    time: int


def collect(events):
    # No emitter identity or signal marking a boundary is delivered.
    return tuple(Receipt(k, t) for k, t in events)


def interval_report(readings):
    a, b, c, d = (v.time for v in readings)
    return int(b - a > d - c)   # 1 means long interval first


def retain(readings, report, design):
    if design == 'archive':
        # The archived report does no work here. Derive the index anew.
        start = int(readings[1].time - readings[0].time >
                    readings[3].time - readings[2].time)
        cause = 'times_again'
    else:
        start = report
        cause = 'report'
    if design == 'separate':
        memory = {'first': readings[start].kind,
                  'again': readings[start].kind,
                  'last': readings[start + 2].kind}
    else:
        memory = {'first': readings[start].kind,
                  'last': readings[start + 2].kind}
        if design == 'triple':
            memory['middle'] = readings[start + 1].kind
    return cause, start, memory


def use(memory, log):
    def access(name):
        log.append(name)
        return memory[name]
    # Two supplied operations. Only memory is accessible as a source of values.
    first = access('first')
    left = access('again' if 'again' in memory else 'first')
    right = access('last')
    return first, int(left == right)


def run(events, design, flip=False, substitute=None):
    received = collect(events)
    made = interval_report(received)
    passed = 1 - made if flip else made
    via, start, memory = retain(received, passed, design)
    before = memory.copy()
    if substitute is not None:
        memory['first'] = substitute
    reads = []
    answer = use(memory, reads)
    # Rendering a log for the examiner never modifies the inputs of use().
    return [made, passed, via, start, before, memory, reads, answer]


def after(memory):
    # A separate, examiner-supplied reader sees only the retained marks.
    if 'middle' not in memory:
        return None
    return memory['middle'], int(memory['middle'] == memory['first'])


def episodes():
    # One source emits three marks. Another emits one extra mark.
    for triple in itertools.product(LETTERS, repeat=3):
        for extra, before, clock in itertools.product(LETTERS, (0,1), TIMES):
            marks = (extra,)+triple if before else triple+(extra,)
            arrivals = tuple(zip(marks, clock))
            record = [['arrivals',arrivals]]
            for design in DESIGNS:
                ordinary = run(arrivals,design)
                flip = run(arrivals,design,flip=True)
                first = [run(arrivals,design,substitute=k) for k in LETTERS]
                record.append([design,ordinary,flip,first])
            late = {trial[0]:after(trial[1][5]) for trial in record[1:]}
            record.append(['later_reader',late])
            # Only now is the nominal result checked against the emission record.
            record.append(['examiner',''.join(triple),extra,before,
                           [triple[0],int(triple[0]==triple[-1])]])
            yield record


if __name__ == '__main__':
    for story in episodes():
        print(json.dumps(story, separators=(',',':')))
