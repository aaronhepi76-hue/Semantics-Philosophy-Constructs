"""Alternative receivers and two later observations.
No examiner's emitter assignments or tracks are used here.
"""
from itertools import permutations
from circle import separate


def current(reading):
    field,=separate(reading)
    return tuple((i,x) for i,x in enumerate(field) if x)


def near(i,j):
    return abs(i-j) in (0,1,5)


def visit(effects,now,extra=False):
    # Here matchings are enumerated by permuting the old positions.
    if effects is None:
        yield tuple((j,1,x,1<<j,*((1<<x,) if extra else ())) for j,x in now),()
        return
    for group in effects:
        assert len(now)==len(group)
        for order in permutations(group):
            if not all(near(i,j) for (i,*_),(j,x) in zip(order,now)):
                continue
            after=[]
            image=[]
            for (_,n,total,seen,*more),(j,x) in zip(order,now):
                known=tuple([bool(more[0] & (1<<x))]) if extra else ()
                changed=tuple([more[0] | (1<<x)]) if extra else ()
                d=x*n-total
                mark='above' if d>0 else 'below' if d<0 else 'equal'
                place='again' if seen&(1<<j) else 'new'
                opposite=bool(seen&(1<<((j+3)%6)))
                image.append((j,n,mark,place,opposite,*known))
                after.append((j,n+1,x+total,seen|(1<<j),*changed))
            yield tuple(after),tuple(image)


def inspect(effects,views,extra=False):
    # Read-only attachment operated at the new occasion.
    now=current(views)
    return tuple(sorted({r for _,r in visit(effects,now,extra)}))


class Keep:
    """Accumulate effects without producing or computing comparisons.
    Without the optional field the states match the original. With
    it they also distinguish which strengths have occurred.
    """
    def __init__(self,extra=False):
        self.effects=None
        self.extra=extra

    def step(self,views):
        now=current(views)
        if self.effects is None:
            self.effects=(tuple((j,1,x,1<<j,*((1<<x,) if self.extra else ())) for j,x in now),)
            return
        updated=set()
        for old in self.effects:
            assert len(old)==len(now)
            for possible in permutations(old):
                if all(near(y[0],z[0]) for y,z in zip(possible,now)):
                    group=[]
                    for (_,n,s,p,*more),(j,x) in zip(possible,now):
                        ext=(more[0]|(1<<x),) if self.extra else ()
                        group.append((j,n+1,s+x,p|(1<<j),*ext))
                    updated.add(tuple(group))
        assert updated
        self.effects=tuple(sorted(updated))


def expand(archive,views):
    # Trace possible earlier positions only when called and drop all
    # temporary routes afterwards. Only raw views are kept between calls.
    now=current(views)
    paths={(now,)}
    for raw in reversed(archive):
        past=current(raw)
        paths={(prev,*route) for route in paths for prev in permutations(past)
               if len(prev)==len(now) and all(near(u[0],v[0]) for u,v in zip(prev,route[0]))}
    return paths


def revisit(archive,views,extra=False):
    if not archive:
        return current(views),()
    responses=set()
    for steps in expand(archive,views):
        answer=[]
        for route in zip(*steps):
            j,value=route[-1]
            places,readings=zip(*route[:-1])
            n=len(readings)
            diff=sum(value-v for v in readings)
            mark='above' if diff>0 else 'below' if diff<0 else 'equal'
            row=j,n,mark,('again' if j in places else 'new')
            if extra:
                row+=(((j+3)%6 in places),value in readings)
            answer.append(row)
        responses.add(tuple(answer))
    return current(views),tuple(sorted(responses))


class Recording:
    def __init__(self):
        self.archive=[]

    def step(self,views):
        assert len(self.archive)<7
        answer=revisit(self.archive,views)
        self.archive.append(views)
        return answer
