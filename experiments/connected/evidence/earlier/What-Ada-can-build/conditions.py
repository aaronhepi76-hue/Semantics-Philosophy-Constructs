"""Only a relation on two pulses crosses from the earlier receiver.
No paths, displays or true sources. The new coupling is a design grant."""
from itertools import product
from within import Within
from still_possible import split


class UseTogether:
    def __init__(self,packet):
        self.opening=packet['opening']
        tokens=tuple(dict.fromkeys(self.opening))
        self.act,=packet['attempts']
        self.cases=[]
        for slots,shape,changes in packet['uses']:
            branch=Within(tokens,slots,dict(packet['earlier']))
            seq=split(self.act,branch.roles)
            key=('bad',) if seq is None else ('text',self.act)
            value=branch.values.get(key)
            if value is None:raise ValueError('no forecast for this application')
            self.cases.append((slots,shape,value,
                branch.supporting((branch.indices[key],))))
        self.input=[]

    def pair(self,relation,law='given'):
        if law=='given':return tuple(sorted(set(relation)))
        if law=='inverted':return tuple(sorted(tuple(1-b for b in r) for r in relation))
        if law=='either':return tuple(sorted(set(relation)|set(self.pair(relation,'inverted'))))
        if law=='separate':return tuple(sorted(product(*(set(row) for row in zip(*relation)))))
        if law=='cut':return tuple(product((0,1),repeat=2))
        raise ValueError('law')

    def read(self,x):
        self.input.append(x)

    def apply(self,relation,held=0,law='given',exception=(),confirmed=(),narrow=None):
        offered=[]
        allowed=[]
        matches=[]
        for pos,(slots,shape,ordinary,reason) in enumerate(self.cases):
            if narrow is not None and slots not in narrow:continue
            live=False
            for signs in self.pair(relation,law):
                modes=tuple(1 if k in exception else b for k,b in enumerate(signs))
                if not all(modes[i]==v for i,v in confirmed):continue
                outcome=tuple(held if b else ordinary for b in modes)
                disagreements=tuple(j for j,(x,y) in enumerate(zip(self.input,outcome))
                                     if x is not None and x!=y)
                matches.append((slots,signs,modes,outcome,disagreements))
                if not disagreements:live=True
            if live:
                allowed.append(slots)
                w=self.opening
                offered.append(tuple(w[:i]+w[-1:]+w[end:] for i,end in enumerate(shape)))
        return dict(operating=tuple(allowed),usable=tuple(offered),grounds=tuple(matches))
