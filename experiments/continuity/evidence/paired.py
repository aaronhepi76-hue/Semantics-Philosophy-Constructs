"""Same reception, with two places for current values at each address.
A missing delivery leaves the other value waiting. One local update
occurs on each complete pair. Inputs in this comparison have no overlap
between successive pairs at the same address.
"""
import together
from receiving import EMPTY


def blank(width):
    return together.blank(width), ((None,None),)*width


def local(field,at,levels,replace):
    # On an actual ending the variant discards an older waiting amount.
    # The two underlying comparisons do not depend on the joint sign.
    if replace and levels==(0,0):
        states,views,joint=field
        if all(row[at]!=EMPTY for row,waiting in states):
            field=tuple((row,EMPTY) for row,waiting in states),views,joint
    field=together.change(field,(0,at,levels[0]))
    return together.change(field,(1,at,levels[1]))


def change(state,signal,replace=False):
    field,waiting=state
    quality,at,x=signal
    slot=list(waiting[at])
    assert slot[quality] is None
    slot[quality]=x
    if None in slot:
        new=tuple(slot)
    else:
        assert bool(slot[0])==bool(slot[1])
        field=local(field,at,tuple(slot),replace)
        new=(None,None)
    return field,waiting[:at]+(new,)+waiting[at+1:]
