"""Create an offline reader. Every labelled path is taken from an actual D pulse."""
from pathlib import Path
import json
import sys

HOME = Path(__file__).resolve().parents[1]
BASE = HOME/'experiments'/'earlier-colour'/'evidence'
OUT = HOME/'reports'/'which-neighbour'/'Earlier-colours.html'
sys.path.insert(0,str(BASE))
from network import Ring, link, bits
from use import exchange, without
from comparison import colours


def measure(t,A,X,red,mode):
    state = dict(t.run(A,X,red,0 if mode=="early" else None))
    cut = state['initial' if mode=='early' else 'block1']
    if mode=='interrupt':
        assert X==21
        cut, drive = without(t,state['force1'],"F1-0","B1-2")
        assert drive==0
    if mode=='exchange':
        assert X in (21,84)
        flip = ("B1-2","B3-2") if X==21 else ("B3-2","B1-2")
        cut = exchange(t,cut,*flip)
    read,move,arrive = (t.enabled(s) for s in t.tail(cut))
    delivered = [[i,j,c] for i,j in t.E for c in "rb" if link('D',(i,j))+c in move]
    assert len(delivered)==len(move)
    assert {f'Y{j}{c}' for i,j,c in delivered}==arrive
    return dict(steps=delivered,actual=sorted(arrive),unavailable=sorted(s for s in read if s.startswith('B')))


def data():
    t=Ring(8)
    answers={}
    for gap in (6,4,2,0):
        X=85-(1<<gap)
        for red in colours(42):
            modes=['ordinary','early']
            if gap in (0,6):
                modes += ['exchange']
            if gap==6:
                modes += ['interrupt']
            for mode in modes:
                answers[f'{gap}-{red}-{mode}']=measure(t,42,X,red,mode)
    both={red:measure(t,170,85,red,'ordinary') for red in colours(170)}
    return dict(answers=answers,both=both)


PAGE=r"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Where did the red go? · Fable Inquiry</title>
<style>

