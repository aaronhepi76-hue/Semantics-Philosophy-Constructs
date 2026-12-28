"""Action-sensitive questions. The client supplies a table of possible labels
and their observable properties. Neither clocks nor actual observations enter
the choice of question. A label can be any hashable action, including inaction.
"""


def questions(rows):
    """What has to be distinguished if an action is to be settled?

    Each pair with different consequences imposes a disjunction of possible
    observations. A proper superset of another such clause adds nothing.
    Retain all remaining fields, including alternatives within a clause.
    Inspect them concurrently. There is no cost, preference or tie-break.
    """
    clauses=set()
    for i,(action,signs) in enumerate(rows):
        for other,contrasts in rows[:i]:
            if other!=action:
                clauses.add(frozenset(j for j,(x,y) in
                            enumerate(zip(signs,contrasts,strict=True)) if x!=y))
    if not clauses:
        return (),'agreement'
    if frozenset() in clauses:
        return (),'inseparable'
    needed=set()
    for c in clauses:
        if not any(d<c for d in clauses):
            needed.update(c)
    return tuple(sorted(needed)),'inspect'


class Reader:
    def __init__(self,rows):
        self.rows=tuple(rows)
        self.live=tuple(range(len(rows)))
        self.pending=set()
        self.state='new'
        self.action=None

    def consider(self):
        if not self.live:
            self.state='contradiction'
            return ()
        panel=tuple(self.rows[i] for i in self.live)
        fields,why=questions(panel)
        if why=='agreement':
            self.action=panel[0][0]
            self.state='settled'
            return ()
        if why=='inseparable':
            self.state='open'
            return ()
        self.state='waiting'
        new=tuple(i for i in fields if i not in self.pending)
        self.pending.update(new)
        return new

    def answer(self,results):
        """Accept a batch of simultaneous readings. No outcome or time input."""
        if self.state!='waiting' or not results or not set(results)<=self.pending:
            raise ValueError('unsolicited reading')
        self.pending.difference_update(results)
        self.live=tuple(i for i in self.live
                        if all(self.rows[i][1][j]==v for j,v in results.items()))
        # Conditioning cannot require an observation that the initial
        # separating family omitted, even when an old redundant clause
        # stops being redundant. Existing pending requests suffice.
        if not self.live:
            self.state='contradiction'
        elif len({self.rows[i][0] for i in self.live})==1:
            self.action=self.rows[self.live[0]][0]
            self.state='settled'
        elif not self.pending:
            self.state='open'
