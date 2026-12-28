"""Make the old travelling instructions for a movement settled by the old books.

The books still determine the choice. Extra information is made available for
a proposal only after the office has tried to make its choice in the usual way.
"""
from itertools import combinations
from .motions import Clerk
from .instructions import Journal,instruction,project,assemble
from .cascade import booking

def prepare(live,act,path,journal):
    already=journal.returns(act,path)
    if not already:return dict(state='untried')
    draft=instruction(live,act,path,journal)
    failed=[]
    for i,row in enumerate(draft):
        if row['status']=='inseparable':
            for (x,a),(y,b) in combinations(row['writes'],2):
                if a!=b and project(live[x][1],path)==project(live[y][1],path):
                    failed.append((i,x,y))
    if failed:return dict(state='blocked',draft=draft,clashes=failed)
    by={}
    for index,(_,signs) in live.items():
        by.setdefault(project(signs,path),set()).add(index)
    ready=[(mark,sorted(ids),sorted(assemble(draft,ids).items())) for mark,ids in sorted(by.items())]
    return dict(state='written',draft=draft,ready=ready)

class Carry(Clerk):
    def __init__(self):
        super().__init__()
        self.current=None
        self.journals={}

    def trial(self,live,handles,choices,log):
        if log['reason']!='files' or len(choices)!=1:
            return dict(state='no movement to prepare')
        move=choices[0]
        act=next(booking(next(iter(live.values()))[0]))
        if act[0]!='dial':return dict(state='direct')
        return dict(warrant=move,act=act,
                    **prepare(live,act,move,self.journals.get(handles,Journal())))

    def proceedings(self,live,handles):
        result,record=super().proceedings(live,handles)
        memo=self.trial(live,handles,result,record)
        return result,dict(record,attempt=memo)

    def work(self,live,handles):
        op=super().work(live,handles)
        take=()
        first=True
        arg=None
        try:
            while True:
                line=op.send(arg)
                if first and line['kind']=='look':take=line['fields']
                first=False
                if line.get('act',(None,))[0]=='dial':act=line['act']
                if 'entry' in line:
                    self.journals.setdefault(handles,Journal()).enter(act,take,*arg)
                arg=yield line
        finally:
            op.close()
