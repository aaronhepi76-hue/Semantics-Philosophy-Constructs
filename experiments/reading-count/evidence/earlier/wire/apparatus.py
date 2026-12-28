"""Experimental connections only. No worker imports or state inspection."""
from fractions import Fraction
from itertools import product

# Each row switches a physical cause. The receiver gets none of these fields.
#                          issue, command reaches sampler, value path, source
SETTINGS = {
    "fresh dark":         (True,  True,  True,  0),
    "rest":               (False, True,  True,  0),
    "open path":          (True,  True,  False, 0),
    "fresh bright":       (True,  True,  True,  9),
    "lost command":       (True,  False, True,  0),
    "open with bright":   (True,  True,  False, 9),
    "rest with bright":   (False, True,  True,  9),
}


def instructions(name):
    issue, link, value_path, value = SETTINGS[name]
    return dict(issued=issue,command_link=link,value_link=value_path,source=value)


def message_frames(history, idle):
    """Both presence lines always tell the truth about the current message."""
    assert idle in ("low","hold shutters","hold all")
    light = left = right = 0
    frames = []
    for encounter in history:
        for x in encounter:
            if type(x) is list:
                left,right = x
                if idle != "hold all":
                    light = 0
                bits = (0,light,1,left,right)
            else:
                light = x
                if idle == "low":
                    left = right = 0
                bits = (1,light,0,left,right)
            frames.append([9*i for i in bits])
    return frames


def calls():
    # One initial dark. Schedule another slot and then a common high.
    # A request that fails upstream never reaches the local sampler.
    for rule in ("delivered","attempted","polled"):
        for name in ("fresh dark","rest","open path","lost command","fresh bright"):
            for spacing in (1,7):
                received=[]
                held = 0
                for t,case in enumerate(("fresh dark",name,"fresh bright")):
                    issue, link, value_path, value = SETTINGS[case]
                    local = issue and link
                    got = local and value_path
                    if got:
                        held = value
                    if {"delivered":got,"attempted":local,"polled":True}[rule]:
                        received.append([spacing*t,held])
                yield dict(rule=rule,case=name,spacing=spacing,setting=instructions(name),
                           calls=received)


def wire(name, prime=True, retention=Fraction(9,10), latency=4):
    """A single passively sampled, leaky node. The clock is the apparatus's.
    All times in the returned table are for the investigator. A start can
    cause a charge even if the source never gets to drive. No 'miss' branch.
    """
    assert 0 < retention < 1 and 1 <= latency < 12
    pulses = {}
    for time,case in ((-12,"fresh dark"),(0,name),(12,"fresh dark")):
        issue, link, value_path, value = SETTINGS[case]
        if issue and link:
            if prime:
                pulses[time]=9
            if value_path:
                pulses[time+latency]=value
    v=Fraction(0)
    record=[]
    for t in range(-12,16):
        v = Fraction(pulses[t]) if t in pulses else v*retention
        record.append([t,pulses.get(t),str(v)])
    return record


def trials():
    # Natural runs at default settings first, then break the priming connection.
    for prime in (True,False):
        for phase,name in product(range(4),SETTINGS):
            series=wire(name,prime)
            sampled=[[t,x] for t,drive,x in series if t%4==phase]
            assert len(sampled)==7
            yield dict(primed=prime,phase=phase,case=name,setting=instructions(name),
                       calls=sampled)