:root{--paper:#f7f4ed;--card:#fffefa;--ink:#102f31;--muted:#456165;--blue:#006f68;--warm:#b64a23;--line:#c7d6ce;--soft:#e7f1eb;--pink:#f8e9df;--dark:#103437;--lit:#f8bc70;--aqua:#65e2be}
*{box-sizing:border-box}
html{background:var(--paper);color:var(--ink);font:17px/1.54 system-ui,-apple-system,sans-serif}
body{width:min(1060px,92%);margin:auto}
header,footer,.row{display:flex;align-items:center;justify-content:space-between;gap:.6rem;flex-wrap:wrap}
header{border-bottom:1px solid var(--ink);padding:1.5rem 0 .85rem}
.kicker,header{font-size:.74rem;font-weight:750;letter-spacing:.13em;text-transform:uppercase}
a{color:inherit;text-decoration:none}
a:hover{text-decoration:underline}
section{padding:2.1rem 0;border-bottom:1px solid var(--line)}
.kicker{color:var(--blue)}
h1,h2,h3{font-family:Georgia,"Times New Roman",serif;font-weight:normal;line-height:1.06;margin:.6rem 0 .75rem;letter-spacing:-.035em}
h1{font-size:clamp(2.45rem,6.2vw,4.7rem)}
h2{font-size:clamp(2rem,4.25vw,3.1rem)}
h3{font-size:1.55rem}
p{max-width:68ch;margin:.45rem 0 .9rem}
.intro{font-size:1.11rem;max-width:72ch}
.columns{display:grid;grid-template-columns:1fr 1.13fr;gap:clamp(1.25rem,4vw,3rem);align-items:start}
.columns>*{min-width:0}
.card{background:var(--card);padding:1.2rem;border:1px solid var(--line);border-radius:.9rem;margin-top:.65rem}
.dark{background:var(--dark);color:#f9f8f0;border:none}
.fine,footer{font-size:.85rem;color:var(--muted)}
.dark .fine{color:#c0d4cf}
.card>:last-child{margin-bottom:0}
.label,label{display:block;font-size:.86rem;font-weight:700}
label,.label{margin:1rem 0 .4rem}
button,select{cursor:pointer;color:inherit;border-radius:.45rem;background:var(--card);border:1px solid #78938e;min-height:44px;padding:.45rem .8rem;font:inherit;font-size:.95rem}
select{width:100%}
button:hover,select:hover{border-color:#19525a;background:#e0f0e8}
button[aria-pressed=true],.solid{background:var(--dark);color:white;border-color:var(--dark)}
.solid:hover{color:var(--dark)}
button:focus-visible,select:focus-visible,input:focus-visible,summary:focus-visible,a:focus-visible{outline:3px solid #dd8144;outline-offset:3px}
button[disabled]{opacity:.42;cursor:default}
.choices{display:flex;gap:.32rem;flex-wrap:wrap}
.choices button{min-width:2.55rem}
details{margin:1.1rem 0 0;font-size:.91rem}
summary{font-weight:700;cursor:pointer}
.note{margin-top:1.05rem;border-left:.22rem solid var(--blue);background:var(--soft);padding:.8rem 1rem;font-size:.94rem}
footer{padding:1rem 0 2.2rem}


:root{--red:#b43025;--sky:#1957a0}
.cols{display:grid;grid-template-columns:minmax(230px, .85fr) 1.15fr;gap:1.8rem;align-items:start}
.cols>*{min-width:0}
.choices button{flex:1;font-variant-numeric:tabular-nums;white-space:nowrap}
[data-colour=r]{color:var(--red);border-color:var(--red)}
[data-colour=b]{color:var(--sky);border-color:var(--sky)}
button[data-colour=r]:hover{background:#f9e4da}
button[data-colour=b]:hover{background:#e2eeff}
.card{margin-top:1rem}
#chart{width:100%;display:block;margin:.2rem auto 1rem}
.dark .kicker{color:var(--aqua)}
.received{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.45rem;text-align:center}
.result{border-radius:.5rem;background:#eaf0e8;color:var(--ink);padding:.35rem .05rem;display:grid}
.result span{font-size:.86rem}
.result b{font-size:1rem}
.result b[data-c=r]{color:var(--red)}
.result b[data-c=b]{color:var(--sky)}
.result b[data-c=none]{font-weight:400;color:#60736a}
#reason{min-height:6rem}
.strip{display:flex;align-items:center;gap:.7rem;margin:.5rem 0}
.strip b{min-width:3.25rem;font-variant-numeric:tabular-nums}
.strip div{display:flex;flex-wrap:wrap;gap:.5rem}
.unit{font-size:.9rem;background:var(--soft);border-radius:6px;padding:.22rem .52rem;font-weight:550}
h2{font-size:clamp(1.9rem,4.3vw,3.1rem)}
@media(max-width:800px){html{font-size:16px}.cols{grid-template-columns:1fr;gap:.4rem}.card{margin-top:.45rem}header,.kicker{font-size:.68rem;letter-spacing:.08em}section{padding:1.45rem 0}.intro{font-size:1.03rem}#reason{min-height:0}}
@media(max-width:460px){.card{padding:.82rem}.received{gap:.25rem}.result b{font-size:.92rem}.choices button,.choices button[data-colour]{padding:.48rem .22rem;font-size:.89rem;min-width:2.2rem}select{font-size:.92rem;padding:.48rem .4rem}.strip{gap:.44rem}.strip div{gap:.3rem}.unit{font-size:.82rem;padding:.27rem .35rem}header{font-size:.61rem}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
</style></head><body>
<header><a href="#film">Fable Inquiry &nbsp; / &nbsp; Ada</a><a href="#more">Two possibilities ↓</a></header>
<main>
<section id="film">
<div class="kicker">01 &nbsp; The earlier colours</div>
<h1>Where did the red go?</h1>
<p class="intro">The first picture gives the colours. The second shows only where the lights are. Every light moves one place, and no two can arrive together. What makes an earlier colour affect one later place?</p>
<div class="cols"><div>
<div class="label" id="which">Change an early colour</div>
<div class="choices" id="colours" role="group" aria-labelledby="which"></div>
<div class="label" id="vacancy">Which later place stays dark?</div>
<div class="choices" id="gaps" role="group" aria-labelledby="vacancy"></div>
<label for="mode">Which contacts should take effect?</label>
<select id="mode"></select>
<div class="note" id="reason" aria-live="polite"></div>
<details><summary>What was supplied?</summary><p>There are eight positions on a ring. Here place 7 is dark in both pictures. A possible movement joins each earlier position to its two later neighbours. Ada gets opportunities to act on these connections, without being told which light went where.</p>
<p>In the first step, a place with only one possibility can block a competing movement. An early colour can then pass on a route left available. These stages are built from the same rule for firing and changing connections.</p></details>
</div>
<div class="card dark"><div class="kicker">Earlier picture</div>
<svg viewBox="0 0 428 225" role="img" id="chart"></svg>
<div class="kicker">Ada’s later colour responses</div>
<div class="received" id="answers"></div>
<p class="fine">The white circles above this row are the second picture. The coloured lines show which earlier contributions passed through. A broken grey line is an opportunity that was blocked.</p>
</div></div>
<p class="fine" id="details"></p>
</section>
<section>
<div class="kicker">02 &nbsp; What the interruption reveals</div>
<h2>Which route had to be ruled out?</h2>
<div class="cols"><div><p>Start with 1 blue, 3 red, 5 blue. Leave 6 dark. The only early light that can reach 0 is 1. So 1 cannot also reach 2. The only colour that can reach 2 comes from 3.</p>
<p>The site signalling that 3 must go to 2 has never fired when the red gets through.</p></div>
<div><p>Interrupt one signal in the apparatus. Place 1 can now also contribute to 2. Both colours get through. Exchange two responses on another copy, and only blue reaches 2. Neither edit describes another legal movement of these lights.</p><button id="reset" type="button">Return to this example ↑</button></div></div>
</section>
<section id="more">
<div class="kicker">03 &nbsp; Two possible movements</div>
<h2>What if no place stays dark?</h2>
<div class="cols"><div><p>Now 7 joins the earlier lights, and all four even places light up later. Either all move one way or all move the other. We have kept the colours out of the second picture.</p>
<div class="label" id="several">Change a colour in the first picture</div>
<div class="choices" id="others" role="group" aria-labelledby="several"></div></div>
<div class="card">
<div class="kicker">What can reach each later place?</div>
<div id="whole"></div>
<p class="fine">Each entry gives the earlier position and colour of one contribution. Each later place can receive two. They cannot be freely combined across the ring.</p></div></div>
<p>For example, 1 reaching 2 and 5 reaching 4 would leave no place for 3. The separate responses at 2 and 4 do not tell us that the two movements could happen together.</p>
</section>
<section>
<div class="kicker">04 &nbsp; What has been established?</div>
<h2>One use can change on its own</h2>
<div class="cols"><div><p>We can keep both pictures and all the earlier colours fixed. On a copy we change how two sites react to a later common signal. The source effective at 2 changes. What reaches 4 is preserved.</p></div><div><p>We chose the layout and timing. Before the final response, the field formed and used particular restrictions on transmission. Which physical movement actually occurred can remain unresolved. Even a successful transfer cannot distinguish moving lights from lamps switched to make the same pictures.</p></div></div>
</section></main>
<footer><span>Computational Semantics &amp; Fable Inquiry · 31 December 2026</span><a href="#film">Back to the pictures ↑</a></footer>
<script>
const data=__DATA__, $=id=>document.getElementById(id)
let gap=6,red=8,other=34,mode='ordinary'
const cName=c=>c==='r'?'Red':'Blue', pc=c=>c==='r'?'#ff9277':'#83cbff'
const hue=(m,i)=>m>>i&1?'r':'b'
const choices={ordinary:'Allow the usual change',early:'Read before blocking',interrupt:'Interrupt one blocking signal',exchange:'Exchange the routes into 2'}
const labels=['ordinary','early','interrupt','exchange']
function enable(sel,k,text,action){
 const b=document.createElement('button')
 b.textContent=text;b.onclick=action;b.type='button';b.dataset.key=k;$(sel).appendChild(b)
 return b
}
function colorButtons(id,marks){
 for(let i of marks)enable(id,i,'',()=>{if(id==='colours'){red^=1<<i;draw()}else{other^=1<<i;showCycle()}})
}
function refresh(id,m){
 for(let b of $(id).children){
  const i=Number(b.dataset.key),c=hue(m,i)
  b.textContent=i+' · '+cName(c);b.dataset.colour=c
  b.setAttribute('aria-label','Position '+i+' is '+cName(c)+'. Change colour.')
 }
}
function el(tag,s,txt){
 const elem=document.createElementNS('http://www.w3.org/2000/svg',tag)
 for(let [a,v] of Object.entries(s))elem.setAttribute(a,v)
 if(txt!==undefined)elem.textContent=txt
 $('chart').appendChild(elem)
}
const x=i=>31+61*i
function mark(i,y,col,ink,txt){
 el('circle',{cx:x(i),cy:y,r:23,fill:col,stroke:ink==='dim'?'#a0b8ad':'none','stroke-width':1.8})
 el('text',{x:x(i),y:y+1,'font-size':22,'font-weight':650,fill:ink==='dim'?'#bdccbd':ink,'text-anchor':'middle','dominant-baseline':'middle'},txt)
}
function draw(){
 refresh('colours',red)
 for(let b of $('gaps').children)b.setAttribute('aria-pressed',Number(b.dataset.key)===gap)
 const visible=labels.filter(m=>data.answers[gap+'-'+red+'-'+m])
 if(!visible.includes(mode))mode='ordinary'
 $('mode').replaceChildren(...visible.map(m=>new Option(choices[m],m)))
 $('mode').value=mode
 const a=data.answers[gap+'-'+red+'-'+mode]
 const explain=mode==='ordinary'?'Place '+gap+' is dark in the later picture. Try changing which place stays dark. Watch which lights now affect 2 and 4.':mode==='early'?'Each occupied end can still receive either early neighbour when both are present. No competing route has yet been blocked.':mode==='interrupt'?'The signal that normally stops 1 also reaching 2 is interrupted. Both 1 and 3 now contribute to 2. Nothing changes at 4.':'On this copy two responses to the common signal have been exchanged. The source for 2 changes, while the one for 4 stays fixed.'
 $('reason').textContent=explain
 $('chart').replaceChildren()
 const summary=a.steps.map(([i,j,c])=>i+' to '+j+' '+cName(c)).join(', ')
 $('chart').setAttribute('aria-label',summary)
 $('details').textContent='Earlier contributions reaching the later places include '+summary+'.'
 for(let i of [1,3,5])for(let j of [i-1,i+1]){
  const ok=a.steps.find(z=>z[0]===i&&z[1]===j)
  el('line',{x1:x(i),y1:42,x2:x(j),y2:182,stroke:ok?pc(ok[2]):'#92afa7','stroke-width':ok?5:2.5,'stroke-dasharray':ok?'none':'6 7'})
 }
 for(let i of [1,3,5]){
  let c=hue(red,i)
  mark(i,42,pc(c),'#0b2c30',i)
  el('text',{x:x(i),y:12,fill:pc(c),'font-size':16,'text-anchor':'middle'},cName(c))
 }
 el('text',{x:214,y:222,'font-size':15,'font-weight':700,'text-anchor':'middle',fill:'#daeee8'},'LATER PICTURE')
 for(let j of [0,2,4,6])mark(j,182,j===gap?'#103437':'#fffcf5',j===gap?'dim':'#0b2c30',j)
 $('answers').replaceChildren()
 for(let j of [0,2,4,6]){
  let col=['r','b'].filter(c=>a.actual.includes('Y'+j+c))
  let row=document.createElement('div');row.className='result'
  let name=document.createElement('span');name.textContent=j
  let tag=document.createElement('b');tag.dataset.c=col.length===2?'both':col[0]||'none'
  tag.textContent=col.length===2?'Both':col.length===1?cName(col[0]):'Quiet'
  row.append(name,tag);$('answers').appendChild(row)
 }
}
function showCycle(){
 refresh('others',other)
 $('whole').replaceChildren()
 for(let j of [0,2,4,6]){
  let row=document.createElement('div');row.className='strip'
  let mark=document.createElement('b');mark.textContent='At '+j
  let incoming=document.createElement('div')
  for(let [i,k,c] of data.both[other].steps){
   if(k!==j)continue
   let label=document.createElement('span');label.className='unit';label.dataset.colour=c;label.textContent=i+' · '+cName(c)
   incoming.append(label)
  }
  row.append(mark,incoming);$('whole').appendChild(row)
 }
}
for(let j of [0,2,4,6])enable('gaps',j,j,()=>{gap=j;draw()})
colorButtons('colours',[1,3,5]);colorButtons('others',[1,3,5,7])
$('mode').onchange=e=>{mode=e.target.value;draw()}
$('reset').onclick=()=>{gap=6;red=8;mode='ordinary';draw();$('film').scrollIntoView()}
draw();showCycle()
</script></body></html>
"""


def render():
    return PAGE.replace("__DATA__",json.dumps(data(),separators=(',',':')))


if __name__=="__main__":
    OUT.write_text(render(), encoding="utf-8")
