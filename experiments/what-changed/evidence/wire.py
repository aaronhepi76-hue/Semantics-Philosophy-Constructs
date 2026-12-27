"""Single receiver, one line per tick. Only signal values on stdin.
The initial choice of apparatus, including the pulse shape if needed,
is made by the examiner at the start. Each invocation begins blank.
"""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from listener import Side
from interval import Ring
from course import Course
from apart import Apart
from circle import Circle
from later import Recording

kind,shape=sys.argv[1:]
signed=shape=='signed'
unit={'recent':lambda:Side(signed),'mean':lambda:Side(signed,'mean'),
      'saved':lambda:Side(signed,'saved'),'replay':lambda:Side(signed,'replay'),
      'rhythm':lambda:Ring(signed),'course':lambda:Course(signed),
      'strength':lambda:Apart(signed,'strength'),'place':lambda:Apart(signed,'place'),
      'circle':Circle,'recording':Recording}[kind]()
for line in sys.stdin:
    frame=json.loads(line)
    if kind in ('circle','recording'):
        assert len(frame)==2 and all(len(v)==3 for v in frame)
        assert all(type(y)==int and 0<=y<=6 for v in frame for y in v)
        frame=tuple(map(tuple,frame))
    else:
        assert len(frame)==2 and all(type(y)==int for y in frame)
        frame=tuple(frame)
    print(json.dumps(unit.step(frame),separators=(',',':')),flush=True)
