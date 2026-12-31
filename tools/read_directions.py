"""Generate an offline reader. No numerical libraries, remote assets or browser requests."""
from itertools import pairwise
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT/'experiments'/'directions'/'evidence'
OUT = ROOT/'reports'/'relative-turn'/'Directions.html'
sys.path.insert(0, str(SRC))
from witness import drawings, check, induced, inputs, movements, edge


def load(name):
    return json.loads((SRC/(name+'.json')).read_text(encoding='utf-8'))


def same_heading():
    drawing = next(d for d in drawings() if d.name == 'same-1')
    name, points, a, b = inputs(drawing)
    adj, contacts = induced(drawing, points, 6)
    assert json.loads(json.dumps(check(drawing))) in load('witness')['cases']
    ways = list(movements(adj, points))
    order = sorted(contacts)
    words = [[i for i, c in enumerate(order) if c in w] for w in ways]
    assert len(ways) == 8 and all(len(w) == 38 for w in words)
    marks = [[order.index(c) for c in pair] for pair in (a, b)]
    uses = [[sum(m in w for m in pair) for pair in marks] for w in words]
    assert [sum(t == 1 for t, _ in uses), sum(u == 1 for _, u in uses)] == [4, 0]
    start = next(i for i, (t, _) in enumerate(uses) if t == 1)
    return dict(sites=sorted(points), links=order, marks=marks,
                words=words, uses=uses, start=start)


