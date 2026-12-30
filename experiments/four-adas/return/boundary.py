"""Check both directions of the merger comparison and the two original lines."""
from one_contact import *
from reference import FourReplay


def ring(k, name):
    if name == 'ordinary':
        return FourReplay(k,8,2,0)
    return CopyRing(k,name=='moved')


def original_merger(item):
    k, name = item
    sim = ring(k,name)
    a, _, _, b = sim.cross(sim.founders())
    for g in range(1,17):
        a,b = [sim.life(g,sim.birth(g,z,vary=True),trace=False).end for z in (a,b)]
        if a[1:] == b[1:]:
            return g
    return 0


def inspect(k, name, data):
    c, x = [ring(k,s) for s in ('repeated',name)]
    first = None
    pairs = {'repeated':{}, name:{}}
    last = [c.cross(c.founders()), x.cross(x.founders())]
    assert last[0] == last[1]
    for g, both in enumerate(zip(c.path(3,trace_ages=(1,4,16,64)),
                                 x.path(3,trace_ages=(1,4,16,64)),strict=True),1):
        masks = []
        for i,(label,lines) in enumerate(zip(('repeated',name),both)):
            z = pairs[label]
            ends = [l.end for l in lines]
            maps = [e[1:] for e in ends]
            if maps[0] == maps[3]:
                z.setdefault('originals_merged',g)
            if len(set(maps)) == 1:
                z.setdefault('all_merged',g)
            if z.get('originals_merged',g) < g:
                assert lines[0] == lines[3]
            if z.get('all_merged',g) < g:
                assert all(l == lines[0] for l in lines)
            if g in (1,4,16,64):
                assert FourReplay.word(lines) == data[label][k-FIRST,3,(1,4,16,64).index(g)+1]
            changes = [imposed(s,l.start) for s,l in zip(last[i],lines)]
            assert all(ch == changes[0] for ch in changes)
            assert all(l.marks == both[0][0].marks and l.start.s == (3,)*8 for l in lines)
            masks.append(changes[0])
            last[i] = ends
            if g == 64:
                z['acts'] = [l.act for l in lines[::3]]
        base,trial = masks
        assert base[:4]==base[4:]==trial[:4]
        if name=='moved':
            assert trial[4:]==base[3:4]+base[:3] and sorted(trial)==sorted(base)
        if first is None and base!=trial:
            first=g
    assert first is not None and first<=16
    return dict(k=k,first_unequal_placement=first,**pairs)


def report(data):
    records = {}
    tasks = set()
    for name in ('ordinary','moved'):
        a,b = data['repeated'], data[name]
        rev = FIRST+np.flatnonzero(split(a,3)&merged(b,3))
        records[name] = dict(reverse=[inspect(int(k),name,data) for k in rev])
        for left,right,label in (('repeated',name,'only_trial_split'),(name,'repeated','only_control_split')):
            x,y = data[left],data[right]
            # Only the still-uncounted cases need the original-pair check here.
            eligible = ~split(x,3)&split(y,3)
            known = merged(x,3)&eligible
            missing = (FIRST+np.flatnonzero(eligible&~known)).tolist()
            tasks.update((k,left) for k in missing)
            records[name][label]=dict(count=int(eligible.sum()),all_four=int(known.sum()),
                                      pending=missing,side=left)
    ordered = sorted(tasks)
    with Pool(4) as pool:
        found = dict(zip(ordered,pool.map(original_merger,ordered)))
    for name,result in records.items():
        for label in ('only_trial_split','only_control_split'):
            row = result[label]
            left = row.pop('side')
            missing = row.pop('pending')
            extra = [k for k in missing if found[k,left]]
            assert all((data[left][k-FIRST,0,0]&384)==384 for k in extra)
            row['additional_original_pair_mergers'] = extra
            row['original_pair_total'] = row['all_four']+len(extra)
    records['illustration'] = inspect(14958,'moved',data)
    return records


if __name__=='__main__':
    print(json.dumps(report(load(sys.argv[1])),separators=(',',':')))
