"""Rebuild the offline wait comparison using the retained records."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
folder = ROOT/'reports/return-after-time'
evidence = ROOT/'experiments/wait-placement/evidence'
source = json.loads((evidence/'placement.json').read_text())
views={}
for c in source['comparisons']:
    if c['name'] in ('strict','minimum','not_permanent'):
        assert c['states_equal']
        collected=[]
        for row in c['sides']:
            slim={}
            for k,answers in row['received'].items():
                slim[k]={i:answers[i][:8] for i in 'bug'}
            collected.append(dict(factors=row['retained'],history=slim,
                                  table=row['received']['AB']['at_boundary']))
        assert collected[0]['table']==collected[1]['table']
        views[c['name']]=dict(sides=collected)

template = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<title>What did the early pulse change? · Fable</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#f8f6ef;color:#193840;font:16px/1.48 system-ui,sans-serif}
main{max-width:860px;padding:22px 18px 50px;margin:auto}
header{border-top:3px solid #254349;padding-top:16px}
h1,h2,h3,p{margin:0 0 .62rem}
h1,h2{font:normal 2rem/1.09 Georgia,serif;letter-spacing:-.02em}
h1{font-size:clamp(2.05rem,5.25vw,3.1rem);margin:.7rem 0}
h2{font-size:1.63rem}
h3,.tag{font-size:.79rem;font-weight:760;letter-spacing:.1em;text-transform:uppercase;color:#11645c}
.lead{font-size:1.12rem;max-width:67ch}
figure,.result{background:#fffefa;border:1px solid #becac4;border-radius:13px;padding:18px;margin:17px 0}
.result{background:#e9f3ee;border:0;border-left:4px solid #14655e;margin:16px 0 2px;padding:12px 16px}
.controls{display:flex;gap:9px 18px;flex-wrap:wrap}
.controls label{flex:1;min-width:min(210px,100%);font-weight:670;font-size:.94rem}
button,select{font:650 .94rem/1.24 system-ui;min-height:42px;background:#faf9f3;color:#153e43;border:1px solid #7b9794;border-radius:7px;padding:6px 9px;touch-action:manipulation;cursor:pointer}
select{display:block;width:100%;margin-top:4px}
button:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid #b75016;outline-offset:2px}
button:hover,select:hover{box-shadow:inset 0 0 0 1px #14675f}
.legend,.muted{font-size:.92rem;color:#35525b}
.legend{display:flex;align-items:center;flex-wrap:wrap;gap:6px 14px;margin:14px 0 8px}
.legend span{display:flex;align-items:center;gap:6px}
.dot{display:inline-block;width:14px;height:14px;border-radius:50%;border:1px solid #6d8582;background:#fffefa}
.on{background:#14685f;border:1px solid #14685f}
.strip{display:grid;grid-template-columns:minmax(8rem,1.1fr) repeat(8,minmax(0,1fr));align-items:stretch;text-align:center;gap:3px}
.strip .cell{display:flex;align-items:center;justify-content:center;border:1px solid transparent;border-radius:5px;min-width:0;min-height:32px}
.strip .select{border-color:#155c57;background:#edf8f4}
.strip .diff,.key{background:#fce3c9;color:#703710;font-weight:650}
.key{padding:0 6px;border-radius:4px}
.strip .head{display:flex;align-items:center;text-align:left;font-size:.94rem;font-weight:540}
.strip button{padding:0;min-width:0}
button[aria-pressed=true]{background:#14685f;color:white}
.schedule{margin:15px 0 5px;display:flex;gap:6px 10px;align-items:center;flex-wrap:wrap}
.schedule strong{font-size:1.04rem}
.weights{display:flex;gap:5px;flex-wrap:wrap}
.weight{background:#ebf0eb;padding:3px 8px;border-radius:4px;font-variant-numeric:tabular-nums;font-size:.92rem}
.weights .p{background:#dfeaf3;color:#1e4362}
.weights .q{background:#f4e2d8;color:#703320}
.result p:last-child,details p:last-child{margin-bottom:0}
details{border-top:1px solid #b7c6bf;margin-top:18px;padding-top:11px}
summary{font-weight:690;cursor:pointer;margin-bottom:12px}
table{border-collapse:collapse;font-size:.93rem;max-width:100%;font-variant-numeric:tabular-nums}
td,th{padding:4px 15px 4px 0;border-bottom:1px solid #dce5e1;text-align:left}
.buttons{display:flex;flex-wrap:wrap;gap:7px;margin:14px 0}
#probe{padding-top:7px}
.path{background:#f1ece3;display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;padding:12px;border-radius:9px;margin:8px 0}
.path b{border-bottom:2px solid #c4b59b}
output{display:block;margin:12px 0}
@media(max-width:570px){
 main{padding:14px 10px 38px}
 figure{padding:12px 10px}
 .lead{font-size:1.02rem}
 .strip{grid-template-columns:77px repeat(8,minmax(0,1fr));gap:2px}
 .strip .head{font-size:.85rem;line-height:1.19}
 .strip button{font-size:.86rem}
 .controls{display:grid;grid-template-columns:1fr}
 .schedule{gap:4px 8px}
 .weight{font-size:.84rem;padding:3px 6px}
 .result{padding:10px}
 .dot{width:13px;height:13px}
 .legend{font-size:.87rem}
}
</style>
</head>
<body>
<main>
<header>
<div class="tag">Fable &nbsp; / &nbsp; Four sites and a single delivery</div>
<h1>What did the early pulse change?</h1>
<p class="lead">A signal from S reaches A and B. Run the same activity twice. Rearrange the waits between rounds. Every pulse is the same. So are all six connection strengths after the waits.</p>
<p>Now give each run a copy. Block that first signal just once on the copy. Compare the two rows in each run. Where the rows differ, that particular response depended on the earlier signal.</p>
</header>
<figure>
<div class="controls">
<label>Wait comparison
<select id="case">
<option value="strict">Four waits</option>
<option value="minimum">Three waits, one gap omitted</option>
<option value="not_permanent">A temporary difference</option>
</select></label>
<label>Block the signal to
<select id="cut"><option value="A">B only</option><option value="B">A only</option><option value="neither">Both A and B</option></select></label>
<label>Watch the response at
<select id="read"><option value="b">B early in each round</option><option value="g">B later in each round</option><option value="u">A in each round</option></select></label>
</div>
<div class="legend"><span><i class="dot on"></i>Pulse</span><span><i class="dot"></i>Quiet</span><span class="key">Blocking changes it</span></div>
<div class="strip" id="rounds"><strong class="head">Round</strong></div>
<div id="streams"></div>
<p class="muted" style="margin-top:13px">A fraction shows how much of every connection strength remains after that round. A smaller fraction means a longer wait under the assumed rule. Both runs continue alike after the listed waits.</p>
<section class="result" aria-live="polite">
<h2 id="status"></h2>
<p id="detail"></p>
</section>
<details>
<summary>Did all the connections really agree?</summary>
<p id="same"></p>
<table><thead><tr><th>Link</th><th>Order 1</th><th>Order 2</th></tr></thead><tbody id="strength"></tbody></table>
<p style="margin-top:12px">The most recent pulses came from A and C in both runs. The machine keeps just those pulses and these six strengths. Giving both intact machines the same future will therefore produce the same results.</p>
</details>
<button type="button" id="reset" style="margin-top:12px">Reset comparison</button>
</figure>
<h2>How can a signal matter in only one order?</h2>
<p>For this example, reset the comparison. Use four waits, block the signal to B only and watch B early in round five. Both intact machines pulse. In the first copy, blocking the original signal still leaves a pulse. In the second copy, blocking it leaves B quiet.</p>
<p>In the copies, B starts alternating one round earlier in the first order. That is why the effect can persist after the waits have ended. The two intact machines have no way to tell which history brought them to the same state.</p>
<details>
<summary>Has the signal stopped mattering in the first order?</summary>
<p>Keep the four waits and the block at B only. Begin again just before round five on each intact machine and its copy.</p>
<div class="buttons"><button id="original">Keep repeating</button><button id="replace">Change the activity</button></div>
<p id="later"></p>
<table><thead><tr><th></th><th>Intact</th><th>Copy</th></tr></thead><tbody id="newread"></tbody></table>
<output id="which"></output>
<p>Changing how the connections are used can reverse which history reveals the earlier effect. The two intact machines stay identical to one another under either continuation.</p>
</details>
<details>
<summary>What happens during a round?</summary>
<p>Each site receives high, intermediate or low contact. High makes it pulse, low keeps it quiet. At intermediate contact it can pulse when its connections to the sites active a moment ago are weaker on average than its connections in general. A tie leaves it quiet.</p>
<p>Each time several sites pulse together, each of them adds one unit shared equally across its connections to the others in that group. The waits reduce all strengths proportionally. No site reads a clock.</p>
<p>B responds to C early in the round and to A later. Joining C increases their shared connection and can suppress the next early response. Joining S later can restore it. The order of the waits changes when that second effect begins on a copy.</p>
<p>The experimenter supplied this repeated activity, including a change to the first round. The experimenter also made the copies.</p>
</details>
<section id="probe">
<details>
<summary>What if one wait changes slightly?</summary>
<h2>One extra test on the intact machines</h2>
<p>Start afresh with the four waits. Change the fraction 10/21 slightly, wherever it occurs in either order. The two tables then differ. At these small changes, every possible sequence of further contacts without more waiting still gives the same pulses.</p>
<p>Now try the following common sequence on each intact machine. The letters together mean that those sites pulse together.</p>
<div class="path"><b>B and C</b> then retain <b>420/719</b> then <b>S, A and B</b> then let <b>B respond</b></div>
<p class="muted">Select a change to 10/21. The added wait stays fixed in this comparison.</p>
<div id="choice" class="buttons">
<button data-d="-1">−1/10,000</button>
<button data-d="0" aria-pressed="true">Exact</button>
<button data-d="1">+1/10,000</button>
</div>
<output id="seen" aria-live="polite"></output>
<p>The extra activity brings the two different inputs to opposite sides of B’s threshold. At exact equality it brings both to zero. The experimenter supplied the extra activity and the precise wait.</p>
</details>
</section>
<p class="muted" style="margin-top:18px">The rows show recorded calculations. The last test uses the signed input formula for this family. This page works offline.</p>
<noscript>JavaScript is required to change the comparison. See the plain text for the same starting result.</noscript>
</main>
<script>
'use strict';
const study=__RECORD__;
const el=x=>document.getElementById(x);
const node=(tag,cls='',words='')=>{const a=document.createElement(tag);a.className=cls;a.textContent=words;return a};
let round=4;
const yn=n=>n==='1'?'pulse':'quiet';
for(let i=0;i<8;i++){
 const b=node('button','',String(i+1));
 b.id='r'+i;
 b.setAttribute('aria-label','Round '+(i+1));
 b.onclick=()=>{round=i;render()};
 el('rounds').append(b);
}
function render(){
 const data=study[el('case').value], cut=el('cut').value, read=el('read').value;
 const focus=el('read').selectedOptions[0].textContent.replace(' in each round','');
 const changes=[];
 for(let i=0;i<8;i++)el('r'+i).setAttribute('aria-pressed',String(i===round));
 el('streams').replaceChildren();
 for(const [side,rec] of data.sides.entries()){
  const schedule=node('div','schedule');
  schedule.append(node('strong','','Order '+(side+1)));
  const factors=node('div','weights');
  for(const v of rec.factors)
    factors.append(node('span','weight '+(v==='1/5'?'p':v==='3/10'?'q':''),v));
  schedule.append(factors);el('streams').append(schedule);
  const art=node('div','strip');
  const intact=rec.history.AB[read],copy=rec.history[cut][read];
  for(const [caption,steps] of [['Intact',intact],['Copy',copy]]){
    art.append(node('span','head',caption));
    for(let j=0;j<8;j++){
      const differs=intact[j]!==copy[j];
      const cell=node('span','cell'+(differs?' diff':'')+(round===j?' select':''));
      cell.setAttribute('role','img');
      cell.setAttribute('aria-label',caption+', round '+(j+1)+', '+yn(steps[j])+(differs?', different':''));
      cell.append(node('i','dot'+(steps[j]==='1'?' on':'')));
      art.append(cell);
    }
  }
  el('streams').append(art);
  changes.push(intact[round]!==copy[round]);
 }
 const both=changes[0]===changes[1];
 el('status').textContent='Round '+(round+1)+' · '+focus;
 const intact=data.sides[0].history.AB[read][round], copy=data.sides.map(s=>s.history[cut][read][round]);
 const opening=intact==='1'?'Both intact machines pulse. ':'Both intact machines stay quiet. ';
 const report=both?changes[0]?'Blocking reverses this response in both orders.':'Blocking leaves this response unchanged in both orders.':
 'Blocking changes this response only in order '+(changes[0]?1:2)+'.';
 const copies=both?'':' The first copy is '+(copy[0]==='1'?'active':'quiet')+' and the second is '+(copy[1]==='1'?'active':'quiet')+'.';
 el('detail').textContent=opening+report+copies;
 el('same').textContent='After round '+data.sides[0].factors.length+' and its wait, both intact machines have these strengths.';
 el('strength').replaceChildren();
 for(const [i,name] of ['AB','AC','AS','BC','BS','CS'].entries()){
   const row=node('tr');row.append(node('th','',name));
   for(const r of data.sides)row.append(node('td','',r.table[i]));
   el('strength').append(row);
 }
}
for(const id of ['case','read','cut'])el(id).onchange=render;
function test(d){
 for(const b of document.querySelectorAll('#choice button'))b.setAttribute('aria-pressed',String(+b.dataset.d===d));
 // x_B(C) left and right are x0+121e/200 and x0-89e/200.
 // Final input is (420/719)(x0-x), so signs can be evaluated exactly.
 const vals=[-121*d,89*d];
 el('seen').textContent='Order 1 gives '+(vals[0]>0?'a pulse':'silence')+'. Order 2 gives '+(vals[1]>0?'a pulse':'silence')+'. '+
  (d?'The same sequence exposes the difference.':'The states are identical. No common sequence could separate them.');
}
for(const b of document.querySelectorAll('#choice button'))b.onclick=()=>test(+b.dataset.d);
el('reset').onclick=()=>{
 el('case').value='strict';el('read').value='b';el('cut').value='A';round=4;render();test(0);again(false)
};
function again(changed){
 const rec=__ANOTHER__;
 el('original').setAttribute('aria-pressed',String(!changed));
 el('replace').setAttribute('aria-pressed',String(changed));
 el('later').textContent=changed?'First B and C pulse together. Then A and B pulse together. Now B responds to A.':'C pulses. B then has its usual early opportunity to respond to C.';
 el('newread').replaceChildren();
 const cases=[];
 for(let side=0;side<2;side++){
   const tr=node('tr');
   tr.append(node('th','','Order '+(side+1)));
   const bits=changed?rec[side].map(x=>x.startsWith('-')?'0':'1'):
     ['AB','A'].map(k=>study.strict.sides[side].history[k].b[4]);
   if(bits[0]!==bits[1])cases.push(side+1);
   for(const bit of bits)tr.append(node('td','',yn(bit)));
   el('newread').append(tr);
 }
 el('which').textContent='Blocking the original delivery changes this response only in order '+cases.join(', ')+'.';
}
el('original').onclick=()=>again(false);
el('replace').onclick=()=>again(true);
again(false);
render();test(0);
</script>
</body>
</html>
'''
effects=source['other_use']['inputs']
assert all('/' in v and not v.startswith('0') for row in effects for v in row)
template=template.replace('__ANOTHER__',json.dumps(effects))
(folder/'Waits.html').write_text(template.replace('__RECORD__',json.dumps(views, separators=(',',':'))))
article = folder/'README.md'
if article.exists():
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',article.read_text())
    text = re.sub(r'^#+ ','',text,flags=re.M).replace('**','')
    text = re.sub(r'^```(?:text)?\n','',text,flags=re.M)
    (folder/'Waits.txt').write_text(text)
