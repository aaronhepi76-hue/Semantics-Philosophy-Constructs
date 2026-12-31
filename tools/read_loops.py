"""Build a standalone viewer of the recorded responses and independent pairings."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT/'experiments'/'motion-topology'/'evidence'
OUT = ROOT/'reports'/'moving-square'/'Loops.html'


def read(name):
    return json.loads((HERE/(name+'.json')).read_text())


def movement(early, late, red, target):
    early = sorted(map(tuple, early))
    late = sorted(map(tuple, late))
    neighbours = [[k for k, (u, v) in enumerate(late) if abs(u-x)+abs(v-y) == 1]
                  for x, y in early]

    def fill(destinations):
        if len(destinations) == len(early):
            yield destinations
            return
        for j in neighbours[len(destinations)]:
            if j not in destinations:
                yield from fill(destinations+[j])

    i = early.index(tuple(red))
    j = late.index(tuple(target))
    assert j in neighbours[i]
    ways = sorted(fill([]), key=lambda assignment: assignment[i] != j)
    return {'e': early, 'l': late, 'i': i, 'j': j, 'neighbours': neighbours,
            'ways': ways, 'used': sum(w[i] == j for w in ways)}


def data():
    control = read('interrupt')['two_squares']
    points = [(x, y) for t in (0, 1) for x in (2*t-1, 2*t) for y in (-t, 1-t)]
    full = movement([p for p in points if not sum(p) % 2],
                    [p for p in points if sum(p) % 2], (0, 0), (1, 0))
    full['red'] = control['baseline']['red_at_Q']
    full['blue'] = control['baseline']['blue_at_Q']
    assert len(full['ways']) == 4 and not full['used']
    films = [full]
    for row in read('missed'):
        p, q = row['red_step']
        earlier = row['earlier']
        f = movement(earlier, [x for x in row['occupied'] if x not in earlier], p, q)
        f['red'] = ['Y', q, 'r'] in row['fired']
        f['blue'] = ['Y', q, 'b'] in row['fired']
        assert len(f['ways']) == row['movements']
        assert (f['used'] == 0) == ([p, q] in row['unavailable'])
        films.append(f)
    cuts = {sum(1 << i for i in r['preserve']): r['red_at_Q'] for r in control['subsets']}
    assert len(cuts) == 16
    arms = read('arms')[0]
    longer = read('later')[0]
    layouts = []
    for side in ('E', 'FG'):
        intact = next(r for r in arms['cases'] if r['right'] == side and r['suppress'] == 'neither')
        f = movement(intact['earlier'], arms['fixed_late'], [0, 1], [-1, 1])
        assert len(f['ways']) == intact['movements']
        assert sorted({f['l'][way[f['i']]] for way in f['ways']}) == list(
            map(tuple, intact['delivered']['red']))
        f['response'] = [intact['delivered']['red']]
        for label in ('right', 'right and centre'):
            case = next(r for r in longer['cases'] if r['right'] == side and r['quiet'] == label)
            f['response'].append(case['final_red'])
        layouts.append(f)
    return {'films': films, 'cuts': cuts, 'arms': layouts,
            'echo': read('second')['helper_comparison'], 'probe': read('second')['isolated']}


PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Which movements can go together? · Fable</title>
<style>
:root{--paper:#f7f4ec;--ink:#182c38;--muted:#4e626b;--green:#056453;--brick:#b33930;--blue:#245f9c;--edge:#c7d1cc;--teal:#dfeee6;--rose:#fae6db}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.5 system-ui,-apple-system,sans-serif}
main,header,footer{max-width:1010px;margin:auto;padding:0 28px}
h1,h2,h3,p{margin:0}
h1,h2,h3{letter-spacing:-.034em;line-height:1.1;font-weight:500;font-family:Georgia,serif}
h1{font-size:clamp(36px,6vw,66px);max-width:850px;margin:.3em 0}
h2{font-size:clamp(28px,4.3vw,43px);margin:.32em 0 .45em}
h3{font-size:25px;margin:.2em 0}
p{max-width:75ch}
.k{font-size:12px;font-weight:750;letter-spacing:.12em;text-transform:uppercase;color:var(--green)}
.brand{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:6px;padding:22px 0 14px;border-bottom:1px solid var(--ink);margin-bottom:26px}
.lead{font-size:clamp(18px,2.3vw,21px);max-width:66ch;line-height:1.47}
section{padding:32px 0 35px;border-top:1px solid var(--edge)}
nav{display:flex;flex-wrap:wrap;gap:8px 22px;padding:17px 0 26px}
a{color:var(--green);font-weight:650;font-size:15px;text-underline-offset:4px}
a:hover{color:var(--brick)}
.grid{display:grid;grid-template-columns:minmax(0,1.18fr) minmax(0,1fr);align-items:center;gap:25px;margin:20px 0}
.canvas,.card{background:#fffdf8;border:1px solid var(--edge);border-radius:16px;padding:18px}
.canvas{display:grid;gap:10px;justify-items:center;padding:15px 12px}
.canvas svg{width:100%;display:block;max-height:350px}
.legend{display:flex;flex-wrap:wrap;gap:6px 17px;color:var(--muted);font-size:14px;align-items:center}
.legend span{display:inline-flex;align-items:center;gap:6px}
.legend i{width:13px;height:13px;border-radius:50%;background:var(--blue)}
.legend .early{background:var(--brick)}
.legend .late{background:white;border:2px solid var(--ink);border-radius:3px}
.legend .route{height:0;background:none;border-top:3px dashed #ba7a22;width:22px}
.controls{display:flex;gap:7px;align-items:center;flex-wrap:wrap;margin:7px 0 15px}
select,button{font:inherit;font-size:15px;font-weight:600;color:var(--ink);background:#fffdf8;border:1px solid #99aaa6;border-radius:9px;padding:10px 12px;cursor:pointer;max-width:100%;min-height:43px}
select{font-size:16px;width:100%;padding-left:8px;margin:6px 0 12px}
button[aria-pressed=true]{background:var(--green);color:white;border-color:var(--green)}
button:hover,select:hover{box-shadow:0 0 0 2px #39897555}
:focus-visible{outline:3px solid #d48222;outline-offset:3px}
label,.label{display:block;font-weight:700;font-size:15px}
.cue{font-size:15px;color:var(--muted)}
.strip{padding:14px 16px;border-radius:11px;background:var(--teal);margin:11px 0}
.strip[data-warn=true]{background:var(--rose)}
.strip strong{display:block;font-size:19px;font-weight:700;margin-bottom:3px}
.answer{font:500 26px/1.2 Georgia,serif;margin:6px 0}
.stats{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.stats div{background:#ebece3;border-radius:10px;padding:10px 12px}
.stats strong{display:block;font-weight:650;font-size:19px}
.story{display:flex;gap:12px;flex-wrap:wrap;align-items:baseline}
.story .cue{flex:1 1 275px}
.full{width:100%;justify-content:center;text-align:center}
.hint{margin-top:10px;font-size:15px;color:var(--muted)}
.bar{height:1px;background:var(--edge);margin:12px 0}
#wide{max-width:790px;margin:16px auto 12px}
#wide svg{max-height:315px}
.twos{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:15px}
footer{font-size:15px;color:var(--muted);padding-bottom:40px}
footer p{margin:7px 0}
[hidden]{display:none!important}
@media(max-width:715px){body{font-size:16px}main,header,footer{padding-left:16px;padding-right:16px}.grid,.twos{grid-template-columns:1fr;gap:14px}.brand{margin-bottom:19px}.canvas{padding:12px 8px}.canvas svg{max-height:310px}section{padding:25px 0}.stats strong{font-size:17px}.controls{gap:6px}button{padding:9px}.card{padding:14px}.k{font-size:11px}.legend{font-size:13px;gap:5px 11px}}
@media(max-width:365px){main,header,footer{padding-left:12px;padding-right:12px}.stats div{padding:8px}.stats strong{font-size:16px}select,button{font-size:14px}}
@media print{body{background:white}section,.grid,.twos{break-inside:avoid}button{border-radius:0}nav{display:none}h1{font-size:36px}h2{font-size:28px}.canvas svg{max-height:210px}}
</style></head>
<body id="top">
<header><div class="brand"><span class="k">Fable inquiry · Movement</span><span class="cue">31 December 2026</span></div>
<h1>Which movements can go together?</h1>
<p class="lead">A light is red in the first picture. The second picture tells us where the lights are. It has no colour information. Where could that red light have moved?</p>
<nav><a href="#compare">1. Compare the possibilities</a><a href="#interrupt">2. Interrupt a loop</a><a href="#distant">3. Change the ends</a><a href="#again">4. Use it twice</a></nav></header>
<main>
<section id="compare">
<div class="k">01 · The pictures</div>
<h2>Could red reach the square marked Q?</h2>
<p>Every light moves one place horizontally or vertically. Each later place gets exactly one light. Swapping places is allowed. Nothing appears, disappears or stays put. A lasting failure means the rules have stopped making changes and an impossible route is still open.</p>
<div class="grid">
<div class="canvas">
<div class="legend"><span><i class="early"></i>Earlier red</span><span><i></i>Earlier blue</span><span><i class="late"></i>Later place</span></div>
<svg id="chart" role="img" aria-label="The selected pictures"></svg>
<div class="legend" id="markLegend"><span><i class="route"></i>Step being tested</span></div>
<div class="controls full" id="views"></div>
</div>
<div>
<label for="film">Arrangement</label>
<select id="film"><option>Two small squares</option><option selected>First lasting failure</option><option>Two ways into one place</option><option>Both links point out</option><option>One link each way</option></select>
<div id="walk" class="controls"><button id="prev" aria-label="Previous movement">←</button><span id="which" aria-live="polite"></span><button id="next" aria-label="Next movement">→</button></div>
<div class="stats" aria-live="polite"><div><span class="cue">Red can reach Q</span><strong id="possible"></strong></div>
<div><span class="cue">Ada sends to Q</span><strong id="sent"></strong></div></div>
<div class="strip" id="outcome"><strong id="where"></strong><span id="point"></span></div>
<p class="cue" id="one"></p>
</div>
</div>
<div class="story"><h3>Why can a step be blocked?</h3><p class="cue">If a point has one remaining option, that option rules out its competitors. A path can also come back to its start with only two choices at every intermediate point. Then its loop needs that starting point. Ada has been given both operations. Some restrictions escape both.</p></div>
</section>
<section id="interrupt">
<div class="k">02 · Four ways to block the same step</div>
<h2>What changes if a return is interrupted?</h2>
<p>In the two small squares, a signal can travel around either square in either direction. Each of the four returns can prevent red crossing to Q. Try leaving only one intact. Then switch that one off as well.</p>
<div class="grid">
<div class="canvas"><svg id="turns" role="img" aria-label="Two loops meeting across a single step"></svg>
<span class="cue">Green arrows show the returns left intact.</span></div>
<div><div class="label">Left loop</div><div class="controls" id="lp"></div>
<div class="label">Right loop</div><div class="controls" id="rp"></div>
<div class="controls"><button id="all">Restore all</button><button id="none">Silence all</button></div>
<div id="disrupt" class="strip" aria-live="polite"><strong id="out"></strong><span id="reason"></span></div>
<p class="cue">The two pictures are unchanged. Only the signals inside the arrangement are being interrupted.</p></div>
</div>
</section>
<section id="distant">
<div class="k">03 · A change away from the centre</div>
<h2>Keep the later picture fixed.</h2>
<p>The red light has the same three immediate neighbours in both films. A few earlier lights near the outer loops change places. The paths joining those loops to the middle square now have different lengths.</p>
<div class="twos">
<div><span class="label">Earlier arrangement</span><div class="controls" id="arms"></div></div>
<div><span class="label">Silence these returns</span><div class="controls" id="loss"></div></div></div>
<div class="canvas" id="wide"><svg id="span" role="img" aria-label="The three loops and red deliveries"></svg>
<div class="legend"><span><i class="early"></i>Earlier red</span><span><i></i>Earlier blue</span><span><i class="late"></i>Later place</span></div>
<p class="cue">Red lines show all the routes on which the field passed red. The square Q is left of R.</p></div>
<div class="stats"><div><span class="cue">Complete movements</span><strong id="ways"></strong></div><div><span class="cue">Red at the three neighbours</span><strong id="routes"></strong></div></div>
<div id="distantResult" class="strip" aria-live="polite"><strong id="together"></strong><span id="explain"></span></div>
<p class="cue">With no interruption, the records here use a three-round read. Both interrupted records use five rounds. With the first film and the right returns silent, the central step closed in round three. An extra route to the place above the red light still survived then. It closed in round four.</p>
</section>
<section id="again">
<div class="k">04 · What remains after firing?</div>
<h2>Would the red site fire again?</h2>
<p>Return to the two small squares. For one reading let red through to Q by temporarily removing one block’s influence. Restore it. On the second reading, silence the red delivery to Q as well. Now watch the receiving site itself.</p>
<div class="grid">
<div>
<span class="label">First red delivery to Q</span><div class="controls" id="before"></div>
<span class="label">Who fires with the first receivers?</span><div class="controls" id="partner"></div>
<label for="after">What reaches the receivers next?</label>
<select id="after">
<option value="p0">Eight deliveries with A</option><option value="p1" selected>Eight deliveries with B</option>
<option value="i0">Only A</option><option value="i1">Only B</option><option value="i2">One unrelated pulse</option><option value="i3">No pulse</option>
</select></div>
<div class="card" aria-live="polite">
<span class="k">Second reading · red at Q</span><p class="answer" id="againAnswer"></p>
<p id="againWhy"></p>
<div class="bar"></div><p class="cue" id="value"></p></div>
</div>
<p>A and B are two other sites in the same apparatus. The effect depends on whether a site that is active now fired alongside this receiver earlier. A later red response, considered on its own, cannot establish that red arrived again.</p>
</section>
</main>
<footer><p><strong>What is shown here?</strong> The complete movements are the investigator’s reconstructions. The reported colours and pulse effects are recorded outputs of the supplied field. Paths, the two times, the role of colours and the opportunity to recognise a return were built into the apparatus.</p>
<p>Every control selects a checked example. The file works offline. It makes no claim that the field identifies a uniquely moving object or understands the film.</p><p><a href="#top">Back to the first picture ↑</a></p></footer>
<script>
const data=__EVIDENCE__
const $=id=>document.getElementById(id)
const put=(id,s)=>{$(id).textContent=s}
function control(where,id,label,act){
 const el=document.createElement("button")
 el.id=id
 el.textContent=label
 el.type="button"
 el.addEventListener("click",act)
 $(where).append(el)
}
function selected(id,yes){$(id).setAttribute("aria-pressed",String(yes))}
function choose(where,labels,get,set,redraw){
 labels.forEach((label,k)=>control(where,where+k,label,()=>{set(k);redraw()}))
 return ()=>labels.forEach((_,k)=>selected(where+k,get()===k))
}
const brick="#b33930",blue="#245f9c",green="#056453", ink="#182c38"
function node(s,tag,attrs={},words){
 let el=document.createElementNS("http://www.w3.org/2000/svg",tag)
 for(const [k,value] of Object.entries(attrs))el.setAttribute(k,value)
 if(words!==undefined)el.textContent=words
 s.appendChild(el);return el
}
function same(a,b){return a[0]===b[0]&&a[1]===b[1]}
function chart(id,f,mode="all",way=0,delivered=[]){
 const svg=$(id);svg.replaceChildren()
 const both=f.e.concat(f.l)
 const xs=both.map(p=>p[0]),ys=both.map(p=>p[1])
 const xmin=Math.min(...xs), ymax=Math.max(...ys)
 const pad=41,u=90
 const width=pad*2+u*(Math.max(...xs)-xmin)
 const height=pad*2+u*(ymax-Math.min(...ys))
 svg.setAttribute("viewBox","0 0 "+width+" "+height)
 const enlarged=width>640
 const at=([x,y])=>[pad+(x-xmin)*u,pad+(ymax-y)*u]
 function link(i,j,stroke,w,dash="",type="possible"){
  const [x1,y1]=at(f.e[i]),[x2,y2]=at(f.l[j])
  node(svg,"line",{x1,y1,x2,y2,stroke,"stroke-width":w,"stroke-linecap":"round","stroke-dasharray":dash,"data-use":type,"data-earlier":i,"data-later":j})
 }
 if(mode!=="early"&&mode!=="late"){
  f.neighbours.forEach((row,i)=>row.forEach(j=>link(i,j,"#c9d3cf",mode==="one"?2.2:4)))
  if(id!=="span")link(f.i,f.j,"#b87519",5,"7 8","mark")
  if(mode==="one")f.ways[way].forEach((j,i)=>link(i,j,i===f.i?brick:blue,7,"","selected"))
  delivered.forEach(p=>link(f.i,f.l.findIndex(q=>same(q,p)),brick,9,"","delivered"))
 }
 if(mode!=="late")f.e.forEach((point,i)=>{
   const [cx,cy]=at(point)
   node(svg,"circle",{cx,cy,r:enlarged?(i===f.i?30:22):17,fill:i===f.i?brick:blue,stroke:"white","stroke-width":2})
   if(i===f.i)node(svg,"text",{x:cx,y:cy+(enlarged?12:6),"text-anchor":"middle","font-weight":700,fill:"white","font-size":enlarged?34:17},"R")
 })
 if(mode!=="early")f.l.forEach((point,j)=>{
   const [x,y]=at(point)
   const h=enlarged?(j===f.j?28:21):16
   node(svg,"rect",{x:x-h,y:y-h,width:2*h,height:2*h,rx:5,fill:j===f.j?"#ffebbc":"white",stroke:ink,"stroke-width":3})
   if(j===f.j)node(svg,"text",{x,y:y+(enlarged?12:6),"text-anchor":"middle","font-weight":700,fill:ink,"font-size":enlarged?34:17},"Q")
 })
 return {svg,at}
}
let film=1,view=3,way=0,mask=15,arm=0,loss=0,first=1,partner=0
const facts=[
 ["Each square needs all four of its corners. Either square can block the marked step.","A signal can return around each square without meeting another branch."],
 ["Each rectangle needs all three of its later places. Using the only crossing would leave one place unfilled.","Every loop meets at least two branches. Neither local rule can remove the crossing."],
 ["Two steps into Q are impossible. The rectangle on the left needs all three of its own places.","The marked step is on a small square. This alone does not make it possible."],
 ["Both steps between the loops lead out of the left loop. Nothing could come back to take the vacant place.","The two links survive. Neither ever occurs in a complete movement."],
 ["One step leads each way. The two links can now be used together.","Only one of the five movements uses either link. The earlier colour can reach Q."]]
const tabs=choose("views",["Earlier","Later","All contacts","One movement"],()=>view,k=>view=k,draw)
function draw(){
 const f=data.films[film]
 const mode=["early","late","all","one"][view]
 chart("chart",f,mode,way)
 tabs()
 $("walk").hidden=view!==3
 $("markLegend").hidden=view<2||(view===3&&f.ways[way][f.i]===f.j)
 put("which",(way+1)+" of "+f.ways.length)
 put("possible",f.used+" of "+f.ways.length+" ways")
 put("sent",f.red?(f.blue?"Red and blue":"Red only"):"Blue only")
 const conflict=!!f.used!==f.red
 $("outcome").dataset.warn=conflict
 put("where",conflict?"An impossible route gets through.":f.used?"Red is possible here.":"The crossing is blocked.")
 put("point",facts[film][0])
 put("one",facts[film][1])
 $("chart").setAttribute("aria-label",$("film").selectedOptions[0].textContent+". "+["Earlier red and blue lights.","Later places, with Q marked.","All neighbouring contacts.",f.ways[way][f.i]===f.j?"This movement sends red to Q.":"In this movement red goes elsewhere."][view])
}
$("film").onchange=()=>{film=$("film").selectedIndex;way=0;draw()}
function turn(n){way=(way+n+data.films[film].ways.length)%data.films[film].ways.length;draw()}
$("next").onclick=()=>turn(1);$("prev").onclick=()=>turn(-1)
function changeMask(n){mask=n;showLoops()}
const names=["Via left","Via top","Via bottom","Via right"]
names.forEach((t,i)=>control(i<2?"lp":"rp","direction"+i,t,()=>changeMask(mask^(1<<i))))
$("all").onclick=()=>changeMask(15);$("none").onclick=()=>changeMask(0)
function showLoops(){
 const f=data.films[0],red=data.cuts[mask]
 const {svg,at}=chart("turns",f,"all",0,red?[f.l[f.j]]:[])
 const count=names.filter((_,i)=>mask&(1<<i)).length
 for(let i=0;i<4;i++){
  selected("direction"+i,mask&(1<<i)?true:false)
  if(!(mask&(1<<i)))continue
  const [cx,cy]=at(i<2?[-.5,.5]:[1.5,-.5])
  const r=i%2?18:30
  let direction=[1,0,0,1][i]
  const s=direction?1:-1
  node(svg,"path",{d:"M "+(cx+s*r)+" "+cy+" A "+r+" "+r+" 0 1 "+direction+" "+cx+" "+(cy-r),fill:"none",stroke:green,"stroke-width":3,"stroke-linecap":"round","data-loop":i})
  node(svg,"path",{d:"M "+(cx-s*7)+" "+(cy-r-5)+" L "+(cx+s*2)+" "+(cy-r)+" L "+(cx-s*7)+" "+(cy-r+5),stroke:green,"stroke-width":2,fill:green})
 }
 $("disrupt").dataset.warn=red
 put("out",count+" of 4 intact. "+(red?"Red passes.":"Red is blocked."))
 put("reason",red?"Blue still arrives at Q. No legal movement sends red there.":count===1?"This one signal suffices. Switch it off to see what it prevents.":"Removing a single return can have no visible effect while others still arrive.")
 $("turns").setAttribute("aria-label",$("out").textContent)
}
const armControls=choose("arms",["First film","Second film"],()=>arm,k=>arm=k,showArms)
const cuts=choose("loss",["Neither","Right","Right and centre"],()=>loss,k=>loss=k,showArms)
function showArms(){
 armControls();cuts()
 const f=data.arms[arm],where=f.response[loss]
 chart("span",f,"all",0,where)
 const positions=where.map(([x,y])=>x<0?"left at Q":x>0?"right":"above")
 put("ways",f.ways.length+" in total, "+f.used+" use red at Q")
 put("routes",positions.join(" · "))
 const extra=arm===1&&loss===2
 $("distantResult").dataset.warn=extra
 put("together",extra?"An extra route survives on the right.":arm===0?"Red can only move to the right.":"Red can move left or up.")
 put("explain",arm===0?(loss===0?"Both outer loops need their attachment points. Following the intervening steps forces the red light out of the middle square.":"The left loop alone eventually forces each necessary step. No central return is required."):(extra?"The left side still closes. The middle square no longer supplies a return to stop the extra delivery on the right.":loss===0?"Now both joins leave the middle square free. It has two possible movements.":"Once the left join closes, a return through the middle square closes the right join."))
 $("span").setAttribute("aria-label",$("together").textContent+" "+$("explain").textContent)
}
const ran=choose("before",["Blocked","Let through once"],()=>first,k=>first=k,again)
const withWho=choose("partner",["Site A","Site B"],()=>partner,k=>partner=k,again)
function again(){
 ran();withWho()
 const value=$("after").value,group=value[0]==="p"
 const participants=["helper","early","alone",null]
 const who=participants[Number(value[1])]
 const row=(group?data.echo:data.probe).find(r=>r.omitted_at_first===!!first&&r.first===participants[partner]&&(group?r.second:r.single_pulse)===who)
 const fired=group?row.red_again:row.red
 put("againAnswer",fired?"It fires again.":"It stays quiet.")
 put("againWhy",!first?"The red site has yet to fire. The later contacts alone do not activate it.":who===null?"With no incoming pulse, nothing can reactivate it here.":fired?"It fired earlier. A later contact from other sites can now reactivate it without a red delivery.":"A site that fired alongside it is active again. Their earlier joint activity now suppresses the response.")
 put("value","The sum at the receiver is "+row.drive+". A positive sum makes it fire.")
}
$("after").onchange=again
draw();showLoops();showArms();again()
</script></body></html>
"""


def render():
    return PAGE.replace('__EVIDENCE__', json.dumps(data(), separators=(',', ':')))


if __name__ == '__main__':
    OUT.write_text(render(), encoding='utf-8')
