"""A finite comparison worker. Only this file is placed in the worker directory.

Rows and columns have no world semantics here. A cell is unobserved, zero,
or one. A pair may lend a reading unconditionally or on a witnessed side of
a third line. There is only one calculation for both axes.
"""
import json
import sys

PAGES = 8
NAMES = 9
BARE = NAMES
CAP = 6
PLAIN = (-1, -1)
MODES = ("fresh", "rows", "both", "pieces", "scope", "local", "varied", "derive")


def parts(g):
    if g<16: return (g,)
    return divmod(g-16,16)

def candidates(mask,val,composite):
    for i,m in enumerate(mask):
        yield i,m,val[i],1<<i
    if composite:
        for i,m in enumerate(mask):
            for j in range(i):
                common=m&mask[j]
                agree=common & ~(val[i]^val[j])
                if agree and agree!=common:
                    yield 16+j*16+i, common, agree, (1<<i)|(1<<j)

def relations(mask, val, axis, mode):
    """Witnessed conditional agreements. No instruction names a contact."""
    live={}
    lines=list(candidates(mask,val,mode=="derive"))
    for i,mi in enumerate(mask):
        for j in range(i):
            joint=mi & mask[j]
            if not joint: continue
            differ=(val[i]^val[j]) & joint
            if not differ:
                live[axis,j,i]=(PLAIN,)
                continue
            if mode not in ("pieces","scope","local","varied","derive") or differ==joint:
                continue
            terms=[]
            same=joint ^ differ
            exclude=(1<<i)|(1<<j)
            for g,mg,line,inputs in lines:
                if exclude & inputs: continue
                ink=line & joint
                if mode in ("pieces","scope"):
                    if mg & joint != joint: continue
                    if ink==same: terms.append((g,1))
                    if ink==differ: terms.append((g,0))
                    continue
                # Find values on ordinary lines that separate some witnessed
                # agreements from every known disagreement. No inference is
                # licensed on the other side by this relation.
                if mg & differ != differ: continue
                if not ink & differ:
                    side,witness=1,same & ink
                elif ink & differ == differ:
                    side,witness=0,same & mg & ~ink
                else:
                    continue
                if not witness: continue
                if mode in ("varied","derive") and (not witness & val[i] or not witness & ~val[i]):
                    continue
                terms.append((g,side))
            if terms: live[axis,j,i]=tuple(terms)
    return live


def fcast(ready):
    marks = {term[-1] for term in ready}
    return marks.pop() if len(marks)==1 else None


def names(index):
    return {(a,i,j,g,b) for (a,i,j),terms in index.items() for g,b in terms}


