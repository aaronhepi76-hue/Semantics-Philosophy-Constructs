"""The new receiving mechanisms. No access to the examiner.
Only two simultaneous levels reach step(). No queries, labels or episode data.
For the finite experiment all histories contain at most 96 ticks.
"""
from prior.turning import trend
from prior.receiving import contrast

ZERO = (0,0)


class Totals:
    """The two totals. The short pulse is its own integrand."""
    def __init__(self,signed):
        self.signed=signed
        self.t=0
        self.z=[0,0]
        self.value=[0,0]

    def step(self,levels):
        assert self.t<96
        for j,m in enumerate(levels):
            self.z[j] = (self.z[j] if self.signed else 0) + m
            self.value[j]+=self.t*self.z[j]
        self.t+=1

    def state(self):
        return (self.t,tuple(self.z),tuple(self.value))


class Separate:
    """Tail cancellation, followed by subtraction of an earlier opposite arrival.
    A separate method of testing misspecification is in challenge.py.
    """
    def __init__(self,signed):
        self.signed=signed
        self.one=self.two=self.near1=self.near2=ZERO
        self.broken=False

    def step(self,m):
        assert len(m)==2 and all(type(v)==int for v in m)
        if self.broken:
            return None
        if self.signed:
            assert all(-16<=v<=16 for v in m)
            s=tuple(a+b+c for a,b,c in zip(m,self.one,self.two))
            if any(v%2 for v in s):
                self.broken=True
                return None
            raw=tuple(v//2 for v in s)
            self.one,self.two=raw,self.one
        else:
            raw=tuple(m)
        last=self.near2
        current=raw[0]-last[1],raw[1]-last[0]
        if min(raw)<0 or max(raw)>8 or min(current)<0 or max(current)>4:
            self.broken=True
            return None
        self.near1,self.near2=current,self.near1
        return current

    def state(self):
        return (self.one,self.two,self.near1,self.near2,self.broken)


def recalled(samples,signed):
    """Independent access route at the point of use, same calibration."""
    previous=[None,None]
    d=Separate(signed)
    for m in samples:
        here=d.step(m)
        assert here is not None
        for i,v in enumerate(here):
            if v:
                previous[i]=v
    return previous


class Side:
    """Keep the most recent positive indication at each place across quiet.
    Use either that registration or earlier raw input. The matched versions
    retain both, for independent interventions after the history went quiet.
    The mean observer uses a separate count and sum, no previous indication.
    """
    def __init__(self,signed,method='recent'):
        assert method in ('recent','mean','saved','replay')
        self.method=method
        self.ear=Separate(signed)
        self.last=[None,None] if method!='mean' else None
        self.sums=[(0,0),(0,0)] if method=='mean' else None
        self.record=[] if method in ('saved','replay') else None

    def step(self,levels):
        z=self.ear.step(levels)
        if z is None:
            return None
        reports=[]
        if any(z):
            reference=(recalled(self.record,self.ear.signed) if self.method=='replay'
                       else self.last)
            for site,v in enumerate(z):
                if not v:
                    continue
                if self.method=='mean':
                    n,total=self.sums[site]
                    change=contrast(v,self.sums[site])
                    self.sums[site]=(n+1,total+v)
                else:
                    change=trend(reference[site],v)
                    self.last[site]=v
                reports.append((site,v,change))
        if self.record is not None:
            assert len(self.record)<96
            self.record.append(tuple(levels))
        return tuple(reports)

    def state(self):
        return (self.ear.state(),tuple(self.last) if self.last else None,
                tuple(self.sums) if self.sums else None,
                tuple(self.record) if self.record is not None else None)
