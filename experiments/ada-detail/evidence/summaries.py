"""Post-film accounting. No values from these routines return to an Ada."""
from movies import *  # standalone


DETAIL_NAMES=('light','firing','last','strength','usable','next','S_then_N')
DETAIL_WIRES=('connected','separated','isolated')


def detail_keys(clip):
    return (['reverse','reorder','still','reverse_vs_reorder'] if clip
            else ['far_strip','own_strip','both_from_equal','both_from_opposite'])


def detail_legend(clip):
    return dict(
      order=list(DETAIL_NAMES),
      comparisons=detail_keys(clip),
      films=['recorded','interior reversed','interior shuffled','last frame held'] if clip else
            ['++','+-','-+','--'],
      wires=['connected','isolated'] if clip else list(DETAIL_WIRES),
      totals="Four rows of counts per wiring. Entries in a row concern the same pair of films.",
      comparisons_read=('From recorded to each playback, then reversed vs shuffled.' if clip else
        'Compare ++ with the far sign reversed, then the near sign, then --. Last compare +- and -+. '
        'Far means across the horizontal join from this centre.'),
      quantities=[
        'At least one of four own brightness categories differed during the movies.',
        'A pulse differed during the movies.', 'The final pulse patterns differed.',
        'Some strength differed.', 'After dark some legal later movie can separate these states '
        'at this centre in isolation. Intermediate contacts are allowed again.',
        'At least one of the 24 immediate probes with available contacts differs.',
        'The displayed response at N after S differs. A change can release or prevent a pulse.'],
      patterns='N after S, bits 1,2,4,8 in movie order. Bin 16 unavailable.'+
        ('' if clip else ' 6 only opposite signs, 9 only equal signs.'),
      distances=('There is no supplied boundary.' if clip else
        'd = vertical steps to the nearest other strip row. d>s keeps every direct history fixed '
        'under far-strip reversal. exterior counts those centres alone. profile rows give d then '
        'the seven counts on connected copies for the far comparison, nonzero distances only.'),
      examples='Zero-based (x,y), y increases down. Weights in sixths NE NS NW ES EW SW. '
               'Pulse bits 1 2 4 8 = N E S W. A single response is distinct from the whole probe table.',
      limits='A difference need not signify motion, an object or a judgement. Repeated locations '
             'and related controls are not independent trials.')


