'use strict';
(()=>{
const $=id=>document.getElementById(id);
const ed=JSON.parse($('dataset').textContent),cases=ed.cases.map(item=>({...item,columns:Trace.labels(item)}));
const elem=tag=>document.createElement(tag);
function h(tag,cl,txt){const e=elem(tag);if(cl)e.className=cl;if(txt!==undefined)e.textContent=txt;return e}
const div=cl=>h('div',cl);
const p=(txt,cl='')=>h('p',cl,txt);
function button(txt,fn,cl=''){
  const b=h('button',cl,txt);b.type='button';b.onclick=fn;return b;
}
const line=(...nodes)=>{const d=div('line');d.append(...nodes);return d};
const info=(label,body)=>{const s=div('permission');s.append(h('h3','',label),p(body));return s};
const cap=t=>p(t,'cap');
function fold(t,parent,c=''){const e=h('details',c);e.append(h('summary','',t));parent.append(e);return e}
function press(b,state){b.setAttribute('aria-pressed',String(state));return b}
const query=new Map(),notes=new Map(),titles={compare:'Question',rows:'Records',gaps:'Gaps',plan:'Plan',keep:'Keep',proof:'Evidence',origin:'Sources'};
let c=cases[0],q=Trace.blank(c),tab='compare',pairN=0,expanded=false,showIndex=false;
const report=message=>{$('alert').textContent=message;$('alert').hidden=!message};
const plus=(arr,k)=>arr.includes(k)?arr.filter(x=>x!==k):[...arr,k];
const csv=(words)=>words.length===0?'no fields':words.length===1?words[0]:words.slice(0,-1).join(', ')+' and '+words.at(-1);
const list=ks=>csv(ks.map(k=>c.columns[k]));
const raw=x=>JSON.stringify(x,null,2);
function format(v,k){
  if(c.custom)return String(v);
  if(v===null&&['waits','switches'].includes(c.id))return 'Unavailable';
  if(c.id==='uses'&&k==='kept'&&v==='-')return 'None';
  if(v===null)return k==='register'?'No reference':'Held';
  if(typeof v==='boolean')return v?'Yes':'No';
  if((k==='act')&&v==='L')return 'Left';
  if((k==='act')&&v==='R')return 'Right';
  if(Array.isArray(v))return v.length?v.join(' · '):'None fit';
  if(typeof v==='string'&&v==='-')return 'Silent';
  return String(v);
}
function modal(title,...nodes){
  $('modal').replaceChildren(h('h2','',title),...nodes);
  $('modal').firstChild.id='dlgtitle';
  if(!$('dialog').open)$('dialog').showModal();
  $('dialog').scrollTop=0;
}
const close=()=>$('dialog').close();
const txt=(name,kind)=>h('span',kind,name);
function hideDrawer(){
  $('aside').classList.remove('expanded');document.body.style.overflow='';
  $('main').inert=false;$('browse').setAttribute('aria-expanded','false');
}
function select(id){
  const next=cases.find(a=>a.id===id);
  if(!next)return;
  c=next;q=query.get(id)||Trace.blank(c);tab='compare';expanded=false;pairN=0;hideDrawer();report('');
  try{history.replaceState(null,'','#'+id)}catch(e){}
  render();window.scrollTo(0,0);
}
function tabGo(t){
  tab=t;render();$((t==='keep'||t==='plan')?'answer':'tabs').scrollIntoView({block:'start'});
}
function edit(update,dest='',top=true){
  const s={...q,...update};
  Trace.validate(c,s);q=s;
  pairN=0;if(dest)tab=dest;
  render();
  if(top)$('answer').scrollIntoView({block:'start'});
}
function pattern(p){
  return p.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().match(/[a-z0-9]+/g)||[];
}
function browse(){
  const key=$('find').value.trim(),tokens=pattern(key);
  const hit=arr=>{const all=pattern(arr.join(' ')).join(' ');return tokens.every(x=>all.includes(x))};
  const box=$('cases');box.replaceChildren();
  const visible=cases.filter(x=>hit([x.id,x.study,x.title,x.about,...Object.values(x.columns),...x.rows.map(r=>r.name),...(ed.index[x.study]?.aliases||[])]));
  box.append(cap(visible.length+' interactive cases'));
  for(const a of visible){
    const e=button('',()=>select(a.id));
    if(c.id===a.id)e.setAttribute('aria-current','true');
    e.append(txt(String(cases.indexOf(a)+1).padStart(2,'0'),'num'),txt(a.title));
    box.append(e);
  }
  const idx=$('indexList');idx.replaceChildren();
  const records=Object.entries(ed.index).filter(([id,r])=>hit([id,r.title,r.comparison,...r.aliases,...r.paths]));
  $('index').textContent=(showIndex||key?'Hide ':'Browse ')+records.length+' indexed studies';
  if(!showIndex&&!key)return;
  idx.append(p('An index entry locates work. Only the cases above have editable comparisons.','mini tight'));
  for(const [id,r]of records){
    const b=button(r.title,()=>study(id),'study');
    b.append(h('small','',id));idx.append(b);
  }
  if(!records.length)idx.append(p('No matches in this index. Try a shorter term.','mini'));
}
function study(id,trail=[]){
  const a=ed.index[id],data=div();
  data.append(cap(id),p(a.comparison,'tight'),p('Also indexed under '+a.aliases.join(', ')+'.','mini'));
  for(const x of cases.filter(x=>x.study===id))data.append(button('Open · '+x.title,()=>{close();select(x.id)},'link'));
  if(trail.length)data.prepend(button('← '+ed.index[trail.at(-1)].title,()=>study(trail.at(-1),trail.slice(0,-1)),'link'));
  const direct=Object.keys(ed.index).filter(k=>ed.index[k].studies.includes(id));
  const chains=new Map([[id,[id]]]),queue=[id];
  while(queue.length){
    const next=queue.shift();
    for(const [key,entry] of Object.entries(ed.index)){
      if(!entry.studies.includes(next)||chains.has(key))continue;
      chains.set(key,[...chains.get(next),key]);queue.push(key);
    }
  }
  const further=[...chains.keys()].filter(k=>k!==id&&!direct.includes(k));
  function related(keys,label,back=false){
    if(!keys.length)return;
    const group=fold(label+' · '+keys.length,data);
    for(const key of keys){
      group.append(button(ed.index[key].title,()=>study(key,[...trail.slice(-20),id]),'study'));
      if(back)group.append(p(chains.get(key).join(' → '),'mini'));
    }
  }
  related(a.studies,'Earlier work this entry draws on');
  related(direct,'Direct uses to reconsider if this changes');
  related(further,'Further studies connected through the index',true);
  if(a.studies.length||direct.length)data.append(p('These are links recorded in the study index. They indicate where to look. A change to one claim need not invalidate the rest.','mini tight'));
  const refs=fold('Repository paths · '+a.paths.length,data);
  for(const f of a.paths)refs.append(h('pre','',f));
  data.append(p('The full archive contains the listed paths. The standalone reader includes the selected values and passages.','mini tight'));
  modal(a.title,data);
}
function header(){
  const intro=c.id==='switches'?'One switch sees a mark. Another hears a word. The detector points right when their settings differ. Can they meet all the selected directions?':
    c.id==='waits'?'Compare what happened in each order with the reported effect of blocking a delivery. The last two columns belong to a separate continuation.':c.about;
  $('mast').replaceChildren(line(p('Fable Inquiry   /   '+(c.custom?'Supplied here':c.modes?'Deduction':'Archived evidence')+'   /   '+String(cases.indexOf(c)+1).padStart(2,'0'),'kicker'),
      button('Reset case',()=>{expanded=false;edit(Trace.blank(c),'compare',false);report('')},'link')),
      h('h1','',c.title),p(intro,'lead'));
  if(tab!=='keep'&&(q.target!==c.target||raw(q.view)!==raw(c.view)||q.mode!==(c.modes?Object.keys(c.modes)[0]:'records')))
    $('mast').append(info('Current question',c.modes?c.modes[q.mode].label+' · '+c.columns[q.target]:
      'Could '+(q.view.length?list(q.view):'one constant answer')+' determine '+c.columns[q.target]+' for this selection?'));
}
function witness(a){
  let pool=a.conflicts.length?a.conflicts:a.gaps.length?a.gaps:a.pairs.filter(t=>t.req);
  if(!pool.length)pool=a.pairs;
  const els=[];
  if(pool.length){
    const pair=pool[pairN%pool.length],pairBox=div('pair');
    for(const i of [pair.i,pair.j]){
      if(i===pair.j)pairBox.append(h('div','versus','vs'));
      const d=div('example');d.append(h('b','',c.rows[i].name));
      for(const key of [...q.view,q.target]){
        const value=Trace.locate(c,q,i+'.'+key),v=div(key===q.target?'finish':'');
        v.append(p(c.columns[key],'mini'),txt(value.hidden?'Withheld':format(value.cell.v,key),'v'));
        d.append(v);
      }
      pairBox.append(d);
    }
    els.push(pairBox);
  }
  let count=pool.length;
  const bar=div('bar');
  bar.append(p(a.active.length+' of '+c.rows.length+' rows · '+(a.conflicts.length?a.conflicts.length+' conflicting '+(a.conflicts.length===1?'pair':'pairs'):a.pairs.length+' pairs checked'),'mini'));
  if(count>1)bar.append(button('Next pair  '+(pairN%count+1)+' / '+count,()=>{pairN++;answer(a)},'link'));
  else bar.append(button('Inspect rows →',()=>tabGo('rows'),'link'));
  els.push(bar);
  return els;
}
function answer(a){
  let title,body,parts=[];
  const v=a.state;
  if(c.modes){
    title={fits:'The settings can meet every requirement',conflict:'The requirements clash',open:'A requirement is missing',empty:'Include at least one case'}[v];
    if(v==='conflict')body='Every local setting in the listed cases occurs an even number of times. The detector would have to turn right an odd number of times. No fixed settings can do both.';
    else if(v==='fits')body='The settings below meet the included cases. '+(a.assignments===1?'For the local records used here, this is the only table.':a.assignments+' assignments to the local settings work.');
    else body=v==='empty'?'Include a row to begin.':'A missing reading keeps that requirement open. Excluding a row deliberately changes the job.';
    const x=div('pad');
    if(a.certificate)x.append(p('Conflicting rows · '+a.certificate.map(i=>c.rows[i].name).join('   /   ')));
    if(a.settings){
      for(const [k,w]of a.variables.entries())x.append(p((a.variables.length>1?'Part '+(w.part+1)+'  ·  ':'')+w.fields.map((f,j)=>c.columns[f]+' '+w.values[j]).join('  +  ')+'  →  set '+a.settings[k],'tight'));
    }
    x.append(button('See the requirements →',()=>tabGo('rows'),'link'));parts.push(x);
  }else{
    title={conflict:'The same record gives two answers',fits:'One table fits these rows',constant:'Every included answer is the same',
           open:'The record leaves this open',empty:'Too few cases to compare'}[v];
    if(v==='conflict'){
      body=q.view.length?'These two rows agree on every selected input. They give different results for “'+c.columns[q.target]+'”. A rule using only these inputs could not give both answers.':'These rows call for different results. One constant answer cannot meet both requirements.';
    }else if(v==='fits')body='For every pair with different results, at least one selected input differs. The recipient might have used something else.';
    else if(v==='constant')body='A constant answer fits this selection. It cannot tell us which of these inputs mattered.';
    else if(v==='open')body='At least one value is withheld. No fully visible pair settles this.'+(c.domains?' Gaps checks what follows if we limit the possible replacements.':'');
    else body='Select at least two rows to compare their consequences.';
    parts=witness(a);
  }
  const shell=div('result '+v),head=div('verdict'),main=div();
  main.append(h('h2','',title),p(body));
  head.append(txt(({conflict:'≠',fits:'=',constant:'=',open:'?',empty:'·'})[v],'seal'),main);
  shell.append(head,...parts);
  $('answer').replaceChildren(shell);
  if(c.id==='arrival'&&tab==='compare')$('answer').append(button('Try two copies of a hidden arrival time',()=>arrivalTry(2),'link'));
  if(!c.modes&&v==='fits'&&a.constraints.kind!=='listed'){
    const b=button('Read access conditions',()=>{tabGo('compare');$('access-limit')?.scrollIntoView()},'link');
    const msg={later:'A selected field is available only later.',elsewhere:'A selected field is outside this recipient’s record.',examiner:'This is an examiner’s comparison.'};
    if(a.constraints.kind!=='examiner'&&a.constraints.localSets.some(set=>set.every(k=>q.view.includes(k))))
      msg[a.constraints.kind]+=' The selected local fields alone already suffice on these rows.';
    $('answer').append(line(p(msg[a.constraints.kind],'mini'),b));
  }
  if(q.skip.length||q.hide.length||q.withhold.length){
    const b=button('Restore rows and values',()=>edit({skip:[],hide:[],withhold:[]},tab,false),'link');
    if(Gaps.options(c,q).length)$('answer').append(button('Check assumptions about the gaps →',()=>tabGo('gaps'),'link'));
    $('answer').append(line(p(q.skip.length+' excluded · '+(q.hide.length+q.withhold.length)+' withheld','mini'),b));
    challengeControls(a);
  }
}

function sampleButton(){
  const cut=c.rows.map((r,i)=>i).filter(i=>!c.sample.includes(i));
  const narrow=cut.length===q.skip.length&&cut.every(i=>q.skip.includes(i));
  return button(narrow?'Use all '+c.rows.length+' rows':'Use five-row extract',()=>edit({skip:narrow?[]:cut}));
}
function compare(a,box){
  if(c.custom||c.id==='uses')box.append(button('What must be kept until later? →',()=>tabGo('keep'),'primary'));
  if(c.id==='access')box.append(line(button('Check a two-reading plan →',()=>tabGo('plan'),'primary'),button('Explore the proof for many senses',bounds,'link')));
  if(c.modes){
    box.append(h('h3','','How are the settings combined?'));
    const b=div('chips');
    for(const [m,v] of Object.entries(c.modes))
      b.append(press(button(v.label,()=>edit({mode:m})),m===q.mode));
    box.append(b);
    box.append(h('h3','','What must the detector do?'));
    const goals=div('chips');
    for(const j of c.jobs)goals.append(press(button(c.columns[j],()=>edit({target:j})),q.target===j));
    box.append(goals,p(c.grant),info('Try omitting one row','In Records remove any one of the four cases. A possible rule for the remaining cases may be impossible to extend to the fourth.'));
    box.append(button('New question · can one set of private rules extend?',()=>{
       edit({...Trace.blank(c),target:'differ',skip:[0,3]});challenge();
    },'link'));
    return;
  }
  const target=h('select');target.id='outcome';target.setAttribute('aria-label','Outcome to explain');
  for(const [k,name] of Object.entries(c.columns)){
    const option=h('option','',name);option.value=k;option.selected=k===q.target;target.append(option);
  }
  target.onchange=()=>edit({target:target.value,view:q.view.filter(k=>k!==target.value)});
  const lead=h('label','cap','What needs explaining?');lead.htmlFor='outcome';
  box.append(line(lead,target));
  if(c.custom)box.append(button('Edit supplied table',paste,'link'));
  const band=div('fieldset');band.append(cap('Which records could we use?'));
  const inputs=div('chips');
  for(const [k,name] of Object.entries(c.columns))if(k!==q.target){
    const on=q.view.includes(k);
    const b=press(button('',()=>edit({view:plus(q.view,k)})),on);
    b.append(txt(on?'✓':'+','mark'),txt(name));inputs.append(b);
  }
  band.append(inputs,p('Select one or more fields. Removing a field limits the proposed rule. Withholding a reading in Records limits what we can check about it.','mini'));
  box.append(band);
  if(c.sample){
    const b=div('call');b.append(sampleButton());
    if(q.target!=='spacing')b.append(button('Try spacing alone',()=>edit({view:['spacing']})));
    box.append(b,p('The extract includes all four cases at one pixel and only the immediate change at four pixels.','mini tight'));
    box.append(button('New question · compare two copies of one hidden spacing',cameraTry,'link'));
  }
  if(c.id==='rail'&&q.view.length===1&&q.view[0]==='register'&&q.target==='given'&&!q.hide.length&&!q.skip.length){
    box.append(info('What if the two empty references were missing from the archive?',
        'Try allowing every position, then just three messages, then the supplied rule itself. Each asks something different.'),railTry());
  }
  const access=a.constraints;
  const limit=div('permission '+access.kind);limit.id='access-limit';
  const name={examiner:'Examiner’s comparison',later:'Selection includes later information',elsewhere:'Selection includes outside information',listed:'Within the listed access'}[access.kind];
  limit.append(h('h3','',name));
  if(access.at)limit.append(p('Point of use · '+access.at,'mini tight'));
  if(access.later?.length)limit.append(p('Available later · '+list(access.later)));
  if(access.outside?.length)limit.append(p('Outside this record · '+list(access.outside)));
  limit.append(p(access.note));
  if(access.permitted?.length)limit.append(button('Use only the listed inputs',()=>edit({view:access.permitted}),'link'));
  box.append(limit);
  const ways=fold('Which combinations would suffice on these rows?',box);
  ways.append(p('These are the smallest sets under removal of a field. Some are later consequences or belong to another part. Select one to check its access.','mini'));
  const items=div('ways');
  for(const set of a.minima){
    const w=Trace.access(c,{...q,view:set,early:q.early.filter(k=>set.includes(k))});
    const b=button(set.length?list(set):'Constant response',()=>edit({view:set}));
    b.append(h('small','mini',({examiner:'Examiner only',later:'Includes later information',elsewhere:'Includes outside information',listed:'Within listed access'})[w.kind]));
    items.append(b);
  }
  if(!a.minima.length)items.append(p(a.missing.length?'A result is missing.':a.active.length<2?'Too few records.':'No set of the listed fields separates all the different answers in the visible data.'));
  ways.append(items);
  const use=div('call');
  use.append(button('Compare records',()=>tabGo('rows')),button(c.custom?'Inspect this question →':'Inspect the earlier work →',()=>tabGo('proof'),'primary'));box.append(use);
}
function inspect(key){
  const s=Trace.locate(c,q,key),cell=s.cell,extra=key[0]==='@';
  const box=div();
  if(s.problem&&!s.out&&!q.hide.includes(key)){
    box.append(p(s.problem),p('This entry stays unavailable until the source has been reviewed.'),
      h('pre','',cell.src+' · '+cell.ptr),h('pre','',raw(cell.raw)));
    return modal(s.label,box);
  }
  box.append(p(s.out?'The row is excluded.':s.hidden?'This value is withheld from the calculation.':'Value used by the comparison','mini'));
  if(!s.hidden){
    box.append(h('pre','',raw(cell.v)));
    const k=key.split('.')[1];
    if(c.id==='arrival'&&k==='drive')box.append(p('This record uses the examiner’s calculation. A signal forcing South high can bypass the operation in the local procedure.'));
    if(c.id==='camera'&&['possible','now','shift'].includes(k))box.append(p('This is a comparison calculated by the examiner. See Sources for the rule.'));
    if(cell.op!=='value'){
      box.append(cap('How this entry was read'),p(cell.op),h('pre','',raw(cell.raw)));
    }
  }
  const ids=[];
  for(const [i,row] of c.rows.entries())for(const [name,t]of Object.entries(row.cells)){
    if(t.src===cell.src&&t.ptr===cell.ptr&&t.op===cell.op)ids.push(i+'.'+name);
  }
  if(ids.length>1){
    box.append(p('This exact reading is displayed in '+ids.length+' cells. The link below changes every display of this reading in this case.','mini tight'));
    const all=ids.every(n=>q.hide.includes(n));
    box.append(button(all?'Restore every copy':'Withhold every copy',()=>{
      close();edit({hide:all?q.hide.filter(x=>!ids.includes(x)):[...new Set([...q.hide,...ids])]},tab,false);
    },'link'));
  }
  const column=cell.src.endsWith('.csv')?' · table indices start at 0, including the heading':'';
  box.append(cap('Source in this edition'),h('pre','',cell.src+'\n'+cell.ptr+column));
  if(!c.custom)box.append(p('File SHA-256','mini'),h('code','',ed.sources[cell.src]));
  const op=s.out?'Include row':s.hidden?'Restore reading':'Withhold reading';
  box.append(div('tight'),button(op,()=>{
    close();const x=s.out?{skip:plus(q.skip,Number(key.split('.')[0]))}:extra?{withhold:plus(q.withhold,key.slice(1))}:{hide:plus(q.hide,key)};
    edit(x,tab,false);
  },'primary'));
  modal(s.label,box);
}
function grid(a,box){
  const top=div('line');top.append(h('h3','',a.active.length+' included · '+c.rows.length+' in this case'));
  if(!c.modes)top.append(button(expanded?'Selected fields':'All fields',()=>{expanded=!expanded;render()}));
  box.append(top,p('Choose a value for the source or to withhold it. Untick a row to remove that entire requirement. Changes affect this question only.','mini tight'));
  if(c.sample)box.append(sampleButton());
  const keys=expanded&&!c.modes?Object.keys(c.columns).filter(k=>k!==q.target):q.view;
  const viewport=div('matrix');viewport.tabIndex=0;
  const t=elem('table'),th=elem('thead'),r=elem('tr'),rows=elem('tbody');
  r.append(h('th','','Include'));
  for(const k of [...keys,q.target])r.append(h('th',k===q.target?'target':'',c.columns[k]));
  th.append(r);t.append(th,rows);
  for(const [i,row] of c.rows.entries()){
    const tr=h('tr',q.skip.includes(i)?'omit':'');
    const on=elem('input');on.type='checkbox';on.checked=!q.skip.includes(i);
    on.onchange=()=>edit({skip:plus(q.skip,i)},'rows',false);
    const lab=h('label','pick');lab.append(on,txt(row.name));
    const cell=elem('th');cell.scope='row';cell.append(lab);tr.append(cell);
    for(const k of [...keys,q.target]){
      const key=i+'.'+k,f=Trace.locate(c,q,key);
      const td=h('td',k===q.target?'target':'');
      const b=press(button(f.out?'—':q.hide.includes(key)?'Withheld':f.problem?'Unavailable':
        format(f.cell.v,k),()=>inspect(key)),f.hidden&&!f.out);
      b.setAttribute('aria-label',row.name+' · '+c.columns[k]+' · '+b.textContent);
      td.append(b);tr.append(td);
    }
    rows.append(tr);
  }
  viewport.append(t);box.append(viewport,p('Scroll a wide table to see more. The last column is the requested outcome.','mini'));
}
function trace(a,box){
  if(c.modes){
    box.append(h('h3','','Why the settings must agree or differ'),p('Each local record always calls for one setting. For the private switches the detector goes right only when an odd number of settings are high. A single reader controls the direction directly.','tight'));
    box.append(p('For the second use this reader accepts a short list of complete statements at the specified rows. An unfamiliar requirement stays open. Check the sentences in Records.','mini'));
    const rows=div('ways');
    for(const line of a.equations){
      const selected=a.certificate?.includes(line.row);
      const label=line.bits.map(j=>{
        const k=a.variables[j];return 'Part '+(k.part+1)+' for '+k.fields.map((n,i)=>c.columns[n]+' '+k.values[i]).join(' + ');
      });
      rows.append(p((selected?'◆ ':'')+label.join('  /  ')+' → '+(line.result?'Right':'Left')));
    }
    box.append(rows);
    if(a.certificate)box.append(info('An impossible set of instructions','In the marked rows, every particular setting appears an even number of times. However each is set, it contributes an even number of highs across those rows. The required directions call for an odd total. The same private rules cannot meet them all.'));
    else if(a.state==='fits')box.append(p('Substitute the settings given above. Each included row yields the required direction. A solution need not be unique.'));
    else box.append(p('No complete set of rules has been claimed for the missing requirements.'));
    return;
  }
  currentTrace(a,box);
  if(c.custom)return;
  box.append(h('h3','','What the earlier calculation checked'));
  box.append(p('These checks follow the original claim. Changing the question above does not turn them into checks of the new claim. Excluded rows and withheld readings apply here too.','mini tight'));
  const audited=Trace.audit(c,q);
  for(const [idx,step]of audited.entries()){
    const d=fold('',box,'check');
    const literal=step.reported;
    d.firstChild.append(txt(literal?'Reported values only':step.state==='open'?'Open':step.state==='conflict'?'Disagrees':'Matches','badge '+step.state),txt(step.label));
    d.open=step.state!=='fits'||idx===0;
    if(literal)d.append(p('The stored statements match these tests. The effect reported at round five still needs checking.'));
    else if(step.state==='fits')d.append(p(step.note));
    else d.append(p(step.state==='open'?'A reading is unavailable, excluded or withheld.':'The checked values disagree with the stated comparison.'));
    for(const t of step.tests){
      const relation=div('rung');
      for(const [idx,s] of [t.left,t.right].entries()){
        if(idx)relation.append(txt(t.op==='is'?'=':t.op,'mark'));
        const x=s.out?'Excluded':s.hidden?'Withheld':s.key?raw(s.cell.v):t.left.hidden?'Required value':'Required '+raw(s.cell.v);
        relation.append(s.key?button(s.label+'  ·  '+x,()=>inspect(s.key)):txt(x));
      }
      d.append(relation);
    }
  }
  if(c.see)box.append(button('Next case · '+cases.find(r=>r.id===c.see).title,()=>select(c.see),'link'));
}
function origin(box){
  box.append(h('h3','','Who had which information?'),p(c.who,'tight'),p(c.grant),p(c.limit));
  if(c.custom){
    const table=fold('Original supplied table, including any withheld values',box);
    table.append(h('pre','tableNotes',c.fingerprint));box.append(button('Edit table',paste,'link'));return;
  }
  const meta=c.ref;
  const source=fold('Show the original passage',box);
  source.append(h('pre','',meta.src+' · '+meta.ptr),p(meta.raw,'excerpt'));
  box.append(p('The quoted record here is independent of any hidden value in the working question. Search the full index for other readings.','mini tight'));
  const rules=[c.gapsource,c.gaprange,c.numbering,c.derived,c.firingRule,c.promotion,c.motor].filter(Boolean);
  if(rules.length){
    const note=fold('Where the rule or derived value came from',box);
    for(const s of rules)note.append(p(s.src+' · '+s.ptr,'mini'),h('pre','',s.raw));
  }
  const refs=new Set([meta.src,...rules.map(s=>s.src),...c.rows.flatMap(r=>Object.values(r.cells).map(e=>e.src)),...Object.values(c.extras).map(e=>e.cell.src)]);
  for(const path of refs)box.append(h('pre','',path+'\nSHA-256  '+ed.sources[path]));
  box.append(button('See related study paths',()=>study(c.study)));
}
/*REVIEW_VIEW*/
/*TABLE_VIEW*/
/*CARRY_VIEW*/
/*GAP_VIEW*/
/*BLANKS_VIEW*/
/*ORDERS_VIEW*/
/*OCCASION_VIEW*/
function occasionSheet(messages=false){
  hideDrawer();
  const drawing=div(''),heading=messages?'What does the later use require?':'What was actually entered?';
  const intro=messages?'There are eight possible early histories. Which of them can a later operation treat as the same?':
    'Two operations agree whenever every change is entered. Keep the readings fixed and change which entries are made.';
  if(messages)messagesIllustration(drawing);else entryIllustration(drawing);
  modal(heading,p(intro,'tight'),drawing,
    button(messages?'Return to the three readings':'Compare three uses of memory',()=>occasionSheet(!messages),'link'),
    p('The investigator supplied these requirements. This is a comparison of two explanations on paper. It does not establish which operation an Ada uses.','mini tight'));
}
$('occasion').onclick=()=>occasionSheet();
function writeSheet(){
  hideDrawer();
  const view=div('');
  writeIllustration(view);
  modal('Was the same value written again?',view,p('These cases assume every enabled offer writes. They do not establish that a mechanism actually writes redundant values.','mini'),
    button('Compare the interruption at three readings',()=>occasionSheet(),'link'));
}
$('writes').onclick=writeSheet;
/*PLAN_VIEW*/
/*BOUNDS_VIEW*/
function render(){
  query.set(c.id,q);
  const a=Trace.examine(c,q);
  const open=[...document.querySelectorAll('#body details[open]')].map(e=>e.firstChild.textContent);
  const old=document.querySelector('.matrix'),pos=old?[old.scrollTop,old.scrollLeft]:[0,0];
  browse();header();if(tab!=='plan'&&tab!=='keep')answer(a);
  $('tabs').replaceChildren();
  for(const [k,title]of Object.entries(titles)){
    if(k==='gaps'&&!c.domains||(k==='plan'||k==='keep')&&c.modes)continue;
    const b=button(title,()=>tabGo(k),tab===k?'active':'');
    if(tab===k)b.setAttribute('aria-current','page');
    $('tabs').append(b);
  }
  const box=$('body');box.replaceChildren();
  if(tab==='compare')compare(a,box);if(tab==='rows')grid(a,box);
  if(tab==='gaps')conditional(a,box);
  if(tab==='plan')planCard(box);
  if(tab==='keep')carryCard(box);
  if(tab==='proof')trace(a,box);if(tab==='origin')origin(box);
  if(c.id==='waits')showRoundFive();
  if(c.id==='switches')showRequirements();
  for(const d of box.querySelectorAll('details'))if(open.includes(d.firstChild.textContent))d.open=true;
  const now=box.querySelector('.matrix');if(now){now.scrollTop=pos[0];now.scrollLeft=pos[1]}
  $('foot').replaceChildren(cap('Limit of this case'),p(c.limit,'mini'),button('Read sources',()=>tabGo('origin'),'link'));
}


function download(name,src,type){
  const link=elem('a'),url=URL.createObjectURL(new Blob([src],{type}));
  link.href=url;link.download=name;document.body.append(link);link.click();
  link.remove();setTimeout(()=>URL.revokeObjectURL(url),10000);
}
const recalculated=new WeakMap();
function write(){
  const prior=recalculated.get(q),note=()=>notes.get(c.id)||'';
  const comment=elem('textarea');comment.maxLength=8000;comment.id='comment';comment.value=note();
  comment.oninput=()=>notes.set(c.id,comment.value);
  const label=h('label','','What might change your conclusion?');label.htmlFor='comment';
  const buttons=div('call');
  buttons.append(button('Save question',()=>{
    const packet=Trace.save(c,q,ed.logic,note());
    download(c.id+(prior?'-recalculated':'')+'-question.json',raw(packet)+'\n','application/json');close();
  },'primary'),button('Download report',()=>{
    const res={...Trace.summary(c,q),consultation:Plan.solve(Trace,c,q),earlierMessage:Carry.solve(Trace,c,q),
      ...(q.skip.length?{extensions:{joint:Challenge.widen(Trace,c,q),plan:Plan.extend(Trace,c,q),keep:Carry.extend(Trace,c,q)}}:{}),
      ...(q.carry?.full?{grid:c.whole}:{})},text=[c.title,'',c.grant,'',
        'Rule under consideration',c.modes?c.modes[q.mode].label:list(q.view),'Requested result · '+res.fields[q.target],
        ...(res.scope?[res.scope]:[]),
        'Comparison · '+res.verdict+' on '+res.included+' of '+res.outOf+' rows',
        'A table that fits cannot establish how the recipient acted.',c.limit,'',
        'Keep compares the roles in earlierMessage separately from the simultaneous verdict. Rows in a full grid refer to the grid list, numbered from zero.',
        'Personal notes',note(),'','Reader edition · '+ed.edition,'Current rules · '+ed.logic,
        ...(prior?['Recalculated from rules · '+prior.from,prior.change]:[]),
        'The original checks below concern the original claim. They do not change the question above.','',
        raw(res), '',...(c.custom?['Source · supplied table. See your saved question for its complete text.']:['Source files in this edition',raw(ed.sources)])].join('\n');
    download(c.id+'-report.txt',text,'text/plain;charset=utf-8');close();
  }));
  modal('Keep this question',p((prior?'Save a new copy under the current rules. Keep the original file to reproduce the earlier reading. ':'')+'The question file keeps your selections and note. Open it here to calculate the result again. The text file is a reading copy.','mini'),label,comment,buttons,
    p((c.custom?'Your saved question includes the entire supplied table. ':'')+'Your edits live in this tab. Save each case you want to keep. No file is sent anywhere.','mini tight'));
}

function refused(e){
  report('The question was left unchanged. '+(e instanceof SyntaxError?'Select a saved question in JSON format.':e.message));
  window.scrollTo(0,0);
}
function restoreQuestion(subject,accepted){
  try{
    Trace.examine(subject,accepted.q);
    if(subject.custom){
      // Recover only the display for an exact worked example with its
      // original roles. Never infer a new role from a label or a name.
      for(const key of Object.keys(Tables.sample)){
        const example=Tables.parse(Tables.sample[key],key);
        if(example.fingerprint!==subject.fingerprint)continue;
        const roles=Carry.initial(example);
        if(Object.keys(roles).every(k=>raw(roles[k])===raw(accepted.q.carry[k])))subject.template=key;
      }
      installTable(subject);
    }
    const prior=accepted.recalculation;
    if(prior)recalculated.set(accepted.q,prior);
    query.set(subject.id,accepted.q);notes.set(subject.id,accepted.note);select(subject.id);
    report(prior?'Recalculated from rules '+prior.from.slice(0,12)+' with rules '+prior.to.slice(0,12)+'. Your note is under Save.':
      subject.custom?'Rechecked the table in your file. These are supplied assumptions.':'Rechecked this question against the recorded comparison. Your note is under Save.');
  }catch(e){refused(e)}
}
async function read(file){
  if(!file)return;
  try{
    if(file.size>250000)throw Error('Select the small saved question file.');
    const packet=JSON.parse(await file.text()),subject=packet?.case==='custom'?Tables.parse(packet.source):cases.find(x=>x.id===packet?.case);
    if(packet?.logic===ed.logic||!Recalculate.supported(packet?.logic))
      return restoreQuestion(subject,Trace.open(subject,packet,ed.logic));
    const accepted=Recalculate.question(Trace,subject,packet,ed.logic);
    modal('Recalculate this question?',p(accepted.recalculation.change),
      p('This keeps your selections and note. Keep the original file and reader ('+accepted.recalculation.revision+') for the earlier answer.'+
        (subject.custom?' This file supplies the whole table. There is no independent copy to check against. These rows will replace your current table.':'')),
      h('pre','','Saved rules · '+packet.logic+'\nCurrent rules · '+ed.logic),
      button('Recalculate',()=>{close();restoreQuestion(subject,accepted)},'primary'));
  }catch(e){refused(e)}
}
function guide(){
  const steps=div();
  steps.append(p('Two histories left the separated partners with the same two bits. After working together A acted differently. Could any rule limited to those two isolated bits give both answers?'),
      info('1. Try a different explanation','Change the fields a proposed rule can read. Look for two rows agreeing on those fields but requiring different answers. One such pair defeats that rule. A fitting rule establishes only a possibility on these rows.'),
      info('2. Check who could use it','A later consequence or a value held elsewhere can separate rows for you. The actual recipient may have no such access. Each case states the permission used.'),
      info('3. Follow a result','Select Records to see where a value came from. Exclude a whole row to change the cases under consideration. Withhold a cell to check what can still be inferred without relying on that entry. Other fields, even those derived from the same source, remain available.'),
      info('4. Inspect the argument','The reader checks specific premises of the original explanation. Their interpretation is written by the investigator. Sources shows the relevant passage, who received what, assumptions and file references.'),
      info('5. Try the Plan tab','One reader may inspect selected columns from a fixed table. Which can wait until the reader knows which one would help? Try Which reading can wait?'),
      info('6. Change the kind of rule','Try the two switches. The same four rows can admit a common table for one reader and make it impossible for two privately instructed switches to do the job.'),
      info('7. Keep the use open','In Keep assign columns to an earlier sender, a later inspection or a required use. Then see how many different earlier messages are necessary. Try What if we learn the use only later?'),
      info('8. Bring your own table','Open Cases, then Add your own table. Paste a small set of requirements, or try one of the proofs. The reader now checks pairs for a new question too.'),
      info('9. Work with named blanks','Try What can a blank tell us? Change which cells share a missing value. Switch between two permitted values, three values and an unspecified range.'),
      p('No machine is being run. Numerical records are extracts from earlier work. The switches use requirements from a proof. The archive search covers case titles, row labels and the research index.','mini tight'),
      button('Start with the partners',()=>{close();select('partners')},'link'));
  modal('How to follow a claim',steps);
}

$('formula').onclick=bounds;
$('accessOrder').onclick=()=>ages();$('rethink').onclick=()=>ages(true);
$('repliesView').onclick=()=>ages('replies');
$('between').onclick=()=>passageLab();
$('guide').onclick=guide;$('save').onclick=write;$('open').onclick=()=>$('file').click();
$('file').onchange=()=>{const f=$('file').files[0];$('file').value='';read(f)};
$('browse').onclick=()=>{
  $('aside').classList.add('expanded');$('main').inert=true;
  $('browse').setAttribute('aria-expanded','true');document.body.style.overflow='hidden';$('find').focus();
};
$('done').onclick=()=>{hideDrawer();$('browse').focus()};
$('find').oninput=browse;
$('index').onclick=()=>{if($('find').value){$('find').value='';showIndex=false}else showIndex=!showIndex;browse()};
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'&&!$('dialog').open&&$('aside').classList.contains('expanded'))$('done').click();
});
window.matchMedia('(max-width:800px)').addEventListener('change',hideDrawer);
$('edition').textContent='Edition '+ed.edition.slice(0,10)+' · Works offline. Selected records and stated rules. No Ada runs here.';
function route(){
  const dest=location.hash.slice(1);
  if(dest==='memory'){if(!$('mast').firstChild)select(cases[0].id);reviewMemory();return}
  if(dest==='pairs'){if(!$('mast').firstChild)select(cases[0].id);pairSheet();return}
  if(dest==='occasion'||dest==='messages'){if(!$('mast').firstChild)select(cases[0].id);occasionSheet(dest==='messages');return}
  if(dest==='writes'){if(!$('mast').firstChild)select(cases[0].id);writeSheet();return}
  if(dest==='starts'){if(!$('mast').firstChild)select(cases[0].id);startSheet();return}
  if(dest==='blanks'){if(!$('mast').firstChild)select(cases[0].id);blankSheet();return}
  if(dest==='copies'){select('arrival');arrivalTry(2);return}
  if(['twogroups','revision','seven','repeated','repair','words','changes','rectangle'].includes(dest)){
    if(!$('mast').firstChild)select(cases[0].id);
    paste(dest==='twogroups'?'pair':dest);
    return;
  }
  if(dest==='keep'){select('uses');tab='keep';render();window.scrollTo(0,0);return}
  if(dest==='table'){if(!$('mast').firstChild)select(cases[0].id);paste();return}
  if(['regroup','replies','lookup'].includes(dest)){if(!$('mast').firstChild)select('uses');ages(dest==='regroup'?true:dest);return}
  if(dest==='ages'){if(!$('mast').firstChild)select('uses');ages();return}
  if(dest==='passage'){if(!$('mast').firstChild)select(cases[0].id);passageLab();return}
  if(dest==='bounds'){if(!$('mast').firstChild)select(cases[0].id);bounds();return}
  select(cases.find(x=>x.id===dest)?.id||cases[0].id);
}
window.addEventListener('hashchange',route);
route();
})();
