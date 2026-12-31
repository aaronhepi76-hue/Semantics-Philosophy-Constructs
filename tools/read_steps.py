"""Build an offline reader from the two ordinary receivers and the stream record."""
from pathlib import Path
import json
import re
import sys

root = Path(__file__).resolve().parents[1]
evidence = root/'experiments/movement-field/evidence'
folder = root/'reports/movement-field'
sys.path.insert(0,str(evidence))
from alternate import run, helpers
from ring import films, on, signal, sites, ordinary, follow
from history import turns


def two(film,start):
    n=8
    A,B,C,R,F,Y,W,Z=helpers(n)
    t=run(n,film,start)
    def vis(name):
        return [i for i in on(t[name]) if i<n]
    return dict(tags=''.join('A' if A in on(t['f'+str(k)]) else 'B'
                             for k in range(1,5)),
                waves=[vis('wave'+str(j)) for j in range(1,n)],
                apart=vis('apart'),gap=vis('gap'),pulse=int(Y in on(t['last'])),
                drive=str(signal(t['W'],Y)))


def one(c,condition):
    H,B,C,L,Y=sites(8)
    t=ordinary(8,(0,1,c,4))
    missed={'path':('visit3',2,3),'later':('visit4',H,4),
            'relay':('store',C,Y)}.get(condition)
    if missed:
        t.update(follow(8,t['cleared'],miss=missed))
    return dict(waves=[[i for i in on(t['visit'+str(j)]) if i<8] for j in range(1,8)],
                read=on(t['read']), stored=int(Y in on(t['store'])),
                last=int(Y in on(t['use'])))


