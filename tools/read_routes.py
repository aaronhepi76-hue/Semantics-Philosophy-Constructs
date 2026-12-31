"""Offline guide to four saved comparisons. Run with python3 -ISB tools/read_routes.py."""
from itertools import permutations
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT/'experiments'/'local-permissions'/'evidence'
OUT = ROOT/'reports'/'without-a-start'/'Routes.html'


def load(name):
    return json.loads((SRC/(name+'.json')).read_text(encoding='utf-8'))


def joint(row):
    def edge(s):
        a, b, x, y = map(int, re.findall(r'-?\d+', s))
        return [[a, b], [x, y]]

    return dict(links=sorted(edge(key) for d in row['step_copies'].values() for key in d),
                marked=list(map(edge, row['marked_steps'])),
                sites={p: kind for kind, values in row['point_copies'].items() for p in values},
                counts=list(row['by_mark_count'].values()),
                ways=[dict(steps=list(map(edge, w['steps'])), count=w['marked'])
                      for w in row['all_movements']])


def data():
    shared = load('projection')
    camera = load('physical')['films']
    a = camera['A']
    links = [[x, y] for x in a['early'] for y in a['late']
             if abs(x[0]-y[0])+abs(x[1]-y[1]) == 1]
    moves = [list(map(list, zip(a['early'], p))) for p in permutations(a['late'])
             if all(e in links for e in map(list, zip(a['early'], p)))]
    assert len(moves) == a['movements'] == 9
    assert [e for e in links if all(e not in m for m in moves)] == a['blocked']
    paired = [joint(shared['connected_'+k]) for k in 'AB']
    assert all(len(row['ways']) == 8 for row in paired)
    fields = {k: {key: a['interruptions'][k][key]
                  for key in ['blocked', 'changed_C', 'changed_delivery', 'changed_output']}
              for k in ['lower_Z', 'lower_absent', 'swap_Z', 'swap_C']}
    fields['ordinary'] = dict(blocked=a['blocked'], changed_C=[], changed_delivery=0, changed_output=0)
    case = load('cause')['checks'][1]
    assert case['rule'] == 'permanent'
    return dict(links=links, moves=moves, pair=paired, status=case, baseline=a['C'],
                fields=fields, waiting=load('waiting'), sign=load('sign'))


