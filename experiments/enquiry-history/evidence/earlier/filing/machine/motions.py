"""One other job for an existing file. A negative use of a disputed entry.

A first motion cannot leave two writers at the same future address if their
commands differ. The file already records both writers at that address.
Here the motion is the one on which those orders got into that volume,
not the 'ask' that the old compiler prepared to distinguish the pair.
Only movements previously exercised by the clerk enter the repertoire.
"""
from .bind import Bindery
from .instructions import project,restrict,imagine,execute
from .cascade import booking
from .questions import questions


class Clerk:
    def __init__(self):
        self.library=Bindery()
        self.repertoire={}

    def grounds(self,act,take,who):
        bans=[]
        for (call,offered,used),books in self.library.rack.items():
            # A substantive assumption. Changes to other handles are
            # ignored when carrying forward a reason against this motion.
            if (call,used)!=(act,take):
                continue
            for book in books:
                for c in book.notice(who):
                    bans.append(dict(context=(call,offered,used),condition=c))
        return bans

    def proceedings(self,live,handles):
        moves={i:next(booking(b)) for i,(b,signs) in live.items()}
        panel=[(m,project(live[i][1],handles)) for i,m in moves.items()]
        js,why=questions(panel)
        log=dict(acquired=sorted(self.repertoire.items()),opening=list(moves.items()))
        if why!='agreement':
            # Choose a single contact by the old distinction at the
            # current opening, if one such contact is uniquely indicated.
            test=[]
            for j in js:
                k=handles[j]
                view=[(m,(s[j],)) for m,s in panel]
                if questions(view)[1]!='inseparable':
                    test.append((k,))
            return test,dict(log,reason='current',trial=test)
        act=next(iter(moves.values()))
        paths=[()]+[(j,) for j in handles if j in self.repertoire]
        offered=[(take,self.grounds(act,take,set(live.values()))) for take in paths]
        able=[p for p,rejections in offered if not rejections]
        # Keep the routine continuation when nothing here counts
        # against it. There is no preference between other motions.
        alternatives=[()] if () in able else able
        return alternatives,dict(log,reason='files',trial=offered)

    def work(self,live,handles):
        if not handles or len(handles)!=len(set(handles)):
            raise ValueError('handles')
        choices,log=self.proceedings(live,handles)
        report=dict(log,choices=choices)
        if len(choices)!=1:
            yield dict(kind='stop',phase='opening',why='several' if choices else 'none',**report)
            return
        used=choices[0]
        if used:
            reading=yield dict(kind='look',fields=used,**report)
            report={}
            live=restrict(live,used,reading)
            self.repertoire.setdefault(used[0],self.library.number+1)
        moves={next(booking(b)) for b,_ in live.values()}
        if len(moves)!=1:
            raise ValueError('opening still ambiguous')
        act=moves.pop()
        if act[0]=='buy':
            yield dict(kind='issue',act=act,route='direct',**report)
            return
        reply,frames=yield dict(kind='issue',act=act,remaining=list(live),**report)
        if type(reply) is not bool or frames!=tuple(sorted(set(frames))):
            raise ValueError('invalid return')
        context=act,handles,used
        owners=set(live.values())
        previous=self.library.find(context,owners)
        remembered=previous.copy(owners,reply,frames) if previous else None
        if remembered is None:
            writes={k:imagine(k[0],act,reply) for k in sorted(owners)}
            source='fresh'
        else:
            writes={k:remembered[k][0] for k in sorted(owners)}
            source='book'
        update=self.library.enter(context,reply,frames,writes)
        rows={i:(writes[w],project(w[1],frames)) for i,w in live.items()}
        (ids,op,why),rest=yield from execute(rows,frames,dict(via=source,entry=update))
        if why=='settled':
            yield dict(kind='issue',act=op,route=source,**rest)
        else:
            yield dict(kind='stop',phase='return',why=why,route=source,**rest)
