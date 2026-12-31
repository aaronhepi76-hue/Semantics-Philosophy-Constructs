function planCard(box){
  const record=k=>'“'+c.columns[k]+'”';
  const target=record(q.target);
  const P=Plan.solve(Trace,c,q);
  const title={fixed:'One order can be fixed in advance',adaptive:'The next reading depends on the first answer',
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
  const pane=div('hypothesis planResult');
  pane.append(cap('One procedure for every case'),h('h3','',title[P.state]));
  if(P.state==='empty')pane.append(p('Include at least two rows to compare answers.'));
  if(P.state==='open')pane.append(p('Restore the missing readings first. This test needs complete selected columns even when a simpler rule might ignore some of them.'));
  if(P.state==='conflict')pane.append(p('These two cases agree on every selected input but need different answers. '+P.pair.map(i=>c.rows[i].name).join('  /  ')));
  if(P.separate)pane.append(p('For each pair that requires different answers, some selected field separates that pair.','tight'));
  if(P.fixed)pane.append(p(P.fixed.length?'Read in this order · '+P.fixed.map(record).join(' → ')+'.':'No further reading required.'));
  if(P.state==='adaptive')pane.append(p('No single fixed list fits the limit. The following plan works because it chooses a further field according to what has arrived.'));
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
    const fixed=fold('Why can we say this about a fixed order?',pane);
    const choices=P.ways.map(s=>s.length?list(s):'Constant answer');
    fixed.append(p('Every sufficient fixed list contains at least one of the following sets. Its size must fit the limit. At most one of its fields can expire after the first consultation.','mini'));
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
