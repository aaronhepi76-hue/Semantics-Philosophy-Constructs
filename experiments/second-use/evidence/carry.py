"""One extra use placed at the existing point of continuation.
The unmodified receiver is alongside it for comparison. The position
and movement procedures below are the receiver's original ones.
"""
from circle import separate,extend


class Running:
    def __init__(self, old_state):
        stopped,effects=old_state
        assert not stopped and effects
        # Keys are the existing full alternatives. One added Boolean per key.
        self.live={p:True for p in effects}

    def state(self):
        return False,tuple(sorted(self.live))

    def step(self,views,*,reverse=False,flatten=False):
        (field,)=separate(views)
        now=tuple((i,x) for i,x in enumerate(field) if x)
        after={}
        reports=set()
        before=sorted(self.live,reverse=reverse)
        for given in before:
            for future,report in extend(given,now,True,1):
                reports.add(report)
                outgoing=self.live[given] and all(v=='again' for j,n,c,v in report)
                after[future]=after.get(future,False) or outgoing
        if not after:raise ValueError('no admitted continuation')
        if flatten:
            # Break only the connection between a flag and its own alternative.
            after=dict.fromkeys(after,any(after.values()))
        self.live={k:after[k] for k in sorted(after)}
        return (now,tuple(sorted(reports))),any(after.values())


class OnlyReports:
    """No access to earlier alternatives. This particular rule allows
    the report on each occasion to have a different witness."""
    def __init__(self):
        self.light=True

    def step(self,report):
        now,rows=report
        self.light=self.light and any(all(v=='again' for j,n,c,v in line) for line in rows)
        return self.light
