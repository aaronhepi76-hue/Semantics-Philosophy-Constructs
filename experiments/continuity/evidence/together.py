"""Two independent receptions with an ongoing conjunction at each contact.
The conjunction reads only the current signs at that contact."""
import serial

def blank(width):
    return ((serial.start(width),serial.start(width)),
            (('quiet',)*width,('quiet',)*width),(False,)*width)


def change(field,signal):
    states,views,joint=field
    which,at,x=signal
    current,new=serial.arrive(states[which],at,x)
    updated=list(states)
    updated[which]=new
    rows=list(views)
    rows[which]=rows[which][:at]+(current,)+rows[which][at+1:]
    value=rows[0][at]=='below' and rows[1][at]=='below'
    return tuple(updated),tuple(rows),joint[:at]+(value,)+joint[at+1:]