def detail_distance(h):
    y=np.arange(h)
    return np.where(y<h//2,h//2-y,y-h//2+1)


def detail_counts(v):
    return {key:int(x) for key,x in zip(DETAIL_NAMES,v)}


def detail_example(run,d,rows):
    # Select by a fixed priority. The content is an example, not a new prediction.
    # Only a row is copied back to find the column. No image is saved.
    h,w,s=run.h,run.w,d['s']
    dist=detail_distance(h)
    choice=None
    for outside in ([False] if run.clip else [True,False]):
        for i in (6,5,4,3,1):
            allowed=rows[0,i]>0
            if outside:
                allowed &= dist>s
            if allowed.any():
                y=int(np.argmax(allowed*(dist if outside else 1)))
                choice=(i,y)
                break
        if choice:
            break
    if not choice:
        return None
    i,y=choice
    read=run.backend.host
    x=int(np.flatnonzero((read(run.flags[0,y])>>i)&1)[0])
    target=1 if run.clip or y<h//2 else 2
    k=int(read(run.hist[0,y:y+1,x:x+1])[0,0])
    q=read(run.weights[:4,:,y,x])
    p=read(run.old[:4,y,x])
    u=read(run.probes[:4,y,x])
    views=[dict(film=j,last=int(p[j]),weights=q[j].tolist(),probes=int(u[j]),
                S_then_N=int((u[j]>>1)&1) if s<=y<h-s else None) for j in (0,target)]
    return dict(x=x,y=y,selected=DETAIL_NAMES[i],distance=None if run.clip else int(dist[y]),
                own_contacts_match=not bool(k&16),first_pulse_change=(k>>8)-1,views=views)


def detail_piece(run,pid,d):
    rows=run.run(d)
    h,w=run.h,run.w
    counts=rows[:,:45].sum(axis=2,dtype=np.int64)
    result=dict(id=pid,film=d,
                readings=[dict(totals=r[:28].reshape(4,7).tolist(),
                               patterns=r[28:].tolist()) for r in counts],
                example=detail_example(run,d,rows))
    if not run.clip:
        dist=detail_distance(h)
        exterior=dist>d['s']
        for item,row in zip(result['readings'],rows):
            item['exterior']=row[:7,:][:,exterior].sum(axis=1,dtype=np.int64).tolist()
            item['at_join']=row[28:45,:][:,~exterior].sum(axis=1,dtype=np.int64).tolist()
        bins=np.zeros((int(dist.max())+1,7),np.int64)
        np.add.at(bins,dist,rows[0,:7].T)
        result['profile']=[[int(k),*bins[k].tolist()] for k in np.flatnonzero(bins.any(1))]
    # Use three separate displays per colour group. Last stage after saving
    # the example, since these now really change pulses in the extra copies.
    result['probed']=run.actual_probe(d)
    return result


def detail_validate(piece,cases,h,w):
    i=piece['id']
    def ok(test):
        detail_require(test,f'Inconsistent panel {i}')
    def counts(values,n,high):
        return type(values) is list and len(values)==n and all(
            type(v) is int and 0<=v<=high for v in values)
    def row(q,n):
        ok(counts(q,7,n))
        ok(q[1]>=q[2] and q[1]>=q[3]>=q[4]>=q[5]>=q[6])
    ok(type(i) is int and 0<=i<len(cases))
    d=cases[i]
    clip=d['kind']=='clip'
    s=d['s']
    g=2 if clip else 3
    n=h*w
    exterior_n=max(0,h-2*s)*w
    ok(set(piece)==({'id','film','readings','probed','example'}|(set() if clip else {'profile'})))
    ok(piece['film']==d and len(piece['readings'])==g)
    ok(type(piece['probed']) is int and piece['probed']==g*4*exterior_n)
    for j,item in enumerate(piece['readings']):
        ok(len(item['totals'])==4)
        for q in item['totals']:
            row(q,n)
        p=item['patterns']
        ok(counts(p,17,n) and sum(p)==n and p[16]==n-exterior_n)
        for q,(a,b) in zip(item['totals'][2:],[(0,3),(1,2)]):
            ok(q[6]==sum(p[k] for k in range(16) if ((k>>a)^(k>>b))&1))
        if clip:
            for q,(a,b) in zip(item['totals'][:2],[(0,1),(0,2)]):
                ok(q[6]==sum(p[k] for k in range(16) if ((k>>a)^(k>>b))&1))
        else:
            ex=item['exterior']
            row(ex,exterior_n)
            ok(not ex[0] and (j==0 or not any(ex)))
            ok(all(0<=a-b<=n-exterior_n for a,b in zip(item['totals'][0],ex)))
            ok(counts(item['at_join'],17,n) and sum(item['at_join'])==n-exterior_n)
            ok(all(a<=b for a,b in zip(item['at_join'],p)))
        if not d['half']:
            ok(not any(item['totals'][k][3] for k in ([0,1,3] if clip else [2,3])))
            if not clip and detail_traits(d)[0]:
                ok(not any(q[3] for q in item['totals']))
    if not clip:
        item=piece['readings'][0]
        previous=0
        totals,ext=[0]*7,[0]*7
        for r in piece['profile']:
            distance=r[0]
            ok(type(distance) is int and previous<distance<=(h+1)//2)
            previous=distance
            row(r[1:],w*(1 if distance*2>h else 2))
            ok(any(r[1:]) and distance<=s+(d['ticks']-2)//2)
            for j,v in enumerate(r[1:]):
                totals[j]+=v
                if distance>s:
                    ext[j]+=v
        ok(totals==item['totals'][0] and ext==item['exterior'])
    e=piece['example']
    ok((e is None)==(piece['readings'][0]['totals'][0][1]==0))
    if e is not None:
        ok(0<=e['x']<w and 0<=e['y']<h and 0<=e['first_pulse_change']<d['ticks'])
        ok(e['selected'] in DETAIL_NAMES and len(e['views'])==2)
        for v in e['views']:
            ok(counts(v['weights'],6,d['ticks']*6) and 0<=v['probes']<2**24 and 0<=v['last']<16)
            status=int((v['probes']>>1)&1) if s<=e['y']<h-s else None
            ok(v['S_then_N']==status)


class DetailProgress:
    """Derived view. Only the committed parts are authoritative for restart."""
    def __init__(self,settings):
        self.settings=settings
        self.clip=settings['source']=='clip'
        self.ticks=0
        self.count=0
        self.probed=0
        self.kinds={}
        self.events={}
        self.since_last={}
        self.last=None

    def add(self,pieces):
        self.since_last={}
        for p in pieces:
            d=p['film']
            k=d['kind']
            self.count+=1
            self.ticks+=d['ticks']
            self.probed+=p['probed']
            self.last=p
            if k not in self.kinds:
                self.kinds[k]=dict(panels=0,counts=[0]*7,pattern_6=0,pattern_9=0)
            entry=self.kinds[k]
            entry['panels']+=1
            wired=p['readings'][0]
            q=wired['totals'][0] if self.clip else wired['exterior']
            entry['counts']=[a+b for a,b in zip(entry['counts'],q)]
            entry['pattern_6']+=wired['patterns'][6]
            entry['pattern_9']+=wired['patterns'][9]
            def keep(label,when,dist=None):
                if not when:
                    return
                if label not in self.events or (dist is not None and dist>self.events[label]['d']):
                    self.events[label]=dict(id=p['id'],film=d,counts=detail_counts(q),d=dist,
                                            example=p['example'])
                    self.since_last[label]=p['id']
            keep('same_last_pulses_yet_later_use',q[6]>q[2])
            keep('strength_without_future_use_in_some_copies',q[3]>q[4])
            keep('future_difference_missing_from_all_immediate_tests',q[4]>q[5])
            if not self.clip:
                keep('ordered_remote',k in ('continuous','seam','pan','phase','fine') and q[6]>0)
                keep('matched_joint_collection',detail_traits(d)[0] and q[6]>0)
                for index in (1,4,6):
                    distance=max([row[0] for row in p['profile'] if row[1+index]]+[0])
                    keep('farthest_'+DETAIL_NAMES[index],distance>d['s'],distance)

    def report(self,status,calibration,pace,total):
        n=self.settings['width']*self.settings['height']
        fields=8 if self.clip else 12
        over=dict(completed=self.count,total=total,Adas_in_one_field=n,
                  fields_per_panel=fields,viewing_updates=n*fields*self.ticks,
                  individual_named_tests=self.probed)
        r=self.last
        latest=None
        if r:
            brief={}
            for name,item in zip(detail_legend(self.clip)['wires'],r['readings']):
                brief[name]={k:detail_counts(a) for k,a in
                             zip(detail_keys(self.clip),item['totals'])}
                if not self.clip:
                    brief[name]['far_with_direct_history_fixed']=detail_counts(item['exterior'])
                    brief[name]['pattern_6_and_9_at_join']=[item['at_join'][j] for j in (6,9)]
            latest=dict(id=r['id'],film=r['film'],contrasts=brief,one_example=r['example'],
                        raw=r)
        return dict(status=status,progress=over,settings=self.settings,pace=pace,
                    verified_before_survey=calibration,latest=latest,
                    examples_to_replay=self.events,latest_example_ids=self.since_last,
                    totals_scope=('Connected copies, recorded vs reversed interior only.' if self.clip else
                    'Connected copies, reversing the other strip only at d>s. Pattern bins cover '
                    'all eligible centres across the four sign combinations.'),
                    totals_by_movie=self.kinds,guide=detail_legend(self.clip))
