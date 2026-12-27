def field(light,opening=1,dazzle=0,working=1,stuck=0):
    return 1+8*int(bool(stuck or (working and opening and (light or dazzle))))
