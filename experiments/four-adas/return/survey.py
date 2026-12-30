"""Read two pins on a local archive, never write to a survey folder."""
from first import *
from read_return import pin, difference, sum_rows, read_json, verify_sample
from series import GROUPS, PAIR_FIELDS
from ledger import catalogue, read_block


def extract(groups, pairs):
    rows=[]
    for i in sorted(pairs,key=int):
        first, last = [dict(zip(PAIR_FIELDS,pairs[i][j:j+6],strict=True)) for j in [0,6]]
        size = groups[i][0]
        for d in (first,last):
            assert sum(d[f] for f in PAIR_FIELDS[:4]) == size
        assert first['departures_only_after_merger'] == 0
        assert last['copies_merged_by_16'] >= (first['copies_merged_by_16']
                                                 +last['departures_only_after_merger'])
        rows.append(dict(group=GROUPS[int(i)],cases=size,birth=first,both=last))
    return dict(highlights=sum_rows(groups), pairs=rows)


def report(oldfile, newfile):
    new = pin(newfile,archive=True)
    old = pin(oldfile)
    assert old['seed']==new['seed']==230237 and old['seq'] < new['seq']
    assert read_json(oldfile)['kind']==read_json(newfile)['kind']=='return'
    delta = difference(new,old)
    directory=Path(newfile).parent
    chain=catalogue(directory/'archive',new['root'])
    data=json.loads((HERE/'panel.json').read_text())
    checked={}
    for i,seq in [('0',2),('2',4)]:
        _,block=read_block(chain[seq-1],new['root'])
        assert block['totals'][i] == data['survey_rows'][i]
        checked[i]=len(data['survey_rows'][i])
    for example in new['examples'].values():
        verify_sample(example,new['seed'],full=True)
    records=[]
    for v in (old,new):
        records.append(dict(checkpoint=v['seq'],end=v['end'],**extract(v['groups'],v['repeats'])))
    return dict(snapshot=records, interval=extract(*delta),
                first_panel_equal_columns=checked, replayed_labels=sorted(new['examples']))


if __name__=='__main__':
    if len(sys.argv)!=3:
        sys.exit('Supply a prior Ada-return.json and a later Ada-return.json beside its local archive.')
    print(json.dumps(report(*sys.argv[1:]),indent=2))
