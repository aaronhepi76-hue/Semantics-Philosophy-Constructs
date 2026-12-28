"""Study 5. Check a prospective construction against changed histories.
Only the examiner enumerates, reads and compares actual outcomes.
"""
from itertools import product
from copy import deepcopy
from bench import run,tape,pair,marks,encode,sha256,NORMAL,REVERSE
from late import earlier,walk
from transfer import prepare
from possible import prepare_first,propose

KEYS=(NORMAL,REVERSE)
SITES=tuple(product(range(3),range(3,6)))


def cable(recent,inherited,link):
    # Independent extra output wire in the rival apparatus only.
    return tuple(link[1] if local==link[0] else actual
                 for local,actual in zip(recent,inherited,strict=True))


def half(label,link):
    return tuple(sorted(set(x[label] for x in link)))


def freeze():
    book=[]
    for local,code in product(('ab','ba'), KEYS):
        p=prepare(earlier('++'),walk((1,0,1)),code,local)
        link=p['released']
        assert link is not None
        live=prepare_first((1,4),local)
        before=deepcopy(live)
        mapped=propose(live,link)
        off=propose(live,None)
        ox,oy=link
        # The two exchanged records here were also prepared on ordinary
        # deliveries with a different coding of one of the two alphabets.
        changed=propose(live,(ox, 's' if oy=='r' else 'r'))
        changed_local=propose(live,('b' if ox=='a' else 'a',oy))
        restored=propose(live,link)
        assert mapped==restored
        assert mapped!=changed and mapped!=changed_local and mapped!=off
        assert set(live.lanes)==set(before.lanes)
        assert all(live.lanes[k].seen==before.lanes[k].seen for k in live.lanes)
        book.append(dict(local=local,code=code,link=link,
                         prepared=mapped,off=off,swap_old=changed,
                         swap_local=changed_local,restored=restored,
                         prepared_id=sha256(encode(mapped)).hexdigest()))
    # The four combinations used for the swaps really are attainable.
    assert {row['link'] for row in book}==set(product('ab','rs'))
    return tuple(book)


def trials(plans):
    # Called only after the four tables are fixed.
    records=[]
    summaries=[]
    for plan in plans:
        code=plan['code']
        local=plan['local']
        key=plan['link']
        ordinary={k:set() for k in SITES}
        restricted={k:set() for k in SITES}
        first=set()
        direct=set()
        for a,b in SITES:
            past=((a,)+(1,)*6,(b,)+(4,)*6)
            old,log=run(tape(*past))
            current=log[-1][0]
            first.add(current)
            # A received present display, completely separate from projection.
            now=prepare_first(tuple(i for i,_ in current[0]),local)
            for k in SITES:
                trial=deepcopy(old)
                report=trial.step(pair(*k))
                incoming=marks(report,code)
                historical=tuple(v for j,v in incoming)
                recent=tuple(x for x,y in deepcopy(now).take(incoming))
                assert cable(recent,historical,key)==historical
                ordinary[k].add(historical)
                if (b-a)%6==3:restricted[k].add(historical)
                direct.add((recent,historical))
                # Overwrite only a copy of one younger output. The independent
                # machine has no return route. The rival has the added wire.
                forced=(local[1-int(recent[0]==local[1])],recent[1])
                own=tuple(v for j,v in marks(report,code))
                rival=cable(forced,historical,key)
                restore=cable(recent,historical,key)
                assert own==historical==restore
                assert old.state()==log[-1][1]
                records.append(dict(key=key,first=(a,b),future=k,recent=recent,
                           ordinary=historical,changed_recent=forced,independent=own,
                           wired=rival,restored=restore))
        assert len(first)==1
        outcomes=[]
        for k,loc,poss in plan['prepared']:
            assert set(poss)==ordinary[k]
            assert restricted[k].issubset(ordinary[k])
            assert all(half(i,restricted[k])==half(i,ordinary[k]) for i in (0,1))
            outcomes.append([k,tuple(sorted(ordinary[k])),tuple(sorted(restricted[k])),
                            tuple(sorted(ordinary[k]-restricted[k]))])
        n=sum(map(len,ordinary.values()))
        m=sum(map(len,restricted.values()))
        summaries.append(dict(link=key,first=next(iter(first)),totals=[n,m],
                              details=outcomes))
    assert any(r['wired']!=r['independent'] for r in records)
    assert any(r['wired']==r['independent'] for r in records)
    return summaries,records
