"""Read only records/14-* under STUDY_ROOT. No study code is imported."""
from collections import Counter
import gzip
from itertools import product
import json
from pathlib import Path
import sys


def words(letters, n):
    return [''.join(w) for i in range(1, n + 1) for w in product(letters, repeat=i)]


def code(t, w):
    s = t['input'][w[0]]
    for x in w[1:]:
        s = t['join'][s][t['input'][x]]
    return s


def audit_table(t, log, letters, reps=None):
    # Direct words, both-side separating witnesses, and the all-gap tail.
    assert set(t['input']) == set(letters)
    n = max(map(len, log), default=0)
    j, out = t['join'], t['out']
    k = range(len(out))
    assert len(j) == len(k) and all(len(row) == len(k) for row in j)
    assert all(z in k for row in j for z in row) and all(i in k for i in t['input'].values())
    assert all(j[j[a][b]][c] == j[a][j[b][c]] for a,b,c in product(k, repeat=3))
    contexts = [''] + words(letters, n - 1)
    rows, tail = {}, set()
    for w in words(letters, n + 1):
        i = code(t, w)
        assert out[i] == log.get(w, '?')
        row = tuple(log.get(u + w + v, '?') for u,v in product(contexts, repeat=2)
                    if len(u) + len(v) < n)
        assert rows.setdefault(i, row) == row
        if len(w) > n:
            tail.add(i)
    assert set(rows) == set(k) and len(set(rows.values())) == len(k)
    assert len(tail) == 1
    dead = tail.pop()
    assert all(j[dead][i] == j[i][dead] == dead for i in k)
    if reps is not None:
        assert len(reps) == len(k)
        assert all((i == dead if w is None else code(t, w) == i) for i,w in enumerate(reps))


def stages_size(log):
    # Intern the finite trees of possible single-letter extensions on
    # either side, bottom up. Every path denotes a surrounding pair.
    pieces = set(log)
    todo = list(log)
    for w in todo:
        for v in (w[1:], w[:-1]):
            if v and v not in pieces:
                pieces.add(v)
                todo.append(v)
    marks, colors = {}, {('?', 0, 0, 0, 0): 0}
    for w in sorted(pieces, key=len, reverse=True):
        key = (log.get(w, '?'),) + tuple(marks.get(t, 0) for t in ('a'+w, 'b'+w, w+'a', w+'b'))
        marks[w] = colors.setdefault(key, len(colors))
    return len(colors)


def balanced(w):
    while 'ab' in w:
        w = w.replace('ab', '')
    return int(not w)


def audit_events(events):
    assert len(events) == 14
    pieces, fields, asked = {'a', 'b'}, [['', '']], set()
    for e in events:
        assert fields == e['fields']
        all_pieces = pieces | {x + y for x,y in product(pieces, repeat=2)}
        asked.update(u + w + v for w in all_pieces for u,v in fields)
        assert len(asked) == e['contacts']
        row = {w: tuple(balanced(u + w + v) for u,v in fields) for w in all_pieces}
        labels = {row[w]: w for w in e['reps']}
        assert set(e['reps']) <= pieces
        assert len(labels) == e['count'] == len(e['reps'])
        assert set(labels) == {row[x] for x in pieces}
        if e['event'] == 'split':
            x,y = e['equal']
            assert {x,y} <= pieces and row[x] == row[y]
            p,q = e['with_partner']
            u,v = e['formerly']
            assert [u,v] in fields and e['new_field'] not in fields
            assert any([a+x+b, a+y+b, [u+a, b+v]] == [p,q,e['new_field']]
                       for t in pieces for a,b in [(t,''), ('',t)])
            assert e['receipts'] == [u+p+v, u+q+v]
            assert e['replies'] == list(map(balanced, e['receipts'])) and set(e['replies']) == {0,1}
            fields.append(e['new_field'])
        elif e['event'] == 'new':
            w = e['collected']
            assert w in all_pieces and row[w] not in labels and list(row[w]) == e['row']
            pieces.add(w)
        else:
            assert e['event'] == 'association'
            x,y,z = e['parts']
            assert {x,y,z} <= set(e['reps'])
            assert row[labels[row[x+y]] + z] != row[x + labels[row[y+z]]]
            pieces.update([x+y, y+z])
    print('bounded obstruction witnesses', dict(Counter(e['event'] for e in events)), len(asked), 'contacts')


