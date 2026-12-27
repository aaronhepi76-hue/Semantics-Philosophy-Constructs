"""Alternative implementation for levels 0,1,2,3. No count of contributions,
total strength or arithmetic mean. A unit stores excess of threes over
ones, any contribution above one, and any below three.
"""
OFF = (0, False, False)
EFFECT = (OFF, (-1,False,True), (0,True,True), (1,True,False))


def empty(width):
    return (OFF,)*width


def combine(a,b):
    return (a[0]+b[0], a[1] or b[1], a[2] or b[2])


def one(old,x):
    difference,over_one,under_three = old
    if not x:
        return 'quiet',OFF
    if not (over_one or under_three):
        result='first'
    elif x==1:
        result='below' if over_one else 'equal'
    elif x==3:
        result='above' if under_three else 'equal'
    else:
        result='above' if difference<0 else 'equal' if difference==0 else 'below'
    return result,combine(old,EFFECT[x])


def simultaneously(contacts, row):
    common=OFF
    for old,x in zip(contacts,row):
        if x==0:
            common=combine(common,old)
    views,after=[],[]
    for old,x in zip(contacts,row):
        view,current=one(common if old==OFF else old,x)
        views.append(view)
        after.append(current)
    return tuple(views),tuple(after)


def individually(state,place,x):
    contacts,common=state
    after=list(contacts)
    old=after[place]
    if x==0:
        common=combine(common,old)
    elif old==OFF:
        old,common=common,OFF
    view,after[place]=one(old,x)
    return view,(tuple(after),common)