def margins(r,darks):
    p=(0,0)+(2,1)*r+(None,)*darks
    front=[int(z[1]//3) for k,h,z in turns(102,p*100) if (k-1)%len(p)==0]
    assert len(front)==100 and front[0]==99
    return dict(length=len(p),values=front)


data=dict(two={''.join(map(str,f))+v:two(f,v) for f in films(8) for v in 'BA'},
          one={str(i)+v:one(i,v) for i in (3,5) for v in ('ok','path','later','relay')},
          timings=[margins(53,0),margins(53,2),margins(54,0)])
data['four']=json.loads((evidence/'history.json').read_text())['boundaries']['four_cases']
page=r'''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Which way together? · Three studies of a changing field</title>
<style>
*{box-sizing:border-box}
:root{--ink:#132f35;--soft:#466168;--line:#cedbd7;--ice:#e6f2ef;--dark:#064f50;--gold:#ffdd98;--alarm:#9d3c17;--pale:#ffefe4}
body{margin:0;color:var(--ink);background:#f5f5ef;font:17px/1.55 system-ui,sans-serif}
main{max-width:1060px;margin:auto;padding:32px 34px 65px}
h1,h2,h3,p{margin:0 0 .7em}h1,h2{font:normal 700 48px/1.04 Georgia,serif;letter-spacing:-.035em}
h2{font-size:30px}h3{font-size:18px}
p{max-width:79ch}button,select{font:inherit;color:inherit;line-height:1.32;border-radius:8px;border:1px solid #95ada8;background:white;min-height:42px;padding:9px 13px;cursor:pointer}
button:hover,select:hover{border-color:#136a69}button:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid #bb4c15;outline-offset:3px}
button[aria-pressed=true],.dark{background:var(--dark);color:#fff;border-color:var(--dark)}
button:disabled{opacity:.46;cursor:default}
header p{color:var(--soft);font-size:18px}
.hat{font:700 12px/1.4 system-ui;letter-spacing:.15em;text-transform:uppercase;color:var(--dark);margin-bottom:15px}
nav{border-top:1px solid #bdcfca;padding:17px 0;display:flex;gap:8px;flex-wrap:wrap}
nav button{font-weight:650;flex:auto}
section{background:white;border:1px solid var(--line);border-radius:16px;padding:26px}
[hidden]{display:none!important}
.cols{display:grid;grid-template-columns:minmax(260px,.95fr) 1.1fr;align-items:center;gap:26px}
figure{margin:0}
svg{width:100%;display:block;max-width:376px;margin:0 auto}
svg text{font-family:inherit;fill:var(--ink)}
.controls{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:14px 0}
.controls button,.controls select{font-size:16px;flex:1 1 auto}
small,.note,figcaption{color:var(--soft);font-size:15px;line-height:1.5}
.strong{color:var(--dark);font-weight:700}
.read{background:var(--ice);border-radius:10px;padding:15px 17px;margin:12px 0}
.read p:last-child{margin:0}.read strong{display:block;margin-bottom:5px}
.film{display:flex;align-items:center;gap:7px;margin:12px 0;flex-wrap:wrap}
.film b{font-size:24px;color:var(--ink);font-weight:700;min-width:46px;text-align:center;background:#f1f3ed;border-radius:9px;padding:5px 7px}
.film small{display:block;font-size:13px}
label{font-weight:650}select{max-width:100%}
input[type=range]{width:100%;accent-color:var(--dark);height:27px;cursor:pointer}
details{padding-top:17px;margin-top:19px;border-top:1px solid var(--line)}
summary{font-weight:650;cursor:pointer}
details p{margin-top:14px}
.hint{border-left:4px solid #be531c;padding:1px 0 1px 15px;margin-top:16px}
.legend{font-size:14px;display:flex;flex-wrap:wrap;justify-content:center;gap:5px 13px;color:#344e52}
.legend span{display:flex;align-items:center;gap:6px}
.swatch{height:14px;width:14px;display:inline-block;flex:none;border:1px solid var(--soft);border-radius:50%}
.blocked{border:2px solid var(--alarm);border-radius:3px;background:var(--pale)}
.seen{background:var(--dark);border-color:var(--dark)}
.now{background:var(--gold);border-color:#74540b}
.key{display:flex;align-items:center;gap:10px;justify-content:space-between}
.foot{margin:24px 0 0}
table{width:100%;border-collapse:collapse;text-align:left;font-size:16px}
th,td{padding:9px 6px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--soft)}
td:nth-child(1),td:nth-child(2){font-variant-numeric:tabular-nums}
.out{font:700 28px/1.3 Georgia,serif}
@media(max-width:760px){
main{padding:19px 13px 50px}section{padding:17px 14px}.cols{grid-template-columns:1fr;gap:18px}
body,header p{font-size:16px}nav button{font-size:15px;padding:9px 6px}
svg{max-width:306px}h1{font-size:38px}h2{font-size:26px}
.controls{margin:9px 0}.controls button,.controls select{padding:7px;font-size:15px}
table{font-size:14px}th,td{padding:8px 4px} .legend{font-size:13px}
}
</style></head>
<body>
<main>
<header><div class="hat">Fable inquiry &nbsp; / &nbsp; 31 December 2026</div>
<h1>Which way together?</h1>
<p>Four places light up in turn. We know they form two steps. Can the same site respond when those steps go the same way, wherever they start?</p></header>
<nav aria-label="Compare the studies">
<button id="tab0" onclick="show(0)">Two steps</button>
<button id="tab1" onclick="show(1)">One missing signal</button>
<button id="tab2" onclick="show(2)">When timing breaks</button>
</nav>
<section id="study0">
<h2>One pulse starts the alternation</h2>
<p>Two helpers, A and B, receive identical stimulation during every picture. One of them fires just before the pictures begin. Then they take turns firing with the light.</p>
<div class="cols">
<figure>
<svg id="chart" viewBox="0 0 340 328" role="img" aria-label="Activity on eight positions"></svg>
<div class="legend"><span><i class="swatch blocked"></i>Blocked</span><span><i class="swatch seen"></i>Reached</span><span><i class="swatch now"></i>Firing now</span></div>
<div class="key"><label for="step">After the four flashes</label><output id="pos" for="step"></output></div>
<input id="step" type="range" min="0" max="7" value="7" oninput="draw()">
<div class="controls"><button id="back" onclick="move(-1)">Earlier</button><button id="forward" onclick="move(1)">Later</button><button onclick="phase(0)">Start again</button></div>
<figcaption id="reach"></figcaption>
</figure>
<div>
<div class="hat">Picture order and active helper</div>
<div id="film" class="film"></div>
<div class="controls"><button onclick="flip(0)">Reverse first step</button><button onclick="flip(2)">Reverse second</button></div>
<div class="controls"><button onclick="rotate()">Rotate all</button><button onclick="shift()">Move second step</button></div>
<div class="controls"><label for="starter">First pulse</label><select id="starter" onchange="draw()"><option value="B">B before the film</option><option value="A">A before the film</option></select><button onclick="reset()">Reset</button></div>
<div class="read" aria-live="polite"><strong id="relation"></strong><p id="why"></p><p id="effect"></p></div>
<p class="note">The green panel reports the completed run. The slider shows how the response travels beforehand.</p>
</div></div>
<div class="hint">Try reversing only the second step. Then change which helper fires first. The path can change even when the final pulse stays the same.</div>
<details><summary>What lets the final site respond?</summary>
<p>The four flashes leave their marks. Two sites marked by A block propagation. Both sites marked by B start it. Any other position can respond to a neighbour once. Check whether any unblocked part was missed.</p>
<p>There is a catch. If the blocked sites are neighbours, there is just one open path. It will be filled even though the two steps oppose one another. So a separate response registers whether the blocked positions are apart. The final site Y fires only if the barriers are apart and no gap remains.</p>
<p>At this size the two helpers would also alternate without updates to their connections. Those updates leave the actual marks that the subsequent activity needs.</p>
<p>The field gets a prepared ring, an initial pulse and a fixed sequence of later contacts. The numbers, arrows and interpretation of the steps belong to us. Nothing here distinguishes moving objects from four independently switched lamps.</p></details></section>
<section id="study1" hidden>
<h2>A place that was never lit</h2>
<p>This earlier arrangement has five helpers. The first and fourth flashes mark places 0 and 4. They block an activity which begins at 1. Only the third flash changes place between the films. Watch whether site Y first responds with another helper, L, then whether it responds after the pause.</p>
<div class="cols">
<figure>
<svg id="single" viewBox="0 0 340 328" role="img" aria-label="Route and third picture"></svg>
<div class="legend"><span><i class="swatch blocked"></i>Outer marks</span><span><i class="swatch seen"></i>Reached</span><span><i class="swatch now"></i>Third flash</span></div>
<figcaption id="path" style="margin-top:13px"></figcaption>
</figure>
<div>
<label for="third">Which film?</label>
<div class="controls"><select id="third" onchange="one()"><option value="3">0 → 1 &nbsp; then &nbsp; 3 → 4</option><option value="5">0 → 1 &nbsp; then &nbsp; 5 → 4</option></select></div>
<label for="miss">Withhold one transmission</label>
<div class="controls"><select id="miss" onchange="one()"><option value="ok">All signals arrive</option>
<option value="path">From 2 to 3</option><option value="later">From H to 4 at the barrier</option><option value="relay">From C to Y after the path</option></select></div>
<div class="read" aria-live="polite"><strong id="signal"></strong><p id="late"></p><p id="outline"></p></div>
<p id="explain"></p></div></div>
<details><summary>Why change one transmission?</summary>
<p>With every transmission intact both films give exactly the same visits, 1, 2 and 3. Counting those visits cannot tell which film occurred. The mark from the third picture is at 3 in one and at 5 in the other.</p>
<p>H is a companion that fires throughout propagation. Without its arrival at 4 when the pulse reaches that barrier, the input from 3 can let 4 respond. C is the helper responding to a later visual return. The transmission from C to Y can change what occurs after all the visual pulses are gone.</p>
<p>The outer marks and the separate time slots were supplied here. The two-step study in the first tab uses a different preparation. The meanings of their last pulses also differ.</p></details></section>
<section id="study2" hidden>
<h2>One more repetition changes the result</h2>
<p>Keep showing one position at a time, with no later movement test. Begin with a B pulse. Repeat the pair 0, 1. Then show a single place x and finally place 3. Which helper fires with 3?</p>
<div class="cols">
<div>
<table><thead><tr><th>Pairs</th><th>x</th><th>A input</th><th>B input</th><th>Fires</th></tr></thead>
<tbody id="four"></tbody></table>
<p class="note">Five places. Inputs are shown in twelfths. A site fires above zero. At zero it stays quiet.</p>
</div>
<div><p>After 18 repetitions and x = 1, A fires twice in a row. Just counting the pulses would miss the change.</p><p>The last picture can even be dark. What the two helpers do on that contact depends on earlier activity.</p></div>
</div>
<hr style="border:0;border-top:1px solid #cedbd7;margin:20px auto">
<h2>Why picture 10,694?</h2>
<p>Use 102 places and a B pulse at the very beginning. Begin each block with 0, 0, followed by 53 repetitions of 2, 1. At the second zero, B receives one pulse from A and one from place 0. The strength of that last connection is rising just fast enough to cancel the combined effect.</p>
<div class="cols">
<div><label for="length">End each block with</label><div class="controls"><select id="length" onchange="clock()"><option value="0">Nothing extra</option><option value="1">Two dark pictures</option><option value="2">One extra pair 2, 1</option></select></div>
<div class="key"><label for="passes">Earlier blocks</label><output id="block" for="passes"></output></div>
<input id="passes" type="range" min="0" max="99" value="99" oninput="clock()">
<div class="controls"><button onclick="jump(0)">Start</button><button onclick="jump(98)">98 blocks</button><button onclick="jump(99)">99 blocks</button></div>
</div>
<div class="read" aria-live="polite"><div id="when" class="out"></div><strong id="margin"></strong><p id="next"></p></div>
</div>
<details><summary>What does the number tell us?</summary>
<p>The average across B’s connections affects each arriving pulse. A particular connection affects the pulse coming through it. Two past visits to different places can increase the average yet have different effects the next time 0 appears.</p>
<p>In this example the input to B at the second zero starts at 99 parts in 109. It loses one part with each whole block. We checked every other place in the sequence to rule out an earlier failure. An extra 2, 1 adds to the average without another visit to the problem position. Now the same input gains one part each time.</p>
<p>The result concerns exact arithmetic on connections that can keep growing. Whether anything continues to move is a separate issue.</p></details></section>
<p class="foot note">The three views use computed histories from isolated fields. No network or external libraries are needed. The pictures, the permitted movements and the checks were specified by the investigators.</p>
</main>
<script>
const data=__RECORD__;
const el=id=>document.getElementById(id);
const put=(id,s)=>el(id).textContent=s;
function show(k){
 for(let i=0;i<3;i++){
  el('study'+i).hidden=i!==k;
  el('tab'+i).setAttribute('aria-pressed',i===k?'true':'false');
 }
}
function around(i){const a=(i-2)*Math.PI/4;return [170+123*Math.cos(a),162+123*Math.sin(a)];}
function txt(x,y,s,size=15,other=''){
 return '<text x="'+x+'" y="'+y+'" text-anchor="middle" font-size="'+size+'" '+other+'>'+s+'</text>';
}
function ring(id,block,seen,active,tags,title,subtitle){
 let out='<circle cx="170" cy="162" r="123" stroke="#b4c7c2" stroke-width="4" fill="#fafbf7"/>';
 for(let i=0;i<8;i++){
  const [x,y]=around(i), hit=active.includes(i), passed=seen.includes(i), closed=block.includes(i);
  const fill=hit?'#ffdd98':passed?'#064f50':closed?'#ffefe4':'white';
  const border=closed?'#9d3c17':hit&&!passed?'#92640e':passed?'#064f50':'#95ada8';
  out+='<g data-index="'+i+'" data-closed="'+closed+'" data-active="'+hit+'" data-passed="'+passed+'">';
  if(closed)out+='<rect x="'+(x-21)+'" y="'+(y-21)+'" width="42" height="42" rx="9" fill="'+fill+'" stroke="'+border+'" stroke-width="2.5"/>';
  else out+='<circle cx="'+x+'" cy="'+y+'" r="21" fill="'+fill+'" stroke="'+border+'" stroke-width="'+(hit&&passed?5:2)+'"/>';
  const style='style="font-weight:700;fill:'+(passed&&!hit?'#fff':'#132f35')+'"';
  out+=txt(x,y+(tags[i]?1:6),i,18,style);
  if(tags[i])out+=txt(x,y+15,tags[i],12,style);
  out+='</g>';
 }
 el(id).innerHTML=out+txt(170,158,title,19,'font-weight="700"')+txt(170,181,subtitle,14);
 el(id).setAttribute('aria-label',title+'. '+subtitle+'. Marked barriers '+block.join(', ')+'. Reached '+(seen.join(', ')||'none')+'.');
}
let f=[0,1,3,4];
function flip(j){ [f[j],f[j+1]]=[f[j+1],f[j]];draw(); }
function rotate(){ f=f.map(x=>(x+1)%8);draw(); }
function shift(){
 do{f[2]=(f[2]+1)%8;f[3]=(f[3]+1)%8;}while(new Set(f).size!==4);
 draw();
}
function phase(k){el('step').value=k;draw();}
function move(inc){phase(+el('step').value+inc);}
function reset(){f=[0,1,3,4];el('starter').value='B';phase(7);}
function draw(){
 const h=data.two[f.join('')+el('starter').value];
 const k=+el('step').value, tags={};
 f.forEach((v,i)=>tags[v]=h.tags[i]);
 const blocked=f.filter((v,i)=>h.tags[i]==='A');
 const seen=h.waves.slice(0,k).flat(), active=k?h.waves[k-1]:[];
 const aligned=(f[1]-f[0]+8)%8===(f[3]-f[2]+8)%8;
 ring('chart',blocked,seen,active,tags,k?'Round '+k:'Before release',k?(active.length?'Pulsing at '+active.join(' and '):'No new pulse'):'Four marks');
 el('film').innerHTML=f.map((v,i)=>(i===2?' then ':i?' → ':'')+'<b>'+v+'<small>'+h.tags[i]+'</small></b>').join('');
 put('pos',k+' of 7');
 el('back').disabled=k===0;el('forward').disabled=k===7;
 put('reach',k?'Reached so far in this activity — '+seen.join(', ')+'.':'A blocks the two marked places. The B places will respond first.');
 put('relation',aligned?'Same direction':'Opposite directions');
 const gap=h.gap.length?'During propagation the response missed '+h.gap.join(', ')+'.':'Every unblocked place responded.';
 put('why',(h.apart.length?'The blocked places are apart. ':'The blocked places are neighbours. ')+gap);
 put('effect','Last input at Y is '+h.drive+'. '+(h.pulse?'Y fires and strengthens its connection to site F.':'Y stays quiet. Its connection to F gains nothing further on this last contact.'));
}
function one(){
 const c=+el('third').value, test=el('miss').value;
 const h=data.one[c+test], path=h.waves.flat();
 ring('single',[0,4],path,[c],{},'Third at '+c,path.includes(c)?'Reached':'Missed');
 put('path','Actual visits in order — '+path.join(' → ')+'.');
 put('signal',h.read.length?'Positions responding later — '+h.read.join(', '):'No visual position responds later');
 put('late',h.stored?'Y first fires with L. Their link gains one.':'Y stays quiet when L fires. Their link is unchanged.');
 put('outline',h.last?'After a pause, Y fires with H.':'After a pause, Y stays quiet.');
 put('explain',test==='ok'?'Compare both films. The path stays fixed. Where the third flash left a mark changes what happens later.':
  test==='path'?(c===3?'Position 2 still fires. Position 3 misses just that delivery. The mark at 3 now has no effect on the later visual response.':'Position 2 still fires. The path is shorter. Neither path reaches the mark at 5, so the later response stays the same.'):
  test==='later'?'Position 4 still has its mark, but misses the inhibiting pulse from H. It now fires alongside H and lets the activity pass. The square shows where the original barrier was marked.':
  h.read.length?'The visual activity is intact. C fires, but Y misses that transmission.':'C was already quiet. There is no transmission to withhold.');
}
function jump(k){el('passes').value=k;clock();}
function clock(){
 const k=+el('passes').value, r=data.timings[+el('length').value], v=r.values[k];
 put('block',k);
 put('when','Picture '+(k*r.length+2).toLocaleString('en-US'));
 put('margin','Input at B is '+(v?v+'/109':'zero')+'.');
 put('next',v===0?'B stays quiet at the tie. Neither helper fires.':r.values[1]<r.values[0]?
 'B fires. This input will reach zero after '+(99-k)+' more '+(k===98?'block.':'blocks.'):'B fires. The input at this point rises with every block. The other phases also keep alternating under the exact rule.');
}
el('four').innerHTML=data.four.map(o=>'<tr><td>'+o.r+'</td><td>'+o.x+'</td><td>'+o.drives_times_D[0]+'</td><td>'+o.drives_times_D[1]+'</td><td>'+({'-':'Neither','AB':'Both'}[o.response]||o.response)+'</td></tr>').join('');
show(0);draw();one();clock();
</script>
</body></html>
'''
(folder/'Steps.html').write_text(page.replace('__RECORD__',json.dumps(data,separators=(',',':'))))
article=folder/'README.md'
if article.exists():
    text=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',article.read_text())
    text=re.sub(r'^#+ ','',text,flags=re.M).replace('**','')
    (folder/'Steps.txt').write_text(text)