def main(root):
    def read(key):
        return json.loads((root / 'records' / ('14-' + key + '.json')).read_text())

    def lines(key):
        with gzip.open(root / 'records' / ('14-' + key + '.jsonl.gz'), 'rt') as stream:
            return list(map(json.loads, stream))

    samples = lines('partial')
    keys = words('ab', 2)
    by_log = {}
    for s in samples:
        log = s['log']
        assert set(log) <= set(keys) and set(log.values()) <= {0,1}
        audit_table(s['table'], log, 'ab', s['reps'])
        assert s['states'] == len(s['table']['out'])
        by_log[tuple(log.get(x, '?') for x in keys)] = s['table']
    assert len(samples) == 729 and set(by_log) == set(product(('?', 0, 1), repeat=6))
    print('exact minimal tables', len(samples), dict(sorted(Counter(s['states'] for s in samples).items())))
    h = {'ab': 1, 'ba': 0}
    c = read('chains')
    assert c['table'] == by_log[tuple(h.get(x, '?') for x in keys)] and len(c['table']['out']) == 5
    assert c['path'] == ['ab', 'bb', 'ba']
    assert c['separately'] == [[x,y,'aa'.replace(y,x),'bc'.replace(y,x)] for x,y in ('ab','bc','ac')]
    assert all(left != right for x,y,left,right in c['separately']) and c['joint'] == ['XX','XX']
    old, new = read('old'), read('after')
    source = ['abc', 'bac']
    assert old['log'] == dict.fromkeys(source, 1) and new['log'] == {**old['log'], 'ab': 1}
    for s in (old, new):
        audit_table(s['table'], s['log'], 'abc')
    assert old['attachments'] == [[0,0,2], [1,0,2]]
    a,b = [source[i][l:r] for i,l,r in old['attachments']]
    assert [code(old['table'], w) for w in (a,b)] == old['codes'] and len(set(old['codes'])) == 1
    def read_new(w):
        return new['table']['out'][code(new['table'], w)]
    assert new['changes'] == [[read_new(w),read_new(b)] for w in (a,b,a)] == [[1,'?'],['?','?'],[1,'?']]
    assert new['from_representative'] == [read_new(a)] * 2
    assert new['merge_split'] == [[code(by_log[(1, x, '?','?','?','?')], w) for w in ('a','b','aa')]
                                  for x in ('?',1)]
    print('attachment switch', new['changes'], 'merge and split', new['merge_split'])
    unseen, actual = read('unseen'), read('actual')
    assert len(unseen) == 5 and unseen[0] == unseen[-1]
    same, free = [[0,0], [1,1]], [[0,0],[0,1],[1,0],[1,1]]
    for p,(src,tail,cut) in zip(unseen, [('s','a',False),('s','b',False),('t','a',False),
                                        ('s','a',True),('s','a',False)]):
        assert p['inlets'] == [['s',['a','ba']], [src,['ab',tail]]] and p['cut'] == cut
        assert [p['keys'][i] for i in p['ids']] == [[s,''.join(pair),i if cut else None]
                                                    for i,(s,pair) in enumerate(p['inlets'])]
        coupled = src == 's' and tail == 'a' and not cut
        assert p['possible'] == (same if coupled else free) and p['difference_possible'] == (not coupled)
    assert actual == [[{**h,'aba':i,'abb':j}, [[i,i],[i,j]]] for i,j in free]
    print('predicted possibility counts', [len(p['possible']) for p in unseen], 'two same-source trials', len(actual), 'completions')
    stages = read('stages')
    assert len(stages) == 8
    for m,s in enumerate(stages, start=1):
        ids = range(1, m + 1)
        log = {'a'*i+'b'*j: int(i == j) for i,j in product(ids, repeat=2)}
        all_log = {w:balanced(w) for w in words('ab', m+1)}
        assert s == dict(depth=m, states=stages_size(log), panel=[[int(i==j) for j in ids] for i in ids],
                         profiles=stages_size(all_log), complete_through=m+1,
                         coverage=[all_log.get('a'*(m-1)+t,'?') for t in ('ab','aabb')])
    print('bounded stages', [(s['states'],s['profiles']) for s in stages])
    audit_events(lines('no-release'))


if __name__ == '__main__':
    if len(sys.argv) != 2 or not __debug__:
        sys.exit('Run with assertions enabled: python3 check_partial.py STUDY_ROOT')
    main(Path(sys.argv[1]))