def turns():
    """Trace one of four journeys on each picture from the checked geometry."""
    trial = load('exchange')
    g = next(d for d in drawings() if d.name == 'fixed')
    ans = []
    for which, circuit in zip('AB', [g.outer[0], g.middle]):
        row = trial['films'][which]
        walk = circuit[:-1]
        n = len(walk)
        stages, q, count = [], 0, 0
        for t in range(33):
            x, y = p = walk[t % n]
            s, u = r = walk[(t+1) % n]
            if t:
                h, v = walk[(t-1) % n]
                q += (y-v)*(s-x)-(x-h)*(u-y)
                if [list(e) for e in edge(p, r)] in [
                        [list(e) for e in w] for w in inputs(g)[2 if which == 'A' else 3]]:
                    count += 1
            stages.append(dict(wire=[p, r], total=q, residue=q % 8, encounters=count))
            if str(t) in row['snapshots']:
                active = row['snapshots'][str(t)]
                z, = (state for d, state in active.items()
                      if trial['wires'][d] == [list(p), list(r)])
                assert z == [0, q % 8, None if t < 16 else False]
        assert count == 2
        assert all(st[1] == q % 8 for st in row['stops'].values())
        assert [s['encounters'] for s in stages] == [i//16 for i in range(33)]
        ans.append(dict(stages=stages, loop=walk,
                        outcomes=row['relative_transfer']['outcomes']))
    assert [row['stages'][12]['residue'] for row in ans] == [3, 7]
    return ans


def data():
    remote = load('remote')['results'][-1]
    assert remote['film'] == 'B' and remote['size'] == 268
    assert all(c['nearest'] == 4 for c in remote['first_contact'])
    return dict(scenes=load('action')['examples'], same=same_heading(),
                trips=turns(), remote=remote)


PAGE = r"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<title>Which directions look alike? · Fable</title>
<style>
*{box-sizing:border-box}
:root{--bg:#f5f4ee;--ink:#152f3a;--muted:#44616a;--edge:#c9d5d3;--sea:#006554;--accent:#b74012;--green:#d9f1e5;--orange:#ffbd7a;--red:#953419;--soft:#fff1dc}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.53 system-ui,sans-serif;letter-spacing:-.009em}
main{margin:auto;max-width:1080px;padding:24px 32px 48px}
header,footer,.line{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:6px 16px}
header{border-bottom:1px solid var(--edge);padding-bottom:13px}
small,.key,footer,figcaption{font-size:.89rem;color:var(--muted)}
h1,h2,h3,p,figure{margin:0}h1,h2{font-family:Georgia,serif;font-weight:500;line-height:1.08;letter-spacing:-.035em}
h1{font-size:clamp(2.4rem,5.5vw,4.3rem);margin:30px 0 14px}
h2{font-size:clamp(1.76rem,4vw,2.62rem);margin:8px 0 10px}
h3{font-size:1.13rem;line-height:1.28}
.tag{font-size:.78rem;letter-spacing:.13em;text-transform:uppercase;font-weight:760;color:var(--sea)}
p{max-width:78ch;margin-bottom:12px}.lead{font-size:1.17rem;max-width:66ch}
a{color:var(--sea);text-underline-offset:4px}
nav,.controls,.key{display:flex;align-items:center;flex-wrap:wrap;gap:9px 14px}
nav{font:600 .92rem system-ui;gap:10px 23px}
section{border-top:1px solid var(--edge);padding-top:23px;margin-top:28px;scroll-margin-top:5px}
.card{background:#fff;border:1px solid var(--edge);border-radius:17px;padding:20px 22px;margin:18px 0 12px;box-shadow:0 5px 13px #1f40470a}
.grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center;gap:24px}
.grid>*,.controls>*,.key>*{min-width:0}
.twin{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:13px}
.twin figure{border:1px solid var(--edge);border-radius:12px;background:#f8faf8;padding:14px}
.graph svg{width:100%;height:auto;display:block;margin:0 auto;max-height:275px;overflow:visible}
button,select,label.switch{display:inline-flex;align-items:center;gap:8px;background:white;color:var(--sea);border:1px solid #8ca8a6;font:620 .94rem/1.21 system-ui;border-radius:9px;cursor:pointer;padding:10px 14px;max-width:100%;min-height:44px}
button:hover,label.switch:hover,select:hover{border-color:var(--sea);box-shadow:0 0 0 1px var(--sea)}
button[aria-pressed=true],button.primary{color:white;background:var(--sea);border-color:var(--sea)}
.controls{gap:8px;margin:14px 0}input{accent-color:var(--sea);margin:0}input[type=checkbox]{height:18px;width:18px}
:focus-visible{outline:3px solid #eba400;outline-offset:3px}
.bar{display:flex;align-items:center;gap:14px;margin:8px 0 16px}.bar input{flex:1;width:80px;min-height:36px}
.answer{display:block;background:var(--green);border-radius:11px;padding:12px 15px;color:#074c41;margin:10px 0;font-weight:635}.off{background:var(--soft);color:#883315}
.key span{display:inline-flex;align-items:center;gap:7px}.key i{display:inline-block;width:13px;height:13px}
.early{border-radius:50%;background:#21445a}.late{border:2px solid #21445a}.key .used{width:24px;height:4px;background:var(--sea)}.key .mark{background:var(--orange);width:22px;border-radius:8px}
.reading{font-variant-numeric:tabular-nums;font-size:1.1rem;font-weight:680;color:var(--sea)}
.graph{overflow:hidden}.prompt{margin:16px 0 8px;font-weight:650}.rule{border-top:1px solid var(--edge);padding-top:14px;margin-top:16px}
.count{font-size:1.36rem;font-weight:710;font-variant-numeric:tabular-nums;line-height:1.16;margin:7px 0}
.note{font-size:.94rem;color:var(--muted)}.labels{display:flex;flex-wrap:wrap;gap:4px 24px}
.metrics{display:grid;grid-template-columns:1fr 1fr;gap:10px;font-size:.9rem}
.metrics>div{border-left:3px solid var(--edge);padding-left:10px}
table{border-collapse:collapse;width:100%;font-size:.94rem;font-variant-numeric:tabular-nums}
td,th{padding:10px 6px;border-bottom:1px solid var(--edge);text-align:center}th:first-child,td:first-child{text-align:left}
tr:last-child td{border-bottom:none}footer{padding-top:15px;margin-top:25px;border-top:1px solid var(--edge)}
@media(max-width:740px){body{font-size:16px}main{padding:17px 15px 44px}.grid{grid-template-columns:minmax(0,1fr);gap:9px}.card{padding:15px}.lead{font-size:1.08rem}nav{gap:10px 15px}.twin{gap:9px}.twin figure{padding:11px 9px}.graph svg{max-height:238px}.twin h3{font-size:1rem}.twin .graph svg{max-height:170px}.metrics{grid-template-columns:1fr}td,th{font-size:.84rem;padding:8px 4px}button,select,label.switch{font-size:.91rem;padding:9px 11px}.count{font-size:1.18rem}section{padding-top:18px}.key{gap:6px 12px}}
@media(max-width:365px){main{padding-left:10px;padding-right:10px}.card{padding:12px}.bar{gap:7px}.twin figure{padding:9px 7px}h1{font-size:2.24rem}}
</style></head>
<body><main id="start">
<header><span class="tag">Fable Inquiry &nbsp;·&nbsp; Ada</span><small>31 December 2026 &nbsp; / &nbsp; Offline</small></header>
<h1>Which directions look alike?</h1>
<p class="lead">Every light moved one place. Each destination was filled once. How much of the movement can Ada distinguish before she knows which light went where?</p>
<nav><a href="#square">01 &nbsp; A square</a><a href="#loops">02 &nbsp; Three loops</a><a href="#distant">A distant change</a><a href="#turn">03 &nbsp; Counting turns</a><a href="#pulse">04 &nbsp; A later pulse</a></nav>
<noscript>Open this file in a browser with JavaScript enabled to use the saved comparisons.</noscript>
<section id="square">
<span class="tag">01 &nbsp;·&nbsp; Two possible movements</span>
<h2>Can she single one out?</h2>
<p>One light started at the top left, another at the bottom right. They moved into the two empty corners. Try both possible movements. Then look at what the contacts can transmit.</p>
<div class="card">
 <div class="key"><span><i class="early"></i>Earlier</span><span><i class="late"></i>Later</span><span><i class="used"></i>Passing</span><span><i class="mark"></i>Marked</span></div>
 <div class="grid">
 <figure><div id="sqChart" class="graph"></div><figcaption>Letters show which places still look alike to Ada. We added the letters for the drawing.</figcaption></figure>
 <div>
 <h3>The same signal for right and down</h3>
 <p class="note">A plus means right or down. A minus means left or up. Read each step from the round point to the square one.</p>
 <div class="controls"><button id="horizontal">Horizontal</button><button id="vertical">Vertical</button><button id="actual">Ada’s output</button></div>
 <label class="switch"><input type="checkbox" id="oneMark">Distinguish the top contact</label>
 <output class="answer" id="sqResult" aria-live="polite"></output>
 <div id="sqWhy"></div>
 </div>
 </div>
</div>
<p>Exchanging the two destinations preserves every signal on the unmarked square. The drawing lets us see a difference which this sense does not supply. Marking one contact breaks that symmetry without changing either possible movement.</p>
</section>
<section id="loops">
<span class="tag">02 &nbsp;·&nbsp; Two marks pointing south</span>
<h2>Can just one be used?</h2>
<p>There are eight possible movements. We keep all the lights and all the movements fixed, and change which steps carry the two orange marks. Check where a dark line passes through orange.</p>
<div class="card">
<div class="line"><h3 id="loopTitle">The two outer loops</h3><span class="reading" id="num"></span></div>
<div class="controls"><button id="a">A · Separate loops</button><button id="b">B · Same loop</button></div>
<div id="longChart" class="graph"></div>
<div class="controls"><label for="zoom">View</label><select id="zoom"><option>Whole drawing</option><option>Left loop</option><option>Middle loop</option><option>Right loop</option></select></div>
<div class="key"><span><i class="early"></i>Earlier</span><span><i class="late"></i>Later</span><span><i class="used"></i>Used</span><span><i class="mark"></i>Marked</span></div>
<div class="controls"><button id="prev">‹ Previous</button><button id="next">Next ›</button><button id="mixed">Show just one in A</button></div>
<output id="used" class="answer" aria-live="polite"></output>
<table aria-label="Number of movements by marks used"><thead><tr><th>Marks</th><th>Neither</th><th>One</th><th>Both</th></tr></thead>
<tbody><tr><td>A · Separate</td><td>2</td><td><strong>4</strong></td><td>2</td></tr><tr><td>B · Same</td><td>4</td><td><strong>0</strong></td><td>4</td></tr></tbody></table>
</div>
<p>On each loop, every other step is used. In B the marked steps are 16 apart, so they have to agree. In A the two loops can alternate independently. The short dead ends force their neighbours to pair with them. That prevents the lights on the loops from moving off them.</p>
<p class="note">The complete layout and the eight movements are ours to inspect. Ada has only local contacts. With horizontal and vertical reports, even adding the difference between a bend and a straight line leaves a counterpart for every local history in A and B. With right and down grouped together, she can separate the two marked sources, omit one and see whether the other remains possible.</p>
</section>
<section id="distant">
<span class="tag">A closer look &nbsp;·&nbsp; a larger version of B</span>
<h2>Can a distant report change the comparison?</h2>
<p>In the small example a direction signal already differs at the two starting places. Here each start has four steps above it before the first bend. We show those stretches of the 268-place arrangement side by side.</p>
<div class="card grid">
<figure><div id="cutDiagram" class="graph"></div><figcaption>The lower orange steps are the two marks. The upper contacts are the first to differ. A broken red line means the comparison no longer receives that contribution.</figcaption></figure>
<div>
<h3>Withhold a distant contribution</h3>
<div class="controls"><label class="switch"><input type="checkbox" id="cut1">First bend</label>
<label class="switch"><input type="checkbox" id="cut2">Second bend</label>
<button id="resetCut">Restore both</button></div>
<div id="contrast"></div>
<output id="cutResult" class="answer" aria-live="polite"></output>
<p class="note">Every wire remains in place. The comparison gives equal records the same rank. Each refinement uses many messages. The later pulse is present in each test.</p>
</div></div>
<p>We also changed the direction signals inside the comparison. Making just the bend signals agree delays the distinction by one refinement. Making the reports agree over both entire paths removes it. Exchanging the two sequences keeps it. Copying a whole sequence introduces a contradiction around this loop. That intervention cannot be a second real picture.</p>
</section>
<section id="turn">
<span class="tag">03 &nbsp;·&nbsp; A different sense</span>
<h2>One trip round or two?</h2>
<p>On this second drawing Ada distinguishes left from right at a bend. A signal starts along a marked step. It stops after entering a marked step twice more. It has no test for whether it has returned to its own starting point.</p>
<div class="card">
<div class="line"><label for="steps"><strong>Steps since launch</strong></label><output id="elapsed" class="reading"></output></div>
<div class="bar"><button id="back">− 1</button><input type="range" min="0" max="32" step="1" value="16" id="steps"><button id="ahead">+ 1</button></div>
<div class="controls"><button id="launch">Start</button><button id="meet">First encounter</button><button id="stop">Finish</button></div>
<div class="twin">
<figure><h3>A · Short loop</h3><div class="graph" id="short"></div><div id="smetrics" class="metrics"></div></figure>
<figure><h3>B · Long loop</h3><div class="graph" id="long"></div><div id="lmetrics" class="metrics"></div></figure>
</div>
<p class="note" style="margin-top:12px">One of four signals is shown in each film. The arrow is its current step. Both drawings show only the particular loop it follows. The scales differ. Faint lines have yet to be visited.</p>
<output id="encounter" class="answer" aria-live="polite"></output>
<p>Left adds one. Right subtracts one. Count round from 0 to 7, so one below 0 is 7. A whole circuit changes the total by four in one direction or the other. Two circuits return the counter to zero.</p>
<div class="rule">
<h3>Change just the stored turn count</h3>
<p class="note">At step 12, copy a count from the corresponding journey in the other film. Choose how many of the four journeys to change. The routes and duration stay fixed. The readings below are at the finish, independently of the slider above.</p>
<div class="controls"><label for="nSwap">Counts replaced</label><select id="nSwap"><option>0</option><option selected>1</option><option>2</option><option>3</option><option>4</option></select><label class="switch"><input type="checkbox" id="undo">Restore at step 20</label></div>
<div class="twin"><div id="sPulse"></div><div id="lPulse"></div></div>
<p class="note">Any one signal can allow the later pulse through. Every subset with the chosen number of changes gave the same result in these two films. The donor count came from a different physical wire.</p>
</div></div>
<p>In these examples both marks can be used together and both can be omitted. In the general case the operation also keeps the time role at the first encounter, and checks separately for compulsory and impossible steps.</p>
</section>
<section id="pulse">
<span class="tag">04 &nbsp;·&nbsp; Six places</span>
<h2>What determined the route?</h2>
<p>Three complete movements are possible here. Give the apparatus separate signals for up, down and horizontal. It builds a list of possible pairings between the groups of places it can distinguish. We supplied a convention to use the first pairing on the list.</p>
<div class="card grid">
<figure><div id="pulseGraph" class="graph"></div><figcaption>A dark line shows where the fresh pulse passes. The contacts were fixed before the pulse arrived.</figcaption></figure>
<div><h3>Change the retained pairing</h3>
<div class="controls"><label for="saved">Earlier calculation</label>
<select id="saved"><option>Original</option><option>Reversed signal order</option><option>Pairing alone replaced</option><option>Original restored</option></select></div>
<label class="switch"><input type="checkbox" id="later" checked>Send the later pulse</label>
<output class="answer" id="transmit" aria-live="polite"></output>
<p id="meaning"></p></div></div>
<p>The same contacts admit three possibilities. A rule of ordering supplied by us can determine which becomes effective without telling Ada what actually moved.</p>
</section>
<footer><span>Replays from the direction study · Works offline</span><a href="#start">Back to top ↑</a></footer>
</main>
<script>
"use strict"
const D=@@DATA@@, q=id=>document.getElementById(id)
const ink="#21445a",sea="#006554",orange="#ffb668",rust="#ab3d13",pale="#c5d1d5"
const svg=(w,h,title,art)=>`<svg role="img" aria-label="${title}" viewBox="0 0 ${w} ${h}">${art}</svg>`
function line([x,y],[a,b],colour,width,extra=""){
 return `<line x1="${x}" y1="${y}" x2="${a}" y2="${b}" stroke="${colour}" stroke-width="${width}" stroke-linecap="round" ${extra}/>`
}
const dot=([x,y],r,c,extra="")=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${extra}/>`
const label=([x,y],t,c,size)=>`<text x="${x}" y="${y}" font-size="${size}" font-weight="700" text-anchor="middle" dominant-baseline="central" fill="${c}">${t}</text>`
function place([x,y],early,r){
 return early?dot([x,y],r,ink):`<rect x="${x-r}" y="${y-r}" width="${2*r}" height="${2*r}" fill="white" stroke="${ink}" stroke-width="${r>.4?2:.068}" rx="${r/6}"/>`
}
function pressed(ids,k){ids.forEach((id,i)=>q(id).setAttribute("aria-pressed",String(i===k)))}
function state(id,yes,msg){
 let el=q(id)
 el.className="answer"+(yes?"":" off")
 el.textContent=msg
}
function view(id,scene,w,title,square){
 const pts=scene.sites.map(([x,y])=>[square?x*156+64:x*108+86,square?y*156+47:y*94+31])
 let art=""
 for(let i=0;i<scene.links.length;i++){
  const [u,v]=scene.links[i],p=pts[u],r=pts[v]
  let yes=w[i]==="1"
  if(scene.marks.includes(i))art+=line(p,r,orange,18,'data-mark="'+i+'"')
  art+=line(p,r,yes?sea:pale,yes?7:3,yes?'data-route="'+i+'"':'')
  if(square){
   const [x,y]=[(p[0]+r[0])/2,(p[1]+r[1])/2],s=scene.signs[i]
   art+=label([x+(p[0]===r[0]?(x>140?24:-24):0),y+(p[1]===r[1]?(y>110?22:-22):0)],s>0?"+":"−",ink,25)
  }
 }
 pts.forEach((p,i)=>{
  let early=i<pts.length/2
  art+=place(p,early,square?18:12)
  if(square)art+=label(p,String.fromCharCode(scene.classes[i]+65),early?"white":ink,17)
 })
 q(id).innerHTML=svg(284,250,title,art)
 q(id).dataset.bits=w
}
let mode=2
function showSq(){
 const marked=q("oneMark").checked
 const item=D.scenes[marked?"marked_square":"square"]
 const w=mode===2?item.pulse_0_1[1]:item.movements[mode]
 view("sqChart",item,w,"Two early and two late corners. "+(mode===2?(marked?"Pulse passed":"Pulse blocked"):(mode?"Vertical movement":"Horizontal movement")),true)
 pressed(["horizontal","vertical","actual"],mode)
 const group=marked?"The later corners now have different labels. Either movement can be transmitted.":
 "Both later corners have the same label. Giving both the same treatment rules out sending on just one of the two movements."
 state("sqResult",mode!==2||marked,mode===2?(marked?"The pulse passes along the horizontal pair.":"The pulse is withheld on all four contacts."):"One of two possible movements.")
 q("sqWhy").textContent=group+(mode===2?"":" This view shows a possibility we listed.")
}
;["horizontal","vertical","actual"].forEach((id,i)=>q(id).onclick=()=>{mode=i;showSq()})
q("oneMark").onchange=showSq
let film=0,m=D.same.start
function showLoop(){
 const data=D.same,used=data.words[m],marks=data.marks[film]
 let xy=([x,y])=>[x+11,y+1],art=""
 for(let i=0;i<data.links.length;i++){
  const [p,r]=data.links[i].map(xy)
  if(marks.includes(i))art+=line(p,r,orange,.71,'data-mark="'+i+'"')
  let yes=used.includes(i)
  art+=line(p,r,yes?sea:pale,yes ? .211 : .087,yes?'data-route="'+i+'"':'')
 }
 data.sites.forEach(p=>{art+=place(xy(p),(p[0]+p[1])%2===0,.174)})
 q("longChart").innerHTML=svg(30,10,`Movement ${m+1} with ${data.uses[m][film]} marked uses`,art)
 const rect=["0 0 30 10","0 0 6.5 6","10 0 10 8","23.5 4 6.5 6"][q("zoom").selectedIndex]
 const drawing=q("longChart").querySelector("svg")
 drawing.setAttribute("viewBox",rect)
 drawing.style.overflow="hidden"
 q("num").textContent="Movement "+(m+1)+" of 8"
 q("loopTitle").textContent=film?"The long middle loop":"The two outer loops"
 pressed(["a","b"],film)
 const n=data.uses[m][film]
 state("used",n===1,["Neither mark is used.","Just one mark is used.","Both marks are used."][n])
 q("used").dataset.n=n
}
q("zoom").onchange=showLoop
q("a").onclick=()=>{film=0;showLoop()}
q("b").onclick=()=>{film=1;showLoop()}
q("prev").onclick=()=>{m=(m+7)%8;showLoop()}
q("next").onclick=()=>{m=(m+1)%8;showLoop()}
q("mixed").onclick=()=>{q("zoom").selectedIndex=0;m=D.same.start;film=0;showLoop()}
function showRemote(){
 const bits=[q("cut1").checked,q("cut2").checked]
 const z=D.remote.withheld[Number(bits[0])+2*Number(bits[1])]
 let art=""
 D.remote.first_contact.forEach((c,i)=>{
   const x=[104,222][i], base=D.remote.marks[i][0], vertical=base[1]-c.points[0][1]
   const turn=40*(c.points[1][0]-base[0])
   const signs=c.sign>0?"+":"−"
   art+=line([x,42],[x+turn,42],bits[i]?rust:sea,4,bits[i]?'stroke-dasharray="5 7"':"")
   art+=place([x+turn,42],false,6)
   art+=label([x+(turn/2),19],bits[i]?"×":signs,bits[i]?rust:sea,22)
   for(let j=0;j<=vertical;j++){
     let p=[x,42+38*j],r=[x,p[1]+38]
     if(j===vertical)art+=line(p,r,orange,17)
     art+=line(p,r,j===vertical?ink:sea,3)
     art+=label([x+(i?20:-20),p[1]+19],j%2?"−":"+",ink,16)
     art+=place(p,j%2===0,7)
     if(j===vertical)art+=place(r,false,7)
   }
   art+=label([x,260],i?"Second":"First",ink,15)
 })
 q("cutDiagram").innerHTML=svg(326,278,"Two vertical paths and the bends four steps away",art)
 q("contrast").textContent=z.first===null?"The starting places keep the same rank.":"The starting places get different ranks after "+z.first+" refinements."
 state("cutResult",!z.lit,z.lit?"The pulse passes. This gives a false possibility.":"The pulse is blocked. Just one mark cannot be used.")
 q("cutResult").dataset.lit=String(z.lit)
}
q("cut1").onchange=q("cut2").onchange=showRemote
q("resetCut").onclick=()=>{q("cut1").checked=q("cut2").checked=false;showRemote()}
function trip(t,k){
 const item=D.trips[k], c=item.loop,n=c.length,frame=item.stages[t]
 const xs=c.map(p=>p[0]),ys=c.map(p=>p[1])
 const x0=Math.min(...xs),y0=Math.min(...ys)
 const size=Math.max(Math.max(...xs)-x0,Math.max(...ys)-y0)
 let pos=([x,y])=>[40+(x-x0)*190/size,40+(y-y0)*190/size]
 let art=""
 for(let i=0;i<n;i++){
   const x=pos(c[i]),y=pos(c[(i+1)%n])
   if(i%16===0)art+=line(x,y,orange,17)
   art+=line(x,y,t>i?sea:pale,t>i?5:3)
   if(t>i+n)art+=line(x,y,"white",1.8)
 }
 for(let i=0;i<n;i++)art+=dot(pos(c[i]),3.25,ink)
 const [x,y]=frame.wire.map(pos),angle=Math.atan2(y[1]-x[1],y[0]-x[0])*180/Math.PI
 art+=`<g transform="translate(${(x[0]+y[0])/2} ${(x[1]+y[1])/2}) rotate(${angle})"><circle cx="0" cy="0" r="12" fill="white" stroke="${rust}" stroke-width="1.5"/><path d="M-6 -7 L8 0 L-6 7 L-3 0 Z" fill="${rust}"/></g>`
 const chart=q(k?"long":"short"), stats=q(k?"lmetrics":"smetrics")
 chart.innerHTML=svg(270,270,`At step ${t} with turn counter ${frame.residue}${k?" on a long loop":" on a short loop"}`,art)
 chart.dataset.position=frame.wire.flat().join(",")
 stats.dataset.count=frame.residue
 stats.innerHTML=`<div><small>Signed total</small><div class="count">${frame.total}</div></div><div><small>Stored count</small><div class="count">${frame.residue}</div></div>`
}
function jump(n){
 q("steps").value=n
 let t=+q("steps").value
 trip(t,0);trip(t,1)
 q("elapsed").textContent=t+" of 32"
 state("encounter",true,t===32?"Second encounter. A has made two circuits and B one. A finishes at 0 and B at 4.":t===16?"First encounter. In A the signal has come back to its first mark. In B it has reached the other mark.":t>16?"Both signals have met a marked step once since launch.":"Neither signal has yet entered another marked step since launch.")
}
q("steps").oninput=()=>jump(q("steps").value)
q("back").onclick=()=>jump(+q("steps").value-1)
q("ahead").onclick=()=>jump(+q("steps").value+1)
q("launch").onclick=()=>jump(0)
q("meet").onclick=()=>jump(16)
q("stop").onclick=()=>jump(32)
function change(){
 let num=q("nSwap").selectedIndex
 D.trips.forEach(({outcomes},i)=>{
   const row=outcomes[q("undo").checked?0:num], id=i?"lPulse":"sPulse"
   state(id,row.pulse_present,(i?"B · ":"A · ")+"Signals "+row.raised+" of 4. "+(row.pulse_present?"Pulse passes.":"Pulse blocked."))
   q(id).dataset.raised=row.raised
 })
}
q("nSwap").onchange=q("undo").onchange=change
function send(){
 const s=D.scenes.turned_ladder,p=Number(q("later").checked),i=q("saved").selectedIndex
 const word=s[["pulse","reversed","substituted","restored"][i]+"_0_1"][p]
 view("pulseGraph",s,word,"Later pulse along the saved contacts",false)
 state("transmit",Boolean(p),p?"The pulse passes along the "+(word===s.pulse_0_1[1]?"original":"second")+" route.":"No pulse was sent. All contacts remain quiet.")
 q("meaning").textContent=["The original grouping and convention are in place.","The signals have the same meanings. We reversed the order used to list them.","The ordinary reports remain. Only the retained pairing was replaced by the one from the reversed order.","Restoring the old pairing brings back its effect whenever the pulse is sent."][i]
}
q("saved").onchange=q("later").onchange=send
showSq();showLoop();showRemote();jump(16);change();send()
</script></body></html>
"""


def render():
    return PAGE.replace('@@DATA@@', json.dumps(data(), separators=(',', ':')))


if __name__ == '__main__':
    OUT.write_text(render(), encoding='utf-8')
    print(OUT.name, OUT.stat().st_size)
