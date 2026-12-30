"""Rebuild the diagrams and browser replay from the original two mechanisms."""
from html import escape
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'reports/ada-parts'
FAMILY = ROOT / 'experiments/four-adas'
sys.path[:0] = [str(FAMILY/'evidence'), str(Path(__file__).resolve().parent)]
from fresh import CopyRing, bits
from inside_one_ada import data as field_history


def group():
    """Recompute original lives and one local interception, leaving the group connected."""
    known = json.loads((FAMILY/'return/quiet.json').read_text())
    ring = CopyRing(14958, True)
    first, _, _, last = ring.lines(3, 64)
    answers = {}
    for branch, original in zip('PQ', (first, last)):
        # Use the saved complete received train to reconstruct actions. Check each
        # pulse against the natural sender on every step except the one replacement.
        alt = tuple(map(int, known[branch]['changed']['incoming']))
        changed = ring.life(64, original.start, marks=original.marks, inputs={0: alt})
        versions = []
        for variant, life in enumerate((original, changed)):
            saved = known[branch][('original','changed')[variant]]
            assert bits(life.inputs()) == saved['incoming'] and life.act == saved['act']
            assert [bits(row) for row in life.states[20]] == saved['at_20']
            assert [bits(row) for row in life.end] == saved['final']
            for t, incoming in enumerate(life.incoming):
                for i, actual in enumerate(incoming):
                    j = (i - 1 - life.states[t].p[i]) % 8
                    assert actual == (life.pulses[t][j] ^ int(variant and i == 0 and t == 16))
            versions.append(dict(state=[list(map(bits, state)) for state in life.states],
                                 marks=bits(life.marks), arrivals=list(map(bits, life.incoming)),
                                 pulses=list(map(bits, life.pulses)), act=life.act))
        difference = [(t+1,i+1) for t in range(64) for i in range(1,8)
                      if original.incoming[t][i] != changed.incoming[t][i]]
        assert difference == ([] if branch == 'P' else [(18,3),(19,3),(20,3)])
        assert all(all(x[1:]==y[1:] for x,y in zip(a,b))
                   for a,b in zip(original.states, changed.states)) == (branch=='P')
        answers[branch] = versions
    return answers


ink, muted, paper, white = '#112f39', '#425e66', '#f8f7f0', '#fffefa'
teal, mint, rust, rose = '#075c55', '#d6eee6', '#9c411c', '#fce5d3'
hair, soft = '#b7c9c4', '#e8efed'
W = 900
buf = []


def tx(x, y, value, size=25, fill=ink, *, weight=400, center=False, serif=False):
    anchor = 'middle' if center else 'start'
    face = 'Georgia,DejaVu Serif,serif' if serif else 'Arial,DejaVu Sans,sans-serif'
    buf.append(f'<text x="{x}" y="{y}" fill="{fill}" text-anchor="{anchor}" font-size="{size}"'
               f' font-family="{face}" font-weight="{weight}">{escape(str(value))}</text>')


def rect(x,y,w,h,fill=white,edge=hair,r=14):
    buf.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{edge}" stroke-width="1.6"/>')


def line(x,y,u,v,c=hair,w=2):
    buf.append(f'<path d="M{x},{y} L{u},{v}" stroke="{c}" fill="none" stroke-width="{w}"/>')


def down(x,y,v,c=teal):
    line(x,y,x,v-7,c,3)
    buf.append(f'<path d="M{x-8},{v-12} h16 l-8,12 z" fill="{c}"/>')


def circle(x,y,r,txt,fill=teal,fg=white):
    buf.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{ink}" stroke-width="1.5"/>')
    tx(x,y+9,txt,26,fg,weight=700,center=True)


def title(index,name,desc,h=1130):
    buf.clear()
    buf.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="title desc">')
    buf.append(f'<title id="title">{escape(name)}</title><desc id="desc">{escape(desc)}</desc>')
    rect(0,0,W,h,paper,paper,0)
    tx(40,46,'FABLE INQUIRY     /     ADA',19,teal,weight=700)
    tx(786,46,f'0{index} / 03',19,muted,weight=700)
    line(40,65,860,65,ink)
    tx(40,130,name,46,ink,serif=True)


def write(name,foot,h=1130):
    line(40,h-68,860,h-68)
    tx(40,h-30,foot,18,muted)
    buf.append('</svg>')
    (DEST/(name+'.svg')).write_text(chr(10).join(buf)+chr(10))

