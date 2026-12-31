"""Post-film accounting. No values from these routines return to an Ada."""
import base64
import zlib
from movies import *  # standalone


DETAIL_NAMES=('light','firing','last','strength','usable','next','S_then_N')
DETAIL_MATCHED=('arrival','exposed','firing','last','strength','usable','next','S_then_N','same_last_changed')
DETAIL_WIRES=('connected','separated','isolated')


def detail_keys(clip):
    return (['reverse','reorder','still','reverse_vs_reorder','still_vs_reorder','still_vs_reverse'] if clip
            else ['far_strip','own_strip','both_from_equal','both_from_opposite','far_from_minus','own_from_minus'])


def detail_legend(clip):
    return dict(
      order=list(DETAIL_NAMES),
      comparisons=detail_keys(clip),
      films=['recorded','interior reversed','interior shuffled','last frame held'] if clip else
            ['++','+-','-+','--'],
      wires=['connected','isolated'] if clip else list(DETAIL_WIRES),
      totals="Six rows of counts per wiring. Entries in a row concern the same pair of films.",
      comparisons_read=('From recorded to each playback, then reversed vs shuffled, still vs shuffled and still vs reversed.' if clip else
        'Compare ++ with the far sign reversed, then the near sign, then --. Also compare +- and -+. '
        'Then reverse the far or near sign from --. Far means across the join from this centre.'),
      same_last_changed_test='Same final four pulses and different later N at that very centre.',
      panels_to_replay='Selected panel IDs, not selected individual addresses. Each separate example is labelled with the metric used to choose that address.',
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
      rows_by_y='Use detail_rows(piece,height). Shape (wiring,132,height), top to bottom. '
                '0..27 first four contrasts, 28..44 seventeen bins, 45 fault count, '
                '46..59 final two contrasts, 60..65 equal last pulses and changed N. '
                '66..71 delivery, 72..77 differing delivery on intermediate at same site and time. '
                '78..131 six groups with fixed direct categories in the following order.',
      matched_columns=list(DETAIL_MATCHED),
      filtered='For fixed_light count only centres whose direct category history agrees in the given comparison. '
               'Of these those with differing arrivals include all those exposed, and all firing differences '
               'require an exposure. This inclusion need not hold without matching. Compare centres, not events.',
      aligned='Connected and the named control both change at the same centres. Subtract '
              'from either total for the counts unique to that wiring. All six pairs in order.',
      clip_order='Clip indices in each part are relative to the first decoded frame. Only interior frames change order. The still repeats the last frame.',
      examples='Zero-based (x,y), y increases down. Weights in sixths NE NS NW ES EW SW. '
               'Pulse bits 1 2 4 8 = N E S W. A single response is distinct from the whole probe table.',
      limits='A difference need not signify motion, an object or a judgement. Repeated locations '
             'and related controls are not independent trials.')


