// Apply the existing Question engine to the reader's own selected comparisons.
// Keep the local question independent of the user's own pasted table.
function lookupAge(proof,receipt,choose){
  const rows=AskReader.requests(proof.revised);
  const box=div('ages revision lookup'),fields=div('line chips'),answer=div();
  let task='lines',visible=[0,1,2],i=0;
  box.append(p('I asked for the comparison at age 5. The reader gave me the one at age 4. The records were intact. What was missing when it tried to find them?'),
    p('The four routes have 15 occasions on which a particular earlier reply is first needed differently. One move can give rise to two such demands. Here we use the tool on its own instructions.','mini'));
  choose(box,'What must be recovered?',Object.entries(AskReader.outputs),task,v=>{task=v;i=0;render()});
  box.append(p('Which information can the lookup use?','tight'),fields);
  const toggles=AskReader.cols.map((name,j)=>button(name,()=>{
    visible=visible.includes(j)?visible.filter(k=>k!==j):[...visible,j].sort();
    i=0;render();
  }));
  fields.append(...toggles);
  box.append(line(button('Leave out the age',()=>{visible=[0,1,2];i=0;render()},'link'),
    button('Leave out the route',()=>{visible=[1,2,3];i=0;render()},'link')),answer);
  const notes=fold('What exactly is being checked?',box);
  notes.append(p('The routes are the four constructions in Which replies have to change? Each row is one first different demand on an old slot and age. The first question asks which of the 92 early situations arrived. The second asks which old reply gave way to which new one. The third asks for the original and incoming lines shown in Trace. The row number cannot be used.'),
    p('For the 105 pairs of requests we also allowed any line for the old slot at that age and any line for the arriving situation at that age. Whenever the displayed pairs differ, at least one of those two sets of possible lines is disjoint from its counterpart. Choosing different representatives cannot remove the obstruction.'),
    p('This is a test of the information on these 15 rows. A field that happens to suffice here may fail elsewhere. Each step is numbered within its own route and includes reader preparations. We have direct evidence of which fields the old display actually used from its implementation.','mini'));
  const shared=fold('What if we kept the situation and the answers?',box,'lookupJoint');
  const first=rows[1],other=rows[5];
  shared.append(p('Keep the moved situation, L age and both replies. Now try to find the earlier comparison from those details alone.'),
    p('These two moves agree even on the incoming line. Each displaced a different earlier use. The old lines have no overlap.','stageKey'));
  for(const v of [first,other])shared.append(p(v.key[0]+' · step '+v.key[1]+' · slot '+v.key[2],'cap'),
    p(v.case+' · age '+v.key[3]+' · '+v.effect+' · incoming line '+v.now.lines[0]+'.','tight'),
    p('Eligible old lines · '+v.eligible[0].join(', '),'smallrecord'));
  shared.append(p('A lookup given the original route, slot and age would identify the precise request here. Saving just the answers it returned can lose that ability. The alternative line viewer below keeps the original comparison fixed.','mini'));
  const explore=fold('Inspect any matching line',box,'lookupAny');
  const controls=div(),source=div();
  let idx=1,which=0;
  const root=fold('Read all 15 demands',box,'lookupRows');
  const label=x=>x.key[0]+' · step '+x.key[1]+' · slot '+x.key[2]+' · age '+x.key[3];
  choose(explore,'Request',rows.map((x,j)=>[j,(j+1)+'. '+label(x)]),idx,t=>{idx=+t;lines()});
  choose(explore,'Which side?',[[0,'Old'],[1,'Incoming']],which,t=>{which=+t;lines()});
  explore.append(controls,source);
  function lines(){
    const v=rows[idx],current=[v.old,v.now][which].lines[0];
    controls.replaceChildren(p('The displayed comparison uses lines '+v.lines+'. Inspecting an alternative here leaves that comparison and the saved question unchanged.','mini tight'));
    choose(controls,'Eligible line',v.eligible[which].slice().sort((a,b)=>a-b).map(n=>[n,'Line '+n+(n===current?' · displayed':'')]),current,n=>view(+n));
    function view(n){
      source.replaceChildren();
      const row=proof.source.grid[n-2];
      source.append(p('This line requires '+(row.u?(row.v?'both replies':'E alone'):(row.v?'L alone':'neither edit'))+'.','stageKey'));
      receipt(source,{s:row.kept,e:row.e,l:row.l,lines:[n]});
    }
    view(current);
  }
  lines();
  for(const [n,x]of rows.entries()){
    const d=fold((n+1)+'. '+label(x),root);
    d.append(p(x.case+' · '+x.effect+' · lines '+x.lines,'tight'));
    for(const ref of [x.old,x.now])receipt(d,ref);
  }
  box.append(button('See the four routes',()=>ages('replies'),'primary'));
  function render(){
    toggles.forEach((el,k)=>press(el,visible.includes(k)));
    const {c,q,a,note}=AskReader.question(Trace,Tables,rows,task,visible);
    const apart=a.conflicts.length;
    answer.replaceChildren(p(!apart?'These fields suffice for this request on all 15 rows.':
      apart+(apart===1?' pair needs different answers':' pairs need different answers')+' with the same visible information.','stageKey'));
    if(apart){
      const pair=a.conflicts[i];
      const time=line(button('Previous pair',()=>{i=(i+apart-1)%apart;render()}),h('b','',(i+1)+' / '+apart),
        button('Next pair',()=>{i=(i+1)%apart;render()}));
      if(apart>1)answer.append(time);
      const duo=div('follow');
      const [x,y]=[rows[pair.i],rows[pair.j]];
      for(const v of [x,y]){
        const d=div();
        d.append(p(label(v),'mini tight'),h('b','',v[task]));
        duo.append(d);
      }
      answer.append(duo);
      if(task==='lines'){
        const intersects=k=>x.eligible[k].some(v=>y.eligible[k].includes(v));
        const k=intersects(1)?0:1;
        answer.append(p((k?'Incoming':'Old')+' lines · '+x.eligible[k].length+' possible in the first case, '+y.eligible[k].length+' in the second. No common line.','mini tight'));
      }
      const why=fold('Inspect both requests in full',answer,'lookupDetail');
      for(const v of [x,y]){
        why.append(p(label(v),'stageKey'),p(v.case+' · '+v.effect,'tight'));
        for(const ref of [v.old,v.now])receipt(why,ref);
        const choices=fold('All lines that could stand for each side',why);
        for(const k of [0,1])choices.append(p((k?'Incoming':'Earlier')+' · '+v.eligible[k].join(', '),'mini'));
      }
    }
    answer.append(h('h3','','What would suffice?'),p('Each set below works for all 15 requests. Remove any one field from it and a pair will disagree. Other sets can work by adding fields.','mini'));
    for(const set of a.minima)answer.append(button(set.map(id=>c.columns[id]).join(' + '),()=>{
      visible=set.map(id=>Number(id.slice(1))-1);i=0;render();
    },'link lookupSet'));
    answer.append(p('Both sides of a comparison are shown so you can inspect it. Only the highlighted fields above went into the check.','mini'),
      button('Save this as a question',()=>download('lookup-'+task+'.json',raw(Trace.save(c,q,ed.logic,note))+'\n','application/json'),'link'),
      p('Use Open in this edition to inspect or change the generated table. Opening it replaces any pasted table in this tab.','mini tight'));
  }
  render();modal('Can the reader find its own evidence?',box);
}