class Ada:
    def __init__(self, public, mode="scope"):
        if mode not in MODES or len(public)!=NAMES+1 or not all(type(m) is int and 0<=m<256 for m in public):
            raise ValueError("bad initial view")
        self.mode = mode
        self.public = tuple(public)
        self.pages = 0
        self.pend = None
        self.target = None
        self.mute = frozenset()   # empty for every ordinary run
        self.load()

    def load(self):
        self.known = [[(1<<(NAMES+1))-1]*PAGES, [255]*(NAMES+1)]
        self.light = [[sum(((m>>i)&1)<<k for k,m in enumerate(self.public)) for i in range(PAGES)],list(self.public)]
        self.build()

    def build(self):
        # Re-form the catalogue from facts alone. No previous verdict, status
        # of the last request or indication of error is an argument.
        self.links = {}
        for a in range(2 if self.mode in ("both","scope","local","varied","derive") else 1):
            self.links.update(relations(self.known[a],self.light[a],a,self.mode))

    def read(self, a, line, loc):
        if line>=16:
            u,v=parts(line)
            x,y=self.read(a,u,loc),self.read(a,v,loc)
            if None not in (x,y): return int(x==y)
            return None
        if self.known[a][line] & (1<<loc):
            return (self.light[a][line]>>loc)&1
        return None

    def put(self,k,v):
        if type(v) is not int or v not in (0,1) or k==self.target or self.read(0,self.r,k)!=None:
            raise ValueError("ineligible reading")
        for a,i,j in ((0,self.r,k),(1,k,self.r)):
            self.known[a][i]|=1<<j
            self.light[a][i]|=v<<j
        self.build()

    def start(self, target, bare):
        if self.pend is not None or self.target is not None or type(target) is not int or not 0<=target<NAMES or self.pages>=PAGES:
            raise ValueError("bad opening")
        self.pages+=1
        if self.mode=="fresh":
            self.load()
        self.r=len(self.known[0])
        self.known[0].append(0)
        self.light[0].append(0)
        self.target=target
        self.tried=0
        self.put(BARE,bare)

    def borrow(self, k):
        # A usable term is (axis, donor, conditioning line, condition, mark).
        # Unavailable old readings cannot be requested. An open prerequisite
        # can be requested only on this piece, never at the reserved address.
        ready, wait = [],[]
        for a,i,j in ((0,self.r,k),(1,k,self.r)):
            for d in range(len(self.known[a])):
                pair=(a,min(i,d),max(i,d))
                for g,b in self.links.get(pair,()):
                    if (*pair,g,b) in self.mute:
                        continue
                    mark=self.read(a,d,j)
                    if g!=-1:
                        z=self.read(a,g,j)
                        if z is None:
                            if a==1:
                                for component in parts(g):
                                    if self.read(a,component,j) is None:
                                        wait.append((component,"condition",a,d,g,b))
                            continue
                        if z!=b:
                            continue
                    if mark is None:
                        if a==1:
                            wait.append((d,"donor",a,d,g,b))
                    else:
                        ready.append((a,d,g,b,mark))
        return ready,wait

    def agenda(self,ready,wait):
        # Same two ways of asking on every pass. Fill a missing input.
        # Or tell rival donors apart at another place. Only cells on the
        # current piece can be contacted.
        requests={}
        def ask(k,why):
            if 0<=k<NAMES and k!=self.target and not self.tried&(1<<k) and self.read(0,self.r,k) is None:
                requests.setdefault(k,[]).append(why)
        for k,why,a,d,g,b in wait:
            ask(k,(why,a,d,g,b))
        rows=[t for t in ready if t[0]==0]
        if fcast(rows) is None and rows:
            for k in range(NAMES):
                if k==self.target or self.tried&(1<<k) or self.read(0,self.r,k) is not None:
                    continue
                eligible=[]
                for _,d,g,b,p in rows:
                    if g!=-1 and self.read(0,g,k)!=b:
                        continue
                    m=self.read(0,d,k)
                    if m is None:
                        continue
                    for d2,g2,b2,p2,m2 in eligible:
                        if m!=m2 and p!=p2:
                            ask(k,("divide",d2,g2,b2,d,g,b))
                    eligible.append((d,g,b,p,m))
        return requests

    def consider(self):
        if self.target is None or self.pend is not None:
            raise ValueError("no open field")
        ready,wait=self.borrow(self.target)
        menu=self.agenda(ready,wait)
        key=min(menu) if menu and self.tried.bit_count()<CAP else None
        probe = self.borrow(key)[0] if key is not None else []
        return dict(ask=key,forecast=fcast(ready),menu=sorted(menu),
                    grounds=ready,why=menu.get(key,[]),predict=fcast(probe),premises=probe)

    def act(self):
        state=self.consider()
        self.pend=state["ask"]
        if self.pend is None:
            self.target=None
        else:
            self.tried|=1<<self.pend
        return state

    def hear(self,v):
        if self.pend is None:
            raise ValueError("no contact")
        if v is not None:
            self.put(self.pend,v)
        self.pend=None


def run():
    mode=sys.argv[1]
    for record in sys.stdin:
        message=json.loads(record)
        if isinstance(message,list) and len(message)==NAMES+1:
            if 'ada' in locals() and ada.target is not None:
                raise ValueError("unfinished encounter")
            ada=Ada(message,mode)
            response=None
        else:
            if isinstance(message,list):
                ada.start(*message)
            else:
                ada.hear(message)
            response=ada.act()
        print(json.dumps(response,separators=(',',':')),flush=True)

if __name__=="__main__":
    run()
