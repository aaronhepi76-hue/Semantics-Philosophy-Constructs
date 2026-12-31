"use strict";
const el=id=>document.getElementById(id);
const paths=JSON.parse(el('data-steps').textContent);
const reads=JSON.parse(el('data-cases').textContent);
function choose(key,fn,initial) {
  const all=Array.from(document.querySelectorAll('[data-'+key+']'));
  for(const b of all)b.onclick=()=>{
    all.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
    fn(b.dataset[key]);
  };
  all[initial].click();
}
choose('hide',k=>{
  el('copy1').textContent=Number(k)>0?'?':'24';
  el('copy2').textContent=Number(k)>1?'?':'24';
  el('copytext').textContent=[
    'Trace finds the conflict. A single response to 24 would have to be both N and silence.',
    'Trace asks for the possible range of steps. The visible copy already gives us 24. The conflict remains.',
    'Trace asks for a range again. Pick any common step. We still need two replies to one input. The equality of the inputs is enough.'
  ][k];
},2);
let current=0,pos=0;
const words=[
 ['The letters name the original messages. A fourth message is available as a spare. Every demand stays in force.',
  'A1 can wait on a separate message while B1 leaves its old partner.',
  'B1 can join A2. The letters are different. R distinguishes them.',
  'A1 can now join B2. The spare is free again.',
  'C1 joins A2 and B1. R gives a different letter in each case.',
  'C2 joins A1 and B2. Every demand is met. Two messages are now in use.'],
 ['All three messages are in use. With every demand active there is no legal first move.',
  'Set aside the A1 requirement with W = 0. Prepare message 2 to read W. A1, B1 and B2 now give 2, 0 and 1. Move A1.',
  'Move B1 to join A2. Both changed messages can use R. The set-aside requirement can return as soon as the readers are prepared.',
  'C1 joins A2 and B1. R distinguishes the three cases.',
  'C2 joins A1 and B2. The final messages and all the obligations are exactly the same as with the spare.']
];
function draw(){
  const p=paths[current],m=[['A1','A2'],['B1','B2'],['C1','C2'],[]];
  for (const [what,to] of p.slice(0,pos)){
    const g=m.find(x=>x.includes(what));
    g.splice(g.indexOf(what),1);m[to-1].push(what);
  }
  const latest=pos?p[pos-1][0]:'',last=pos===p.length;
  el('slots').replaceChildren();
  m.forEach((g,i)=>{
    if(i===3&&current===1)return;
    const box=document.createElement('div'),unique=new Set(g.map(x=>x[0]));
    const w=current===1&&pos===1&&i===1;
    box.className='slot'+(w?' special':'')+(g.length?'':' empty');
    const via=g.length===0?'Unused':g.length===1?'One case':w?'Read W':unique.size===g.length?'Read R':'Read P';
    box.innerHTML='<small>Message '+(i+1)+'</small><div class="dots">'+g.sort().map(x=>
      '<strong class="'+(x===latest?'just':'')+'">'+x+'</strong>').join('')+'</div><small>'+via+'</small>';
    el('slots').append(box);
  });
  el('slots').classList.toggle('three',current===1);
  el('journey').textContent=words[current][pos];
  el('count').textContent=pos?'Move '+pos+' of '+p.length:'Start';
  el('prev').disabled=pos===0;
  el('next').textContent=last?'Start again':'Next move →';
}
choose('way',v=>{current=Number(v);pos=0;draw();},0);
el('next').onclick=()=>{pos=(pos+1)%(paths[current].length+1);draw()};
el('prev').onclick=()=>{if(pos>0){pos--;draw()}};
choose('show',key=>{
  const grouped={};
  for(const [label,type,p,r,w,old,answer,other] of reads[key]){
    (grouped[w]??=[]).push(type+' '+(label.endsWith('a')?'quiet':'pulse'));
  }
  el('groups').replaceChildren();
  Object.keys(grouped).forEach(w=>{
    const row=document.createElement('div');
    row.className='entry group';
    const mark=document.createElement('strong');
    mark.textContent='W = '+w;
    const desc=document.createElement('span');
    desc.textContent=grouped[w].join(' · ');
    row.append(mark,desc);el('groups').append(row);
  });
  el('jobtext').textContent={
    ordinary:'The second job works. But zero can now come from any of the three cases. We have lost their identities.',
    protected:'We can identify the cases. In B2, reading 1 leaves open whether the branch acted. The two B2 histories have the same reading.',
    four:'The branch can be reported. But the common 3 for disturbed A1 and B2 prevents identification.',
    five:'Only the two B1 histories are together. Both give the same required answers. Either job is possible.'
  }[key];
},1);
choose('condition',v=>{
  const pair=[[[1,2],[3,2]],[[3,4],[1,4]],[[3,2],[1,2]],[[1,4],[3,4]]][v];
  pair.forEach(([a,b],i)=>{
    el('word'+(i+1)).textContent=a+' then '+b;
    el('same'+(i+1)).textContent=(a<3)===(b<3)?'Same range':'Different ranges';
  });
  el('paired').textContent=Number(v)<2?'If both services share the pulse condition, agreement picks out the first setting.':'The reading that indicated the first setting under the old condition now indicates the second. The relation between the pulses matters.';
},0);
const bag=new Map();
function files(){
  document.querySelectorAll('a[data-file]').forEach(a=>{
    const f=a.dataset.file;
    if(!bag.has(f)){
      const bytes=Uint8Array.from(atob(el('data-'+f).textContent.trim()),c=>c.charCodeAt(0));
      bag.set(f,URL.createObjectURL(new Blob([bytes],{type:'application/octet-stream'})));
    }
    a.href=bag.get(f);
  });
}
files();
const nav=Array.from(document.querySelectorAll('nav a[href^="#"]'));
function sync(){
  const here=nav.filter(a=>el(a.hash.substring(1))?.getBoundingClientRect().top<125).at(-1) || nav[0];
  for(const a of nav)a.classList.toggle('active',a===here);
  el('mobile').value=here.hash;
}
let busy=false;
addEventListener('scroll',()=>{if(!busy){busy=true;requestAnimationFrame(()=>{sync();busy=false})}},{passive:true});
function locate(){
  const t=el(location.hash.slice(1));
  if(t?.tagName==='DETAILS'){t.open=true;t.scrollIntoView({block:'start'})}
  sync();
}
el('mobile').onchange=e=>{location.hash=e.target.value;locate()};
addEventListener('hashchange',locate);
document.querySelectorAll('a[href^="#src-"]').forEach(a=>a.addEventListener('click',()=>{el(a.hash.slice(1)).open=true}));
locate();