PAGE = r"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<title>Which paths stay open? · Ada</title>
<style>
:root{--paper:#faf7ef;--ink:#102f36;--tone:#45646b;--sea:#09675d;--blue:#225574;--rust:#ae392c;--warm:#efb941;--line:#cbd7d0;--white:#fffffb}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.52 system-ui, sans-serif}
main{max-width:1016px;margin:auto;padding:24px 30px 56px}a{color:var(--sea);text-underline-offset:.19em}
h1,h2{font-family:Georgia,serif;font-weight:normal;line-height:1.04;text-wrap:balance;letter-spacing:-.026em}
h1{font-size:clamp(2.45rem,5.5vw,4rem);margin:24px 0 15px}
h2{font-size:clamp(1.85rem,3.6vw,2.42rem);margin:12px 0 14px}
h3,p{margin:0 0 14px}h3{font-size:1.08rem;line-height:1.25}
small,.data{font-size:.88rem;color:var(--tone);line-height:1.48}
.kicker{font-size:.76rem;letter-spacing:.095em;text-transform:uppercase;line-height:1.6;font-weight:760;color:var(--sea)}
header{padding:10px 0;border-bottom:1px solid var(--ink);display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap}
.intro{font:1.28rem/1.4 Georgia,serif;max-width:45rem}
nav,.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}nav{padding-top:4px;font-size:.92rem;column-gap:18px}
section{padding:26px 0 30px;border-bottom:1px solid #9aafa3}
.lede{max-width:49rem}strong{font-weight:690}
.split,.pair{display:grid;gap:14px;grid-template-columns:1fr 1fr;align-items:stretch;margin-top:15px}
.box{padding:20px;border-radius:15px;background:var(--white);border:1px solid var(--line);min-width:0}
aside.box{display:flex;flex-direction:column;justify-content:center}
.chart{display:flex;align-items:center;justify-content:center;min-height:2rem}
.chart svg{width:100%;max-width:365px;overflow:visible;display:block}
.pair .chart svg{max-width:425px}
button,select,label.tap{font:inherit;font-size:.94rem;font-weight:610;background:#fff;color:var(--sea);border:1px solid #7c9990;border-radius:9px;line-height:1.25;padding:.61em .8em;min-height:42px;max-width:100%;cursor:pointer}
button[aria-pressed=true]{background:var(--sea);color:white}
button:hover,select:hover,label.tap:hover{box-shadow:0 0 0 2px #87b1a2}
:focus-visible{outline:3px solid #f4a923;outline-offset:3px}label.tap{display:flex;align-items:center;gap:8px}input{accent-color:var(--sea);height:18px;width:18px;margin:0}
.note{margin:14px 0 0;padding:12px 14px;background:#eaf3ef;border-left:4px solid var(--sea);border-radius:0 8px 8px 0}
.result{font-family:Georgia,serif;font-size:1.3rem;line-height:1.27;margin-top:14px;color:#073d39}
.big{font-size:1.42rem;font-weight:670;color:var(--sea);font-variant-numeric:tabular-nums}
.key{display:flex;gap:10px 18px;align-items:center;flex-wrap:wrap;color:var(--tone);font-size:.88rem}
.key span{display:flex;align-items:center;gap:6px}.key i{display:block;width:14px;height:14px}
.early{border-radius:50%;background:var(--blue)}.late{background:white;border:2px solid var(--ink)}
.key .line{height:4px;width:20px;background:var(--sea)}.key .marked{background:var(--warm);height:10px;border-radius:4px}
hr{width:100%;border:0;border-top:1px solid var(--line);margin:15px 0}
[hidden]{display:none}details{margin-top:12px}summary{cursor:pointer;color:var(--sea);font-weight:650}
details p{margin:12px 0 0}footer{padding-top:24px}#fieldChooser{width:100%}
@media(max-width:719px){main{padding:16px 15px 40px}.split,.pair{grid-template-columns:minmax(0,1fr)}
body{font-size:16px}.box{padding:15px}nav{column-gap:14px}.chart svg{max-height:300px}h1{margin-top:20px}
header{gap:0 12px}.intro{font-size:1.18rem}.pair .chart svg{max-height:250px}section{padding-top:20px}}
@media(max-width:370px){.box{padding:11px}button,select,label.tap{font-size:.87rem;padding:.58em .68em}}
</style></head>
<body><main>
<header><span class="kicker">Fable inquiry &nbsp; / &nbsp; Ada</span><span class="data">31 December 2026 &nbsp; · &nbsp; Offline study</span></header>
<h1>Which paths stay open?</h1>
<p class="intro">If one light could have moved to a place in the next picture, should Ada let its colour through? Follow one crossing, then try putting two steps together.</p>
<nav><a href="#crossing">One crossing</a><a href="#earlier">What caused it?</a><a href="#together">Two steps</a><a href="#waiting">Waiting</a><a href="#sign">A negative number</a></nav>
<noscript>Turn on JavaScript for the controls. All records are stored in this file.</noscript>
<section id="crossing">
<div class="kicker">01 &nbsp; / &nbsp; Two pictures, shown together</div>
<h2>Why can’t the red light cross?</h2>
<p class="lede">Read each circle as a light in the first picture. Each square is a light in the second. Every circle has to reach one adjacent square. Every square must receive exactly one circle. A line is an available contact. Try every complete movement.</p>
<div class="key"><span><i class="early"></i>Earlier</span><span><i class="late"></i>Later</span><span><i class="line"></i>In this movement</span><span><i class="line marked"></i>Crossing</span></div>
<div class="split">
<div class="box">
<div class="chart" id="one"></div>
<div class="row" style="justify-content:space-between"><button id="mPrev">Previous</button><strong id="mov"></strong><button id="mNext">Next</button></div>
<p class="note">The red circle and the square labelled V touch. Yet none of the nine movements uses that crossing. If red crossed, the three earlier lights on the left would have only two destinations left.</p>
</div>
<aside class="box">
<h3>What did this version of Ada keep?</h3>
<p>Each place changes a number in response to its neighbours. When the earlier number minus the later one falls to −15,552 or below, this rule closes the crossing for this pair of pictures.</p>
<label class="data" for="stage">Inspect a saved moment</label>
<select id="stage"></select>
<div class="result" id="numbers"></div>
<div id="gate" class="note" role="status"></div>
<hr>
<h3>Try changing the effect</h3>
<p class="data">Read the colour immediately at this moment. This is a test made on a copy. Ordinarily Ada waits until the calculation is over.</p>
<div class="row"><label class="tap"><input type="checkbox" id="erase">Erase prior closure</label>
<label class="tap"><input type="checkbox" id="competing">Make W red too</label></div>
<div class="result" id="arrive" role="status"></div>
<small id="pool"></small>
</aside></div>
<details><summary>What was supplied to Ada?</summary><p>The earlier and later roles, neighbours, one-to-one restriction, count of equal contacts, update rule, numerical limits and waiting period are supplied. The examiner drew the green movements. Ada never receives these drawings. At her ordinary read she allows all individual contributions that some whole movement could use. That is why W can contribute even in a green drawing where W goes elsewhere.</p></details>
</section>
<section id="earlier">
<div class="kicker">02 &nbsp; / &nbsp; A different construction</div>
<h2>What produced the closure?</h2>
<p class="lede">A second device uses pulses in a field of 284 sites. It counts neighbours and neighbours of neighbours. On these rectangles it also blocks the crossing. Change an earlier pulse or a stored response and follow what reaches V.</p>
<div class="split">
<div class="box">
<label class="data" for="fieldChooser">Use the same two pictures</label>
<select id="fieldChooser">
<option value="ordinary">Leave everything alone</option>
<option value="lower_Z">Suppress the pulse at R</option>
<option value="lower_absent">Suppress the silent site S</option>
<option value="swap_Z">Exchange R and S</option>
<option value="swap_C">Exchange U and W later</option>
</select>
<div class="chart" id="two"></div>
<div class="key"><span><i class="line marked"></i>Stored response</span><span>× &nbsp;Blocked step</span></div>
</div>
<aside class="box">
<div id="pulse" role="status"></div>
<hr><h3>Across all 64 colourings</h3>
<div><span class="big" id="inputs"></span> changed a contribution</div>
<div><span class="big" id="outputs"></span> changed the final colour signal</div>
<p class="note">Several sources can signal red to V. If one starts contributing and another already did, V can look just the same.</p>
</aside></div>
<details><summary>How do R, S, U and W enter?</summary><p>R has exactly two neighbours and each of them has at least three neighbours. S normally lacks that property. These sites can affect a later signal stored at their neighbours. U and W are two such neighbours. The letters belong to this diagram. No site has to recognise its letter. The device has separate wires for the two time roles and for local contacts.</p><p>Changing U and W directly can exchange the two permissions. Two other local rules would have done the same. Neither would respond to suppressing R. All three devices need not agree elsewhere. This pulse version misses the crossing between two joined unit squares.</p></details>
</section>
<section id="together">
<div class="kicker">03 &nbsp; / &nbsp; A limit of local reports</div>
<h2>Can exactly one gold step occur?</h2>
<p class="lede">There are eight movements on each side. The pictures exchange the earlier and later roles and put the two identical marks in different places. The green steps show one possible movement on each side.</p>
<div class="row">
<button id="jPrev">Previous</button><strong id="which"></strong><button id="jNext">Next</button>
<label class="tap"><input type="checkbox" id="types">Show local groups</label>
</div>
<div class="pair">
<div class="box"><h3>Marks on separate squares</h3><div class="chart" id="left"></div><div class="result" id="total0"></div><small>Exactly one in 4 of 8 movements.</small></div>
<div class="box"><h3>Marks on the middle loop</h3><div class="chart" id="right"></div><div class="result" id="total1"></div><small>Exactly one in 0 of 8 movements.</small></div>
</div>
<p class="note" id="groups">Every marked step can occur. Both can occur together. Both can be absent. The two cases differ over the one remaining possibility.</p>
<details><summary>Why can’t the sites tell them apart?</summary><p>Turn on the groups. Every letter occurs twice in each picture. Compare the two places labelled A with the two A places in the other drawing. They have the same time role, exactly the same kinds of neighbours and the same marks on their steps. This works for every letter. So if everyone starts with their time role, gets the same update rule and counts the reports arriving over these contacts, the correspondence persists after every round.</p><p>The geometry is visible to you. A site receives no headings, no names for the two marks, no letter and no green step. If a site received more, this argument might cease to apply.</p></details>
</section>
<section id="waiting">
<div class="kicker">04 &nbsp; / &nbsp; When can a site stop?</div>
<h2>What if nobody supplies a size bound?</h2>
<p class="lede">A step on a square can be used. Deep inside a long straight path, the middle step can be impossible. The ends cannot affect the middle until their signals reach it. There is a separate comparison in which the apparent exclusion is the premature one.</p>
<label class="data" for="size">Choose one of the checked lengths</label>
<div class="row"><select id="size"></select></div>
<div class="pair" id="limits"></div>
<p class="note">More rounds can settle each particular case. With no size bound or completion signal, these local reports cannot always tell a step when its answer is safe to make permanent. The first construction was given a bound.</p>
</section>
<section id="sign">
<div class="kicker">05 &nbsp; / &nbsp; Another picture</div>
<h2>Can a negative number belong to a possible step?</h2>
<p class="lede">Begin with a four-by-four square and remove the top-right and bottom-right corners. The earlier number at A ends up smaller than the later number at B. In the version that keeps a closure, their difference is −704. Does this mean A could never have moved to B?</p>
<div class="split"><div class="box">
<div class="chart" id="negative"></div>
<div class="row" style="justify-content:space-between"><button id="nPrev">Previous</button><strong id="nm"></strong><button id="nNext">Next</button></div></div>
<aside class="box"><h3 id="isUsed" role="status"></h3>
<p>Only one of the twelve movements uses the gold step. Every other contact is possible too. A rule that requires a positive number here would lose a genuine possibility.</p>
<button id="rare">Show the movement using A to B</button>
<p class="note">Increasing the precision of these two rules cannot remove this negative sign. The difference helps determine how to change the two numbers. Its sign alone does not settle whether the movement could occur.</p></aside>
</div></section>
<footer><small>Saved data from <strong>experiments/local-permissions</strong>. Each trial uses compulsory occupation and one-to-one movement. The rules do not establish which light actually went where. They make no inference about objects entering or leaving the camera.</small></footer>
</main>
<script>
"use strict";
const DATA=@@DATA@@,el=id=>document.getElementById(id)
const U=[2,2],W=[1,1],V=[1,2],R=[3,2],S=[1,0],bridge=[U,V], competing=[W,V]
const same=(a,b)=>String(a)===String(b)
const has=(xs,e)=>xs.some(x=>same(x,e))
const show=n=>n.toLocaleString("en-US").replace("-","−")
function graph(id,links,chosen,marks,opts={}){
 const sites=[...new Map(links.flat().map(p=>[String(p),p])).values()]
 const minX=Math.min(...sites.map(p=>p[0])),minY=Math.min(...sites.map(p=>p[1]))
 const unit=56,space=24
 const x=p=>space+unit*(p[0]-minX),y=p=>space+unit*(p[1]-minY)
 const width=space+Math.max(...sites.map(x)),height=space+Math.max(...sites.map(y))
 let g='<svg viewBox="0 0 '+width+' '+height+'" role="img" aria-label="'+opts.alt+'">'
 function line(e,stroke,thick,detail=''){
  g+='<line x1="'+x(e[0])+'" x2="'+x(e[1])+'" y1="'+y(e[0])+'" y2="'+y(e[1])+'" stroke="'+stroke+'" stroke-width="'+thick+'" stroke-linecap="round" '+detail+'/>'
 }
 for(const e of links)line(e,'#c4d0cf',2.6)
 for(const e of marks)line(e,'#efb941',14,'data-mark="'+e+'"')
 for(const e of chosen)line(e,'#09675d',6,'data-use="'+e+'"')
 for(const e of opts.closed||[]){
  let a=(x(e[0])+x(e[1]))/2,b=(y(e[0])+y(e[1]))/2
  g+='<g data-block="'+e+'" transform="translate('+a+' '+b+')"><circle r="10" fill="#fffffb"/><path d="M-5 -5L5 5M-5 5L5 -5" stroke="#ae392c" stroke-linecap="round" stroke-width="3"/></g>'
 }
 for(const p of sites){
  const early=links.some(e=>same(p,e[0])),red=has(opts.red||[],p),on=has(opts.glow||[],p)
  const label=(opts.names||{})[p]||""
  g+='<g transform="translate('+x(p)+' '+y(p)+')"><title>'+(early?'Earlier':'Later')+' ('+p+')</title>'
  if(on)g+='<circle r="19" fill="#efb941"/>'
  g+=early?'<circle r="13.5" fill="'+(red?'#ae392c':'#225574')+'"/>':'<rect x="-12" y="-12" width="24" height="24" rx="4" fill="white" stroke="#102f36" stroke-width="2.6"/>'
  if(label)g+='<text y=".345em" text-anchor="middle" fill="'+(early?'white':'#102f36')+'" font-family="system-ui,sans-serif" font-weight="700" font-size="15">'+label+'</text>'
  g+='</g>'
 }
 el(id).innerHTML=g+'</svg>'
}
const info=DATA.status
let m=0,j=1
el('stage').innerHTML=info.times.map((r,i)=>'<option value="'+i+'">'+['Beginning','Just before closure','Closure','One round later','Two rounds later','At rest'][i]+' · '+show(r[0])+'</option>').join('')
el('stage').selectedIndex=3
function main(){
 const [t,ends,diff,report,kept]=info.times[+el("stage").value], erasing=el("erase").checked
 const fresh=diff>info.close_if_difference_at_most,passes=fresh&&(kept||erasing),also=el("competing").checked
 graph("one",DATA.links,DATA.moves[m],[bridge],{red:also?[U,W]:[U],names:{[U]:"U",[V]:"V",[W]:"W"},alt:"Movement "+(m+1)+" of 9. The crossing never appears in green."})
 el("mov").textContent=(m+1)+" of 9"
 el("numbers").textContent="U "+show(ends[0])+" · V "+show(ends[1])+" · Difference "+show(diff)
 el("gate").textContent=kept?"The crossing is still open.":fresh?"The numbers alone permit it again. The earlier closure is still stored.":"These numbers trigger closure. Removing a previous closure would still leave this same trigger."
 if(!kept&&fresh&&erasing)el("gate").textContent="With the stored closure erased, the present numbers let red through again."
 el("arrive").textContent=passes?"U sends red to V.":"U does not send red to V."
 el("pool").textContent=also?"V receives red from W either way.":passes?"V receives red from U alone.":"V receives no red."
 el("arrive").dataset.red=String(passes);el("pool").dataset.red=String(passes||also)
}
function second(){
 const op=el("fieldChooser").value,r=DATA.fields[op]
 const glow=DATA.links.flat().filter(p=>has(DATA.baseline,p)!==has(r.changed_C,p))
 graph("two",DATA.links,[],[],{names:{[U]:"U",[V]:"V",[W]:"W",[R]:"R",[S]:"S"},glow,closed:r.blocked,alt:"Stored C responses and blocked steps. "+r.blocked.length+" blocked."})
 const messages={ordinary:"R gives an earlier pulse. U later stores the condition that helps block its own contribution to V. W can still contribute.",lower_Z:"R was active. Suppress its recall and U loses the stored response. The crossing opens. W can still contribute.",lower_absent:"S was already silent. The same attempt to suppress it leaves the whole field unchanged.",swap_Z:"Move the earlier response from R to S. Four later responses change. The crossing opens and W loses its route to V.",swap_C:"Exchange the later responses at U and W. Only those two responses change at this stage. The same two routes exchange as when R and S changed."}
 el("pulse").textContent=messages[op]
 el("inputs").textContent=r.changed_delivery;el("outputs").textContent=r.changed_output
}
function pairs(){
 el("which").textContent=(j+1)+" of 8"
 const types=el("types").checked
 DATA.pair.forEach((r,i)=>{
  const names={}
  if(types)for(let [coord,label] of Object.entries(r.sites)){
   names[coord.slice(1,-1)]="ABCDEFGH"[(label[0]==="p"?0:4)+Number(label[1])]
  }
  const way=r.ways[j],twice=way.count
  graph(["left","right"][i],r.links,way.steps,r.marked,{names,alt:"Movement "+(j+1)+". Uses "+twice+" of two marks."})
  el("total"+i).textContent=["Neither mark is used.","Exactly one mark is used.","Both marks are used."][twice]
 })
 el("groups").textContent=types?"Look at A. In both pictures, each A meets one B along a marked step, one D and one E. Every letter has this kind of agreement. Ada has no names for the two copies.":"Every marked step can occur. Both can occur together. Both can be absent. The two cases differ over the one remaining possibility."
}
const waiting=DATA.waiting
el("size").innerHTML=waiting.paths.map((r,i)=>'<option value="'+i+'">'+r.sites+' points on the path</option>').join('')
el("size").selectedIndex=2
function pause(){
 const i=+el("size").value,p=waiting.paths[i],l=waiting.ladders[i]
 el("limits").innerHTML='<div class="box"><h3>A premature yes</h3><div class="big">'+p.equal_through+' equal '+(p.equal_through===1?'round':'rounds')+'</div>On the square one of two movements uses the step. On this path of '+p.sites+' points the sole movement omits it. The first local difference arrives at round '+p.first_difference+'.</div><div class="box"><h3>A premature no</h3><div class="big">'+l.equal_through+' equal rounds</div>The link joining two perimeters is impossible. In a ladder of '+l.sites+' points, one of '+l.movements+' movements uses the corresponding link. The first local difference arrives at round '+l.first_difference+'.</div>'
}
el("mPrev").onclick=()=>{m=(m+8)%9;main()}
el("mNext").onclick=()=>{m=(m+1)%9;main()}
el("jPrev").onclick=()=>{j=(j+7)%8;pairs()}
el("jNext").onclick=()=>{j=(j+1)%8;pairs()}
for(const id of ["erase","competing","stage"])el(id).onchange=main
el("fieldChooser").onchange=second;el("types").onchange=pairs;el("size").onchange=pause
let n=0
function negative(){
 const s=DATA.sign,way=s.ways[n],taken=has(way,s.disputed)
 const [a,b]=s.disputed
 graph("negative",s.edges,way,[s.disputed],{names:{[a]:"A",[b]:"B"},alt:"Movement "+(n+1)+" of twelve. "+(taken?"Uses A to B.":"Does not use A to B.")})
 el("nm").textContent=(n+1)+" of 12"
 el("isUsed").textContent=taken?"This movement uses A to B.":"This movement leaves A to B out."
}
el("nNext").onclick=()=>{n=(n+1)%12;negative()}
el("nPrev").onclick=()=>{n=(n+11)%12;negative()}
el("rare").onclick=()=>{n=DATA.sign.ways.findIndex(row=>has(row,DATA.sign.disputed));negative()}
main();second();pairs();pause();negative()
</script></body></html>
"""


def render():
    return PAGE.replace('@@DATA@@', json.dumps(data(), separators=(',', ':')))


if __name__ == '__main__':
    OUT.write_text(render(), encoding='utf-8')
    print(OUT.name, OUT.stat().st_size)
