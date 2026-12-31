function planCard(box){
  const record=k=>'“'+c.columns[k]+'”';
  const target=record(q.target);
  const P=Plan.solve(Trace,c,q);
  planConclusion(P);
  const title={fixed:'One order can be fixed in advance',adaptive:P.masked?'A procedure avoids the gaps':'Which field to read next depends on earlier replies',
    blocked:'No plan can settle every case in time',conflict:'Even all the selected inputs would fall short',
    empty:'Too few rows',open:'A proposed reading is missing'};
  box.append(h('h3','','What if we cannot read everything together?'),
    p('One reader may inspect one selected field at a time and keep the values. It must determine '+target+' for every included row. It cannot consult row names or the required result.','tight'),
    p('These are assumptions about consulting fixed records. They give the examiner new permissions. No Ada makes these requests.','mini tight'));
  if(!q.view.length){
    box.append(p('No input selected. The only possible plan is a constant answer.','tight'));
  }
  box.append(cap('How many fields may we inspect in a single case?'));
  const count=div('chips');
  for(const n of [1,2,3])count.append(press(button(n===1?'1 reading':n+' readings',()=>edit({reads:n},'plan',false)),q.reads===n));
  box.append(count);
  if(q.view.length){
    box.append(cap('Which can be read only on the first consultation?'));
    const fields=div('chips');
    fields.append(press(button('None',()=>edit({early:[]},'plan',false)),!q.early.length));
    for(const k of q.view)fields.append(press(button(c.columns[k],()=>edit({early:plus(q.early,k)},'plan',false),''),q.early.includes(k)));
    box.append(fields,p('All selected fields are available at first. Any marked here disappear after that first consultation. Everything already read stays with the examiner.','mini'));
  }
  const inactive=q.early.filter(k=>!q.view.includes(k));
  if(inactive.length)box.append(p('First-only if selected again · '+list(inactive)+'.','mini'));
  const pane=div('hypothesis planResult');
  pane.append(cap('One procedure for every case'),h('h3','',title[P.state]));
  if(P.state==='empty')pane.append(p('Include at least two rows to compare answers.'));
  if(P.masked)pane.append(p('A working plan must avoid each hidden cell on every branch where it could be read. To rule out all plans we give the reader extra help. We leave out rows with missing answers and allow a hidden reading, if requested, to identify its row. Failure even with this help is decisive.','mini'));
  if(P.state==='open')pane.append(p('Neither check settles this. Showing more of the record may help. The reader has not proved this missing value is necessary.'));
  if(P.state==='conflict')pane.append(p('These two cases agree on every selected input but need different answers. '+P.pair.map(i=>c.rows[i].name).join('  /  ')));
  if(P.separate)pane.append(p('For each pair that requires different answers, some selected field separates that pair.','tight'));
  if(P.fixed)pane.append(p(P.fixed.length?'Read in this order · '+P.fixed.map(record).join(' → ')+'.':'No further reading required.'));
  if(P.state==='adaptive'&&!P.masked)pane.append(p('No single fixed list fits the limit. The following plan works because it chooses a further field according to what has arrived.'));
  if(P.state==='blocked')pane.append(p('For every first choice there is a possible answer that leaves no successful continuation. Follow the branches to the two cases still unresolved.'));
  function show(t,level=0){
    const group=div('tree');
    if(t.state==='settled'){
      group.append(p('Result · '+format(t.result,q.target),'end'),p(t.rows.map(i=>c.rows[i].name).join(' / '),'mini'));
    }else if(t.state==='read'){
      group.append(h('b','','Read '+record(t.field)));
      for(const {value,step} of t.answers){
        const d=fold('If '+format(value,t.field),group,'branch');d.open=level===0&&t.answers.length<=4;
        d.append(show(step,level+1));
      }
    }else if(t.pair){
      group.append(p(t.cause==='expired'?'No further field available.':'Reading limit reached.','end'));
      for(const i of t.pair)group.append(p(c.rows[i].name+' → '+format(c.rows[i].cells[q.target].v,q.target),'mini'));
    }else{
      for(const {field,value,step}of t.reasons){
        const d=fold('If we read '+record(field)+' and get '+format(value,field),group,'branch');
        d.open=level===0&&t.reasons.length<=4;d.append(show(step,level+1));
      }
    }
    return group;
  }
  if(P.plan){
    const d=fold(P.state==='blocked'?'Check every attempted first reading':'Follow a working plan',pane);
    d.open=true;d.append(show(P.plan));
    const fixed=fold(P.masked?'Fixed lists using only complete columns':'Why can we say this about a fixed order?',pane);
    const choices=P.ways.map(s=>s.length?list(s):'Constant answer');
    fixed.append(p(P.masked?'We list sufficient sets minimal under removal among complete columns. We make no claim about fixed lists involving missing cells.':'Every sufficient fixed list contains at least one of the following sets. Its size must fit the limit. At most one of its fields can expire after the first consultation.','mini'));
    for(const k of choices)fixed.append(p(k,'tight'));
  }
  box.append(pane);
  if(c.id==='access'){
    const full=q.skip.length===0;
    box.append(button(full?'Return to the first six records':'Bring back all nine records',()=>edit({skip:full?[...c.initialSkip]:[]},'plan',false),'primary'));
  }
  if(c.id==='access')box.append(info('What does the plan rely on?',
    'Try two readings with none expiring. Then let Entry sent expire. A comparison that uses the earlier message only after a release needs that message to have survived somewhere.'));
  else box.append(button('See the five kinds of change on the rail',()=>{select('access');tabGo('plan')},'link'));
}

