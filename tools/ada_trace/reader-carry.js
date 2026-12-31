// A second question about the same rows. Role assignments are separate
// from the simultaneous view on Question and survive a visit to Records.
function carryCard(box){
  const H=q.carry;
  const r=Carry.solve(Trace,c,q);
  const data=Carry.dataset(c,q);
  const groupName=i=>'#'+(i+1);
  const val=(i,k)=>data.rows[i].cells[k].v;
  const record=(i,ks)=>ks.map(k=>c.columns[k]+' '+fmt(val(i,k),k)).join(' · ');
  const fmt=(v,k)=>c.id==='uses'&&k==='kept'?(v==='-'?'none':'{'+v.split(' ').join(', ')+'}'):format(v,k);
  const early=i=>H.before.length?record(r.types[i].rows[0],H.before):'No earlier input';
  const cases=g=>g.map(i=>(r.method==='groups'?groupName(i)+'  ':'')+early(i)).join('   /   ');
  const change=over=>edit({carry:{...H,...over}},'keep',true);
  const number=n=>n.toLocaleString('en');
  const cost=n=>n===1?'1 message':number(n)+' messages';
  const bits=n=>Math.ceil(Math.log2(n));
  const summary=div('result '+(r.state==='fits'?'fits':r.state==='impossible'?'conflict':'open'));
  const msg=div('verdict'),text=div();
  const titles={masked:'A selection is still in effect',empty:'No rows included',open:'Restore missing entries first',
      impossible:'Even keeping everything early would fail',limit:'This table exceeds the check here'};
  if(r.state==='fits'){
    const n=r.joint.count;
    const head=H.uses.length===1?n===1?'The message can be constant':cost(n)+' are necessary and sufficient':
      n===1?'One constant message covers all uses':cost(n)+' keep every use open';
    text.append(h('h2','',head),p('The use is specified after the message. '+(n===1?'No earlier difference needs to pass.':'A fixed-width channel needs '+bits(n)+(bits(n)===1?' bit.':' bits.'))));
    if(H.uses.length>1){
      const nums=r.separate.map(x=>x.count),worst=Math.max(...nums);
      text.append(p('If the use is known before sending, '+cost(worst)+(worst===1?' suffices.':' suffice.'),'tight'));
      if(n>worst)text.append(p('Knowing the use earlier changes what has to be kept.','mini'));
      if(n<nums.reduce((a,b)=>a*b,1))text.append(p('Using every combination of the separate message labels would allow more possibilities than the common procedure needs.','mini'));
    }
  }else{
    text.append(h('h2','',titles[r.state]));
    if(r.state==='impossible')text.append(p('The earlier record “'+early(r.type)+'” admits no procedure for “'+c.columns[r.use]+'” with this later access. The limit is in what can be consulted later.'));
    if(r.state==='open')text.append(p('This count requires complete early values, required answers and any permitted late columns. A cell is withheld. This limit of the reader does not establish that the hidden value matters.'));
    if(r.state==='masked')text.append(p('The large table requires all rows and readings. Keep the current selection or explicitly restore everything below.'));
    if(r.state==='limit')text.append(p('With different late possibilities across earlier records the reader handles up to nine distinct earlier records and six later fields. This is a limit of the tool.'));
    if(r.state==='empty')text.append(p('Include a row to impose a requirement.'));
  }
  msg.append(text);summary.append(msg);
  const foot=div('pad');
  foot.append(p('Earlier · '+list(H.before),'mini'),p('Later · '+list(H.after)+' · at most '+H.budget+(H.budget===1?' reading':' readings'),'mini'),
    p('Required · '+list(H.uses),'mini'));
  if(r.records)foot.append(p(number(r.lines)+' rows · '+number(r.types.length)+' different early records'+(H.full?' · '+number(r.records)+' distinct comparisons':''),'mini'));
  summary.append(foot);
  $('answer').replaceChildren(summary);
  if(q.skip.length||q.hide.length)$('answer').append(line(p(q.skip.length+' excluded · '+q.hide.length+' withheld','mini'),
      button('Restore rows and values',()=>edit({skip:[],hide:[]},'keep',false),'link')));
  if(q.skip.length&&r.state==='fits'&&!H.full)$('answer').append(button('Challenge this message count with excluded rows',carryChallenge,'link'));
  box.append(h('h3','','What must survive until the use is known?'),
    p('One process sees only the earlier values and leaves one message. The next process gets that message and learns which one of the results it must give. It may then consult designated later entries, one at a time. It cannot use row names.','tight'),
    p('This is an examiner’s question about the same rows. Its field assignments are separate from Question and Plan. Every use is possible on every row. The table is fixed. A different use is never a second request in the same trial.','mini tight'));
  if(q.early.length)box.append(p('Plan has first-only settings for '+list(q.early)+'. Keep is a separate comparison. Its later fields remain available throughout inspection.','mini tight'));
  if(c.whole){
    box.append(button('Compare orders on the complete archive',ages,'link'),
      p('Separate proof. Uses all records, including any withheld here. Your present comparison will stay as it is.','mini'));
    const big=button(H.full?'Return to the 16 selected rows':'Check all 5,832 archived rows',()=>{
      if(H.full)change({full:false});
      else change({...c.defaults,legacy:'',full:true,budget:H.budget});
    },'primary');
    box.append(big,p(H.full?'The full grid fixes the early set, the two later ages and the two candidate uses. Change the reading limit or return to the 16-row extract to reassign columns.':'The full comparison reinstates the original roles and retains your reading limit. It summarises equal entries and lists their original lines.','mini tight'));
  }
  box.append(cap('Maximum later readings'));
  const numbers=div('chips');
  for(const budget of [0,1,2,3])
    numbers.append(press(button(String(budget),()=>change({budget})),budget===H.budget));
  box.append(numbers);
  if(!H.full){
    const setup=div('roles');
    function set(k,key){
      const s={legacy:H.legacy===k?'':H.legacy};
      for(const category of ['before','after','uses'])
        s[category]=H[category].filter(v=>v!==k);
      if(key==='legacy')s.legacy=k;else if(key)s[key].push(k);
      if(!s.uses.length||s.uses.length>3)return;
      change(s);
    }
    for(const [k,title]of Object.entries(c.columns)){
      const row=div('role');
      const label=h('label','',title);label.htmlFor='role-'+k;
      const sel=elem('select');sel.id=label.htmlFor;
      for(const [key,name] of [['','Leave out'],['before','Earlier'],['after','Later'],['uses','Use'],['legacy','Old message']]){
        const o=h('option','',name);o.value=key;
        o.selected=key==='legacy'?H.legacy===k:key&&H[key].includes(k);
        if(key==='legacy'&&H.legacy&&H.legacy!==k)o.disabled=true;
        if(H.uses.length===1&&H.uses.includes(k)&&key!=='uses')o.disabled=true;
        if(key==='uses'&&H.uses.length>=3&&!H.uses.includes(k))o.disabled=true;
        sel.append(o);
      }
      sel.onchange=()=>set(k,sel.value);row.append(label,sel);setup.append(row);
    }
    box.append(setup,p('An optional Old message column names the previous instruction for each earlier observation. It never supplies the proposed procedure with a new input.','mini'),p('Choose one to three uses. Add another before removing the last one. Assigning a column grants access at that stage, even if the recipient in the study did not have it.','mini'),
      line(button('Reset these roles',()=>change(Carry.initial(c)),'link'),
      button(q.early.length?'Copy inputs and limit without expiry':'Copy inputs and limit from Question',()=>change({before:[],after:[...q.view],uses:[q.target],budget:q.reads,full:false,legacy:''}),'link')));
  }
  if(r.state==='impossible'){
    const bad=fold('Why even full earlier access fails',box);
    bad.open=true;bad.append(carryTree(r.failed,r.use));return;
  }
  if(r.state!=='fits')return;
  function rows(step){
    if(!H.full)return step.map(i=>data.rows[i].name).join(' / ');
    return 'Lines '+step.flatMap(i=>data.rows[i].lines).join(', ');
  }
  function carryTree(t,goal){
    const d=div('tree');
    if(t.state==='settled'){
      d.append(p('Give '+fmt(t.result,goal),'end'));
      const sources=fold(H.full?'Show matching CSV lines':'Show rows',d);
      sources.append(p(rows(t.rows),'mini'));
    }else if(t.state==='read'){
      d.append(h('b','','Read '+c.columns[t.field]));
      for(const {value,step} of t.answers){
        const branch=fold('If '+fmt(value,t.field),d,'branch');branch.append(carryTree(step,goal));
      }
    }else if(t.pair){
      d.append(p(t.cause==='expired'?'No other field is available.':'No readings remain.'));
      for(const i of t.pair)d.append(p(data.rows[i].name+' → '+fmt(val(i,goal),goal),'mini'));
    }else{
      for(const {field,value,step}of t.reasons){
        const branch=fold('If we try '+c.columns[field]+' and get '+fmt(value,field),d,'branch');
        branch.append(carryTree(step,goal));
      }
    }
    return d;
  }
  if(r.old)fixedMessage(box,r,cases,data,carryTree);
  passageCard(box,r,cases,carryTree);
  stageCard(box,r,H,cases,carryTree);
  const strategies=fold('See one message rule that works',box);
  strategies.open=!H.full&&r.joint.count<=5&&!r.old;
  if(r.old)strategies.append(p('A separate freely chosen rule. Use the message numbers and replies inside this rule together.','mini'));
  for(const [j,message]of r.messages.entries()){
    const card=fold('Message '+(j+1)+'  ·  '+cases(message.group),strategies);
    for(const {use,plan} of message.readers){
      card.append(cap(c.columns[use]),carryTree(plan,use));
    }
  }
  if(H.uses.length>1){
    const separate=fold('If we know the use before sending',box);
    separate.append(p('One earlier rule per known use. The same label can mean different things under different rules.','mini'));
    for(const s of r.separate){
      const key=fold(c.columns[s.use]+'  ·  '+cost(s.count),separate);
      for(const [i,g] of s.parts.entries()){
        const card=fold('Message '+(i+1)+'  ·  '+cases(g),key);
        card.append(carryTree(Plan.tree(data,s.use,g.flatMap(j=>r.types[j].rows),H.after,H.budget),s.use));
      }
    }
  }
  refinementCard(box,r,cases);
  const proof=fold('Why can’t a smaller message work?',box);
  if(r.method==='common'){
    proof.append(p((H.budget?'Each early record occurs with the same '+(r.contexts===1?'late possibility.':r.contexts+' possible late records.'):'No late reading is permitted. All outcomes must follow from the message and the use alone.')+' Two different required answer tables must be given different messages. For each, we also check that the permitted later readings suffice.','tight'));
    const clauses=div('pairsteps');
    if(!r.joint.differences.length)clauses.append(p('One message already works. Nothing needs to differ.'));
    for(const e of r.joint.differences){
      const first=e.pair[0],second=e.pair[1];
      const part=fold(cases(e.types),clauses);
      part.append(p(c.columns[e.use]+'  ·  '+fmt(val(first,e.use),e.use)+' / '+fmt(val(second,e.use),e.use)),
        p(H.budget?'Same later values · '+(record(first,H.after)||'no later fields'):'Neither later record can be read.','mini'),
        p('Compare '+data.rows[first].name+' with '+data.rows[second].name+'.','mini'));
    }
    proof.append(clauses);
    if(H.full){
      const refs=fold('Show the rows behind every comparison',proof);
      refs.append(p('Each group lists ages kept, the two later ages, the effects of editing E and L, and the source lines. The heading of later.csv is line 1.','mini'));
      const lines=c.whole.map(([kept,a,b,e,l,ids])=>
        fmt(kept,'kept')+' · '+a+', '+b+' · '+fmt(e,'usedE')+', '+fmt(l,'usedL')+' · lines '+ids.join(', '));
      refs.append(h('pre','tableNotes',lines.join('\n')));
    }
  }else{
    proof.append(p('Each entry below is a group that cannot have a single message for the named use. Any smaller part of that group can, for that use. A larger group containing it also fails.','tight'));
    if(!r.bad.length)proof.append(p('All earlier records may share. Nothing needs to differ.'));
    if(r.bad.length&&r.bad.every(b=>b.group.length>=3))
      proof.append(info('Every pair can share','All pairs work in isolation. The common procedure fails for a larger group.'));
    for(const b of r.bad){
      const block=fold(c.columns[b.use]+'  ·  '+cases(b.group),proof);
      block.append(carryTree(b.failure,b.use));
    }
    const calc=fold('Check the count on each remaining group',proof);
    calc.append(p('Start with no records and zero messages. Give the first remaining record one message together with any others that avoid every obstruction. Add one to the count for the remainder. Keep the smallest number across these choices.','mini'));
    const entries=div('pairsteps');
    r.joint.counts.forEach((x,m)=>entries.append(p((m?r.types.map((a,i)=>i).filter(j=>m&(1<<j)).map(groupName).join(' + '):'Empty')+' → '+x,'mini')));
    calc.append(entries);
  }
  if(c.id==='uses')box.append(info('Which activity is this about?',
    'The actual recipient retained the common ages and prepared expressions. The two reports are the examiner’s reading of separate edits to E and L. Asking for a report and restricting later inspection are new assumptions.'));
  else box.append(button('Open the archived two-entry case',()=>{select('uses');tabGo('keep')},'link'));
}

function carryChallenge(){
  const a=Carry.extend(Trace,c,q),d=div();
  d.append(p('Restore '+q.skip.length+' rows without changing which fields are early, which are late or the permitted number of consultations. Withheld values stay withheld.'));
  const answer={fits:'Before · '+a.previousCount+'. After · '+a.count+'.',open:'A required cell is hidden.',limit:'The enlarged irregular table exceeds the tool’s limit.',
    impossible:'Even a full description of the earlier record no longer suffices.'};
  d.append(info('Required messages with a fresh design',answer[a.state]));
  if(a.oldMessage){
    d.append(p(a.oldMessage.state==='open'?'The old label check needs a withheld label. The new design does not use it.':a.oldMessage.state==='checked'?'Preserving the supplied old message as well requires '+a.oldMessage.count+' different labels after restoration.':
      'On the larger set, a single early record would give different old labels. The supplied label cannot be a deterministic message of these fields.','tight'));
  }
  d.append(p('These counts allow the grouping and later procedures to change. Equal counts alone do not show that a particular rule still works.','mini tight'),
    button('Restore rows and inspect the result',()=>{close();edit({skip:[]},'keep')},'primary'));
  modal('What would the whole set require?',d);
}