def member(values):
    shown = values['Q']
    title(1,'Inside one member of the ring',
          'Ada 3 receives the common outside signal and one binary pulse from Ada 1. Her current state and a fixed rule give the next state. Two outcomes are drawn from one replay.')
    tx(40,180,'In Colab, one Ada is one member. Here we follow Ada 3.',26,muted)
    tx(40,230,'WHAT ARRIVES AT STEP 20',19,teal,weight=700)
    for x,t,b in [(40,'Outside signal','1 for everyone'),(460,'Pulse from Ada 1','0 or 1 reaches Ada 3')]:
        rect(x,251,400,99)
        tx(x+22,290,t,23,muted)
        tx(x+22,328,b,26,ink,weight=700)
        down(x+200,350,391)
    rect(40,392,820,328,white,teal,21)
    tx(66,438,'ADA 3    /    Three things can change',26,teal,weight=700)
    state = [''.join(row[2] for row in v['state'][19]) for v in shown]
    assert state == ['110','110']
    for y,k,v in [(495,'Memory','1  (range 0 to 3)'),
                  (546,'Whom she hears','Two places back, Ada 1'),
                  (597,'Response setting','0  (the other setting is 1)')]:
        tx(67,y,k,24,ink,weight=700)
        tx(410,y,v,24,ink)
    line(66,623,833,623)
    tx(67,663,'The same fixed rule acts on the current state',24,muted)
    tx(67,695,'and the two incoming signals.',24,muted)
    for variant,v in enumerate(shown):
        pulse = int(v['arrivals'][19][2])
        s, p, r = [int(row[2]) for row in v['state'][20]]
        assert (pulse,s,p,r) == ((0,0,1,0),(1,1,0,0))[variant]
        x = 40+420*variant
        fg,bg = (teal,mint) if not variant else (rust,rose)
        down(x+200,720,769,fg)
        rect(x,770,400,162,bg,bg)
        tx(x+18,810,'Pulse '+str(pulse)+' arrives',27,fg,weight=700)
        tx(x+18,852,'Memory becomes '+str(s),24)
        tx(x+18,890,'Next hears Ada '+str(2-p),24)
        tx(x+18,918,'Response setting stays 0',20,muted)
    tx(40,989,'Different states. The same outgoing pulse.',28,ink,weight=700)
    tx(40,1030,'Memory 0 and 1 both send 0. Memory 2 and 3 both send 1.',24,muted)
    write('One-member','Eight members   •   Case 14958, history Q   •   Original and altered arrival histories')


def travel(values):
    title(2,'How far does one pulse travel?',
          'One altered delivery at step 17 affects the first member. In P nobody receives the changed pulse. In Q member 3 receives the difference at three later steps and changes neighbour.')
    tx(40,180,'At step 17 we reverse just the pulse arriving at Ada 1.',26,muted)
    tx(40,218,'Ada 8’s own pulse is unchanged in each comparison.',26,muted)
    for i,branch in enumerate(('P','Q')):
        a,b = values[branch]
        y = 255+330*i
        rect(40,y,820,302)
        fg = rust if i else teal
        tx(65,y+45,('P    Nobody listens to Ada 1','Q    Ada 3 listens to Ada 1')[i],29,fg,weight=700)
        tx(65,y+84,'Who receives from whom at steps 18, 19 and 20',22,muted)
        for t in range(17,20):
            assert [v['state'][t][1][:3] for v in (a,b)] == [('010','011')[i]]*2
            assert [int(v['pulses'][t][0]) for v in (a,b)] == [1-i,i]
        def route(x,z,up,colour=ink):
            yy = y+165
            if up:
                buf.append(f'<path d="M{x},{yy-34} C{x+90},{yy-84} {z-90},{yy-84} {z-5},{yy-37}" stroke="{colour}" stroke-width="3.8" fill="none"/>')
                buf.append(f'<path d="M{z},{yy-31} l-18,-2 8,-13 z" fill="{colour}"/>')
            else:
                line(x+35,yy,z-43,yy,colour,4)
                buf.append(f'<path d="M{z-35},{yy} l-14,-8 v16 z" fill="{colour}"/>')
        route(121,338,False)
        route(121,555,True)
        if i:
            buf.append(f'<path d="M338,{y+199} C425,{y+256} 685,{y+256} 765,{y+201}" stroke="{fg}" stroke-width="4.5" fill="none"/>')
            buf.append(f'<path d="M772,{y+196} l-18,2 8,13 z" fill="{fg}"/>')
        else:
            route(555,772,False)
        for x,j in zip([121,338,555,772],[8,1,2,3]):
            mark = j==1 or (j==3 and i)
            circle(x,y+165,33,j,fg if mark else soft,white if mark else ink)
        tx(65,y+277,('Ada 1 sends 0 instead of 1. No one receives the change.',
                       'Ada 3 gets 1 instead of 0 at each of these three steps.')[i],23,fg,weight=700)
    tx(40,941,'At step 21 in Q',27,ink,weight=700)
    tx(40,981,'Ada 3 now listens to Ada 2 instead of Ada 1. Both send 0.',24,muted)
    tx(40,1020,'Ada 3’s own outgoing pulse stays 0 in both histories.',24,muted)
    write('A-pulse','Arrows run from sender to listener. Four of the eight members are shown.')