function planConclusion(P){
  const frame=div('result '+(['fixed','adaptive'].includes(P.state)?'fits':['blocked','conflict'].includes(P.state)?'conflict':'open'));
  const banner=div('verdict'),result=div();
  const t={fixed:'A fixed list suffices',adaptive:P.masked?'A plan works using visible readings':'Only a conditional plan works',open:'No verdict with these omissions',
           empty:'Too few rows',blocked:'No plan meets this limit',conflict:'Even all the selected fields together fail'};
  result.append(h('h2','',t[P.state]),p('Plan · '+q.reads+(q.reads===1?' consultation':' consultations')+' at most. The result required is “'+c.columns[q.target]+'”.'));
  const selected=q.early.filter(k=>q.view.includes(k));
  result.append(p('Selected · '+list(q.view)+'. '+(selected.length?'First consultation only · '+list(selected)+'.':'All remain available.'),'mini tight'));
  banner.append(result);frame.append(banner);$('answer').replaceChildren(frame);
  if(q.hide.length||q.skip.length)$('answer').append(line(p(q.skip.length+' excluded · '+q.hide.length+' withheld','mini'),
    button('Restore rows and values',()=>edit({skip:[],hide:[],withhold:[]},'plan',true),'link')));
  if(q.skip.length&&['fixed','adaptive'].includes(P.state))
    $('answer').append(button('Challenge this plan with excluded rows',()=>planChallenge(),'link'));
}
function planChallenge(){
  const a=Plan.extend(Trace,c,q),d=div();
  d.append(p('Restore '+q.skip.length+' rows. Keep '+q.reads+(q.reads===1?' consultation':' consultations')+' at most. The same fields expire. All hidden cells stay hidden.'));
  const text={conflict:'The selected fields can agree with incompatible results.',blocked:'Every plan fails under the same reading limit and expiry rules.',
    open:'Unsettled by the checks on the visible readings.',fixed:'A fixed order works on the larger set.',adaptive:a.masked?'A plan works on the visible readings.':'A conditional plan works. No one fixed list does.'};
  d.append(info('Allowing a new plan',text[a.state]));
  if(a.held){
    const held={conflict:'The plan shown cannot keep all its previous choices and stopping points.',open:'Unsettled by the checks on the visible readings.',fits:'The decisions and stopping points shown can be kept.'};
    d.append(info('Keeping earlier choices',held[a.held.state]));
    if(a.held.pair)d.append(p('A previous stopping point gives the wrong answer for a restored row. Compare '+a.held.pair.map(i=>c.rows[i].name).join(' / ')+'.','tight'));
    if(a.held.rows)d.append(p('An unfamiliar answer leaves too little access for '+a.held.rows.map(i=>c.rows[i].name).join(' / ')+'.','tight'));
    d.append(p('New branches after a previously unseen reply may be filled in freely within the original permissions.','mini tight'));
  }
  d.append(button('Restore rows and inspect the result',()=>{close();edit({skip:[]},'plan')},'primary'));
  modal('Will the plan still work?',d);
}