def detail_distance(h):
    y=np.arange(h)
    return np.where(y<h//2,h//2-y,y-h//2+1)


def detail_counts(v):
    return {key:int(x) for key,x in zip(DETAIL_NAMES,v)}


def detail_example(run,d,rows,negative=False):
    # Select by a fixed priority. The content is an example, not a new prediction.
    # Only a row is copied back to find the column. No image is saved.
    h,w,s=run.h,run.w,d['s']
    dist=detail_distance(h)
    choice=None
    for outside in ([False] if run.clip else [True,False]):
        for i in (6,5,4,3,1):
            allowed=rows[0,i+(46 if negative else 0)]>0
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
    flags=run.extra if negative else run.flags
    history=run.alt if negative else run.hist
    x=int(np.flatnonzero((read(flags[0,y])>>i)&1)[0])
    target=1 if run.clip or y<h//2 else 2
    k=int(read(history[0,y:y+1,x:x+1])[0,0])
    q=read(run.weights[:4,:,y,x])
    p=read(run.old[:4,y,x])
    u=read(run.probes[:4,y,x])
    views=[dict(film=j,last=int(p[j]),weights=q[j].tolist(),probes=int(u[j]),
                S_then_N=int((u[j]>>1)&1) if s<=y<h-s else None) for j in ((3,3-target) if negative else (0,target))]
    return dict(x=x,y=y,selected=DETAIL_NAMES[i],distance=None if run.clip else int(dist[y]),
                own_contacts_match=not bool(k&16),first_pulse_change=(k>>8)-1,views=views)


def detail_rows(piece,h):
    raw=base64.b64decode(piece['rows_by_y'],validate=True)
    size=len(piece['readings'])*132*h*4
    buf=zlib.decompressobj()
    data=buf.decompress(raw,size+1)
    detail_require(len(data)==size and buf.eof and not buf.unused_data,'Damaged row profile')
    return np.frombuffer(data,dtype='u1').reshape(4,-1).T.copy().view('<u4').reshape(-1,132,h)


def detail_unpack(piece,h):
    return detail_rows(piece,h)[:,28:45]


def detail_piece(run,pid,d):
    rows=run.run(d)
    h,w=run.h,run.w
    counts=rows.sum(axis=2,dtype=np.int64)
    pack=zlib.compress(rows.astype('<u4').view('u1').reshape(-1,4).T.tobytes(),3)
    pairs=run.backend.host(run.pair_rows).sum(axis=2,dtype=np.int64)
    aligned=[dict(both=np.r_[r[:28],r[46:60]].reshape(6,7).tolist(),
                  both_same_last_changed=r[60:66].tolist(),
                  both_arrival=r[66:72].tolist(),both_exposed=r[72:78].tolist(),
                  both_fixed_light=r[78:].reshape(6,9).tolist()) for r in pairs]
    result=dict(id=pid,film=d,rows_by_y=base64.b64encode(pack).decode('ascii'),aligned=aligned,
                readings=[dict(totals=np.r_[r[:28],r[46:60]].reshape(6,7).tolist(),
                               same_last_changed_test=r[60:66].tolist(),patterns=r[28:45].tolist(),
                               arrival=r[66:72].tolist(),exposed=r[72:78].tolist(),
                               fixed_light=r[78:].reshape(6,9).tolist())
                          for r in counts],
                example=detail_example(run,d,rows))
    if not run.clip:
        result['minus_example']=detail_example(run,d,rows,True)
        dist=detail_distance(h)
        exterior=dist>d['s']
        for item,row in zip(result['readings'],rows):
            for key,z in [('exterior',0),('minus_exterior',46)]:
                item[key]=row[z:z+7,:][:,exterior].sum(axis=1,dtype=np.int64).tolist()
            item['same_last_outside']=row[[60,64]][:,exterior].sum(axis=1,dtype=np.int64).tolist()
            item['at_join']=row[28:45,:][:,~exterior].sum(axis=1,dtype=np.int64).tolist()
            item['received_outside']=row[[66,72,70,76]][:,exterior].sum(1,dtype=np.int64).reshape(2,2).tolist()
        for key,z in [('profile',0),('minus_profile',46)]:
            bins=np.zeros((int(dist.max())+1,7),np.int64)
            np.add.at(bins,dist,rows[0,z:z+7].T)
            result[key]=[[int(k),*bins[k].tolist()] for k in np.flatnonzero(bins.any(1))]
    else:
        result['shuffle_indices']=detail_plan(d)[:,2,0,3].tolist()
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
    def same(q,num):
        ok(type(num) is int and max(0,q[6]-q[2])<=num<=min(q[6],q[1]-q[2]))
    ok(type(i) is int and 0<=i<len(cases))
    d=cases[i]
    clip=d['kind']=='clip'
    s=d['s']
    g=2 if clip else 3
    n=h*w
    outside=max(0,h-2*s)*w
    fields={'shuffle_indices'} if clip else {'profile','minus_profile','minus_example'}
    ok(set(piece)==({'id','film','readings','probed','example','rows_by_y','aligned'}|fields))
    ok(piece['film']==d and len(piece['readings'])==g)
    ok(type(piece['probed']) is int and piece['probed']==g*4*outside)
    if clip:
        ok(piece['shuffle_indices']==detail_plan(d)[:,2,0,3].tolist())
    full=detail_rows(piece,h)
    ok(np.all(full<=w) and not full[:,45].any() and len(piece['aligned'])==g-1)
    packed=full[:,28:45]
    ok(np.all(packed.sum(axis=1)==w))
    dist=detail_distance(h)
    for j,item in enumerate(piece['readings']):
        ok(len(item['totals'])==6 and len(item['same_last_changed_test'])==6)
        all_counts=full[j].sum(axis=1,dtype=np.int64)
        ok(np.r_[all_counts[:28],all_counts[46:60]].reshape(6,7).tolist()==item['totals'])
        ok(all_counts[60:66].tolist()==item['same_last_changed_test'])
        ok(all_counts[66:72].tolist()==item['arrival'])
        ok(all_counts[72:78].tolist()==item['exposed'])
        ok(all_counts[78:].reshape(6,9).tolist()==item['fixed_light'])
        grids=full[j].astype(np.int64)
        light=grids[[0,7,14,21,46,53]]
        ok(np.array_equal(light,full[0,[0,7,14,21,46,53]]))
        fixed=grids[78:].reshape(6,9,h)
        ok(np.all(grids[72:78]<=grids[66:72]))
        if j==g-1: ok(not grids[66:78].any())
        if not d['half']: ok(not grids[72:78].any())
        unrestricted=np.concatenate((grids[66:72,None,:],grids[72:78,None,:],
            np.concatenate((grids[:28],grids[46:60])).reshape(6,7,h)[:,1:],
            grids[60:66,None,:]),axis=1)
        ok(np.all(fixed<=unrestricted) and np.all(unrestricted-fixed<=light[:,None,:]))
        ok(np.all(fixed<=w-light[:,None,:]))
        ok(np.all(fixed[:,0]>=fixed[:,1]) and np.all(fixed[:,1]>=fixed[:,2]))
        ok(np.all(fixed[:,3]<=fixed[:,2]) and np.all(fixed[:,4]<=fixed[:,2]))
        ok(np.all(fixed[:,4:7]>=fixed[:,5:8]))
        ok(np.all(fixed[:,8]<=fixed[:,7]) and np.all(fixed[:,8]+fixed[:,3]<=fixed[:,2]))
        ok(np.all(fixed[:,8]+fixed[:,3]>=fixed[:,7]))
        if j:
            for tag,source in [('both','totals'),('both_same_last_changed','same_last_changed_test'),
                               ('both_arrival','arrival'),('both_exposed','exposed'),
                               ('both_fixed_light','fixed_light')]:
                z=np.asarray(piece['aligned'][j-1][tag])
                a=np.asarray(piece['readings'][0][source])
                b=np.asarray(item[source])
                ok(z.shape==a.shape and z.dtype.kind in 'iu')
                ok(np.all((z>=0)&(z<=a)&(z<=b)&(a+b-z<=n)))
        for q,count in zip(item['totals'],item['same_last_changed_test']):
            row(q,n)
            same(q,count)
        p=item['patterns']
        ok(counts(p,17,n) and sum(p)==n and p[16]==n-outside)
        ok(packed[j].sum(axis=1).tolist()==p)
        expected=[0]*6
        for side,part in enumerate((slice(None,h//2),slice(h//2,None))):
            rem=1 if not side or clip else 2
            local=packed[j,:,part].sum(1).tolist()
            order=((0,rem),(0,3-rem),(0,3),(1,2),(3,3-rem),(3,rem))
            for slot,(a,b) in enumerate(order):
                expected[slot]+=sum(local[k] for k in range(16) if ((k>>a)^(k>>b))&1)
        ok(expected==[q[6] for q in item['totals']])
        if not clip:
            region=dist>s
            joint=grids[[66,72,70,76]][:,region].sum(1).reshape(2,2)
            ok(joint.tolist()==item['received_outside'])
            if j: ok(not joint.any())
            for slot,ex_key in [(0,'exterior'),(4,'minus_exterior')]:
                ex=item[ex_key]
                row(ex,outside)
                same(ex,item['same_last_outside'][slot//4])
                ok(not ex[0] and (j==0 or not any(ex)))
                ok(all(0<=a-b<=n-outside for a,b in zip(item['totals'][slot],ex)))
            ok(packed[j][:,dist<=s].sum(1).tolist()==item['at_join'])
        if not d['half']:
            ok(not any(item['totals'][k][3] for k in ([0,1,3] if clip else [2,3])))
            if not clip and detail_traits(d)[0]:
                ok(not any(q[3] for q in item['totals']))
    if not clip:
        item=piece['readings'][0]
        for key,z in [('',0),('minus_',4)]:
            previous=0
            totals,ext=[0]*7,[0]*7
            for r in piece[key+'profile']:
                distance=r[0]
                ok(type(distance) is int and previous<distance<=(h+1)//2)
                previous=distance
                row(r[1:],w*(1 if distance*2>h else 2))
                ok(any(r[1:]) and distance<=s+(d['ticks']-2)//2)
                for j,v in enumerate(r[1:]):
                    totals[j]+=v
                    if distance>s:
                        ext[j]+=v
            ok(totals==item['totals'][z] and ext==item[key+'exterior'])
    for label,z in ([('example',0)] if clip else [('example',0),('minus_example',4)]):
        e=piece[label]
        ok((e is None)==(piece['readings'][0]['totals'][z][1]==0))
        if e is not None:
            ok(0<=e['x']<w and 0<=e['y']<h and 0<=e['first_pulse_change']<d['ticks'])
            ok(e['selected'] in DETAIL_NAMES and len(e['views'])==2)
            for v in e['views']:
                ok(counts(v['weights'],6,d['ticks']*6) and 0<=v['probes']<2**24 and 0<=v['last']<16)
                status=int((v['probes']>>1)&1) if s<=e['y']<h-s else None
                ok(v['S_then_N']==status)
            if e['selected']=='S_then_N':
                ok(e['views'][0]['S_then_N']!=e['views'][1]['S_then_N'])


def detail_partition(air,met,fired):
    detail_require(0<=fired<=met<=air,'Invalid division of matched recipients')
    return dict(different_deliveries=air,only_forced=air-met,
                intermediate_same_firing=met-fired,changed_firing=fired)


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
                self.kinds[k]=dict(panels=0,counts=[0]*7,minus_counts=[0]*7,
                                   same_last=0,minus_same_last=0,pattern_6=0,pattern_9=0,
                                   matched_arrivals={},minus_matched_arrivals={},
                                   all_pattern_panels=0,all_pattern_6=0,all_pattern_9=0)
            entry=self.kinds[k]
            wired=p['readings'][0]
            entry['all_pattern_panels']+=1
            for j in (6,9):
                entry['all_pattern_'+str(j)]+=wired['patterns'][j]
            # Repeated fixed clip contrasts check the same replay with different
            # shuffles. Count a fixed comparison once per optical setting.
            if self.clip and d['seed']!=0:
                continue
            entry['panels']+=1
            entry['pattern_6']+=wired['patterns'][6]
            entry['pattern_9']+=wired['patterns'][9]
            for key in ([''] if self.clip else ['','minus_']):
                q=wired['totals'][0] if self.clip else wired[key+'exterior']
                count=(wired['same_last_changed_test'][0] if self.clip else
                       wired['same_last_outside'][int(bool(key))])
                entry[key+'counts']=[a+b for a,b in zip(entry[key+'counts'],q)]
                entry[key+'same_last']+=count
                if self.clip:
                    seen=detail_partition(*wired['fixed_light'][0][:3])
                else:
                    seen=detail_partition(*wired['received_outside'][int(bool(key))],q[1])
                rec=entry[key+'matched_arrivals']
                for label,num in seen.items():
                    rec[label]=rec.get(label,0)+num
                def keep(label,when,dist=None):
                    label=key+label
                    if not when:
                        return
                    if label not in self.events or (dist is not None and dist>self.events[label]['d']):
                        self.events[label]=dict(id=p['id'],film=d,counts=detail_counts(q),
                                                same_last_changed_test=count,d=dist)
                        self.since_last[label]=p['id']
                keep('received_with_no_intermediate',seen['only_forced']>0)
                keep('intermediate_and_same_firing',seen['intermediate_same_firing']>0)
                keep('same_last_pulses_yet_later_use',count>0)
                keep('strength_without_future_use_in_some_copies',q[3]>q[4])
                keep('future_difference_missing_from_all_immediate_tests',q[4]>q[5])
                if not self.clip:
                    keep('ordered_remote',k in ('continuous','seam','pan','phase','fine') and q[6]>0)
                    keep('matched_joint_collection',detail_traits(d)[0] and q[6]>0)
                    for index in (1,4,6):
                        distance=max([row[0] for row in p[key+'profile'] if row[1+index]]+[0])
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
                brief[name]['equal_last_changed_N']=dict(zip(detail_keys(self.clip),
                                                            item['same_last_changed_test']))
                brief[name]['same_direct_categories']={
                    key:dict(eligible=n-item['totals'][j][0],
                             **dict(zip(DETAIL_MATCHED,values)),
                             partition=detail_partition(*values[:3]))
                    for j,(key,values) in enumerate(zip(detail_keys(self.clip),item['fixed_light']))}
                if not self.clip:
                    brief[name]['remote_arrivals_plus_minus']=[
                        detail_partition(*pair,item[key][1]) for pair,key in
                        zip(item['received_outside'],['exterior','minus_exterior'])]
                    brief[name]['far_from_minus_direct_fixed']=detail_counts(item['minus_exterior'])
                    brief[name]['same_last_outside_plus_minus']=item['same_last_outside']
                    brief[name]['far_with_direct_history_fixed']=detail_counts(item['exterior'])
                    brief[name]['pattern_6_and_9_at_join']=[item['at_join'][j] for j in (6,9)]
            latest=dict(id=r['id'],film=r['film'],contrasts=brief,one_example=r['example'],
                        raw=r)
        return dict(status=status,progress=over,settings=self.settings,pace=pace,
                    verified_before_survey=calibration,latest=latest,
                    panels_to_replay=self.events,latest_example_ids=self.since_last,
                    totals_scope=('Connected, recorded vs reversed interior once per s and half. matched_arrivals also requires equal direct categories. Minus counts unused. pattern_6 and pattern_9 count seed zero. all_pattern_* counts every saved shuffle, including seed zero.' if self.clip else
                    'Connected, far reversal at d>s. Counts start at ++, minus_counts at --. Pattern bins cover '
                    'all eligible centres across the four sign combinations. Each partition of differing arrivals counts centres once, even with several arrival times.'),
                    totals_by_movie=self.kinds,guide=detail_legend(self.clip))
