"""Two individual receivers. Neither carries the pairing between
the earlier strengths and earlier places. No sorting by any other field.
"""
from listener import Separate


class Apart:
    def __init__(self,signed,mode):
        assert mode in ('strength','place')
        self.mode=mode
        self.sensor=Separate(signed)
        self.slots=[()] * 14

    def begin(self,j,x):
        return x if self.mode=='strength' else 1<<j

    def register(self,prev,j,x):
        return prev+x if self.mode=='strength' else prev | (1<<j)

    def observe(self,n,prev,j,x):
        if self.mode=='place':
            return 'again' if prev & (1<<j) else 'new'
        return 'above' if n*x>prev else 'below' if n*x<prev else 'equal'

    def step(self,frame):
        v=self.sensor.step(frame)
        if v is None:
            return None
        nodes=[]
        output=[]
        for j,x in enumerate(v):
            if not x: continue
            traces=set()
            reg=set()
            for gap,group in enumerate(self.slots,1):
                for p,y,old in group:
                    allowed=[(n,value) for d,n,value in old if abs(d-gap)<=1]
                    if not allowed:
                        a=self.register(self.begin(p,y),j,x)
                        traces.add((gap,2,a))
                    for n,val in allowed:
                        reg.add((gap,n,self.observe(n,val,j,x)))
                        traces.add((gap,n+1,self.register(val,j,x)))
            nodes.append((j,x,tuple(sorted(traces))))
            output.append((j,x,tuple(sorted(reg))))
        self.slots=[tuple(nodes)]+self.slots[:-1]
        return tuple(output)

    def state(self):
        return self.sensor.state(),tuple(self.slots)
