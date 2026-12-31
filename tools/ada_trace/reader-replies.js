// All events refer to reconstructed instructions for reading a fixed archive.
// The historic device never received this sequence of edits.
function replyAge(proof,subject,receipt,choose,outcome,set){
  const {records,change:r,messages}=proof.revised,u=r.uses;
  const box=div('ages revision replyView');
  const name=x=>'E age '+r.first[records[x].i].join(' or ')+' · kept '+set(records[x].s);
  const mark=v=>v===null?'–':['0','L','E','EL'][v];
  const at=(xs,k)=>xs.map(x=>records[x].answers[k]).find(v=>v!==null)??null;
  const need=xs=>[0,1,2,3,4,5].map(k=>at(xs,k));
  const numbered=t=>'Slot '+(t.slot+1)+' · L age '+(t.k+1);
  const key=p('Each column gives the age of the last entry L. E or L means that editing it changed the expression. EL means both edits mattered separately. 0 means neither. A dash means the combination cannot occur.','mini');
  function matrix(root,entries,focus=-1){
    const chart=div('ageMatrix');
    for(const [title,vs] of [['L age',[1,2,3,4,5,6]],...entries]){
      const d=div('pattern');d.append(h('b','',title));
      vs.forEach((v,k)=>d.append(h('span',(title==='L age'?'':v===null?'dim':v===0?'zero':'active')+(k===focus?' focusAge':''),title==='L age'?String(v):mark(v))));
      chart.append(d);
    }
    root.append(chart);
  }
  // Show requirements, independent of any unused instructions in the table.
  const groups=(route,n)=>{
    const g=r.all.map(v=>v.slice());
    for(const ev of route.events.slice(0,n))if(ev.kind==='sender'){
      g[ev.from]=g[ev.from].filter(x=>x!==ev.x);
      g[ev.to].push(ev.x);
    }
    return g;
  };
  const route=u.second,edit=route.ever.find(d=>d.slot===14);
  const vacant=groups(route,edit.first-1)[edit.slot],after=groups(route,edit.first)[edit.slot];
  box.append(p('Can we change what a message does while it is still in use?'),
    p('Look at slot 15. It is one of 23 possible messages. Two entries, E and L, can each be edited. A reader gets one message, then the age of L. Together these must tell it which edits would matter. Both parts can be revised, one at a time.','tight'));
  matrix(box,[['At first',need(r.all[14])],['Step '+(edit.first-1),need(vacant)],['Step '+edit.first,need(after)]],edit.k);
  box.append(p('The message stays in use. Just before step '+edit.first+' it still serves '+vacant.length+' situations. Neither can have L age 4. That lets the reader prepare a different reply for that age at step '+(edit.first-1)+'.','stageKey'),key,
    p('We designed these changes to our own reader. All 5,832 original cases remain in force. No message is in flight between steps. The historical Ada did not perform this revision.','mini'));
  const detail=fold('See the cases before, during and after',box,'replyReceipts');
  for(const [j,x]of [edit.x,edit.y].entries()){
    detail.append(p((j?'After':'Before')+' · '+name(x)+' · '+outcome(records[x].answers[edit.k])+'.','tight'));
    receipt(detail,records[x].table[edit.k][0]);
  }
  detail.append(p('During the change · still using slot 15','stageKey'));
  for(const x of vacant){
    detail.append(p(name(x)+'. No L age 4.','tight'));
    for(const [k,rows] of records[x].table.entries())if(rows.length){
      detail.append(p('Age '+(k+1)+' · '+rows.flatMap(m=>m.lines).join(', '),'smallrecord'));
    }
  }
  box.append(h('h3','','How many replies must differ?'),
    p('Count an old combination of slot and age once if a different reply is ever required there. Ignore writing into gaps. We are going from 23 messages to the particular 22 groups used in The order of access. We can choose the slots for them.','tight'));
  const panels=div('follow');
  panels.append(info('2 · Ends alone','Two replies can differ between the two completed arrangements.'),
    info('3 · On the way','At least three must differ somewhere along the way.'),
    info('4 · Ends fixed','Insist on either assignment with just two differences at the end. Four are needed along the way.'));
  box.append(panels,p('If changes to old replies may affect only two slots, four are needed too. The different repair that splits only group 4 requires none.','mini'));
  box.append(button('Can Trace find its own evidence?',()=>ages('lookup'),'link'));
  const passage=fold('Follow any of the four routes',box,'replyRoutes');
  const routes=[route,u.first,...u.fixedRoutes];
  const menu=['Three replies · three slots','Four replies · two slots','Fixed end · at age 4','Fixed end · at age 5'];
  const routeInfo=div(),controls=div(),read=div();
  let index=0,n=edit.first-1;
  choose(passage,'Route',menu.map((s,j)=>[j,s]),0,v=>{index=+v;n=routes[index].ever[0].first;draw()});
  passage.append(routeInfo,controls,read);
  const prev=button('Previous',()=>jump(n-1)),next=button('Next',()=>jump(n+1));
  const position=h('b','');
  const move=line(prev,position,next);
  controls.append(move);
  function jump(step,requested=null){
    const v=routes[index];n=Math.max(0,Math.min(v.events.length,step));
    prev.disabled=n===0;next.disabled=n===v.events.length;
    position.textContent=n+' / '+v.events.length;
    read.replaceChildren();
    const now=groups(v,n),op=v.events[n-1],prior=groups(v,Math.max(0,n-1));
    const reader=op?.kind==='reader';
    const message=!op?'The original assignment.':reader?
      'Prepare slot '+(op.slot+1)+'. '+(op.edits?'Edit the written replies at L age '+op.edits.map(t=>t.k+1).join(', ')+'.':
        ({same:'The written entries stay identical.',extend:'Fill gaps.',withdraw:'Remove entries.',replace:'Replace at least one reply.'})[op.writing]):
      name(op.x)+' · move from '+(op.from+1)+' to '+(op.to+1)+'.';
    read.append(p(message,'stageKey'),p(now.filter(g=>g.length).length+' slots occupied · '+v.ever.filter(t=>t.first<=n).length+' different old combinations used differently so far.','mini tight'));
    for(const i of !op?[14]:reader?[op.slot]:[op.from,op.to]){
      const demands=v.ever.filter(t=>t.slot===i&&t.first===n);
      const focus=demands.includes(requested)?requested:demands[0];
      read.append(p('Slot '+(i+1)+' · '+prior[i].length+' → '+now[i].length+' situations.','tight'));
      matrix(read,[['Before',need(prior[i])],['After',need(now[i])]],focus?.k);
      if(reader){
        const table=r.earlier[i].split('').map(y=>y==='.'?null:+y);
        const before=table.slice();
        for(const e of v.events.slice(0,n))if(e.kind==='reader'&&e.slot===i){
          before.splice(0,6,...table);
          if(e.edits)for(const t of e.edits)table[t.k]=t.after;
          else table.splice(0,6,...messages[e.target].split('').map(y=>y==='.'?null:+y));
        }
        read.append(p('Above are the replies actually required. Below is the written instruction. A dash below means no reply is specified.','mini'));
        matrix(read,[['Written',before],['Revised',table]]);
      }
      if(demands.length>1)read.append(p('This move changes '+demands.length+' old replies together. The table highlights age '+(focus.k+1)+'. Both comparisons are below.','mini'));
      for(const t of demands){
        const section=div('sourcePair');
        if(t===focus)section.classList.add('currentAge');
        section.append(p('First new demand at '+numbered(t)+' · '+mark(t.was)+' → '+mark(t.now)+'.','tight'));
        const why=fold('Compare both records at age '+(t.k+1),section);
        for(const record of Review.pair(proof.revised,t))receipt(why,record);
        if(t===requested)why.open=true;
        read.append(section);
      }
    }
  }
  function draw(){
    const v=routes[index];
    routeInfo.replaceChildren(p('At the end · '+v.endpoint.length+' different replies. Anywhere along this route · '+v.ever.length+' in '+v.slots+' slots. Jump to a first different use.','mini'));
    const steps=line(...v.ever.map(t=>button((t.slot+1)+' at age '+(t.k+1),()=>jump(t.first,Review.pick(proof.revised,index,t.first,t.slot+1,t.k+1)),'link')));
    routeInfo.append(steps);jump(n);
  }
  draw();
  const ends=fold('Why do the ends need two?',box,'replyEnd');
  ends.append(p('Only final groups 5 and 19 clash with every old slot. Each needs its own slot. If only two slots can have different old replies, all other groups must go to their unique compatible slots. That leaves 4, 15 and 16.','tight'));
  const test=div();
  let target=4,slot=14;
  choose(ends,'Final group',u.final.map((_,i)=>[i,'Group '+(i+1)]),target,v=>{target=+v;inspect()});
  const slots=r.all.map((_,i)=>[i,'Slot '+(i+1)]);
  choose(ends,'Physical slot',slots,slot,v=>{slot=+v;inspect()});
  ends.append(test);
  function inspect(){
    const matches=u.fits[target],ds=u.diffs[target][slot];
    test.replaceChildren(p(matches.length?'Compatible without any difference only in slot '+(1+matches[0])+'.':'Every old slot has a different reply somewhere.','mini'));
    const vals=t=>t.map(x=>x?.value??null);
    matrix(test,[['Old slot',vals(u.initial[slot])],['Group',vals(u.final[target])]],ds[0]?.k);
    test.append(p(ds.length?'Different at L age '+ds.map(d=>d.k+1).join(', ')+'.':'No change of a previously used reply.','stageKey'));
    for(const d of ds){
      const detail=fold('Inspect both demands at age '+(d.k+1),test);
      for(const x of [d.x,d.y])receipt(detail,records[x].table[d.k][0]);
    }
  }
  inspect();
  const proofBox=fold('Why can’t the first of four cases leave?',box,'replyBlock');
  proofBox.append(p('Suppose all changed replies must stay within 15 and 16. These two slots have to split. Choose one of four cases and try moving it first. For a slot outside 15 and 16, the objection is to changing an old reply, even if its former occupant has already gone.','tight'));
  const origin=x=>r.all.findIndex(g=>g.includes(x));
  const detailBox=div(),toMenu=div();
  let moving=u.xs[0],to=15;
  choose(proofBox,'First case to move',u.xs.map(x=>[x,'Slot '+(origin(x)+1)+' · '+name(x)]),moving,v=>{moving=+v;recreate()});
  function recreate(){
    const at=origin(moving);
    if(to===at)to=at===15?14:15;
    toMenu.replaceChildren();
    choose(toMenu,'Try moving to',slots.filter(([i])=>i!==at),to,v=>{to=+v;blocked()});blocked();
  }
  function conflict(root,x,y,k){
    root.append(p('At L age '+(k+1)+' one needs '+mark(records[x].answers[k])+', the other '+mark(records[y].answers[k])+'.','stageKey'));
    matrix(root,[['Moving',records[x].answers],['Earlier',records[y].answers]],k);
    for(const j of [x,y])receipt(root,records[j].table[k][0]);
  }
  function blocked(){
    const failure=u.objections.find(q=>q.moving===moving&&q.to===to);
    detailBox.replaceChildren(p([14,15].includes(to)?'One of the other three cases still there needs a different reply.':'One reply would have to differ outside 15 and 16.','tight'));
    conflict(detailBox,moving,failure.x,failure.k);
  }
  proofBox.append(toMenu,detailBox);recreate();
  const fixed=fold('If we fix the ends, why can’t one more reply suffice?',box,'replyFixed');
  fixed.append(p('A two-difference end reserves one change in each of 15 and 16. If a third changed reply outside those slots could help, the first departure of a trapped case would have to use it. There are seven candidate slots. Each has a case which needs that very reply and cannot itself go elsewhere.','tight'));
  const trial=div(),otherMenu=div();
  let blocker=u.blockers[0],dest=14;
  choose(fixed,'Extra slot',u.blockers.map(({i},j)=>[j,'Slot '+(i+1)]),0,v=>{blocker=u.blockers[+v];other()});
  function other(){
    if(blocker.i===dest)dest=14;
    otherMenu.replaceChildren();
    choose(otherMenu,'Move its blocking case to',slots.filter(([i])=>i!==blocker.i),dest,v=>{dest=+v;stop()});stop();
  }
  function stop(){
    const d=u.detours.find(t=>t.i===blocker.i),f=blocker.elsewhere[dest];
    trial.replaceChildren(p('To open slot '+(1+d.i)+' for a first departure would require changing its reply at age '+(d.k+1)+'. This case still needs the old reply. Moving the case to '+(dest+1)+' would require another change.','tight'));
    conflict(trial,blocker.x,f.x,f.k);
  }
  fixed.append(otherMenu,trial);other();
  box.append(button('Back to the two ways to reach 22',()=>ages(true),'primary'),
    button('Download the routes and source records',()=>download('age-replies.json',raw(AgeCheck.summary(subject))+'\n','application/json'),'link'));
  modal('Which replies have to change?',box);
}
