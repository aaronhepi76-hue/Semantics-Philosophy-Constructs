"""Separately interrupt an arrival, a response or a change after the pulse."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from activity import (change, d, ends, F, HELD, label, line, PROBE,
                      read, READS, same_from, trace, totals, WORDS)
from bench import delta, q
from period import certify, BLOCKS


def balanced(items):
    return {e:v for v,es in ((-1,items[0]),(1,items[1])) for e in es.split()}


def summarize(shape,log,start):
    cert=certify(shape,log,start+1)
    names=READS[shape]
    patterns={str(j)+i:''.join(str(log[t,j].reply(i)) for t in range(1,13)) for j,i in names}
    values=[[log[t,j].values.get(i) for j,i in names] for t in range(1,13)]
    return dict(samples=values,pulses=patterns,period=[cert['starts'],cert['period']])


class Comparisons:
    def __init__(self,shape):
        self.shape=shape
        self.base=trace(shape)
        self.records={'ordinary':summarize(shape,self.base,0)}

    def test(self,key,*,cuts=None,edits=None,alternate=None):
        log=trace(self.shape,cuts=cuts,edits=edits,alternate=alternate)
        positions=sorted(set(edits or {})|set(cuts or {})|set(alternate or {}))
        result=summarize(self.shape,log,positions[-1][0])
        result['interventions']=[]
        for k in positions:
            frame=log[k]
            record=[*k,frame.action,frame.arrival,frame.values,label(frame.actual),
                    delta(frame.before,frame.actual),delta(frame.actual,frame.after)]
            result['interventions'].append(record)
            if k in (edits or {}):
                undo=change(frame.after,{e:-v for e,v in edits[k].items()})
                earlier={j:v for j,v in edits.items() if j<k}
                usual=trace(self.shape,cuts=cuts,alternate=alternate,edits=earlier)
                assert undo==usual[k].after==frame.actual
                assert all(v==usual[j] for j,v in log.items() if j<k)
                if sum(edits[k].values())==0:
                    assert totals(frame.after)==totals(frame.actual)
            if k in (cuts or {}):
                assert k==positions[0]
                assert self.base[k].before==frame.before
                assert trace(self.shape)[k].after==self.base[k].after
        self.records[key]=result
        return log

    def exhibit(self):
        return dict(shape=self.shape,columns=READS[self.shape],
                    key='cycle, position, levels, inputs, signed numerators, pulse set, original gains, edited differences',
                    samples='first 12 rounds in column order, effective input under a local cut, null for forced intensity',
                    period='first certified block after final edit, then number of blocks in a period',
                    cases=self.records)
