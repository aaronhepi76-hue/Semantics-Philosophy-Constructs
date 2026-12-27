"""A separate replay. Prepare a record before a delayed mark, then read only
that record and the mark. The source's position is never an input to a reader.
"""
from pathlib import Path
import json


def pattern(marks):
    assigned = {}
    result = []
    for mark in marks:
        if mark not in assigned:
            assigned[mark] = len(assigned)
        result.append(assigned[mark])
    return result


def prepare(arrivals):
    marks = ''.join(k for k,t in arrivals)
    times = [t for k,t in arrivals]
    start = int(times[1]-times[0] > times[3]-times[2])
    group = marks[start:start+3]
    outside = marks[3] if start==0 else marks[0]
    far = group[0] if start==0 else group[2]
    if outside == far:
        relation = 'far'
    elif outside == group[1]:
        relation = 'middle'
    else:
        relation = 'other'
    return dict(close=start, provisional=int(group[0]==group[2]),
                patterns_only=pattern(marks),
                with_reference=[pattern(marks),marks[0]],
                with_triple=[start, group, relation])


def format_answer(rows):
    return dict(groups=sorted(s for s,r in rows), returns=sorted({r for s,r in rows}))


def read_by_pattern(kept,late):
    ids,first = kept
    if late != first:
        # By the contract the witness is truthful and comes from one end.
        starts = [0]
    elif ids[0] != ids[3]:
        starts = [1]
    else:
        starts = [0,1]
    return format_answer([(s,int(ids[s]==ids[s+2])) for s in starts])


def read_by_triple(kept,late):
    s,triple,relation = kept
    far = triple[0] if s==0 else triple[-1]
    now = int(triple[0]==triple[2])
    other = int(relation=='middle' or (relation=='far' and far==triple[1]))
    candidates=[]
    if late==far:
        candidates.append((1-s,other))
    if late!=far or relation=='far':
        candidates.append((s,now))
    return format_answer(candidates)


def replay(records):
    for line in records:
        exam = json.loads(line)
        kept = prepare(exam[0][1])
        # The first-source group and all old procedures are unavailable to
        # the readers below. Only the examiner can consult the original row.
        late = exam[-1][2]
        a = read_by_pattern(kept['with_reference'],late)
        b = read_by_triple(kept['with_triple'],late)
        yield [['kept',kept],['late',late],['reference',a],['triple',b]]


if __name__=='__main__':
    with Path(__file__).with_name('Records.jsonl').open(encoding='utf-8') as stream:
        for record in replay(stream):
            print(json.dumps(record,separators=(',',':')))
