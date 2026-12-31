"""Build a single offline page from the actual visual contacts. No scripted answers."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT/'experiments/simultaneous-lights/evidence'
OUT = ROOT/'reports/simultaneous-lights'
sys.path.insert(0,str(DATA))
from twelve import build
from pairs import run
from hold import read, follow
from field import State
from histories import bits
from routes import layout
from late import late

FAMILIES = [('Together right',(0,1),(1,2)),('Together left',(1,2),(0,1)),
            ('In from outside',(-1,2),(0,1)),('Exchange',(0,1),(0,1)),
            ('Separate',(0,1),(-1,2)),('No film · one imposed pulse',(),()),
            ('No film · two imposed pulses',(),())]
ACTIONS = ['Leave all changes in place','Prevent the change at 9',
           'Subtract only that increase before 28','Freeze changes after 28',
           'Keep place 0 quiet at 29 only','Clear the pulses after 28']
SIZES = (7,15,16,21)
TITLES = ['Both neighbours','Place 0 only','Place 2 only','Neither neighbour']
EARLY = ('601','603','623','612')


def main_case(n, family, change):
    t=build(n,False)
    _,a,b=FAMILIES[family]
    film = bool(a)
    def positions(z):
        return bits(i%n for i in z)
    def display(state):
        shown=[j for j in range(-1,4) if t.lit(state,t.V[j%n])]
        assert len(shown)==t.visible(state).bit_count()
        return shown
    if film:
        old,now=positions(a),positions(b)
        steps,_=run(t,old,now,early=(9,) if change==1 else (),late=(9,) if change==2 else ())
        selected = {i:display(steps[i-1]) for i in (1,2,9,14,15,28)}
        state=steps[-1]
        target = 0 if family==0 else 2 if family==1 else None
        tested = str(t.amount(steps[12],t.V[target])) if target is not None else None
    else:
        assert change not in (1,2)
        stamp= ('V1',) if family==5 else ('V0','V1')
        state=t.visit(t.initial,stamp,())
        selected={28:display(state)}
        tested=None
    if change in (4,5):
        next_state=t.visit(state,(),t.V,skip='V0') if change==4 else t.visit(state,(),())
        future=[state]+follow(t,next_state,5)
    else:
        future=follow(t,state,6,frozen=(change==3))
    for i,x in enumerate(future):
        selected[28+i]=display(x)
    # Two alternative probes on copies. The terminal probe is the one displayed.
    p=[read(t,future[j]) for j in (0,3,5)]
    amt=str(t.amount(future[3],'p'))
    return dict(rows=selected,probe=p,at_14=tested,input=amt)


def triple_case(which,source):
    a=bits(map(int,EARLY[which]))
    s=source if source>=0 else None
    res=[]
    for rival in (False,True):
        ring=layout(7,3,rival)
        state=ring.blank
        for i,(high,mid) in enumerate(ring.contacts(a,7,s),1):
            state=ring.visit(state,high,mid)
            if i==4:
                early=[j for j in range(7) if 'E'+str(j) in ring.active(state)]
            if i==7:
                received=[j for j in range(7) if 'E'+str(j) in ring.active(state)]
        out=ring.mask(state,'V')
        res.append(dict(early=early,passed=received,output=out))
    t=build(7,True)
    cut=t.sequence(t.initial,t.prefix(a,7))[-1]
    trial=t.sequence(cut,t.suffix(s))
    final=t.visible(trial[-1])
    assert res[0]['output']==res[1]['output']==final==late(7,3,a,7,s)
    assert res[0]['passed']==res[1]['passed']
    return dict(first=sorted(map(int,EARLY[which])),early=[d['early'] for d in res],
                passed=res[0]['passed'],last=[j for j in range(7) if final&(1<<j)])


def records():
    return dict(names=[item[0] for item in FAMILIES],actions=ACTIONS,
                sizes=list(SIZES),earlier=EARLY,
                cases={f'{n}-{f}-{c}':main_case(n,f,c) for n in SIZES
                       for f in range(len(FAMILIES)) for c in range(len(ACTIONS))
                       if f<5 or c not in (1,2)},
                triples=[[triple_case(i,s) for s in range(-1,7)] for i in range(4)])


PAGE=r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:">
<meta name="color-scheme" content="light">
<title>What kept firing? · Fable Inquiry</title>
<style>
*{box-sizing:border-box}html{color-scheme:light;--paper:#f7f4ed;--card:#fffefa;--ink:#142f31;--muted:#4f6668;--accent:#087367;--hot:#c04c22;--line:#d5ddd6;--shade:#e8f2ed;--bg:#f3ebdc;background:var(--paper);color:var(--ink);font:17px/1.5 system-ui,sans-serif}body{margin:0}main,header,footer{width:min(1080px,92vw);margin:auto}header{padding:1.5rem 0 .4rem}header div,footer,.split{display:flex;align-items:center;justify-content:space-between;gap:.8rem}.brand,.eyebrow,small,.number{font:700 .69rem/1.3 system-ui,sans-serif;text-transform:uppercase;letter-spacing:.125em}header div{padding-bottom:1rem;border-bottom:1.5px solid var(--ink)}header a{color:inherit;text-decoration:none}a{color:#096057;text-underline-offset:.22em}a:hover{text-decoration-thickness:.15em}h1,h2,h3{font-family:Georgia,serif;font-weight:400;letter-spacing:-.037em;line-height:1.08;text-wrap:balance;margin:.5rem 0}h1{font-size:clamp(2.45rem,6.3vw,4.85rem)}h2{font-size:clamp(1.9rem,4.4vw,3.3rem)}h3{font-size:1.5rem}p{margin:.55rem 0 .85rem;max-width:73ch}.lead{font-size:1.1rem;max-width:67ch}.eyebrow,.number{color:var(--accent)}.number{margin-top:.3rem;white-space:nowrap}section{padding:1.7rem 0 2rem;border-bottom:1px solid var(--line)}.intro{padding-top:.95rem}.twocol{display:grid;grid-template-columns:1fr 1.18fr;gap:1.5rem;align-items:start;margin-top:1rem}.guide{padding:.35rem 0}.guide p,.aside{font-size:.91rem;color:var(--muted)}.aside{line-height:1.5;margin:.6rem 0 .15rem}.choices{display:flex;gap:.3rem;flex-wrap:wrap}.control{margin:.6rem 0 1rem}button,select{font:inherit;font-size:.94rem;color:var(--ink);padding:.5rem .65rem;background:var(--card);border:1px solid #83958c;border-radius:.42rem;min-height:44px;cursor:pointer}select{display:block;min-width:0;max-width:100%;width:100%;margin:.35rem 0}button:hover,select:hover{border-color:var(--accent);background:#f4faf7}button[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:white}button:focus-visible,select:focus-visible,a:focus-visible,summary:focus-visible{outline:3px solid #e99244;outline-offset:3px}label,.controltitle{font-weight:650;font-size:.86rem;display:block;margin-bottom:.35rem}button.light{background:transparent;border-color:var(--line);font-size:.79rem;min-height:38px}.paper{background:var(--card);border:1px solid #d5d9cc;border-radius:.85rem;padding:1.25rem;box-shadow:0 4px 8px #12301504;min-width:0}.guide,.controls,.slots{min-width:0}.numbers{font-variant-numeric:tabular-nums}.fieldset{border-top:1px solid var(--line);margin-top:1rem;padding-top:1rem}.notes{background:var(--shade);padding:.8rem 1rem;border-left:.2rem solid var(--accent);margin:.75rem 0;font-size:.9rem}.notes p{color:var(--ink);margin:.25rem 0}.stripe{display:flex;align-items:center;justify-content:space-between;margin-bottom:.38rem;gap:.5rem}.legend{display:flex;gap:1rem;color:var(--muted);font-size:.77rem;flex-wrap:wrap}.legend span{display:flex;gap:.35rem;align-items:center}
.timeline{margin:.1rem 0 0}.line{display:grid;grid-template-columns:minmax(6.2rem,1.5fr) repeat(5,minmax(1.45rem,1fr));align-items:center;text-align:center;min-height:1.78rem;padding:.05rem .3rem;border-radius:.2rem;gap:.1rem}.line>span:first-child{text-align:left;white-space:nowrap;font-size:.78rem}.line.head{color:var(--muted);font-size:.74rem;background:#f1f3ee}.line.hot{background:var(--bg)}.line.highlight{background:var(--shade)}.line.note{font-style:italic}.line .id{display:inline-block;min-width:1.43rem;color:var(--muted);font:500 .7rem ui-monospace,monospace}.dot{display:block;margin:auto;width:.97rem;height:.97rem;border-radius:50%;background:#087367;box-shadow:0 0 0 1px #087367}.dot.void{background:transparent;border:1px solid #bccac1;width:.75rem;height:.75rem;box-shadow:none}.dot.input{border-radius:3px;background:var(--hot);box-shadow:0 0 0 1px var(--hot)}.break{height:1px;background:var(--line);margin:.3rem .15rem}.dot.sender{background:#614d97;box-shadow:0 0 0 1px #614d97;transform:rotate(45deg);border-radius:2px;width:.8rem;height:.8rem}.legend .dot{width:.72rem;height:.72rem}.probe{display:flex;justify-content:space-between;align-items:center;gap:1rem;margin-top:.75rem;padding-top:.75rem;border-top:1px solid var(--line);font-size:.86rem}.flag{font-weight:700;color:var(--accent);background:var(--shade);border-radius:.35rem;padding:.32rem .6rem;white-space:nowrap}.flag.off{color:#5e5651;background:#efede7}.meta{color:var(--muted);font-size:.77rem;line-height:1.48;margin-top:.55rem}.movelist .line{grid-template-columns:minmax(4rem,1.6fr) repeat(7,minmax(1rem,1fr));min-height:2.1rem}.gaps{display:flex;flex-wrap:wrap;gap:.5rem;margin:.7rem 0 1rem}.gap{display:flex;gap:.55rem;align-items:center;border-radius:.45rem;padding:.52rem .7rem;background:#f0eee7;font-weight:600;font-size:.84rem}.gap.on{background:var(--shade);color:#06584c}.key{color:var(--muted);font-size:.72rem;text-transform:uppercase;letter-spacing:.07em}summary{cursor:pointer;font-weight:600}details{border-top:1px solid var(--line);padding-top:.8rem;margin-top:.85rem;font-size:.89rem}.chart{margin:.5rem 0;display:block;width:100%;height:auto}table{border-collapse:collapse;font-size:.87rem;width:100%}th,td{text-align:left;padding:.6rem .3rem;border-bottom:1px solid var(--line)}.footnote{font-size:.82rem;color:var(--muted)}footer{font-size:.8rem;color:var(--muted);padding:1.25rem 0 2rem}#senders button{padding:.45rem .72rem}#numbers button{min-width:3.05rem}.pairKey{color:var(--accent);font-weight:700}.dotlabel{display:flex;justify-content:center;align-items:center;min-height:1.45rem}
@media(max-width:775px){html{font-size:16px}.twocol{grid-template-columns:1fr;gap:.6rem}.intro{padding-top:.45rem}section{padding:1.5rem 0}.paper{padding:1rem}.guide{padding:0}h1{margin-top:.6rem}.guide p{margin:.6rem 0}.lead{font-size:1.02rem}.line{min-height:1.88rem}.controls{display:grid;grid-template-columns:1fr}.brand{font-size:.66rem}header{padding-top:.9rem}.control{margin-bottom:.65rem}footer{flex-wrap:wrap}.control select{font-size:1rem}.notes{padding:.6rem .8rem}.line>span:first-child{font-size:.76rem}}
@media(max-width:385px){html{font-size:15px}.paper{padding:.8rem}.line{grid-template-columns:6.15rem repeat(5,1fr);padding:.08rem}.legend{gap:.65rem}.gaps{gap:.25rem}.gap{padding:.45rem}.brand{font-size:.6rem}.control select{font-size:16px}}
@media print{.twocol{grid-template-columns:1fr 1.15fr}.paper{break-inside:avoid}button.light{display:none}body{print-color-adjust:exact}}
</style></head><body><header><div class="brand"><span>Fable Inquiry &nbsp; / &nbsp; Ada</span><a href="#routes">Which neighbour? ↓</a></div></header>
<main>
<section class="intro" id="continue"><div class="eyebrow">01 &nbsp; An unintended effect</div>
<h1>What kept firing?</h1>
<p class="lead">We built a field for three lights. Then we showed it two and left out the signal it was meant to receive. Some places fired anyway. On a large enough ring, the activity could keep going.</p>
<div class="twocol">
<div class="guide"><h3>Try fifteen, then sixteen</h3>
<p>Each place has two neighbours. A light moves one place between pictures. The strip shows five consecutive places around the ring.</p>
<div class="controls">
<div class="control"><span class="controltitle">Number of visual places</span><div class="choices" id="numbers" role="group" aria-label="Ring size"></div></div>
<div class="control"><label for="story">Film or control</label><select id="story"></select></div>
<div class="control"><label for="change">Change the conditions</label><select id="change"></select></div></div>
<div class="notes" aria-live="polite"><p id="explanation"></p><p id="reason"></p></div>
<button class="light" id="reset">Reset this comparison</button>
</div>
<div class="paper numbers"><div class="stripe"><span class="eyebrow">Visual sites</span><div class="legend"><span><i class="dot input"></i>Light</span><span><i class="dot"></i>Pulse</span></div></div>
<div class="timeline" id="mainGrid" aria-label="Selected visits to the visual sites"></div>
<div class="probe"><strong>Late site p on visit 32</strong><span id="probe" class="flag"></span></div>
<div class="meta" id="probeText"></div>
</div></div>
<details><summary>What do these visits mean?</summary><p>Visits 1 and 2 force the two pictures. The next contacts are fixed. On visit 9 two places can fire together, increasing their shared connection. On 14 the field responds to marks from the later picture. If one extra place joins that response, a single place can fire on 15 instead of two. Firing alone writes nothing.</p><p>No one sends the usual later signal. The original sequence ends at 28. From 29 onward all visual places receive the same steady intermediate stimulation. Helpers stay quiet. On a separate copy, p alone receives a chance to respond on 32. A firing p tells us that at least one visual pulse reached it. It has no way to tell from that response how long the activity will last.</p>
<p>The diagram gives the actual responses of the ideal rational field at selected visits. Boxes show the two forced pictures. Rows after 28 show uninterrupted visual contacts except for the selected change. A blank location in a displayed row did not fire. All other positions off the strip were quiet in those rows. When no film is shown, a pulse or pair is imposed once in the prepared field.</p></details>
</section>

<section id="routes"><div class="eyebrow">02 &nbsp; The original comparison</div>
<h2>Which neighbour can reach 1?</h2>
<p class="lead">Now three places are lit in each picture. Keep the second picture fixed. After the field has changed, send one pulse. A response at another place shows whose signal got through.</p>
<div class="twocol">
<div class="guide">
<div class="control"><label for="triple">First picture</label><select id="triple"></select></div>
<div class="control"><span class="controltitle">Later sender</span><div id="senders" class="choices" role="group" aria-label="Later sender"></div></div>
<p>Switch between 6 0 3 and 6 2 3. Send from 0 and then from 2. In both films place 1 starts dark and ends lit. Its response now depends on a different neighbour.</p>
<div class="notes" id="routeNotes" aria-live="polite"></div></div>
<div class="paper">
<div class="stripe"><span class="eyebrow">Seven places</span><div class="legend"><span><i class="dot sender"></i>Sender</span><span><i class="dot"></i>Response</span></div></div>
<div class="movelist numbers" id="otherGrid"></div>
<div class="fieldset"><div class="key">Before selecting a sender</div><div class="gaps" id="permitted"></div></div>
<p class="aside" id="twoWays"></p>
<details><summary>When did the work happen?</summary>
<p>In one arrangement a site at each closed gap fires early, increasing the strength to all possible senders. This prevents a later response. In another, a site at each open gap fires instead. Its total rises while its links to senders remain unchanged.</p>
<p>The field in the first section uses twelve helpers. The visual sites themselves send and receive. A fourth calculation simply holds both pictures until it gets a sender. All four give these last responses, for different reasons.</p></details>
</div></div>
</section>
<section><div class="eyebrow">03 &nbsp; A limit on the pictures</div>
<h2>Which way did they go?</h2>
<p class="lead">Light all eight places twice. The pictures are fixed. Change just the movements underneath and watch what happens to the steps ending at 0 and 1.</p>
<div class="twocol">
<div class="guide"><div class="control"><span class="controltitle">Movement known to the examiner</span><div class="choices" id="history" role="group" aria-label="Hidden movement"></div></div><p id="limit" aria-live="polite"></p><p>This case uses eight lights. It asks what the readings alone could tell anyone. It is outside the two earlier arrangements’ stated conditions.</p></div>
<div class="paper"><div class="eyebrow">Both pictures</div><svg id="tracks" class="chart" viewBox="0 0 400 166" role="img" aria-label="Eight lit places in each picture and the movements joining them"></svg><div class="meta">The arrows show the examiner’s record. The camera supplies only the two rows of lights. A line leaving one end reappears at the other.</div></div>
</div>
</section>
<section><div class="eyebrow">04 &nbsp; The distinction</div><h2>What has been supplied?</h2>
<div class="twocol"><div><p>Each site receives forced light, forced silence or a chance to fire. In the third case it fires when its connections to the other sites that just fired are, on average, weaker than its connections to all other places. A tie stays quiet.</p><p>When two or more sites fire together, each of them gains one unit in total. It divides that unit equally among the connections to the others that fired. A single site firing alone adds nothing.</p></div>
<div><p>We supplied those rules, the ring, the starting connections, two distinct picture times and the later opportunities for activity. The field changed its connections and used them. We supplied the interpretation in terms of motion.</p><p>Two neighbouring lights can move the same way without belonging to the same object. With only two lights, a simple check for one repeated place can explain the response to common movement. These cases leave tracking an individual open.</p></div></div>
</section></main>
<footer><span>Computational Semantics &amp; Fable Inquiry · 31 December 2026</span><span>Offline reader · <a href="#continue">Start again ↑</a></span></footer>
<script id="data" type="application/json">@@DATA@@</script>
<script>
const D=JSON.parse(document.getElementById('data').textContent),el=id=>document.getElementById(id)
let size=16,f=0,c=0,earlier=1,source=1,example=0
function setButtons(id,list,chosen,action){
 let node=el(id)
 if(!node.children.length)list.forEach((name,i)=>{let b=document.createElement('button')
 b.type='button';b.textContent=name;b.addEventListener('click',()=>action(i));node.append(b)})
 Array.from(node.children).forEach((b,i)=>b.setAttribute('aria-pressed',i===chosen?'true':'false'))
}
function choices(id,labels,callback){
 let node=el(id);labels.forEach((text,i)=>{let o=document.createElement('option')
 o.value=i;o.textContent=text;node.append(o)});node.onchange=()=>callback(Number(node.value))
}
const loc=(i,n)=>i<0?i+n:i
function setrow(header,numbers,active,mode='pulse',tone='',id=''){
 const vv=active.map(j=>loc(j,size))
 const label=header.replace(/<[^>]*>/g,' ')+' '+(vv.length?vv.join(', '):'none')
 let html='<div class="line '+tone+'" data-id="'+id+'" data-sites="'+active.join(',')+'" role="img" aria-label="'+label+'"><span>'+header+'</span>'
 numbers.forEach(j=>{let lit=active.includes(j)
 html+='<span class="dotlabel"><i class="dot '+(lit?mode:'void')+'"></i></span>'})
 return html+'</div>'
}
function heading(numbers){return '<div class="line head"><span>Place</span>'+numbers.map(j=>'<span>'+loc(j,size)+'</span>').join('')+'</div>'}
function explain(d){
 const early=f<2, imposed=f>=5, old=f===0?0:2
 let line=''
 if(imposed)line=(f===5?'One pulse was imposed at 1.':'A pair of pulses was imposed at 0 and 1.')+' There was no film.'
 else if(early){
 let sign=d.at_14==='0'?'exactly zero':d.at_14.startsWith('-')?'negative':'positive'
 line='At 14 the input at place '+old+' is '+sign+' ('+d.at_14+'). '+(d.rows[14].includes(old)?'It joins the other two. Only one place fires on 15.':'It stays quiet. The pair fires together on 15.')
 }else if(f===2)line='Both lights came from outside. The two neighbours fire together at 28.'
 else if(f===3)line='The lights exchanged places. By 28, the same two places have already fired together several times.'
 else line='Both lights moved outward. There is no final neighbouring pair.'
 let effect=['',((d.rows[9]||[]).length?'The pulses at 9 still occur. Their connection change has been withheld.':'No visual pair fired at 9. There was no change between visual sites to prevent.'),((d.rows[9]||[]).length?'The unit added at 9 was there during recall at 14. Removing it later cannot redo that visit.':'No visual pair fired at 9. There was no change between visual sites to remove.'),'Every connection keeps its value from 28. Each pulse can affect the next visit without changing the connections.','On 29 only, place 0 cannot respond. This can start a different pattern.','One all-quiet visit leaves the connections in place and removes the last pulses.'][c]
 if(c===0){
  if(imposed)effect=f===5?'One imposed pulse is enough to start the alternation.':'Here p fires on 32, yet the activity stops one visit later. A positive response cannot establish persistence.'
  else if(early)effect=size>=16?'The single pulse on 28 is followed by its two neighbours. Then the centre fires again.':'On this size the two places still fire together at 28. They subsequently fall quiet.'
  else effect='Once every place is quiet, steady stimulation alone cannot start a pulse.'
 }
 el('explanation').textContent=line;el('reason').textContent=effect
}
function show(){
 setButtons('numbers',D.sizes,D.sizes.indexOf(size),i=>{size=D.sizes[i];show()})
 el('story').value=f; if(f>=5&&(c===1||c===2))c=0
 ;[1,2].forEach(i=>el('change').options[i].disabled=f>=5)
 el('change').value=c
 let d=D.cases[size+'-'+f+'-'+c],idx=[-1,0,1,2,3]
 let html=heading(idx)
 let titles={1:'First',2:'Second',9:'Response',14:'Recall',15:'Response',28:f>=5?'Imposed':'Last',29:'Steady',30:'Steady',31:'Steady',32:'Steady',33:'Steady',34:'Steady'}
 Object.keys(titles).map(Number).forEach(i=>{
  if(!d.rows[i])return
  if([9,28,29].includes(i)&&!(f>=5&&i===28))html+='<div class="break"></div>'
  let label=(i===29&&c===5)?'Cleared':(i===29&&c===4)?'0 quiet':titles[i]
  html+=setrow('<span class="id">'+i+'</span>'+label,idx,d.rows[i],i<3?'input':'pulse',i===14?'hot':i===28||i===31?'highlight':'',i)
 })
 el('mainGrid').innerHTML=html
 el('probe').textContent=d.probe[1]?'Fires':'Quiet';el('probe').classList.toggle('off',!d.probe[1])
 el('probeText').textContent='On a separate copy, p gets the pulses from 31. Its input is '+d.input+'. The rows 32–34 above continue without this test.'
 explain(d)
}
choices('story',D.names,i=>{f=i;show()});choices('change',D.actions,i=>{c=i;show()})
el('reset').onclick=()=>{size=16;f=0;c=0;show()}
show()


function showTriple(){
 setButtons('senders',['None',0,1,2,3,4,5,6],source+1,i=>{source=i-1;showTriple()})
 let d=D.triples[earlier][source+1]
 let ids=[6,0,1,2,3,4,5],html=heading(ids)
 html+=setrow('First',ids,d.first,'input','','old')
 html+=setrow('Second',ids,[0,1,2],'input','','new')
 html+='<div class="break"></div>'
 html+=setrow('Sender',ids,source>=0?[source]:[],'sender','','sender')
 html+=setrow('Result',ids,d.last,'pulse','highlight','result')
 el('triple').value=earlier
 el('otherGrid').innerHTML=html
 el('permitted').innerHTML=[0,1].map(j=>{
  let open=d.early[1].includes(j)
  return '<span class="gap '+(open?'on':'')+'">'+j+' ↔ '+(j+1)+' &nbsp; '+(open?'Open':'Closed')+'</span>'
 }).join('')
 let phrase=source<0?'There is no sender. No visual place responds.':d.last.length?'Place '+source+' reaches '+d.last.join(' and ')+'.':source>2?'Place '+source+' was dark in the second picture. No place responds.':'Neither neighbour receives a signal from '+source+'.'
 el('routeNotes').textContent=phrase
 const shown=g=>g.length?g.map(j=>j+'–'+(j+1)).join(' and '):'neither'
 el('twoWays').textContent='For the two gaps shown, the first arrangement changes '+shown(d.early[0].filter(x=>x<2))+' to prevent transmission. The second changes '+shown(d.early[1])+' to allow it. Their final responses agree.'
}
choices('triple',D.earlier.map(p=>p.split('').join('   ')),i=>{earlier=i;showTriple()});showTriple()
function draw(){
 setButtons('history',['Common shift','Exchange in pairs'],example,i=>{example=i;draw()})
 const x=i=>43+i*45
 let html='<defs><marker id="head" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto" markerUnits="strokeWidth"><path d="M0,0 L6,3 L0,6 Z" fill="#087367"/></marker></defs>'
 for(let i=0;i<8;i++){
  let j=example?(i^1):i+1
  let selected=(j%8)<2
  let attr='stroke="'+(selected?'#087367':'#b3c1ba')+'" stroke-width="'+(selected?2.3:1.6)+'" '+(selected?'marker-end="url(#head)"':'')
  html+='<line x1="'+x(i)+'" y1="47" x2="'+x(j)+'" y2="117" '+attr+'/>'
  if(j==8)html+='<line x1="'+x(-1)+'" y1="47" x2="'+x(0)+'" y2="117" '+attr+'/>'
 }
 for(let i=0;i<8;i++){
  for(let y of [32,133]){
    html+='<rect x="'+(x(i)-9)+'" y="'+(y-9)+'" width="18" height="18" rx="4" fill="#c04c22"/>'
    html+='<text x="'+x(i)+'" y="'+(y<50?16:161)+'" text-anchor="middle" fill="#142f31" font-size="12">'+i+'</text>'
  }
 }
 el('tracks').innerHTML=html
 el('tracks').setAttribute('aria-label',example?'Eight lit places at each visit. The arrivals at zero and one move in opposite directions.':'Eight lit places at each visit. The arrivals at zero and one move in the same direction.')
 el('limit').textContent=example?'The lights at 0 and 1 exchanged places. Their steps are opposed.':'Place 7 supplied 0. Place 0 supplied 1. Those two steps agree.'
}
draw()
</script></body></html>
"""

if __name__ == '__main__':
    data=records()
    page = PAGE.replace('@@DATA@@',json.dumps(data,separators=(',',':')))
    (OUT/'Lights.html').write_text(page,encoding='utf8')
    print(f"{len(data['cases'])} two-light and control settings, 32 three-light settings and two hidden movements.")
