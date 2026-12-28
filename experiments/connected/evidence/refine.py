"""Refine automatic combinations using clashes. No target model, examples
labelled by an examiner, chosen mismatch or known class count as input."""
from itertools import product


class Unavailable(Exception):
    pass


def fold(packet, text):
    letter = packet['input']
    state = letter[text[0]]
    for x in text[1:]:
        state = packet['join'][state][letter[x]]
    return state


def output(packet, text):
    return packet['out'][fold(packet, text)]


class Refinement:
    def __init__(self, stream, reverse=False):
        self.letters = list(dict.fromkeys(stream))
        if reverse:
            self.letters.reverse()
        self.pieces = self.letters[:]
        self.contexts = [('', '')]
        self.log = {}
        self.events = []
        self.ready = None
        self.reverse = reverse

    def take(self, s, bit):
        if bit not in (0, 1):
            raise Unavailable(s)
        if self.log.setdefault(s, bit) != bit:
            raise ValueError('fixed contact violated')

    def add(self, s):
        if s not in self.pieces:
            self.pieces.append(s)

    def reopen(self, w):
        for j in range(1, len(w)+1):
            for i in range(len(w)-j+1):
                self.add(w[i:i+j])

    def later(self, w, bit, active=True):
        """Register actual contact, with a separate path to reopening."""
        previous = output(self.ready, w)
        self.take(w, bit)
        self.events.append(dict(event='contact', word=w, derived=previous,
                                actual=bit, admitted=active))
        if active and bit != previous:
            self.ready = None
            self.reopen(w)

    def settle(self, channel):
        # Only a complete table can pass to a fresh use.
        self.ready = None
        previous_count = None
        while True:
            stage = self.step(channel)
            if previous_count is not None and stage['event'] in ('stable','split','new'):
                if stage['count'] <= previous_count:
                    raise AssertionError('expected a strict separation')
            self.events.append(stage)
            if stage['event'] == 'stable':
                self.ready = stage['table']
                return self.ready
            if stage['event'] in ('split','new'):
                previous_count = stage['count']
            else:
                previous_count = max(stage['count']-1, previous_count or 0)

    def step(self, channel):
        pieces = list(self.pieces)
        columns = list(self.contexts)
        everything = list(dict.fromkeys(pieces+[x+y for x in pieces for y in pieces]))
        rows = {}
        for s in everything:
            entries = []
            for a,b in columns:
                word = a+s+b
                if word not in self.log:
                    self.take(word, channel(word))
                entries.append(self.log[word])
            rows[s] = tuple(entries)

        classes, ids, representatives = {}, {}, []
        for s in pieces:
            row = rows[s]
            if row not in classes:
                classes[row] = len(representatives)
                representatives.append(s)
            ids[s] = classes[row]
        m = len(classes)
        info = dict(count=m, contacts=len(self.log), reps=representatives, fields=columns)
        # Compare each member with the first member of the same row.
        # Only the registered first difference opens a new comparison.
        for u in pieces:
            v = representatives[ids[u]]
            if u == v:
                continue
            for t in pieces:
                for l,r in ((t,''),('',t)):
                    p, q = l+u+r, l+v+r
                    if rows[p] == rows[q]:
                        continue
                    k = next(i for i,(a,b) in enumerate(zip(rows[p],rows[q])) if a!=b)
                    left, right = columns[k]
                    new = (left+l, r+right)
                    assert new not in columns
                    self.contexts.append(new)
                    return dict(info, event='split', equal=[u,v], with_partner=[p,q],
                                formerly=columns[k], new_field=new,
                                receipts=[left+p+right,left+q+right],
                                replies=[rows[p][k],rows[q][k]])
        operation = []
        for u in representatives:
            line = []
            for v in representatives:
                row = rows[u+v]
                if row not in classes:
                    self.add(u+v)
                    return dict(info, event='new', collected=u+v, row=row)
                line.append(classes[row])
            operation.append(line)
        for i,j,k in product(range(m), repeat=3):
            if operation[operation[i][j]][k] != operation[i][operation[j][k]]:
                x,y,z = (representatives[h] for h in (i,j,k))
                self.add(x+y)
                self.add(y+z)
                return dict(info, event='association', parts=[x,y,z])
        table = dict(input={x:ids[x] for x in self.letters},
                     join=operation,out=[rows[s][0] for s in representatives])
        for w, value in self.log.items():
            if output(table, w) != value:
                self.reopen(w)
                return dict(info, event='old contact', word=w, registered=value,
                            derived=output(table,w))
        return dict(info, event='stable', table=table)
