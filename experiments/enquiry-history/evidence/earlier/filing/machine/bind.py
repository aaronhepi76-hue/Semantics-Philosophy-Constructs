"""A second branch from the ordinary caller. There is NO forecast of how
a contact changes the paper here. The book attempts to hold the actual
return instructions of overlapping orders under one heading. Each write
retains its own domain. The same old question writer compiles the cases
which cannot share a slot. A look by the new owner of the book can use that
instruction without making another comparison of prospective purchases.
"""
from itertools import combinations
from .questions import questions
from .cascade import booking
from .instructions import project,restrict,execute,imagine


class Volume:
    def __init__(self):
        self.members=set()
        self.rows={}
        self.leaves=[]
        self.conditions=[]

    def add(self,other):
        self.members.update(other.members)
        self.leaves.extend(other.leaves)
        for addr,cells in other.rows.items():
            here=self.rows.setdefault(addr,{})
            for key,entry in cells.items():
                if here.setdefault(key,entry)[0]!=entry[0]:
                    raise ValueError('different work on one identical order')

    def copy(self,owners,reply,ports):
        # Actual source of commands, not a description for the investigator.
        commands={}
        for item in owners:
            cell=self.rows.get((reply,ports,project(item[1],ports)),{})
            if item not in cell:
                return None
            commands[item]=cell[item]
        return commands

    def compile(self,available):
        # A small conditional instruction for each simultaneous pair of
        # writers. There is only one earlier handle in this office.
        self.conditions=[]
        for addr,slot in self.rows.items():
            for l,r in combinations(sorted(slot),2):
                panel=[(slot[k][0],project(k[1],available)) for k in (l,r)]
                js,why=questions(panel)
                if why!='agreement':
                    self.conditions.append(dict(address=addr,owners=(l,r),
                        sources=(slot[l][1],slot[r][1]),commands=(slot[l][0],slot[r][0]),
                        status=why,ask=tuple(available[j] for j in js)))

    def notice(self,owners):
        return [c for c in self.conditions if set(c['owners'])<=owners]


class Bindery:
    def __init__(self):
        self.rack={}
        self.number=0

    def find(self,context,owners):
        if not owners:
            raise ValueError('empty order')
        return next((v for v in self.rack.get(context,[]) if owners<=v.members),None)

    def enter(self,context,reply,frames,writes):
        self.number+=1
        entry=Volume()
        entry.leaves.append(self.number)
        entry.members.update(writes)
        for key,command in writes.items():
            slot=reply,frames,project(key[1],frames)
            entry.rows.setdefault(slot,{})[key]=(command,self.number)
        near=[]
        other=[]
        for v in self.rack.get(context,[]):
            (near if v.members & entry.members else other).append(v)
        book=Volume()
        previous=[]
        for v in near:
            book.add(v)
            previous.extend(v.conditions)
        book.add(entry)
        act,before,done=context
        book.compile(() if done else before)
        self.rack[context]=other+[book]
        # Only the return value is for reporting. The operative instruction
        # is book.conditions. Compilation does not read this report.
        return dict(visit=self.number,parents=[v.leaves for v in near],
                    written=list(writes.items()),members=sorted(book.members),
                    first=[c for c in book.conditions if c not in previous])


class Clerk:
    def __init__(self):
        self.library=Bindery()

    def work(self,live,handles):
        if len(handles)!=1:
            raise ValueError('one earlier handle in this office')
        # Identical descriptions can use the same command.
        moves={i:(next(booking(b)),project(props,handles))
               for i,(b,props) in live.items()}
        (ids,act,state),extra=yield from execute(moves,handles,{})
        if state!='settled':
            yield dict(kind='stop',why=state,phase='opening')
            return
        if act[0]=='buy':
            yield dict(kind='issue',act=act,route='direct')
            return
        used=() if len(ids)==len(live) else handles
        active={i:live[i] for i in ids}
        found=self.library.find((act,handles,used),set(active.values()))
        need=found.notice(set(active.values())) if found else []
        report=dict(opened=found.leaves if found else [],applicable=need)
        if any(c['status']=='inseparable' for c in need):
            yield dict(kind='stop',phase='book',why='inseparable',**report)
            return
        fields=tuple(sorted({k for c in need for k in c['ask']}))
        if fields:
            got=yield dict(kind='look',fields=fields,**report)
            active=restrict(active,fields,got)
            used=fields
            report={}
        context=act,handles,used
        reply,frames=yield dict(kind='issue',act=act,remaining=list(active),**report)
        if type(reply) is not bool or tuple(sorted(set(frames)))!=frames:
            raise ValueError('invalid return')
        owners=set(active.values())
        seen=self.library.find(context,owners)
        commands=seen.copy(owners,reply,frames) if seen else None
        # Making the current commands uses only the actual return.
        # It does not call the press planner or another earlier book.
        if commands is None:
            writes={k:imagine(k[0],act,reply) for k in sorted(owners)}
            via='fresh'
            from_jobs=[]
        else:
            writes={k:commands[k][0] for k in sorted(owners)}
            via='book'
            from_jobs=[(k,commands[k][1]) for k in sorted(owners)]
        change=self.library.enter(context,reply,frames,writes)
        rows={i:(writes[w],project(w[1],frames)) for i,w in active.items()}
        (ids,op,why),rest=yield from execute(rows,frames,
            dict(via=via,from_jobs=from_jobs,entry=change))
        if why=='settled':
            yield dict(kind='issue',act=op,route=via,**rest)
        else:
            yield dict(kind='stop',phase='return',why=why,route=via,**rest)