def four(frames):
    title(3,'The other Ada has four sites',
          'One network contains four sites A, B, C and S. All six strengths are shown before B responds to C. Three repeated responses give a change of behaviour.')
    tx(40,180,'This is a separate experiment. The whole network is one Ada.',25,muted)
    tx(40,219,'She retains four firing results and six connection strengths.',25,muted)
    f = frames[6]
    assert f['prev']=='C' and f['active']=='BC'
    rect(40,258,820,395)
    tx(66,305,'ROUND 1    /    C just fired',22,teal,weight=700)
    pts = {'A':(112,390), 'B':(429,390), 'S':(112,577), 'C':(429,577)}
    places = dict(BA=(270,390),BS=(197,527),BC=(429,480),
                  AC=(197,440),CS=(270,577),AS=(112,480))
    for pair in f['start']:
        line(*pts[pair[0]],*pts[pair[1]],rust if pair=='BC' else hair,6 if pair=='BC' else 3)
    for pair, amount in f['start'].items():
        x,y = places[pair]
        rect(x-23, y-16, 46,32,white,white,3)
        tx(x,y+8,f'{amount:g}',22,rust if pair=='BC' else ink,center=True,weight=700)
    for key,pt in pts.items():
        on = key in f['active']
        circle(*pt,35,key,teal if on else soft,white if on else ink)
    for j,t in enumerate(['On this step B and C','fire together. Their','connection increases','from 0.5 to 1.5.']):
        tx(505,383+37*j,t,25,rust if j==3 else ink,weight=700 if j==3 else 400)
    tx(505,570,'Numbers show strengths',23,muted)
    tx(505,602,'before this step.',23,muted)
    tx(40,716,'B responds here when B–C is below B’s average.',27,ink,weight=700)
    for i,k in enumerate((6,16,26)):
        item = frames[k]
        b = item['start']
        mean = (b['BA']+b['BC']+b['BS'])/3
        act = 'B' in item['active']
        assert item['prev']=='C' and act == (b['BC']<mean)
        x=40+280*i
        rect(x,750,260,176,mint if act else rose,paper)
        tx(x+17,788,'Round '+str(i+1),22,muted)
        tx(x+17,828,'B–C    '+str(b['BC']),24)
        tx(x+17,862,f'Average    {mean:.2f}',23)
        tx(x+17,905,'B fires' if act else 'B is quiet',26,teal if act else rust,weight=700)
    tx(40,983,'B–C keeps growing. B’s other connections change too.',25)
    tx(40,1021,'Together they determine how B will respond to C next.',25)
    write('Four-sites','The same ten inputs repeat. These are the responses at step two of each round.')


if __name__ == '__main__':
    examples = group()
    member(examples)
    travel(examples)
    four(field_history())
    reader = Path(__file__).with_name('ada_members.html').read_text()
    for key, name in [('ONE','One-member'),('PULSE','A-pulse'),('FOUR','Four-sites')]:
        svg = (DEST/(name+'.svg')).read_text()
        svg = svg.replace('id="title"',f'id="title{key}"').replace('id="desc"',f'id="desc{key}"')
        svg = svg.replace('labelledby="title desc"', f'labelledby="title{key} desc{key}"')
        reader = reader.replace('@@'+key+'@@', svg)
    reader = reader.replace('@@LIFE@@', json.dumps(examples, separators=(',',':')))
    assert '@@' not in reader
    (DEST/'One-pulse-between-Adas.html').write_text(reader)
