"""A second, supplied use. It receives no old orders or trial numbers.
The premise that distinct trials cannot affect this replay matters."""
def supported(r,i):
    lookup={z.index:z for z in r.rows[i]}
    valid=[];rejected=[]
    for j,basis in r.keep[i].items():
        if i==j:continue
        if len(basis)!=2 or not all(k in lookup for k in basis):
            rejected.append(j)
            continue
        p,q=(lookup[k] for k in basis)
        delta=[k for k,(x,y) in enumerate(zip(p.prior,q.prior)) if x!=y]
        if delta==[j] and p.effect!=q.effect:
            valid.append((j,basis))
        else:rejected.append(j)
    return valid,rejected
class Use:
    """Particular addresses are assigned by delivery. P and M are
    contact kinds. The use of an isolated contrast is supplied."""
    def __init__(self,anchor,kinds):
        self.anchor=anchor
        self.kinds=kinds
        self.slips={}
    def hear(self,i,old):
        assert old in (0,1) and i not in self.slips
        self.slips[i]=old
    def consider(self,r):
        i=self.anchor
        read=[(i,self.slips.get(i))]
        valid=[];rejected=[]
        def issue(state,companion=None,request=None):
            return dict(state=state,companion=companion,request=request,
                    read=read,evidence=valid,rejected=rejected)
        if i not in self.slips:return issue('wait',request=i)
        if self.slips[i]:return issue('continued')
        valid,rejected=supported(r,i)
        if rejected or len(valid)>1:return issue('conflict')
        if not valid:return issue('open')
        j,basis=valid[0]
        if self.kinds[i]==self.kinds[j]:return issue('conflict')
        read.append((j,self.slips.get(j)))
        if j not in self.slips:return issue('wait',j,j)
        if self.slips[j]:return issue('continued',j)
        return issue('stopped',j)
