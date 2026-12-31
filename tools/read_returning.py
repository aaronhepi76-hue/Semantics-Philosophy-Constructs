"""Create the self-contained delayed-response reader from actual field visits."""
from pathlib import Path
import json
import sys

HOME = Path(__file__).resolve().parents[1]
BASE = HOME/'experiments'/'directed-return'/'evidence'
OUT = HOME/'reports'/'directed-return'/'A-direction.html'
sys.path.insert(0,str(BASE))

PAGE=r"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<title>Which place came next? · Fable Inquiry</title>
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

svg{display:block;margin:auto;width:100%;max-width:415px}
#display{position:relative}
#position{font-variant-numeric:tabular-nums;font-size:.87rem}
.reading{font-weight:700;color:var(--aqua)}
.dark .kicker{color:#a7d9cc}
.legend{font-size:.8rem;text-align:center;margin:0 auto .6rem;line-height:1.65}
.dot{display:inline-block;background:var(--aqua);height:.76em;width:.76em;border-radius:50%;margin:0 .24em;vertical-align:0}
.dot.gold{border-radius:15%;background:var(--lit)}
.dark button{background:transparent;color:inherit;border-color:#89b5ae;font-size:.85rem}
.dark button:hover{background:#24595a}
#start{color:var(--dark);background:var(--aqua);font-weight:700;min-width:4.5rem;border-color:var(--aqua)}
#controls{justify-content:center}
input[type=range]{width:100%;margin:.35rem 0 .6rem;accent-color:var(--aqua);cursor:pointer;min-height:24px}
#story{min-height:5.6em}
#series{font-variant-numeric:tabular-nums;letter-spacing:.01em}
.wrap{overflow-x:auto}
table{width:100%;border-spacing:0;text-align:left;white-space:nowrap;font-size:.88rem;font-variant-numeric:tabular-nums}
th{font-size:.82rem;color:var(--muted)}
td,th{padding:.55rem .48rem;border-bottom:1px solid var(--line)}
td:last-child,th:last-child{text-align:right}
#amount{font-size:1.9rem;font-family:Georgia,serif;line-height:1.1;margin:.7rem 0}
#signal{display:grid;gap:.85rem;grid-template-columns:repeat(3,1fr);text-align:center;margin:1.3rem 0}
.source{background:var(--soft);padding:.55rem 0;border-radius:.5rem;color:var(--ink);font-size:.82rem}
.source.silent{background:#eeefeb;color:#526464}
.source.stop{background:var(--pink);color:#993718}
.source b{display:block;font-size:1.5rem;margin-bottom:.05rem}
.verdict{color:var(--blue);font-weight:750;font-size:1.25rem}
.verdict.off{color:var(--warm)}
@media(max-width:780px){html{font-size:16px}.columns{grid-template-columns:1fr;gap:.8rem}section{padding:1.35rem 0}.card{padding:1rem}.kicker,header{font-size:.68rem}#story{min-height:0}h1{margin:.75rem 0}.intro{font-size:1rem}.chooser{display:grid;grid-template-columns:1fr 1fr;gap:0 .65rem}.chooser select{font-size:16px}.chooser .full{grid-column:1/-1}.card{margin-top:.35rem}}
@media(max-width:440px){button,.dark button{padding:.45rem .56rem}.card{padding:.9rem}.kicker,header{letter-spacing:.09em}.chooser{display:block}.chooser .choices button{flex:1}.row{gap:.32rem}.note{padding:.75rem}.legend{font-size:.73rem}.intro{margin-bottom:.7rem}}
@media(max-width:360px){header{font-size:.61rem}.card{padding:.75rem}.label,label{margin-top:.6rem}.choices{gap:.26rem}.choices button{min-width:2.15rem}.dark button{padding:.35rem .45rem}.fine{font-size:.8rem}}
@media print{body{width:auto}#controls,#seek{display:none}.dark{print-color-adjust:exact}section,.card{break-inside:avoid}}
</style>
</head>
<body>
<header><span>Fable Inquiry &nbsp; / &nbsp; Ada</span><a href="#timing">Which signal mattered? ↓</a></header>
<main>
<section id="ring">
<div class="kicker">01 &nbsp; After the pictures</div>
<h1>Which place came next?</h1>
<p class="intro">Two lights shift together. After the pictures are gone, one place fires, then its neighbours on both sides. The field can keep going in one direction. What happens if the place behind stays quiet?</p>
<div class="columns"><div>
<div class="chooser">
<div class="full"><label for="film">What happened before the display?</label>
<select id="film"><option value="right">0 and 1 lit, then 1 and 2</option><option value="left">3 and 4 lit, then 2 and 3</option><option value="synthetic">No film · two places marked</option></select></div>
<div class="full" id="countrow"><span class="label" id="waitLabel">Earlier returns of the two sides</span>
<div class="choices" aria-labelledby="waitLabel" role="group" id="wait"></div></div>
<div class="full"><label id="what" for="intervention">Change the response after 2 fires</label><select id="intervention"></select></div>
</div>
<div class="note" id="story" aria-live="polite"></div>
<p class="label">Middle responses in the displayed passage</p>
<p id="series"></p>
<p class="fine" id="alignment"></p>
</div>
<div class="card dark" id="display"><div class="row"><span class="kicker">Sixteen positions</span><span id="position"></span></div>
<svg role="img" viewBox="0 0 400 400" id="visual"></svg>
<div class="legend"><span class="dot"></span>Middle response &nbsp; <span class="dot gold"></span>Third response</div>
<input type="range" min="0" value="0" id="seek" aria-label="Block in the displayed passage">
<div id="controls" class="row">
<button type="button" id="first">First</button><button type="button" id="back">Back</button><button type="button" id="start">Play</button><button type="button" id="next">Next</button>
</div>
<p class="fine" id="pulse"></p>
</div></div>
<details><summary>What is a block? Why is there a wait?</summary>
<p>Earlier steady stimulation can keep a centre firing in alternation with its neighbours. Every time the two neighbours fire together one connection grows. For 0 and 1 shifting to 1 and 2, the centre is 1. The button marked 26 starts after 0 and 2 have returned together 26 times.</p>
<p>Then we repeat three visits, called a block. First we activate a site called a, which earlier fired with the first picture. Next we activate it again and allow all visual places to respond. This is the middle response. Last, we let all visual places respond to those pulses without forcing any site to fire. This is the third response.</p>
<p>Each display begins at the first block with only one visual site firing in the middle. We chose that starting point to make comparisons easier. The mechanism receives the same repeating contacts throughout. The diagram shows both successive responses on one ring. They happen at different times. You can inspect every visit in this passage below.</p>
</details>
<details id="all"><summary>All three visits of each displayed block</summary>
<div class="wrap"><table><thead><tr><th>Block</th><th>First</th><th>Middle</th><th>Third</th></tr></thead><tbody id="raw"></tbody></table></div>
<p class="fine">Letters denote the other sites that took part. A dash means no pulses. Block numbers count from the start of the repeating contacts.</p></details>
</section>
<section id="timing">
<div class="kicker">02 &nbsp; Holding the receiving place fixed</div>
<h2>Why did 3 have to wait?</h2>
<p class="intro">Start again from the shift of 0 and 1 to 1 and 2. Compare the third response of block eight. Every connection at place 3 has exactly the same value across these cases.</p>
<div class="columns">
<div>
<label for="cause">Deliveries to 3</label>
<select id="cause"></select>
<p class="note" id="meaning"></p>
<p class="fine">The input is the sum of contributions from the other sites that just fired. A positive total makes 3 fire. Zero is quiet. Withholding a delivery on a copy leaves the connections unchanged up to this response.</p>
</div>
<div class="card" aria-live="polite">
<div class="kicker">Who reached 3?</div><div id="signal"></div>
<div class="row"><div><div class="fine">Exact total input</div><div id="amount"></div></div><div class="verdict" id="verdict"></div></div>
</div></div></section>
<section>
<div class="kicker">03 &nbsp; A different use of the same change</div>
<h2>How long can the difference last?</h2>
<div class="columns"><div>
<p>Now leave out every third visit. Each time a visual place responds with a, that shared connection grows. This makes the next response to a harder. The newly lit place survives the others for one final response.</p>
<p>Throughout this comparison all visual positions receive the same intensity as one another. The longer the earlier pair kept returning, the longer it can take for this difference to appear. Once the pair has returned at least once, one repeating sequence eventually reveals the difference after any finite wait. No fixed number of visits can do so after every wait under these conditions.</p>
</div><div class="card">
<div class="kicker">Two visits to each block</div>
<div class="wrap">
<table><thead><tr><th>Earlier returns</th><th>Visits until 2 alone</th></tr></thead><tbody id="duration"></tbody></table>
</div>
<p class="fine">These counts come from the actual two-visit continuations for sixteen places. For this procedure from 26 returns onward, 25 additional returns add exactly four visits.</p>
</div></div>
</section>
<section><div class="kicker">04 &nbsp; What does this show?</div>
<h2>Where direction entered</h2>
<div class="columns"><div>
<p>We gave each site a way to respond and to change with other active sites. When two fire together, each gains one unit on the shared connection. When more join, each site divides its unit equally among the others. Firing alone leaves no such change.</p>
<p>We also gave the spatial arrangement, the starting strengths, the two picture times and the repeating contacts. The positions that continued were determined by the field. We identified their order.</p>
</div><div>
<p>The comparison without a film gives the field a starting place and a less responsive neighbour directly. The resulting pulses can agree with those after a shift. It takes more than a continuing sequence to establish that the field represented a moving object.</p>
<p>All examples here use the ideal preparation, fixed conditions and strengths that can increase without a limit. Neither the rate of the display nor the colour of a mark enters a site’s calculations.</p>
</div></div></section></main>
<footer><span>Computational Semantics &amp; Fable Inquiry · 31 December 2026</span><a href="#ring">Back to the ring ↑</a></footer>
<script>
'use strict'
const D=@@DATA@@,el=id=>document.getElementById(id)
let k=1,mo='base',h='right',pos=0,timer=null,bundle
const options=(node,list,selected)=>{
 node.replaceChildren(...list.map(([v,name])=>{
 const o=document.createElement('option')
 o.value=v;o.textContent=name;o.selected=v===selected;return o
 }))
}
const visible=arr=>arr.filter(v=>typeof v==='number'),nameOf=arr=>arr.length?arr.join(', '):'–'
const block=()=>bundle.rows[pos]
const dir=()=>h==='left'?-1:1
function point(i,r){
 let t=Math.PI*(i-1)/8
 return [200+Math.sin(t)*r,200-Math.cos(t)*r]
}
function draw(){
 const row=block(),m=visible(row[1]),r=visible(row[2])
 const peak=pos===bundle.rows.length-1
 let svg='<circle cx="200" cy="200" r="143" fill="none" stroke="#648d83" stroke-width="1.25"/>'
 for(let j=0;j<16;j++){
  let [x,y]=point(j,143),[tx,ty]=point(j,175)
  svg+=`<g data-site="${j}" data-middle="${m.includes(j)?1:0}" data-third="${r.includes(j)?1:0}">`
  if(m.includes(j))svg+=`<circle r="15" cx="${x}" cy="${y}" fill="#65e2be"/>`
  else svg+=`<circle r="10" cx="${x}" cy="${y}" fill="#103437" stroke="#91b2ab" stroke-width="1.6"/>`
  if(r.includes(j))svg+=`<rect x="${x-12}" y="${y-12}" width="24" height="24" rx="4" fill="#f8bc70"/>`
  svg+=`<text text-anchor="middle" x="${tx}" y="${ty+6}" font-size="17" fill="#f0f6f0">${j}</text></g>`
 }
 svg+=`<g text-anchor="middle"><text x="200" y="146" font-size="14" fill="#c1d7cf" letter-spacing="1">MIDDLE</text>
 <text x="200" y="188" fill="#65e2be" font-size="34" font-family="Georgia,serif">${nameOf(m)}</text>
 <text x="200" y="230" font-size="14" fill="#c1d7cf" letter-spacing="1">THIRD</text>
 <text x="200" y="270" fill="#f8bc70" font-size="34" font-family="Georgia,serif">${nameOf(r)}</text></g>`
 el('visual').innerHTML=svg
 let title='Block '+(pos+bundle.start)
 let spoken=title+'. Middle '+nameOf(m)+'. Third '+nameOf(r)+'.'
 el('visual').setAttribute('aria-label',spoken)
 el('position').textContent=title+' of '+(bundle.start+bundle.rows.length-1)
 el('seek').value=pos
 el('back').disabled=pos===0;el('next').disabled=peak;el('first').disabled=pos===0
 el('pulse').textContent=m.length?'Active visual places on the two successive visits. The first visit activates a alone.':'Visual places stay quiet from here under these contacts. Site a still receives its two signals.'
 if(peak)stop()
}
function stop(){
 clearInterval(timer);timer=null;el('start').textContent='Play'
}
function move(j){stop();pos=j;draw()}
el('start').onclick=()=>{
 if(timer){stop();return}
 if(pos===bundle.rows.length-1){pos=0;draw()}
 el('start').textContent='Pause'
 timer=setInterval(()=>{pos++;draw()},1100)
}
el('back').onclick=()=>move(pos-1)
el('next').onclick=()=>move(pos+1)
el('first').onclick=()=>move(0)
el('seek').oninput=e=>move(Number(e.target.value))
function choose(){
 stop();pos=0
 el('countrow').hidden=h==='synthetic'
 el('what').textContent=h==='synthetic'?'Which neighbour was marked?':'Change the response after 2 fires'
 el('wait').replaceChildren(...D.waits.map(v=>{
  let b=document.createElement('button');b.textContent=v;b.setAttribute('aria-pressed',k===v?'true':'false')
  b.onclick=()=>{k=v;choose()};return b
 }))
 const keys=h==='synthetic'?['named','reverse']:['base','without','partner',...(k===21&&h==='right'?['redirect']:[])]
 if(!keys.includes(mo))mo=keys[0]
 options(el('intervention'),keys.map(key=>[key,D.modes[key]]),mo)
 bundle=D.stories[h==='synthetic'?mo:h+'-'+k+'-'+mo]
 el('story').textContent=bundle.info
 el('alignment').textContent=(h==='synthetic'?'The two marks have been supplied.':'The first solitary visual middle occurred in block '+bundle.start+'.')+' Braces group simultaneous pulses. The diagram gives both later visits in each block.'
 el('series').textContent=bundle.rows.map(z=>visible(z[1])).map(j=>j.length>1?'{'+nameOf(j)+'}':j.length?String(j[0]):'quiet').join(' → ')
 el('seek').max=bundle.rows.length-1
 el('raw').innerHTML=bundle.rows.map((v,i)=>'<tr><td>'+(i+bundle.start)+'</td>'+v.map(s=>'<td>'+nameOf(s)+'</td>').join('')+'</tr>').join('')
 draw()
}
el('film').onchange=e=>{h=e.target.value;mo='base';choose()}
el('intervention').onchange=e=>{mo=e.target.value;choose()}
choose()
function compare(){
 let b=D.why[el('cause').value]
 el('signal').innerHTML=['a',2,0].map(s=>{
 let yes=b.sources.includes(s)
 return '<div class="source '+(yes?s===0?'stop':'':'silent')+'"><b>'+s+'</b>'+(yes?'Delivered':'Absent')+'</div>'
 }).join('')
 el('meaning').textContent=b.note
 el('amount').textContent=b.drive
 el('verdict').className=b.pulse?'verdict':'verdict off'
 el('verdict').textContent=b.pulse?'3 fires':'3 stays quiet'
}
options(el('cause'),D.why.map((d,i)=>[String(i),d.name]),'1')
el('cause').onchange=compare
compare()
el('duration').innerHTML=D.times.map(r=>'<tr><td>'+r[0].toLocaleString('en-US')+'</td><td>'+r[1].toLocaleString('en-US')+'</td></tr>').join('')
</script>
</body></html>"""

from passage import single,film,build,flow,prepare,direction
from shift import places,cut,blocks_to_event
from field import State

WAIT=(1,21,25,26,27,414)
MODES=dict(base='Leave both arrivals in place',without='Block the backward delivery once',
           partner='Give the forward place a different partner',
           redirect='Exchange two entries after the pair',
           named='Start 2 and suppress 1', reverse='Start 2 and suppress 3')


def active(t,state):
    return sorted(t.active(state).difference(t.V))+places(t.visible(state))


def passage_rows(t,first):
    rows=[[active(t,s) for s in first]]
    for reset,mid,last in flow(t,first[2],19):
        rows.append([active(t,s) for s in (reset,mid,last)])
        if not t.visible(mid):
            assert not t.active(last)
            assert mid.loads==reset.loads==last.loads
            return rows
    raise ValueError("No quiet ending")


def film_view(t,k,name,mode):
    right=name=='right'
    (o,i,u,x),a,b=film(16,1 if right else 3,1 if right else -1)
    index,reset,mid,third=single(t,a,b,k)
    assert u==2
    if mode in ('without','partner'):
        third=t.visit(mid,'p' if mode=='partner' else (),t.V,omit=('V2',t.V[i]))
    if mode=='redirect':
        third=direction(t,third,1,3)
    rows=passage_rows(t,(reset,mid,third))
    if mode=='without':
        note=f'Keep 2’s delivery to {x} but withhold it from {i}. Place {x} still fires, alone. It gains nothing, and the next block gives no visual pulse.'
    elif mode=='partner':
        note=f'Keep {i} quiet as before and force helper p to fire with {x} once. Now {x} gains a unit and continues. The helper is outside the ring.'
    elif mode=='redirect':
        note='After 1 and 3 fire, exchange their responses to a by editing four strengths on a copy. All visual links and row totals stay fixed. Now 1 continues instead of 3.'
    elif k==26:
        note=f'Place {x} continues. One block later, 2 returns alongside the next place. Compare 25 and 27 returns, where 2 stays quiet at that moment.'
    elif k==414:
        note=f'After a much longer wait a distant place can join the two neighbours. Here {o} also fires on the third visit after {x}.'
    elif k==21 and right:
        note='The same pair, 1 and 3, can be followed by either direction. Try exchanging their two entries after this pair and compare the next block.'
    else:
        note=f'Place 2 fires, then 1 and 3 both fire. Only {x} continues at the next middle visit. Change the earlier film and watch which one takes over.'
    return dict(start=index,rows=rows,info=note)


def data():
    t=build(16)
    stories={}
    for name in ('left','right'):
        for k in WAIT:
            for mode in ['base','without','partner']+(['redirect'] if name=='right' and k==21 else []):
                stories[f'{name}-{k}-{mode}']=film_view(t,k,name,mode)
    for seed,mode in ((1,'named'),(3,'reverse')):
        first=next(flow(t,prepare(t,2,[seed]),1))
        rows=passage_rows(t,first)
        assert rows==stories[('right' if seed==1 else 'left')+'-21-base']['rows']
        stories[mode]=dict(start=1,rows=rows,info='No lights moved. After equal stimulation, we made 2 responsive and '+str(seed)+' less responsive. This supplies the orientation. The displayed pulses match the corresponding film with 21 returns.')
    why=[]
    _,a,b=film(16,1,1)
    short,longer=[list(blocks_to_event(t,cut(t,a,b,k,False),3,12)) for k in (26,27)]
    def case(label,row,sources,note):
        table=row[1].loads
        arrived=State(sum(1<<t.ix[s if isinstance(s,str) else t.V[s]] for s in sources),table)
        assert arrived.loads[3]==longer[7][1].loads[3]
        why.append(dict(name=label,sources=sources,note=note,
                        drive=str(t.amount(arrived,'V3')),pulse=t.lit(t.visit(arrived,(),t.V),'V3')))
    case('26 returns · block 8',short[7],['a',2],'With 26 earlier returns there is no pulse from 0 here. The pulse from 2 is enough to let 3 fire.')
    case('27 returns · block 8',longer[7],['a',2,0],'Both a and 2 reach 3. This time 0 also reaches it. That extra arrival prevents a response.')
    case('27 returns · withhold 0 at block 8',longer[7],['a',2],'On a copy we interrupt just the delivery from 0 to 3. Place 3 now fires one block earlier.')
    case('27 returns · block 9',longer[8],['a',2],'In the ordinary run, 0 stops firing at this middle visit. Nothing at 3 had to change in the meantime.')
    case('27 returns · withhold 2 at block 9',longer[8],['a'],'Leave just the common site a. Place 3 stays quiet. The earlier arrival from 2 really mattered.')
    case('27 returns · withhold a at block 9',longer[8],[2],'The contribution from a is slightly negative. Place 3 still responds to 2 alone.')
    case('27 returns · give 0 in place of 2',longer[8],['a',0],'The same number of signals reach 3 as in ordinary block nine. Which signals reach it matters.')
    times=[]
    for k in (1,26,27,235,10000,10025):
        lines=list(blocks_to_event(t,cut(t,a,b,k,False),2,2000))
        assert t.visible(lines[-1][1])==4
        times.append([k,2*len(lines)])
    return dict(stories=stories,why=why,times=times,waits=WAIT,modes=MODES)


if __name__=='__main__':
    record=data()
    OUT.write_text(PAGE.replace('@@DATA@@',json.dumps(record,ensure_ascii=False,separators=(',',':')))+'\n')
    print(len(record['stories']),'passages,',len(record['why']),'deliveries')
