"""External deliveries and independent witnesses of indistinguishability."""
from pathlib import Path
import sys,itertools
sys.path.insert(0,str(Path(__file__).resolve().parent))
from separate_fact import Gather
from role import indications
from returns import dump,sha
plan=sha('Before-the-separate-indication.txt')
assert plan=='00308841b6707634b7098899c159ea67876c19cd5f54fd32d52296edaa482e3f'
codes={'A':('M','second',0),'B':('M','second',1),'C':('P','second',0),
       'D':('P','second',0),'F':('P','lead',1),'G':('P','lead',0)}
def run(seq,bound=2,guarantee=True,old=True):
    c=Gather(bound,guarantee,old)
    log=[]
    for k in seq:
        c.hear(*codes[k]);log.append(c.state())
    st=log[-1]
    def verdict(x,y):
        eq={r[0][seq.index(x)]==r[0][seq.index(y)] for r in st['possibilities']}
        return ('same' if True in eq else 'apart') if len(eq)==1 else ('open' if eq else 'inconsistent')
    # A later use of the relationship. Marks are addressed *locally*
    # by the order of admission only, independent of trial membership.
    v={seq.index('A'):1,seq.index('B'):0,seq.index('C'):1}
    use=c.prepare(seq.index('C'),v)
    facts={pair:verdict(*pair) for pair in ['AC','AF','CF','BF','CD','DF'] if all(k in seq for k in pair)}
    return dict(sequence=seq,bound=bound,requires_prior=guarantee,restricted=old,
                timeline=log,results=facts,use=use)
def twins():
    # C and D denote admissions in order, not places assigned beforehand.
    answers=[]
    for seq in ('ABCDF','ABCFD'):
        for first in (0,1):
            cases={'A':0,'B':1,'C':first,'D':1-first,'F':0}
            orders=('PYM','MPY')
            records=[]
            for key in seq:
                kind,task,expected=codes[key]
                delivered=indications(orders[cases[key]],kind)[task]
                assert delivered==expected
                records.append((kind,task,delivered))
            prior=any(cases[k]==cases['F'] and codes[k][:2]==('P','second') for k in seq[:seq.index('F')])
            answers.append(dict(received=records,order=seq,sources=cases,actual=(first==0),
                            satisfies_precedence=prior,latest_P='D' if seq=='ABCDF' else 'C'))
    assert answers[0]['received']==answers[1]['received'] and answers[2]['received']==answers[3]['received']
    return answers
def scope():
    result=[]
    for n,earlier,old in itertools.product((2,3),(True,False),(True,False)):
        for route in itertools.permutations('ABCDF'):
            if route.index('C')>route.index('D'):continue
            seq=''.join(route)
            row=run(seq,n,earlier,old)
            pos=seq.index('F')
            starts=int(seq.index('C')<pos)+int(seq.index('D')<pos)
            h=row['results']
            if earlier and not starts:
                assert h['AC']=='inconsistent'
            else:
                assert h['CF']==('same' if earlier and starts==1 else 'open')
                assert h['AF']==('same' if n==2 else 'open')
                assert h['AC']==('same' if n==2 and earlier and starts==1 else 'open')
                assert h['BF']=='apart'
            result.append((seq,n,earlier,old,h))
    return result
def main():
    examples=[]
    for seq in ('ABCFD','ABCDF','CABFD','ABFCD','ABCFGD','ABCDGF','ABCDFF','ABCDFG'):
        for n,condition in ((2,True),(2,False),(3,True)):
            examples.append(run(seq,n,condition))
    print(dump(dict(plan=plan,twins=twins(),examples=examples,orders=scope())))
if __name__=='__main__':main()
