"""CPU checks and importable study operations for Ada-Colab. Import does not run a GPU study."""
import os, sys, time, pathlib, io, itertools as it, math, random, json, hashlib
import datetime as dt, gzip, traceback, concurrent.futures as futures, threading
from collections import Counter, defaultdict
from dataclasses import dataclass
import numpy as np
import torch

def insist(ok, message):
    if not ok:
        raise RuntimeError(message)

def serialize(obj):
    return json.dumps(obj, ensure_ascii=True, sort_keys=True, separators=(",",":"), allow_nan=False).encode("ascii")

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def utc_now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")

def packed_digest(v, m):
    return digest(v.to_bytes(max(1, ((1 << m)+7)//8), "little"))

def truth(bits, subset):
    return [j for j, b in enumerate(bits) if (b >> subset) & 1]

def calibration(k, refused):
    # The instrument itself supplies only one 0 or 1 after a forced attempt.
    log = []
    for p in it.combinations(range(k), 2):
        value = int(refused(p))
        insist(value in (0,1), "Unrecognised reference value")
        log.append((p[0], p[1], value))
    return tuple(log)

def reference_attempt(gates, on):
    return int(any(all(a in on for a in gate) for gate in gates))

def observed_pairs(log):
    return tuple((i,j) for i,j,r in log if r == 1)

def truth_masks(k, events, contact_log):
    return predicted_bits(k, events, observed_pairs(contact_log))


def _pred_occurrence(j, width):
    """Bit s is set exactly when subset s keeps occurrence j."""
    run = 1 << j
    bits = ((1 << run) - 1) << run
    period = 2 * run
    while period < width:
        bits |= bits << period
        period *= 2
    return bits


def _pred_add(rows, a, b, active):
    """Require (a OR b) on these subsets. A repeated literal is a unit."""
    if not active or a == -b:
        return
    if abs(a) > abs(b):
        a, b = b, a
    row = rows[abs(a)]  # The first variable to be eliminated owns the clause.
    key = (a, b)
    if key in row:
        row[key] |= active  # Any derivation suffices, including a duplicate reading.
    else:
        row[key] = active


def _pred_eliminate(rows, variables, conflicts, trail=None):
    """Forget variables in ascending order and return all conflicting subsets."""
    for x in variables:
        positive, negative = [], []
        for (literal, other), active in rows[x].items():
            # Zero denotes the absent alternative of a unit requirement.
            tail = 0 if literal == other else other
            (positive if literal > 0 else negative).append((tail, active))
        if trail is not None:
            trail.append((x,positive,negative))
        rows[x] = {}
        # (x OR a) and (-x OR b) require (a OR b) wherever both apply.
        # Conversely, unless some such pair fails, x can meet all requirements.
        for a, left in positive:
            for b, right in negative:
                together = left & right
                if a == b == 0:
                    conflicts |= together
                else:
                    _pred_add(rows, a or b, b or a, together)
    return conflicts


def predicted_bits(k, events, pair_observations, keep_proposals=False):
    """Return possible final 0 and possible final 1, one bit per active subset."""
    trail=[] if keep_proposals else None
    width = 1 << len(events)
    full = (1 << width) - 1
    rows = [{} for _ in range(3 * k + 1)]
    first_control = 2 * k + 1
    controls = range(first_control, 3 * k + 1)

    # Signed literals 1..2k denote stable A values, the next k the controls.
    # A=1 implies hidden. A hidden position can still carry a zero.
    for address in range(2 * k):
        control = first_control + address // 2
        hidden = control if address % 2 else -control
        _pred_add(rows, -(address + 1), hidden, full)

    for j, (a, b, value) in enumerate(events):
        sign = 1 if value else -1
        _pred_add(rows, sign * (a + 1), sign * (b + 1), _pred_occurrence(j, width))

    # Project out A once. The ordinary pass permits a final zero without vetoes.
    bad = _pred_eliminate(rows, range(1, first_control), 0, trail)
    ordinary = [row.copy() for row in rows]
    zero = full ^ _pred_eliminate(ordinary, controls, bad)

    # A final one needs a block. Only observed pair refusals enter this branch.
    for i, j in pair_observations:
        _pred_add(rows, -(first_control + i), -(first_control + j), full)
    one = full ^ _pred_eliminate(rows, controls, bad, trail)
    if not keep_proposals:
        return zero, one
    proposals=tuple(_propose(trail,one,k,events,pair_observations,pref) for pref in (0,1))
    return (zero,one),proposals

def _propose(trail,live,k,events,pairs,prefer_on):
    # Use what the procedure kept when forgetting each variable. Here a
    # single Python integer executes the same step on many separate copies.
    vals=[0]*(3*k+1)
    for x,pos,neg in reversed(trail):
        def required(alts):
            wanted=0
            for other,mask in alts:
                literal=vals[abs(other)]
                if other<0:
                    literal=~literal
                wanted |= mask & ~literal
            return wanted & live
        turn_on,turn_off=required(pos),required(neg)
        insist(not (turn_on&turn_off),"The proposed setting is internally contradictory")
        vals[x]=(live & ~turn_off) if prefer_on and x>2*k else turn_on
    setting=tuple(vals[2*k+1:])
    for addr in range(2*k):
        selected=setting[addr//2]
        if addr%2==0:
            selected=~selected
        insist(not (vals[addr+1]&~selected),"A passed side contradicts the initial zero")
    for j,(a,b,v) in enumerate(events):
        left,right=vals[a+1],vals[b+1]
        satisfied=(left|right) if v else ~(left&right)
        insist(not (live&_pred_occurrence(j,1<<len(events))&~satisfied),"A proposed value lost a reading")
    for i,j in pairs:
        insist(not (setting[i]&setting[j]),"A proposed setting violates a calibration pair")
    return setting

def try_one(on,attempt):
    # The program receives only the refusal bit. Each call starts from reset.
    current=list(on)
    history=[]
    def touch(row):
        value=int(attempt(row))
        history.append((list(row),value))
        return value
    refused=touch(current)
    if refused:
        for i in on:
            reduced=[x for x in current if x!=i]
            if touch(reduced):
                current=reduced
    return dict(refused=refused,found=current if refused else None,contacts=history)


# The generated apparatus and the delays are the investigator's choices.
# Only the reference replies and the named readings reach the predictor.
FAMILIES = ("unplanted", "pair_chain", "triple_chain", "positive",
            "switches", "mixed", "repeat", "reversal")
SIZES = ((10,14), (12,16), (13,17), (14,16), (14,19), (15,18), (16,18), (16,20))
# Each round crosses eight families with ten sizes, including the heavy tail.
def study_shape(number):
    row=number%80
    if row>=64:
        return (17+(row-64)//8,20)
    return SIZES[(row//8 + 3*(row%8)) % len(SIZES)]

def make_panel(number, seed, shape=None, family=None, cycle=80):
    insist(cycle==80 or (cycle==64 and shape is not None), "Use 64 only to replay the fixed-size pilot")
    k,m = shape or study_shape(number)
    insist(6 <= k <= 18 and k+2 <= m <= 20, "Invalid panel dimensions")
    family = family or FAMILIES[number%len(FAMILIES)]
    insist(family in FAMILIES, "Invalid family")
    rng = random.Random(int(seed)*1_000_000_007 + int(number))
    order = list(range(k))
    rng.shuffle(order)
    gates = set()
    events = []
    core_kind = "none"
    protected = set()
    def high(i):
        return 2*i+1
    def veto(i,j):
        gates.add(tuple(sorted((i,j))))
    # A high address can read zero even with its control on.
    if family in ("pair_chain", "triple_chain"):
        h = 2 if family == "pair_chain" else 3
        maximum = min((k-h-2)//2, (m-2*h-1)//2)
        depth = maximum if (number//cycle)%2==0 else rng.randint(0,maximum)
        targets = order[:h]
        u,v = order[h:h+2]
        extra = order[h+2:h+2+2*depth]
        protected = set(order[:h+2+2*depth])
        if h==2:
            veto(*targets)
        # Extend just one positive demand by alternating reports.
        path = [targets[0], *extra, u]
        events.extend((high(i),high(j),1-(n%2)) for n,(i,j) in enumerate(zip(path,path[1:])))
        events.extend((high(i),high(j),1) for i in targets for j in (u,v)
                      if (i,j)!=(targets[0],u))
        events.append((high(u),high(v),0))
        core_kind = family
    elif family == "switches":
        # No switch is forced by the four positive readings alone.
        p,q,r,s = order[:4]
        protected = {p,q,r,s}
        veto(p,q)
        veto(r,s)
        events.extend((high(i), high(j),1) for i in (p,q) for j in (r,s))
        core_kind = "switches"
    elif family in ("reversal","repeat"):
        # At the core the hidden triple matters. A further contradictory
        # or duplicate reading tests what removing an arrival changes.
        protected = set(order[:3])
        events.extend((high(i),high(i),1) for i in order[:3])
        core_kind = family
    elif family == "mixed":
        # Both 1s with a shared alternative can be screened by a later zero.
        p,q,r = order[:3]
        protected = {p,q,r}
        veto(p,q)
        events.extend([(high(p),high(r),1),(high(q),high(r),1),(high(r),high(r),0)])
        core_kind = "mixed"
    # A truly new group of three. No contained pair can already refuse.
    if family in ("triple_chain", "repeat", "reversal"):
        triple=tuple(sorted(order[:3]))
    else:
        eligible=[t for t in it.combinations(range(k),3)
                  if not any(set(edge).issubset(t) for edge in gates)]
        triple=rng.choice(eligible)
    core_length=len(events)
    if family=="reversal":
        events.append((high(order[0]), high(order[0]), 0))
    if family=="repeat":
        events.append(events[0])
    # Vary pair connectivity. Keep target groups genuine and keep every
    # auxiliary control free of other core vetoes.
    topology=("matching","path","hub","web")[(number//cycle + number//8)%4]
    wiring=list(range(k))
    rng.shuffle(wiring)
    if topology=="matching":
        candidates=list(zip(wiring[::2],wiring[1::2]))
    elif topology=="path":
        candidates=list(zip(wiring,wiring[1:]))
    elif topology=="hub":
        candidates=[(wiring[0],v) for v in wiring[1:]]
    else:
        candidates=rng.sample(list(it.combinations(range(k),2)), min(2*k,k*(k-1)//2))
    for i,j in candidates:
        if (i in protected and j in protected) or (i in triple and j in triple):
            continue
        veto(i,j)
    # All controls occur in at least one candidate address.
    unmentioned = [i for i in range(k)
                   if not any(i in (a//2,b//2) for a,b,v in events)]
    rng.shuffle(unmentioned)
    while len(events)<m:
        if unmentioned:
            i=unmentioned.pop()
            j=unmentioned.pop() if unmentioned else rng.choice([x for x in range(k) if x!=i])
            a,b=2*i+rng.randrange(2),2*j+rng.randrange(2)
        else:
            a,b=rng.sample(range(2*k),2)
        value=1 if family=="positive" else rng.randrange(2)
        events.append((a,b,value))
    insist(len(events)==m and not unmentioned, "Coverage of control addresses")
    # Hide the order of all planted tests. Keep their indices for the examiner.
    perm=list(range(m))
    rng.shuffle(perm)
    core=sum(1<<j for j,i in enumerate(perm) if i<core_length)
    extra_id=perm.index(core_length) if family in ("repeat","reversal") else None
    events=tuple((min(events[i][:2]),max(events[i][:2]),events[i][2]) for i in perm)
    return dict(number=number, k=k, m=m, family=family, topology=topology, events=events,
                gates=tuple(sorted(gates)), hidden=triple, core=core,
                core_kind=core_kind, extra_id=extra_id)

def prepare_panel(panel):
    k,events=panel['k'],panel['events']
    hardware=panel["gates"]
    contact_log=calibration(k,lambda on: reference_attempt(hardware,on))
    alt_log=calibration(k,lambda on: reference_attempt(hardware+(panel['hidden'],),on))
    insist(alt_log==contact_log,"A supposedly hidden dependency leaked at calibration")
    prediction,plans=predicted_bits(k,events,observed_pairs(contact_log),True)
    actions=[digest(b"".join(c.to_bytes(max(1,((1<<len(events))+7)//8),"little") for c in plan))
             for plan in plans]
    answers=[packed_digest(v,len(events)) for v in prediction]
    loghash=digest(serialize(contact_log))
    # Freeze both settings before a physical reply to either one.
    first=digest(serialize([k,events,loghash,answers,actions]))
    # Only the examiner ever sees the wiring and the hidden triple.
    return (panel,prediction,loghash,answers,plans,actions,first)


def physical_bits(k, events, gates):
    """Enumerate the ten physical positions, independent of the reduced rules."""
    if k != 2:
        raise ValueError("The physical check requires exactly two controls")
    events = tuple(events)
    if len(events) > 20:
        raise ValueError("The physical check takes at most 20 events")
    if any(a not in range(4) or b not in range(4) or v not in (0, 1)
           for a, b, v in events):
        raise ValueError("Expected two nonterminal even addresses and a bit")
    gates = tuple(tuple(group) for group in gates)
    supported = (set(), set())
    for switches in it.product((0, 1), repeat=2):
        refusal = any(all(switches[i] for i in group) for group in gates)
        for block in (False, True):
            if block and refusal:
                continue
            # One hidden bit per position. The direct A at odds and B at
            # evens are fixed to zero. Index zero is unused on both sides.
            for hidden in it.product((0, 1), repeat=10):
                A = [0] + [bit if pos % 2 == 0 else 0
                           for pos, bit in enumerate(hidden, 1)]
                B = [0] + [bit if pos % 2 else 0
                           for pos, bit in enumerate(hidden, 1)]
                for left in range(1, 10):
                    even = left if left % 2 == 0 else left + 1
                    odd = 2 * left + 1 - even
                    if even == 10:
                        pass_even = not block
                    else:
                        control = (even - 2) // 4
                        pass_even = even != 4 * control + 2 + 2 * switches[control]
                    even_side = A[even] if pass_even else 0
                    odd_side = 0 if pass_even else B[odd]
                    if (even_side, odd_side) != (0, 0):
                        break
                else:
                    # Each event may independently use either source, but
                    # all events read the same complete physical assignment.
                    mask = sum(1 << j for j, (a, b, value) in enumerate(events)
                               if A[2*a + 2] == value or A[2*b + 2] == value)
                    supported[A[10]].add(mask)

    def physical_subsets(masks):
        packed = sum(1 << mask for mask in masks)
        # Copy each supported bit into the position with one event removed.
        # For three events, low selects 00001111, then 00110011, then 01010101.
        stride = (1 << len(events)) // 2
        low = (1 << stride) - 1
        while stride:
            packed |= (packed >> stride) & low
            stride //= 2
            low ^= low << stride
        return packed

    return physical_subsets(supported[0]), physical_subsets(supported[1])


# Independent examiner. Neither the contact record nor a predicted answer
# enters these tables. Each switch has four states (side, free bit).
def half_supports(start, n, events):
    s = 1 << n
    controls=np.arange(s,dtype=np.int32)[:,None]
    hidden=np.arange(s,dtype=np.int32)[None,:]
    support=np.zeros((s,s), dtype=np.int32)
    for j,(a,b,value) in enumerate(events):
        for addr in {a,b}:
            i=addr//2-start
            if 0<=i<n:
                selected=((controls >> i)&1) == addr % 2
                actual=selected & (((hidden >> i)&1)!=0)
                support |= (actual==bool(value)).astype(np.int32) << j
    return support

def examiner_tables(panel):
    k=panel["k"]
    events=panel["events"]
    d=k//2
    left=half_supports(0,d,events)
    right=half_supports(d,k-d,events)
    controls = np.arange(1<<k, dtype=np.int32)
    # 0 = pair prevents. 1 = allowed by pairs, prevented by extra triple.
    # 2 = both devices allow a block. All classes can pass a final zero.
    code=np.full(1<<k,2,dtype=np.int32)
    def active(group):
        mask=sum(1<<j for j in group)
        return controls & mask == mask
    if panel["hidden"] is not None:
        code[active(panel["hidden"])]=1
    for pair in panel["gates"]:
        code[active(pair)]=0
    cat=code.reshape(1<<(k-d),1<<d).T.copy()
    return left,right,cat

def cpu_hist(panel):
    # A separate NumPy replay for small panels only.
    k,m=panel['k'],panel['m']
    insist(k<=11,"Large runs require the GPU examiner")
    left,right,cat=examiner_tables(panel)
    H=np.zeros((3,1<<m),np.int64)
    for i in range(len(left)):
        ids=(left[i,:,None,None] | right[None,:,:])+(cat[i,None,:,None]<<m)
        H+=np.bincount(ids.ravel(),minlength=3<<m).reshape(3,-1)
    return H

def to_tensor_tables(panel,device):
    return tuple(torch.as_tensor(x,device=device,dtype=torch.int32)
                 for x in examiner_tables(panel))

def tile_shape(k,logtile):
    short=k//2
    extra=min(k,max(0,logtile-k))
    u=min(short,extra//2)
    return 1<<u,1<<(extra-u)

def fused_histogram(tables,k,m,shape,device,stop_tiles=0,pickup=None,tick=None):
    # Broadcasting enumerates a rectangular tile without a Python loop over states.
    # The classes and supporter bits share one integer index. Replicas use
    # different bins for simultaneous writes and are summed exactly at the end.
    logtile,replicas=shape
    left,right,cat=tables
    nl,nr=left.shape[0],right.shape[0]
    insist(1<=replicas<=nr and replicas*(3<<m)<=2**31 and logtile>=k, "Unsafe tile parameters")
    step_l,step_r=tile_shape(k,logtile)
    insist(nl%step_l==0 and nr%step_r==0,"Incomplete tile")
    bins = 3<<m
    hist=torch.zeros((replicas,bins),dtype=torch.int64,device=device)
    flat=hist.view(-1)
    index_classes=(cat<<m)[:,None,:,None]
    unit=torch.ones((),device=device,dtype=torch.int64)
    if replicas>1:
        stripe=(torch.arange(nr,dtype=torch.int32,device=device)%replicas)*bins
        right=right+stripe[None,:]   # replica base is a multiple of 2**m
    size=step_l*step_r*nl*nr
    ntiles=4**k//size
    after=0
    if pickup is not None:
        after,counts=pickup
        insist(0<after<ntiles and int(counts.sum())==after*size, "Partial coverage")
        hist[0].copy_(torch.as_tensor(counts.reshape(-1),device=device))
    # Limit how far ahead the CPU can queue work on a long device pass.
    stride=max(1,(1<<31)//size)
    done=0
    for a in range(0,nl,step_l):
        A=left[a:a+step_l,:,None,None]
        for b in range(0,nr,step_r):
            if done<after:
                done+=1
                continue
            B=right[None,None,b:b+step_r,:]
            code=A | B
            code.add_(index_classes[a:a+step_l,:,b:b+step_r,:])
            ids=code.view(-1).long()
            flat.scatter_add_(0,ids,unit.expand_as(ids))
            del ids,code
            done+=1
            if tick is not None and done<ntiles and (done%stride==0 or (ntiles<stride and done==ntiles//2)):
                if torch.device(device).type=="cuda":
                    torch.cuda.synchronize(device)
                tick(done,ntiles,lambda:hist.sum(dim=0).reshape(3,-1).cpu().numpy())
            if stop_tiles and done==stop_tiles:
                return hist.sum(dim=0).reshape(3,-1),done*step_l*step_r*nl*nr
    return hist.sum(dim=0).reshape(3,-1),done*step_l*step_r*nl*nr

def measured_hist(panel,device,shape,pickup=None,tick=None):
    k,m=panel['k'],panel['m']
    tables=to_tensor_tables(panel,device)
    hist,seen=fused_histogram(tables,k,m,shape,device,pickup=pickup,tick=tick)
    insist(seen==4**k,"A tile was omitted")
    return hist.cpu().numpy()

def transform(panel,H):
    # Convert exact support masks to counts for every INCLUDED subset.
    k,m=panel["k"],panel["m"]
    insist(H.dtype==np.int64 and H.shape==(3,1<<m),"Histogram format")
    insist(int(H.sum())==4**k and int(H.min())>=0,"Wrong number of states")
    # Independently count control settings. A free bit for each control.
    counts=H.sum(axis=1).tolist()
    permits=setting_totals(k,tuple(panel["gates"]),panel["hidden"])
    insist(counts==[c*(1<<k) for c in permits],"Gate-class mass differs")
    totals=H.copy()
    for j in range(m):
        view=totals.reshape(3,-1,2,1<<j)
        view[:,:,0,:]+=view[:,:,1,:]
    # Convert disjoint classes into feasible 0, pair-only 1 and actual 1.
    totals[1]+=totals[2]
    totals[0]+=totals[1]
    insist(int(totals[0,0])==4**k,"Empty set check")
    insist(np.all(totals[0]>=totals[1]) and np.all(totals[1]>=totals[2]),"Nesting")
    for j,(a,b,v) in enumerate(panel["events"]):
        num=(4 if v else 12) if a==b else ((8 if v else 16) if a//2==b//2 else (7 if v else 15))
        insist(16*int(totals[0,1<<j])==num*(4**k),"Single-report count")
    return totals

def setting_totals(k,pairs,extra):
    # A control-by-control cross-check using 1 bit per setting.
    states=1<<k
    full=(1<<states)-1
    ids=np.arange(states,dtype=np.int32)
    on=[int.from_bytes(np.packbits(((ids>>i)&1).astype(np.uint8),bitorder="little").tobytes(),"little")
        for i in range(k)]
    rejected=0
    for a,b in pairs:
        rejected |= on[a] & on[b]
    hidden=0
    if extra is not None:
        hidden=full
        for i in extra:
            hidden &= on[i]
    excluded=hidden & (full^rejected)
    return rejected.bit_count(),excluded.bit_count(),states-rejected.bit_count()-excluded.bit_count()

def pack_flags(flags):
    return int.from_bytes(np.packbits(flags,bitorder="little").tobytes(),"little")

def answers_from_counts(counts):
    return tuple(pack_flags(row>0) for row in counts)


from functools import lru_cache

@lru_cache(maxsize=8)
def layer_masks(m):
    width=1<<m
    counts=np.zeros(width,dtype=np.uint8)
    for j in range(m):
        counts[1<<j:2<<j]=counts[:1<<j]+1
    return tuple(pack_flags(counts==j) for j in range(m+1))

@lru_cache(maxsize=8)
def deletion_masks(m):
    subset=np.arange(1<<m,dtype=np.int32)
    return tuple(pack_flags((subset & (1<<j))!=0) for j in range(m))

def first_set(bits):
    return (bits & -bits).bit_length()-1

def shortest(bits,m):
    if bits:
        for n,layer in enumerate(layer_masks(m)):
            if bits & layer:
                return first_set(bits & layer)
    return None

def of_size(mask):
    return mask.bit_count() if mask is not None else -1

def flag(bits,index):
    return bool((bits>>index)&1)

def check_core(panel,z,one,other):
    mask=panel["core"]
    kind=panel["core_kind"]
    if kind=="none":
        return
    # Each of the deliberately planted contrasts must survive relabelling.
    insist(flag(z,mask),"Expected feasible base on the positive control")
    hidden=kind in ("triple_chain","repeat","reversal")
    insist(flag(one,mask)==hidden, "Core pair prediction disagrees")
    insist(not flag(other,mask),"The core should exclude the altered endpoint")
    for j in range(panel["m"]):
        if mask&(1<<j):
            smaller=mask^(1<<j)
            insist(flag(one,smaller),"A proper core subset still excludes the endpoint")
            if hidden:
                insist(flag(other,smaller),"Concealed control did not recover")
    if kind in ("repeat","reversal"):
        larger=mask|(1<<panel["extra_id"])
        if kind=="repeat":
            insist(flag(one,larger) and not flag(other,larger),"Duplicate changed meaning")
            matches=0
            for j,event in enumerate(panel['events']):
                if mask&(1<<j) and event==panel['events'][panel['extra_id']]:
                    matches+=1
                    insist(not flag(other,larger^(1<<j)),"Withdrawing one copy erased both")
            insist(matches==1,"The duplicate lost its original")
        else:
            insist(not flag(z,larger),"A contradiction did not remain a contradiction")

def ignore_zero(bits,events):
    # Force the procedure to lose the restriction carried by every zero.
    for j,active in enumerate(deletion_masks(len(events))):
        if events[j][2]==0:
            bits &= ~active
            bits |= bits << (1<<j)
    return bits

def audit_panel(prep,H):
    p,pred,loghash,committed,plans,actions,first=prep
    m,k=p['m'],p['k']
    T=transform(p,H)
    z,o,other=answers_from_counts(T)
    bad=(z^pred[0]) | (o^pred[1])
    if bad:
        t=shortest(bad,m)
        raise RuntimeError(f"In-scope difference on subset {t}, predicted {truth(pred,t)}, observed {truth((z,o),t)}")
    check_core(p,z,o,other)
    # A difference can disappear behind a new contradiction, and reappear
    # when just that reading is suspended. These are directed edges.
    gap=o^other
    changed_by_zero=(ignore_zero(z,p["events"])^z) | (ignore_zero(o,p["events"])^o)
    adjacent=0
    reveal=hide=restore=from_consistent=from_conflict=0
    recovered=None
    from_feasible=None
    for j,active in enumerate(deletion_masks(m)):
        stride=1<<j
        after=(gap<<stride) & active
        adjacent |= after
        newly_exposed=after & ~gap
        reveal+=newly_exposed.bit_count()
        from_consistent+=(newly_exposed & z).bit_count()
        from_conflict+=(newly_exposed & ~z).bit_count()
        if from_feasible is None and (newly_exposed & z):
            from_feasible=[first_set(newly_exposed & z),j]
        hide+=(gap & active & ~after).bit_count()
        restored=(o<<stride)&active
        restore+=(restored&~o).bit_count()
        if newly_exposed and recovered is None:
            recovered=[first_set(newly_exposed),j]
        # For both devices withdrawing data never removes a possible end.
        for vals in (z,o,other):
            insist((vals & active & ~(vals<<stride))==0, "An end vanished on suspension")
    # On a gap the pair-only end is possible, hence stays possible on any
    # subset. If an immediate subset restores the true end, all its subsets do.
    minimal=gap & ~adjacent
    smallest=shortest(minimal,m)
    core_pair=z^o
    probe=shortest(core_pair,m)
    insist(from_consistent+from_conflict==reveal, "Withdrawal classification")
    counts={
        "panels":1, "states":4**k, "subsets":1<<m, "withdrawals":m*(1<<(m-1)),
        "consistent":z.bit_count(), "conflicting":(1<<m)-z.bit_count(),
        "both_ends":o.bit_count(), "only_zero":core_pair.bit_count(),
        "pair_disagreements":bad.bit_count(),
        "lost_some_but_one_still_possible":int(np.count_nonzero((T[1]>T[2]) & (T[2]>0))),
        "hidden_lost_one":gap.bit_count(), "visible_panels":int(bool(gap)),
        "minimal_separators":minimal.bit_count(),
        "withdrawal_reveals":reveal,"withdrawal_conceals":hide,
        "withdrawal_reopens_one":restore,
        "reveals_from_consistent":from_consistent,"reveals_from_conflict":from_conflict,
        "ignoring_zero_changes_answer":changed_by_zero.bit_count(),
        "single_reports_only_changes_answer":(1<<m)-o.bit_count(),
        "calibration_per_device":k*(k-1)//2,
    }
    insist(not gap or minimal, "No smallest separating set")
    if p['family']=="positive":
        insist(not changed_by_zero,"No zero was supplied")
    if p['family']=="reversal":
        insist(reveal>0,"Missing withdrawal control")
    details,route_counts=inspect_proposals(p,plans,o,other)
    counts.update(route_counts)
    # Store compact data so another session can repeat the exact inputs
    # even if a future language runtime shuffles in a different order.
    return dict(id=p["number"], input=p, counts=counts,
                answers_before_check=committed, reference_log=loghash,
                proposals_before_check=actions, joint_commitment=first, route=details,
                after_check=packed_digest(other,m),
                distribution=digest(np.ascontiguousarray(H,dtype="<i8").tobytes()),
                first_pair_loss=probe, least_hidden=smallest, withdrawal=recovered,
                consistent_withdrawal=from_feasible,
                first_missed_zero=shortest(changed_by_zero,m),
                smallest_hidden_size=of_size(smallest))

def describe(result,mask):
    if mask is None:
        return "None in this panel."
    return [f"arrival {j+1}  =  {v} from {2*a+2} or {2*b+2}"
            for j,(a,b,v) in enumerate(result['input']['events']) if mask & (1<<j)]

def inspect_proposals(p,plans,pair_possible,true_possible):
    # The examiner checks both proposals for every subset. This is a logical
    # replay, distinct from the actual new reset calls on the full record below.
    def denied(plan):
        region=pair_possible
        for i in p["hidden"]:
            region &= plan[i]
        insist((pair_possible & ~true_possible)&~region==0,"A claimed route bypassed an impossibility")
        return region
    denied_a,denied_b=map(denied,plans)
    some=(denied_a|denied_b) & true_possible
    both=denied_a&denied_b&true_possible
    distinct=0
    for left,right in zip(*plans):
        distinct|=left^right
    insist(not ((denied_a^denied_b)&~distinct),"Identical settings gave different replies")
    counts=dict(distinct_proposals=distinct.bit_count(),
                two_distinct_fail_end_still_possible=(both&distinct).bit_count(),
                either_proposal_fails_end_still_possible=some.bit_count(),
                both_proposals_fail_end_still_possible=both.bit_count(),
                proposal_replies_differ=(denied_a^denied_b).bit_count(),
                full_with_attempt=0, full_refused_attempts=0, full_group_isolated=0,
                diagnostic_contacts=0)
    full=(1<<p['m'])-1
    transcript=[]
    if flag(pair_possible,full):
        counts["full_with_attempt"]=1
        # A pair of settings is committed before receiving any further reply.
        send=[tuple(i for i,b in enumerate(plan) if flag(b,full)) for plan in plans]
        altered=p["gates"]+(p["hidden"],)
        for setting,expected in zip(send,(denied_a,denied_b)):
            reply=try_one(setting,lambda row: reference_attempt(altered,row))
            insist(reply["refused"]==flag(expected,full),"Reference reply did not match")
            counts["diagnostic_contacts"]+=len(reply["contacts"])
            if reply["refused"]:
                counts["full_refused_attempts"]+=1
                insist(tuple(reply["found"])==p['hidden'],"Minimal grouping differs")
                counts["full_group_isolated"]=1
            # An exact replay of every contact follows from the initial setting,
            # its order, the returned bits and the declared deletion procedure.
            transcript.append(dict(sent=setting,replies=[v for _,v in reply["contacts"]],found=reply["found"]))
    details=dict(full=transcript,distinct_fail=shortest(both&distinct,p["m"]),some_route_fails=shortest(some,p["m"]),both_fail=shortest(both,p["m"]))
    return details,counts


def witness_trace():
    # Two same-valued deliveries d and e are separate arrivals.
    # Preserve predicted pending marks before the independent check.
    events=((1,5,1),(1,7,1),(3,5,1),(3,7,1),(3,7,1))
    order=(31,23,7,15)
    traces={}
    for name,pairs in (("I",((0,1),(2,3))),("II",((0,3),(1,2)))):
        log=calibration(4,lambda on: reference_attempt(pairs,on))
        frozen=truth_masks(4,events,log)
        trace=[]
        for active in order:
            bits=truth(frozen,active)
            trace.append(dict(arrivals="".join(x for j,x in enumerate("abcde") if active&(1<<j)),
                              pending_marks=["00" if x==0 else "10" for x in bits]))
        check=dict(k=4,m=5,gates=pairs,hidden=None,events=events)
        table=transform(check,cpu_hist(check))
        insist(answers_from_counts(table)[:2]==frozen,"Continuing trace mismatch")
        traces[name]=trace
    observed=[[len(t["pending_marks"]) for t in row] for row in traces.values()]
    insist(observed==[[1,1,2,1],[2,2,2,2]],"A repeated reading was lost")
    return traces

def check_withdrawals(p,device):
    prep=prepare_panel(p)
    H=measured_hist(p,device,(min(2*p['k'],19),1))
    result=audit_panel(prep,H)
    T=transform(p,H)
    # Literal loop over all edges for an independent check of the packed arithmetic.
    obs=Counter()
    gap=(T[1]>0) & (T[2]==0)
    for mask in range(1<<p['m']):
        for j in range(p["m"]):
            if not mask&(1<<j):
                continue
            to=mask^(1<<j)
            if not gap[mask] and gap[to]:
                obs["reveals_from_consistent" if T[0,mask] else "reveals_from_conflict"]+=1
            if gap[mask] and not gap[to]:
                obs["withdrawal_conceals"]+=1
            if not T[1,mask] and T[1,to]:
                obs["withdrawal_reopens_one"]+=1
    for key in ("reveals_from_consistent","reveals_from_conflict","withdrawal_conceals","withdrawal_reopens_one"):
        insist(obs[key]==result["counts"][key],"Withdrawal edge check "+key)

def quick_checks(device):
    empty_plan=predicted_bits(3,(),(),True)
    insist(empty_plan==((1,1),((0,0,0),(1,1,1))),"Free settings")
    insist(try_one((),lambda w:reference_attempt(((0,1,2),),w))["refused"]==0,"All-off should pass")
    insist(try_one((0,1,2),lambda w:reference_attempt(((0,1,2),),w))["found"]==[0,1,2],"Distinct proposals")
    checks=[]
    ev=tuple((a,b,v) for a,b in it.combinations_with_replacement(range(4),2) for v in (0,1))
    for wiring in [(),((0,1),)]:
        p=dict(k=2,m=20,gates=wiring,hidden=None,events=ev)
        predicted=truth_masks(2,ev,calibration(2,lambda on: reference_attempt(wiring,on)))
        actual=physical_bits(2,ev,wiring)
        host=cpu_hist(p)
        direct=measured_hist(p,device,(3,1))
        insist(np.array_equal(host,direct),"Physical fixture histogram differs on this device")
        totals=transform(p,direct)
        insist(predicted==actual==answers_from_counts(totals)[:2],"Full physical check failed")
        nz,no=[b.bit_count() for b in actual]
        insist((nz,no)==(78044,66528 if wiring else 78044),"Stored regression differs")
        checks.append({"pair_veto":bool(wiring),"subsets":1<<20,"possible_0":nz,
                       "possible_1":no, "mismatches":0})
    p=dict(number=-1,k=3,m=4,gates=(),hidden=(0,1,2),events=((1,1,1),(3,3,1),(5,5,1),(1,1,0)),
           core_kind="none",core=0,extra_id=None,topology="control",family="control")
    prep=prepare_panel(p)
    r=audit_panel(prep,measured_hist(p,device,(5,1)))
    keys=("conflicting","hidden_lost_one","withdrawal_reveals","withdrawal_conceals","withdrawal_reopens_one")
    insist(tuple(r["counts"][a] for a in keys)==(4,1,1,3,8),"Withdrawal controls")
    insist(r["counts"]["reveals_from_conflict"]==1,"Contradiction must be present")
    q=dict(p,k=4, gates=((0,3),),events=((1,1,1),(3,3,1),(5,5,1),(7,7,1)))
    second=audit_panel(prepare_panel(q),measured_hist(q,device,(6,1)))
    insist(tuple(second["counts"][a] for a in keys)==(0,1,1,3,8),"Feasible control")
    insist(second["counts"]["reveals_from_consistent"]==1,"Reveal without prior contradiction")
    for fixture in (p,q):
        check_withdrawals(fixture,device)
    for i in range(8):
        p=make_panel(i,2801,shape=(7,10))
        prep=prepare_panel(p)
        check_withdrawals(p,device)
        H=cpu_hist(p)
        for size,copies in ((10,1),(14,4),(12,8)):
            insist(np.array_equal(H,measured_hist(p,device,(size,copies))),"Device tile mismatch")
        audit_panel(prep,H)
    tiny=dict(physical=checks, two_wirings=witness_trace(), families_checked=8,
              withdrawal_control={k:r['counts'][k] for k in keys})
    print("Two-control comparison, 2,097,152 active subsets across two wirings. No discrepancy.")
    print("The order is abcde, abce, abc, abcd. The last two letters are separate copies.")
    for board,trace in tiny["two_wirings"].items():
        print("Device",board,[" or ".join(t["pending_marks"]) for t in trace])
    print("Direct inspection, tensor calculation, duplicate and withdrawal checks passed.")
    return tiny

def small_survey(device,panels=16,cycle=64):
    counts=Counter()
    examples=[]
    for number in range(panels):
        p=make_panel(number,2801,(7,10),cycle=cycle)
        prepared=prepare_panel(p)
        record=audit_panel(prepared,measured_hist(p,device,(11,4)))
        counts.update(record["counts"])
        if number<8:
            examples.append(record)
    return dict(cycle=cycle,profile="Small controls, k=7 m=10",counts=dict(counts),examples=examples)


# Timings configure the research instrument only. The process receiving a
# reading has no timer, objective or GPU information.
def cuda_selected(device):
    return torch.device(device).type=="cuda"

def card_info(device):
    info=dict(torch=str(torch.__version__),numpy=str(np.__version__),python=sys.version.split()[0],
              device=str(device),using_cuda=cuda_selected(device))
    if info['using_cuda']:
        prop=torch.cuda.get_device_properties(device)
        info.update(card=prop.name, memory_bytes=int(prop.total_memory),
                    cuda=str(torch.version.cuda), sm_count=int(prop.multi_processor_count))
    return info

def current_gpu_use(device):
    if not cuda_selected(device):
        return None
    try:
        return int(torch.cuda.utilization(device))
    except Exception:
        # This optional counter is absent on some hosted runtimes.
        return None

def tune_card(device):
    if not cuda_selected(device):
        return (18,1),[]
    # Measure throughput on both repeated and less concentrated destinations.
    # Each timed call processes exactly the same number of complete products.
    inputs=[make_panel(i,9127,shape=(k,20),family=f) for i,k,f in
            [(3,17,"positive"),(7,18,"repeat")]]
    samples=[(p["k"],to_tensor_tables(p,device)) for p in inputs]
    points=[]
    x=torch.cuda
    x.synchronize(device)
    x.empty_cache()
    free,total=x.mem_get_info(device)
    ceiling=min(int(.48*free),free-768*1024**2)
    print(f"GPU memory available before tuning {free/2**30:.1f} GiB")
    print("Measuring tile widths and counter layouts. The survey excludes these repetitions.")
    candidates=[(exp,rep) for exp in (20,22,24,26,27) for rep in (1,4,8)]
    # Every candidate also has to match a complete small NumPy histogram.
    control=make_panel(7,581,shape=(8,10))
    expected=cpu_hist(control)
    for size,copies in candidates:
        # Leave device headroom for the host runtime and the largest histogram.
        estimate=(20*(1<<size)+(copies+2)*(3<<20)*8+128*1024**2)
        if estimate>ceiling:
            continue
        ntiles=1<<(27-size)
        try:
            insist(np.array_equal(measured_hist(control,device,(size,copies)),expected),
                   "Counter layout differs from the independent replay")
            x.reset_peak_memory_stats(device)
            warm,_=fused_histogram(samples[0][1],17,20,(size,copies),device,1)
            x.synchronize(device)
            del warm
            durations=[]
            for run in range(2):
                x.synchronize(device)
                start=time.perf_counter()
                for k,t in samples:
                    H,n=fused_histogram(t,k,20,(size,copies),device,ntiles)
                    insist(n==1<<27,"Tuner volume")
                    # Synchronization includes both kernel completion and readback of the count.
                    insist(int(H.sum().item())==n,"Tuning count mismatch")
                    del H
                x.synchronize(device)
                durations.append(time.perf_counter()-start)
            sec=sum(durations)/len(durations)
            points.append(dict(tile=size,copies=copies,states_per_s=int((1<<28)/sec),
                               peak_bytes=int(x.max_memory_allocated(device)),seconds=durations))
        except torch.cuda.OutOfMemoryError:
            x.empty_cache()
            print("Skipping a tile that did not fit",size,copies)
    insist(points,"No GPU layout fit safely. Release other GPU work and retry.")
    best=max(points,key=lambda p:p["states_per_s"])
    shape=best['tile'],best['copies']
    print(f"Selected 2^{shape[0]} states per tile and {shape[1]} histogram replicas.")
    print(f"Fastest measured kernel rate {best['states_per_s']:,} states/s. The survey also includes checking and saving.")
    return shape,points

def reference_run(device,shape,expected):
    # Repeat two whole precomputed panels, with a different tile on the larger.
    # Checking the distribution, not just the final yes/no, catches more errors.
    out=[]
    for j in (0,2):
        p=make_panel(j,2801)
        t=time.perf_counter()
        premade=prepare_panel(p)
        H=measured_hist(p,device,shape)
        r=audit_panel(premade,H)
        elapsed=time.perf_counter()-t
        insist(r["distribution"]==expected[str(j)],"Hardware regression on full histogram")
        if j==2:
            alternate=(21,1) if shape!=(21,1) else (22,4)
            check=measured_hist(p,device,alternate)
            insist(np.array_equal(H,check),"Tile sensitivity. Do not start the long study.")
        out.append(dict(id=j,seconds=round(elapsed,5),sha256=r['distribution']))
    print("Full reference panels passed. The larger one also matched a different tiling.")
    return out

CPU_REFERENCES = {'0': 'e3a68fb946d56bb89557f1885ca353e34925374bf8e72ecc7b122d4293348645', '1': '0d833e412d7dad4fb2ac8a3598a775f7f74838646278fa5e24d0831c77d9442c', '2': '07d46e8e0dc75f83da857e8123a0abe0f30c60d12bcc6d1395616169d23b0b50', '3': 'ba07642fbf2427166fe15ac115efc8833178c833e3492cedbb27ba462bbe2ba0', '4': '851f2dd6c6270cdb569ab0afdb9d1a89552c3f5dde3d8acf3270706e331f1f03', '5': 'd009f5e12a1aca84c1118e0aebd9f1e3746b3a38aec362b0b9ef87840cdace0d', '6': 'd06e3ca87e7972f71c95a14aaf87347244841cda03422273acc84944eb86943d', '7': 'e74f39aed3c3d4bba3b54e255114517665e5ea45faa1db3bb04bb37fc19b196b'}


import zlib
# Each checkpoint is immutable. Only the compact take-home summary is replaced.
# A truncated temporary file never claims a completed interval.
def safe_bytes(path, data, replace=True):
    path=pathlib.Path(path)
    temp=path.with_name(path.name+f".{time.time_ns()}.partial")
    try:
        with temp.open("xb") as f:
            f.write(data)
            f.flush()
            try:
                os.fsync(f.fileno())
            except OSError as err:
                if err.errno not in (22,38,95):
                    raise
        insist(temp.read_bytes()==data, "Checkpoint did not read back correctly")
        if not replace and path.exists():
            insist(path.read_bytes()==data,"Refusing to overwrite an existing checkpoint")
        else:
            os.replace(temp,path)
        insist(path.read_bytes()==data, "Readback after the rename failed")
    finally:
        if temp.exists():
            temp.unlink()

def empty_progress():
    return dict(next_id=0,counts={},families={},examples={},sizes={},depths={},chunks=0)

def add_rows(previous,rows):
    # Build a new summary without editing the committed one.
    s=json.loads(serialize(previous))
    total=Counter(s["counts"])
    for row in rows:
        insist(row["id"]==s["next_id"],"Gap or duplicate in panel IDs")
        s["next_id"]+=1
        p=row["input"]
        counts=row["counts"]
        total.update(counts)
        key=p['family']
        by_family=Counter(s["families"].get(key,{}))
        by_family.update(counts)
        s["families"][key]=dict(by_family)
        size=f'{p["k"]} controls, {p["m"]} arrivals'
        s["sizes"][size]=s["sizes"].get(size,0)+1
        n=row["smallest_hidden_size"]
        bucket=str(n) if n>=0 else "no difference"
        s["depths"][bucket]=s["depths"].get(bucket,0)+1
        samples=s["examples"]
        if row["route"]["distinct_fail"] is not None:
            samples.setdefault("two_distinct_failed",row)
        if row["route"]["both_fail"] is not None:
            samples.setdefault("surviving_third_route",row)
        if counts["full_group_isolated"]:
            samples.setdefault("working_group",row)
        if n>=0 and n>samples.get("longest_minimum",{}).get("smallest_hidden_size",-1):
            samples["longest_minimum"]=row
        if n>=0 and key=="unplanted":
            samples.setdefault("unplanted_gap",row)
        if row["withdrawal"] is not None:
            samples.setdefault("withdrawal_exposes",row)
        if row["consistent_withdrawal"] is not None:
            samples.setdefault("withdrawal_from_consistent",row)
        if row["first_missed_zero"] is not None:
            samples.setdefault("zero_matters",row)
        if key=="pair_chain" and p["core"].bit_count()>samples.get("pair_chain",{}).get("input",{}).get("core",0).bit_count():
            samples["pair_chain"]=row
    s["counts"]=dict(total)
    insist(total["panels"]==s["next_id"],"Count and next ID diverge")
    s["chunks"]+=1
    return s

def read_block(path):
    raw=path.read_bytes()
    insist(digest(raw)==path.name.split(".")[0].split("-")[-1],
           f"Changed checkpoint {path.name}. Retain the file and inspect the preceding range.")
    return json.loads(gzip.decompress(raw))

def roll(chain,name):
    return digest((chain+"|"+name).encode())

def block_paths(base):
    return sorted(list(base.glob("*.json.gz"))+list(base.glob("group-*/*.json.gz")),key=lambda q:q.name)

class RecordBook:
    def __init__(self,root,protocol,seed,full_check=False,audit_only=False):
        self.root=pathlib.Path(root)
        self.blocks=self.root/"batches"
        self.blocks.mkdir(parents=True,exist_ok=True)
        self.return_path=self.root/"Ada-return.json"
        self.protocol=dict(version=protocol,seed=seed)
        init=self.root/"study-start.json"
        self.audit_only=audit_only
        files=block_paths(self.blocks)
        try:
            previous_report=json.loads(self.return_path.read_bytes()) if self.return_path.is_file() else None
            if previous_report is not None:
                insist(isinstance(previous_report,dict) and {"header","latest","chain","progress"}<=set(previous_report)
                       and isinstance(previous_report.get("progress"),dict) and "next_id" in previous_report["progress"],"Invalid return structure")
        except (ValueError,RuntimeError) as error:
            if not (audit_only and full_check):
                raise RuntimeError("The summary is damaged. Choose Verify saved study. Preserve the original.") from error
            print("Damaged summary. Checking all visible batches only. Keep the original. A missing final batch cannot be ruled out.")
            self.return_path=self.root/"Visible-batches.json"
            previous_report=None
        if not init.is_file():
            insist(previous_report is None,"A return file exists without its header. Wait for Drive sync.")
            insist(not files and not audit_only, "Missing study header")
            header=dict(identity=self.protocol,first_utc=utc_now(),first_epoch=time.time())
            safe_bytes(init,serialize(header),False)
        self.header=json.loads(init.read_bytes())
        insist(self.header["identity"]==self.protocol, "Another seed or protocol owns this folder. Choose a new folder for a new study.")
        self.progress=empty_progress()
        self.chain=digest(serialize(self.header))
        self.last=""
        self.telemetry={}
        cursor=0
        self.recovery=dict(mode="full" if full_check else "chain-and-latest-two",
                           payloads=len(files) if full_check else min(2,len(files)),
                           names=len(files))
        if previous_report is not None:
            insist(previous_report["header"]==self.header,"A different folder owns this return")
            known_end=previous_report["progress"]["next_id"]
            insist(known_end>0,"Invalid return file")
        found_return=(previous_report is None)
        for j,path in enumerate(files):
            start,stop,_=path.name.split(".")[0].split("-")
            insist(int(start)==cursor and int(stop)>cursor,"Missing or overlapping checkpoint. Wait for Drive sync and reopen.")
            # Fast resume checks all interval names and their chain. Reopen the
            # newest two payloads. Full check rereads and sums every saved batch.
            if full_check or j>=len(files)-2:
                book=read_block(path)
                insist(book["chain_in"]==self.chain and book["parent"]==self.last,
                       "The checkpoint chain disagrees. Do not merge two runs.")
                insist(book["identity"]==self.protocol,"Checkpoint identity mismatch")
                insist([a['id'] for a in book["rows"]]==list(range(cursor,int(stop))),"Wrong interval contents")
                if full_check:
                    rebuilt=add_rows(self.progress,book["rows"])
                    insist(serialize(rebuilt)==serialize(book["progress"]),"Recomputed totals differ")
                self.progress=book["progress"]
                self.telemetry=book["telemetry"]
                insist(self.progress["next_id"]==int(stop),"Cursor mismatch")
            self.chain=roll(self.chain,path.name)
            self.last=path.name
            cursor=int(stop)
            if previous_report is not None and cursor==known_end:
                insist(previous_report["latest"]==self.last and previous_report["chain"]==self.chain,
                       "Return file and batch chain disagree. Wait for storage sync.")
                found_return=True
        insist(found_return,"The return file is ahead of the visible batches. Wait for Drive sync and reopen.")
        insist(cursor==self.progress["next_id"] and len(files)==self.progress["chunks"],"Incomplete recovery")
        if files:
            self.summary()

    def summary(self):
        report=dict(study="Which readings have to stay connected?", header=self.header,
                    checked_at=utc_now(),progress=self.progress,latest=self.last,chain=self.chain,
                    last_session=self.telemetry,resume_verification=self.recovery,
                    interpretation="Counts of designed panels and active subsets. The altered device adds a concealed veto. No frequency in nature is estimated.")
        safe_bytes(self.return_path,json.dumps(report,indent=2,allow_nan=False).encode())

    def commit(self,rows,telemetry):
        if not rows:
            return
        updated=add_rows(self.progress,rows)
        block=dict(rows=rows,progress=updated,parent=self.last,chain_in=self.chain,
                   identity=self.protocol,utc=utc_now(),telemetry=telemetry)
        payload=gzip.compress(serialize(block),compresslevel=3,mtime=0)
        name=f"{rows[0]['id']:010d}-{updated['next_id']:010d}-{digest(payload)}.json.gz"
        # Run one notebook per study folder. The chain is also checked on recovery.
        insist(not self.audit_only,"No appending in verification mode")
        shard=self.blocks/f"group-{self.progress['chunks']//512:06d}"
        shard.mkdir(exist_ok=True)
        safe_bytes(shard/name,payload,False)
        self.progress=updated
        self.chain=roll(self.chain,name)
        self.last=name
        self.telemetry=telemetry
        self.summary()

    def failure(self,panel,error,predicted,info):
        report=dict(input=panel,error=str(error)[:1800],kind=type(error).__name__,
                    precommit=predicted,last=self.last,device=info,utc=utc_now())
        name=self.root/f"review-{time.time_ns()}.json"
        safe_bytes(name,serialize(report),False)
        return name

def save_partial(book,panel,shape,done,ntiles,H):
    insist(panel["number"]==book.progress["next_id"],"Finish earlier panels first")
    k,m=panel["k"],panel["m"]
    insist(0<done<ntiles and H.shape==(3,1<<m) and np.min(H)>=0 and
           int(H.sum())==done*(4**k//ntiles),"Partial histogram did not balance")
    serial=time.time_ns()
    seq=book.progress["next_id"]
    tag=dict(identity=book.protocol,next=seq,chain=book.chain,layout=list(shape),serial=serial,
             panel=digest(serialize(panel)),done=done,ntiles=ntiles,utc=utc_now())
    binary=serialize(tag)+b"\n"+np.ascontiguousarray(H,dtype="<i8").tobytes()
    payload=digest(binary).encode()+b"\n"+gzip.compress(binary,compresslevel=1,mtime=0)
    slot=getattr(book,"slot",-1)
    book.slot=1 if slot==0 else 0
    target=book.root/f"active-{book.slot}.part.gz"
    safe_bytes(target,payload)
    return target

def load_partial(book,panel,shape):
    best=None
    best_key=(-1,-1)
    for slot in (0,1):
        path=book.root/f"active-{slot}.part.gz"
        if not path.exists():
            continue
        try:
            seal,blob=path.read_bytes().split(b"\n",1)
            decoded=gzip.decompress(blob)
            insist(digest(decoded).encode()==seal,"Partial checksum failed")
            head,raw=decoded.split(b"\n",1)
            h=json.loads(head)
            if h["next"]!=panel["number"] or h["chain"]!=book.chain:
                continue
            insist(h["identity"]==book.protocol and h["panel"]==digest(serialize(panel)),
                   "Panel does not match this checkpoint")
            k,m=panel["k"],panel["m"]
            step=min(h["layout"][0],2*k)
            ntiles=1<<(2*k-step)
            # Replica count can change. The order of rectangular tiles cannot.
            insist(k<=step<=2*k, "Invalid checkpoint tile width")
            H=np.frombuffer(raw,dtype="<i8").reshape(3,1<<m).copy()
            n=h["done"]
            insist(h["ntiles"]==ntiles and 0<n<ntiles and np.min(H)>=0 and
                   int(H.sum())==n*(1<<step),"Invalid saved coverage")
            position=(n*(1<<step),h["serial"])
            if position>best_key:
                best=(n,H)
                book.resume_logtile=step
                best_key=position
                book.slot=slot
        except (ValueError,KeyError,RuntimeError,OSError,EOFError,TypeError,IndexError,zlib.error) as error:
            print("An unfinished copy could not be read. Trying the other copy.",str(error)[:120])
    return best


class SurveyActivity:
    """Poll device activity independently of panel boundaries. No scientific inputs."""
    def __init__(self, device, period=3.0, read=None, enabled=None):
        self.enabled = cuda_selected(device) if enabled is None else enabled
        self.read = read if read is not None else lambda: current_gpu_use(device)
        self.period = period
        self.lock = threading.Lock()
        self.stop = threading.Event()
        self.start = self.last = time.monotonic()
        self.gap = 0.0
        self.good = self.unavailable = self.missed = self.total = 0
        self.worker = None
        self.failure = False
        self.end = None

    def __enter__(self):
        self.start = self.last = time.monotonic()
        if self.enabled:
            try:
                self.worker = threading.Thread(target=self._loop, name='Ada-device-activity', daemon=True)
                self.worker.start()
            except Exception:
                self.failure = True
                self.worker = None
        return self

    def __exit__(self, *exc):
        self.end = time.monotonic()
        self.stop.set()
        if self.worker is not None:
            self.worker.join(timeout=0.3)
            if self.worker.is_alive():
                self.failure = True
        return False

    def _loop(self):
        try:
            choose = random.SystemRandom()
            i = 0
            while not self.stop.is_set():
                now = time.monotonic()
                current = int((now-self.start) / self.period)
                if current > i:
                    with self.lock:
                        self.missed += current-i
                    i = current
                t = self.start + (i+choose.random()) * self.period
                if self.stop.wait(max(0.0, t-time.monotonic())):
                    return
                if time.monotonic() >= self.start+(i+1)*self.period:
                    continue
                try:
                    v = self.read()
                    if v is not None:
                        v = int(v)
                        if not 0 <= v <= 100:
                            v = None
                except Exception:
                    v = None
                now = time.monotonic()
                if self.stop.is_set():
                    return
                with self.lock:
                    if v is None:
                        self.unavailable += 1
                    else:
                        self.total += v
                        self.good += 1
                        self.gap = max(self.gap, now-self.last)
                        self.last = now
                i += 1
        except Exception:
            self.failure = True

    def snapshot(self):
        with self.lock:
            now = self.end if self.end is not None else time.monotonic()
            return dict(method="one randomized time per interval" if self.enabled else "no device",
                        period_seconds=self.period, elapsed_seconds=round(now-self.start,3),
                        observed_utilization_samples=self.good, unavailable=self.unavailable,
                        missed_intervals=self.missed, failed=self.failure,
                        longest_unobserved_s=round(max(self.gap,now-self.last),3) if self.enabled else None,
                        mean_gpu_percent=round(self.total/self.good,2) if self.good else None)


class PlannedStop(Exception):
    pass

def run_series(book,device,shape,seed,absolute_limit,deadline,
               checkpoint_s=60,chunk_limit=256,report_s=150,
               factory=make_panel,verbose=True):
    """Execute a finite session. One CPU prediction and one audit overlap GPU work."""
    insist(seed==book.protocol["seed"],"Seed mismatch")
    began=time.monotonic()
    start=book.progress["next_id"]
    if start>=absolute_limit or deadline<=began:
        print("This session has reached its configured boundary.")
        return book.progress
    info=card_info(device)
    cuda=cuda_selected(device)
    live_shape=tuple(shape)
    prepared=None
    pending=None
    writing=None
    buffered=[]
    last_save=last_print=began
    prior_partial=0
    states0=book.progress['counts'].get('states',0)
    current=None
    error_context=None
    stopping="configured panel limit"
    timers=Counter()
    if cuda:
        torch.cuda.reset_peak_memory_stats(device)

    def telemetry(batch=()):
        elapsed=max(1e-9,time.monotonic()-began)
        sample=activity.snapshot()
        through=book.progress["counts"].get("states",0)+sum(row["counts"]["states"] for row in batch)
        new=max(0,through-states0-prior_partial)
        return dict(start_id=start,seconds=round(elapsed,3),card=info,shape=live_shape,
                    meter_revision=2,through="survey to batch submission",activity=sample,
                    verified_new_states=new,restored_states=prior_partial,
                    verified_states_per_second=round(new/elapsed,1),
                    observed_utilization_samples=sample["observed_utilization_samples"],
                    mean_gpu_percent=sample["mean_gpu_percent"],
                    peak_allocated_MiB=round(torch.cuda.max_memory_allocated(device)/2**20,1) if cuda else None,
                    timing_seconds={key:round(value,3) for key,value in timers.items()})

    def finish_write():
        nonlocal writing
        if writing is not None:
            writing.result()
            writing=None

    def harvest():
        nonlocal pending,error_context
        if pending is not None:
            previous,task=pending
            t=time.monotonic()
            try:
                verified=task.result()
                if not buffered or buffered[-1]["id"]!=verified["id"]:
                    buffered.append(verified)
                pending=None
            except Exception:
                pending=None
                error_context=previous
                raise
            timers['wait_for_audit']+=time.monotonic()-t

    def save(wait):
        nonlocal writing,buffered,last_save
        finish_write()
        if buffered:
            batch=tuple(buffered)
            writing=io_queue.submit(book.commit,batch,telemetry(batch))
            buffered=[]
            last_save=time.monotonic()
        if wait:
            finish_write()

    def progress_line(force=False):
        nonlocal last_print
        t=time.monotonic()
        if not verbose or (not force and t-last_print<report_s):
            return
        last_print=t
        saved=book.progress
        counts=saved["counts"]
        elapsed=max(.001,t-began)
        rate=max(0,counts.get("states",0)-states0-prior_partial)/elapsed
        reading=activity.snapshot()
        util=reading["mean_gpu_percent"]
        suffix=(f"   GPU active {util:.0f}% over {reading['observed_utilization_samples']} samples"
                if util is not None else ("   GPU counter unavailable or pending" if cuda else ""))
        print(f"{utc_now()}   saved {saved['next_id']:,} panels   {counts.get('subsets',0):,} active lists   "
              f"{counts.get('visible_panels',0):,} panels expose an extra restriction   "
              f"{rate:,.0f} saved states/s" + suffix,flush=True)

    def new_prep(i):
        return prepare_panel(factory(i,seed))

    with SurveyActivity(device) as activity, futures.ThreadPoolExecutor(2) as host, futures.ThreadPoolExecutor(1) as io_queue:
        try:
            prepared=host.submit(new_prep,start)
            for i in range(start,absolute_limit):
                if time.monotonic()>=deadline:
                    raise PlannedStop("session time")
                current=None
                if writing is not None and writing.done():
                    finish_write()
                t=time.monotonic()
                current=prepared.result()
                timers["wait_for_inputs"]+=time.monotonic()-t
                p=current[0]
                # Do not feed a result back to the process preparing the next panel.
                if i+1<absolute_limit:
                    prepared=host.submit(new_prep,i+1)
                pickup=load_partial(book,p,live_shape) if i==start else None
                layout=(book.resume_logtile,live_shape[1]) if pickup else live_shape
                if pickup and verbose:
                    print(f"Restoring panel {i} after {pickup[0]} complete tiles.",flush=True)
                def tick(done,ntiles,materialize):
                    nonlocal last_save
                    now=time.monotonic()
                    if now-last_save>=checkpoint_s or now>=deadline:
                        harvest()
                        save(wait=True)
                        save_partial(book,p,layout,done,ntiles,materialize())
                        last_save=time.monotonic()
                        if verbose:
                            print(f"Saved panel {i} in progress, {done:,} of {ntiles:,} tiles.",flush=True)
                        if time.monotonic()>=deadline:
                            raise PlannedStop("session time, unfinished panel saved")

                t=time.monotonic()
                while True:
                    try:
                        H=measured_hist(p,device,layout,pickup,tick)
                        if pickup is not None:
                            prior_partial=pickup[0]*(1<<layout[0])
                        break
                    except torch.cuda.OutOfMemoryError:
                        if not cuda or (layout[0]<=20 and layout[1]<=1):
                            raise
                        # Never retain counts from a failed attempt.
                        pickup=None
                        layout=(max(20,layout[0]-2),1)
                        live_shape=layout
                        print("GPU memory was tight. Retrying this panel from its start with",layout)
                    torch.cuda.empty_cache()
                timers["histogram_including_transfers"]+=time.monotonic()-t
                harvest()
                pending=(current, host.submit(audit_panel,current,H))
                del H
                now=time.monotonic()
                if len(buffered)+1>=chunk_limit or now-last_save>=checkpoint_s:
                    harvest()
                    save(wait=False)
                progress_line()
        except PlannedStop as done:
            stopping=str(done)
        except KeyboardInterrupt:
            stopping="manual interrupt. Unsaved panels will be repeated"
            print("Manual stop. Reopening the durable cursor. Any unfinished work is replayed.")
            # A signal could land in the middle of queue submission or ledger
            # advancement. Never submit a second copy of an uncertain batch.
            if pending is not None:
                previous,task=pending
                try:
                    task.result()
                except Exception as failed:
                    book.failure(previous[0],failed,previous[3],info)
                    raise
            if writing is not None:
                finish_write()
            # The single I/O worker is a barrier even if the interrupt landed
            # just before a future was assigned to the local variable.
            io_queue.submit(lambda: None).result()
            reopened=RecordBook(book.root,book.protocol["version"],seed)
            book.__dict__.update(reopened.__dict__)
            pending=None
            buffered=[row for row in buffered if row["id"]>=book.progress["next_id"]]
            # Any gap means an interruption during the append. Replay from
            # the first missing ID, keeping the completed continuous prefix.
            if any(r["id"]!=book.progress["next_id"]+j for j,r in enumerate(buffered)):
                buffered=[]
        except Exception as exc:
            # Preserve the context of the failed calculation before stopping.
            problem=error_context or current
            try:
                if pending is not None:
                    harvest()
                save(wait=True)
            finally:
                trace=book.failure(problem[0] if problem else {"id":i},exc,
                                   problem[3] if problem else None,info)
                print("Stopped at an unexpected issue. Keep",trace)
            raise
        else:
            stopping="configured panel limit"
        try:
            harvest()
            save(wait=True)
        except Exception as exc:
            problem=error_context or current
            trace=book.failure(problem[0] if problem else {"id":i},exc,problem[3] if problem else None,info)
            print("The last batch needs review. Keep",trace)
            raise
    progress_line(True)
    if verbose:
        if cuda:
            print("Survey activity to final flush",activity.snapshot())
        print(f"Stopped at {stopping}. Next panel {book.progress['next_id']}.")
        if book.progress["next_id"]:
            print("Small return file",book.return_path)
    return book.progress


def restart_check(device):
    import tempfile
    seed=2801
    def tiny(i,s):
        return make_panel(i,s,(7,10))
    with tempfile.TemporaryDirectory(prefix="ada-restart-") as tmp:
        root=pathlib.Path(tmp)
        def book(name,full=False):
            return RecordBook(root/name,"tiny-restart-1",seed,full)
        def run(b,end,layout):
            return run_series(b,device,layout,seed,end,time.monotonic()+120,
                              checkpoint_s=60,chunk_limit=3,factory=tiny,verbose=False)
        base=run(book("whole"),10,(12,1))
        split=book("split")
        run(split,5,(11,4))
        p=tiny(5,seed)
        shape=(10,4)
        tables=to_tensor_tables(p,device)
        for n in (2,5):
            H,seen=fused_histogram(tables,7,10,shape,device,stop_tiles=n)
            insist(seen==n*(1<<10),"Tile count")
            filename=save_partial(split,p,shape,n,16,H.cpu().numpy())
        # Simulate a torn newest partial in disposable storage.
        filename.write_bytes(b"incomplete")
        split=book("split",True)
        print("Testing a deliberately torn partial save. Expect one recovery message.")
        pickup=load_partial(split,p,(12,1))
        insist(pickup is not None and pickup[0]==2,"Did not recover the previous partial")
        insist(np.array_equal(cpu_hist(p),measured_hist(p,device,(10,1),pickup)),
               "Mismatch when recovering with a different replica count")
        # Replace the damaged disposable slot with a new verified partial.
        H,seen=fused_histogram(tables,7,10,shape,device,stop_tiles=7)
        save_partial(split,p,shape,7,16,H.cpu().numpy())
        run(book("split"),10,(12,1))
        restored=book("split",True)
        def rows(b):
            return [row for path in block_paths(b.blocks)
                    for row in read_block(path)["rows"]]
        # An eventually consistent mount can briefly hide the newest block.
        last=block_paths(restored.blocks)[-1]
        tail=last.read_bytes()
        summary=restored.return_path.read_bytes()
        last.unlink()   # Disposable restart fixture only.
        try:
            book("split")
        except RuntimeError as exc:
            insist("ahead" in str(exc),"Unexpected lost-tail diagnostic")
        else:
            raise RuntimeError("A checkpoint disappeared without warning")
        finally:
            last.write_bytes(tail)
        insist(restored.return_path.read_bytes()==summary,"Recovery overwrote a newer return")
        insist(serialize(rows(book("whole")))==serialize(rows(restored)),
               "An interrupted survey did not reproduce all ten panels")
        for key in ("counts","families","sizes","examples","depths","next_id"):
            insist(serialize(base[key])==serialize(restored.progress[key]),"Restart totals")
        insist(json.loads(restored.return_path.read_bytes())["progress"]==restored.progress,
               "Take-home summary does not match")
    print("Restart check passed. Both runs preserved the same ten result records.")
    return True


def worked_checks():
    ev=((1,5,1),(1,7,1),(3,5,1),(3,7,1),(5,7,0))
    wiring=((0,1),)
    log=calibration(4,lambda on: reference_attempt(wiring,on))
    z,o=truth_masks(4,ev,log)
    per=transform(dict(k=4,m=5,events=ev,gates=wiring,hidden=None),
                  cpu_hist(dict(k=4,m=5,events=ev,gates=wiring,hidden=None)))
    insist(answers_from_counts(per)[:2]==(z,o) and o==(1<<31)-1 and z==(1<<32)-1,"Five-arrival calculation")
    print("Five readings. All five together permit only 0. Each proper subset also permits 1.")
    # A retrospective illustration taken from the local pilot, not a discovery
    # by the processor. Re-enact it on separate copies after naming it.
    p=make_panel(2,2801,(7,10),cycle=64)
    subset=265
    events=tuple(e for j,e in enumerate(p['events']) if subset&(1<<j))
    log=calibration(7,lambda on:reference_attempt(p['gates']+(p['hidden'],),on))
    ends,plans=predicted_bits(7,events,observed_pairs(log),True)
    actions=[tuple(i for i,b in enumerate(plan) if flag(b,7)) for plan in plans]
    # The investigator supplies the third attempt after inspecting the pilot.
    common=set.intersection(*(set(e[:2]) for e in events))
    address=next(iter(common))
    proposed=(address//2,)
    insist(common=={11} and address%2==1,"Shared position")
    separate=tuple(sorted(({a//2 for e in events for a in e[:2]})-{address//2}))
    insist(separate==p["hidden"] and all(set(separate)<=set(setting) for setting in actions)
           and len(set(actions))==2,"Two distinct attempted settings")
    replies=[try_one(on,lambda x:reference_attempt((p['hidden'],),x)) for on in actions+[proposed]]
    insist([s["refused"] for s in replies]==[1,1,0],"Lost the two failed routes")
    insist(not p['gates'] and all(v==1 and address in (a,b) for a,b,v in events),"Source witness")
    print("Three readings of 1. Their possible positions are",
          [(2*a+2,2*b+2) for a,b,v in events])
    print("Both proposed settings switch on all three separate controls. The device refuses both attempts.")
    print("The investigator's third attempt uses the shared position 24 alone. It works.")
    return dict(candidates=events,actions=actions+[proposed],reference_contacts=replies)

def summarize(progress):
    c=progress["counts"]
    if not c:
        print("No completed panels yet.")
        return
    print(f"Verified panels {c['panels']:,}. Active lists {c['subsets']:,}. Directed withdrawals {c['withdrawals']:,}.")
    print(f"In-scope discrepancies {c['pair_disagreements']:,}.")
    print(f"An extra hidden restriction removed the last route to 1 on {c['hidden_lost_one']:,} lists.")
    print(f"Both proposed routes failed although another route remained on {c['both_proposals_fail_end_still_possible']:,} lists.")
    print(f"The settings were distinct in {c['two_distinct_fail_end_still_possible']:,} of these.")
    print(f"Withdrawals revealing a difference from a consistent state {c['reveals_from_consistent']:,}.")
    print(f"Withdrawals revealing a difference after a contradiction {c['reveals_from_conflict']:,}.")
    print(f"The supplied contact routine exposed the hidden group on {c['full_group_isolated']:,} full lists.")
    print("Designed cases, including deliberate failures. These counts are not independent samples.")
    print()
    print(f"{'Family':<16} {'Panels':>9} {'Gap panels':>12} {'Gaps':>14} {'Both fail, end open':>21}")
    for name,t in sorted(progress["families"].items()):
        print(f"{name:<16} {t['panels']:>9,} {t['visible_panels']:>12,} {t['hidden_lost_one']:>14,} {t['both_proposals_fail_end_still_possible']:>21,}")
    print("A gap means that the pair account permits a final 1 which the altered device excludes.")
    example=progress["examples"].get("unplanted_gap") or progress["examples"].get("longest_minimum")
    if example:
        print()
        print("One separating list chosen after the survey. Panel",example["id"],example['input']['family'])
        for s in describe(example,example['least_hidden']):
            print(" ",s)

def rate_note(units,per_hour):
    if units and per_hour:
        print(f"At your stated rate, the entered balance corresponds to about {units/per_hour:.2f} hours before a reserve.")
    else:
        print("No live billing data. Check the actual Colab rate and balance before choosing a session length.")

VERSION = 'fable-acts-1-7d03861e82cf'
BUILD = '9b1602a44cc9ceb50c2e45c129774106d376a8efc7feb44b9a8df8c22c8d8d83'

if __name__=="__main__":
    torch.set_num_threads(min(4,torch.get_num_threads()))
    quick_checks("cpu")
    restart_check("cpu")
    worked_checks()
