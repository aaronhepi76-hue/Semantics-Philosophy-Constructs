"""A one-off change and a repeating change. Each receiver hears bits alone."""
from pathlib import Path
from copy import deepcopy
import json, gzip, sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import HERE, deposit
from refine import Refinement, output, fold
from census import difference, external
from again import automaton
from concealed import make

letters = 'pqa'

def recurrent(w):
    n = len(w)//2
    return int(w == 'pq'*n+'a' and n%7 != 6)

def machine4():
    edges = []
    for i in range(7):
        edges.extend([[2*i+1,15,14 if i!=6 else 15],[15,2*((i+1)%7),15]])
    return [int(i==14) for i in range(16)], edges+[[15]*3,[15]*3]

def read(name):
    return [json.loads(s) for s in gzip.decompress((HERE/'records'/name).read_bytes()).splitlines()]

def construct():
    only = make('late',letters,0)
    three = Refinement(letters)
    four = Refinement(letters)
    releases, observations, facts = {}, {}, {}
    for name,model,giver,examine in (
        ('one',three,only,automaton),('repeat',four,recurrent,machine4)):
        model.settle(giver)
        model.later('pqa',giver('pqa'))
        seven = model.settle(giver)
        assert len(seven['out'])==7
        assert all(only(w)==b==recurrent(w) for w,b in model.log.items())
        if 'prior' in releases:
            assert seven==releases['prior']
        releases['prior']=seven
        w = 'pq'*6+'a'
        assert w not in model.log
        model.later(w,giver(w))
        model.settle(giver)
        sizes = [len(model.ready['out'])]
        pairs = []
        colors, edges = examine()
        bound = external(colors,edges,letters)
        for i in range(101):
            if difference(model.ready,colors,edges,letters) is None:
                break
            word = 'pq'*i+'a'
            pairs.append(i)
            model.later(word,giver(word))
            if model.ready is None:
                model.settle(giver)
                sizes.append(len(model.ready['out']))
        assert difference(model.ready,colors,edges,letters) is None
        assert len(model.ready['out'])==bound
        releases[name] = model.ready
        observations[name] = model.log
        facts[name] = dict(sizes=sizes,extra_schedule=pairs,needed=bound,
                           longest=max(map(len,model.log)),distinct=len(model.log))
    assert list(three.log.items()) == [tuple(row) for row in read('11-readings.jsonl.gz')]
    common=0
    for first,second in zip(three.log.items(),four.log.items()):
        if first != second:
            break
        common+=1
    first_diff = difference(releases['one'],*machine4(),letters)
    assert first_diff == 'pq'*13+'a'
    facts.update(shared_prefix=common, next_each=[list(m.log.items())[common] for m in (three,four)],
                 first_possible=first_diff)
    deposit('13-repeat.jsonl.gz',list(four.log.items()))
    deposit('13-formation.jsonl.gz',four.events)
    deposit('13-summary.json',facts)
    print(facts)
    return releases,observations

def combine(table,out,x,y,z):
    # The final use gets only the table, its output rule and three references.
    l=out[table[table[x][y]][z]]
    r=out[table[x][table[y][z]]]
    assert l==r
    return l

def material(releases,observations):
    n0 = 1 + max(len(w) for log in observations.values() for w in log)
    pending=[]
    for n in range(n0,n0+21):
        for bad in (False,True):
            left = ('q' if bad else '')+'pq'*(n-2)
            right = 'pqa'
            mid = 'pq'
            test = left+mid+right
            assert all(test not in log for log in observations.values())
            item = dict(n=n,bad=bad,whole=test,references={},forecasts={})
            for name,data in releases.items():
                get=lambda s:fold(data,s)
                x,z = get(left),get(right)
                mids=[get(mid*j) for j in (1,2,8,1)]
                vals = [combine(data['join'],data['out'],x,m,z) for m in mids]
                assert vals[0]==vals[-1]==vals[2]==output(data,test)
                item['references'][name] = [x,mids,z]
                item['forecasts'][name] = vals
            pending.append(item)
    return pending

def main():
    tables, observations = construct()
    prepared=material(tables,observations)
    deposit('13-before.jsonl.gz',prepared)
    outcomes=[]
    before=after=0
    for t in prepared:
        w=t['whole']
        replies=dict(prior=make('I',letters,0)(w),one=make('late',letters,0)(w),repeat=recurrent(w))
        f=t['forecasts']
        for name,bit in replies.items():
            assert f[name][0]==bit
        assert len(set(f['prior']+f['one']))==1
        if t['bad']:
            assert not any(sum(f.values(),[]))
        else:
            before+= int(f['one'][0]!=f['repeat'][0])
            after+= int(f['repeat'][1]!=f['repeat'][0])
        outcomes.append((w,replies))
    assert (before,after)==(3,6)
    deposit('13-after.jsonl.gz',outcomes)
    print('First n',prepared[0]['n'],'contrasts',before,after)

if __name__=='__main__':
    main()
