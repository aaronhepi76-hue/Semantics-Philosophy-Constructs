class PulseFile:
    """A blank, edge-sensitive store. It detects its own changes and lengths.

    Keys are physical input sockets. A cluster is a conjectured grouping
    of simultaneous responses, not an object. There is no free timestamp.
    """
    def __init__(self,width,threshold=5):
        self.states=[0]*width
        self.ages=[0]*width
        self.threshold=threshold
        self.rows=[]
        self.since=0
    def step(self,*inputs):
        if len(inputs)!=len(self.states):raise ValueError('socket count changed')
        changes=[]
        self.since+=1
        for i,x in enumerate(inputs):
            level=int(x>=self.threshold)
            if level!=self.states[i]:
                changes.append((i,level,self.ages[i]))
                self.ages[i]=0
            self.states[i]=level
            self.ages[i]+=1
        if changes:
            self.rows.append((self.since,tuple(changes)))
            self.since=0
    def copyout(self):
        return tuple(self.rows),self.since
    def last_values(self):
        return tuple(self.states)
