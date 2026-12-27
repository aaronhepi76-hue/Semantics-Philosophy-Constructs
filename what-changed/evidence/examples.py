"""Read-only extraction of a few small records in plain language."""
from pathlib import Path
from textwrap import fill
import json
d=Path(__file__).resolve().parent/'records'


def data(stem):
    return json.loads((d/(stem+'.json')).read_text(encoding='utf-8'))


def words(values):
    return ' '.join(map(str,values))


def block(t):
    print(fill(t,72))
    print()


def comparison(row):
    return row[-2]+', '+row[-1]


def main():
    print('WHAT GOT STRONGER?')
    print('Selected records, read directly from the saved runs\n')
    block('The captions are mine. The numbers, earlier states and reports below come from the files named in each section. First and second refer to the order of the two cases. A comparison with an average uses only the earlier strengths.')
    print('1    The click at each place     clicks.json\n')
    print('Case        Tick   Place    Level   From last   From mean')
    for k,z in data('clicks')['short']['named'].items():
        for t,j,v,latest,mean in z['reports']:
            print(f"{k:12} {t:3}   {('left','right')[j]:8} {v:2}     {latest:11} {mean}")
        print()
    print('2    Which previous indication?     use.json\n')
    block('Two matched receivers, experiment A. Between the second and third clicks I kept, exchanged or cleared each kind of earlier information on a copy. Other means exchange between the two sides. Each result reads left then right.')
    print('Earlier levels  Recording     Using levels       Replaying')
    v=data('use')['short']['examples']['A']
    for x,y in zip(v['saved']['cross'],v['replay']['cross'],strict=True):
        print(f"{x['earlier_indications']:15} {x['recording']:13} {words([s[3] for s in x['now']]):18} {words([s[3] for s in y['now']])}")
    print('\n3    A single arrival     assignment.json\n')
    block('Both summed earlier strengths are present. Each includes eight events. The comparison at tick 86 is with a single arriving 2 on the right.')
    v=data('assignment')['short']['meeting']
    for k in ('first','second'):
        q=v[k]
        print(k.capitalize()+' case')
        for gap,n,total,seen in q['before'][1][8][0][2]:
            print(f"  Total {total} in {n} events. Previous places "+{1:'left',3:'left and right'}[seen]+'.')
        print('  Pairs      '+'   '.join(comparison(s) for s in q['outputs'][-1][1][0][2]))
        print('  Separate   '+', '.join(s[-1] for s in q['outputs'][-1][2][0][2])+'     '+
              ', '.join(s[-1] for s in q['outputs'][-1][3][0][2])+'\n')
    print('4    One change of position     middle.json\n')
    block('Place 0 is at the top and 3 at the bottom. Entries in the first two columns of numbers are the actual available sums. The two occupied places are recovered. The last column is the result at the top whenever present.')
    for trial in data('middle')['cases']:
        if trial['initial']!=[1,3]:continue
        for key,title in [('back','Out and back'),('round','Moving on')]:
            print(title+'\n')
            print('Look   First view    Second view    Places    At the top')
            for n,row in enumerate(trial['examples'][key]['log'],1):
                u,v=row['input']
                positions,reports=row['outputs']
                result='First' if not reports else next((comparison(r) for r in reports[0] if r[0]==0),'')
                print(f"{n:3}    {words(u):14}{words(v):15}{words([e[0] for e in positions]):10}{result}".rstrip())
            print()
        block('Keep the original inputs for out and back. On copies vary just the third registration of positions and the intervening history used for the fifth comparison.')
        print('Third registration    History kept        Fifth at the top')
        name={'back':'Out and back','round':'Moving on'}
        for v in trial['changes']:
            if v['actual']=='back':
                answer=v['results']['held_fifth'][1][0][0]
                print(f"{name[v['separated']]:22}{name[v['held']]:20}{comparison(answer)}")
    print('\n5    What can remain open?     access.json\n')
    q=data('access')
    block('Two different routes through the same neighbouring places. These are the alternative reports at the top on one final look.')
    for z in ('different','both_above'):
        item=q['unresolved'][z]['ordinary']
        print('  Strength',item[0][0][1],'   ', '   or   '.join(comparison(r[0]) for r in item[1]))
    print()
    block('The last pair of cases uses all six earlier strengths of the same travelling source. The current strength is 2. The answer about an earlier 2 is supplied only by the additional means of access.')
    for k,seq in zip(('first','second'),q['missing']['earlier']):
        info=q['missing'][k]
        print('  Earlier strengths',words(seq))
        print('  Original report                 '+comparison(info['ordinary'][1][0][1]))
        print('  Earlier 2 in the extended record '+('yes' if info['additional'][0][1][-1] else 'no')+'\n')
    print('Complete original states identical before the last reading?',
          'yes' if q['missing']['first']['prior']==q['missing']['second']['prior'] else 'no')


if __name__=='__main__':main()
