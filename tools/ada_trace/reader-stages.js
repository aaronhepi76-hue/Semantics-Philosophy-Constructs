// Use only the consequences of the declared two-stage comparison.
function stageCard(box,r,H,names,carryTree){
  if(r.stages.state==='one'){
    if(!H.full)box.append(p('To compare two successive messages, mark two or more columns Earlier.','mini'));
    return;
  }
  const part=fold('What if the earlier inputs arrive separately?',box,'stages');
  if(r.stages.state==='limit'){
    part.append(p('This comparison is limited to nine distinct combinations of earlier values. The joint result above can still apply.'));
    return;
  }
  const stageOrders=div('chips'),pane=div('stagePane');
  const role=k=>c.columns[k],label=v=>typeof v==='string'?JSON.stringify(v):raw(v);
  const noun=n=>n+(n===1?' message':' messages');
  const firstLabels=e=>e.first.map(g=>g.map(x=>label(active.xs[x])).join(' or ')).join('  /  ');
  let active=r.stages.orders[0];
  part.append(p('One field arrives first. Only a message from it survives. A second process receives this message and the other early fields together. It leaves a new message. Only then does the reader learn which use is required.'),
    p('Keep the same later reading limit. The first message need never be recovered. Any Old message column is set aside for this comparison. Counts refer to the number of different values a message can take.','mini'),
    cap('Which arrives first?'),stageOrders,pane);
  function show(order){
    active=order;
    stageOrders.replaceChildren(...r.stages.orders.map(o=>press(button(role(o.field),()=>show(o)),o===order)));
    const verdict=order.together?'Both separate limits work together':'The two separate limits cannot work together';
    pane.replaceChildren(info(verdict,'With as much room as needed afterwards, the first step needs '+noun(order.first)+'. With the whole earlier record available together, the second needs '+noun(order.second)+'.'));
    if(!order.together)pane.append(p('Leave just '+order.first+' at first and the second step needs '+order.secondAtFirst+'. To get by with '+order.second+' at the second step, the first must allow at least '+order.firstAtSecond+'.','stageKey'));
    const who=div('flow');
    for(const [k,v]of [['1 · First',role(order.field)],['2 · Next','First message + '+list(order.later)],['3 · At use','Second message + use + up to '+H.budget+(H.budget===1?' later reading':' later readings')]]){
      const span=div();span.append(cap(k),p(v,'tight'));who.append(span);
    }
    pane.append(who,cap('Explore how many first messages are used'));
    for(const row of order.rows){
      const result=row.least===null?'Impossible':row.least+' next';
      const line=fold(row.firstCount+' first  →  '+result,pane,'stageChoice');
      const divisions=row.tried===1?(row.possible?'The only division works':'The only division fails'):row.possible+' of '+row.tried+' divisions of the first input work';
      line.append(p(divisions+' with unlimited room afterwards. The order and names of the messages do not matter.','mini'));
      if(row.firstCount>1&&row.possible){
        if(row.forced===row.possible)line.append(p('Every successful design also reveals which first message was sent. We did not require this.','tight'));
        else line.append(p('In at least one design a later message can come from different first messages. That design may need more room than the smallest.','mini tight'));
      }
      const trials=row.trials||(row.example?[row.example]:[]);
      const test=div(),choices=div('chips');
      function select(e){
        choices.replaceChildren(...(trials.length<=1?[]:trials.map(t=>press(button(firstLabels(t),()=>select(t)),e===t))));
        test.replaceChildren();
        for(const [j,group] of e.first.entries())
          test.append(p('Send '+(j+1)+' for '+group.map(v=>label(order.xs[v])).join(' or ')+'.','tight'));
        if(e.blocked){
          test.append(p('These inputs reach the second process in exactly the same form. They would need a common message, but no later procedure can serve all of them.','stageKey'),p(names(e.blocked),'smallrecord'));
          const failure=e.reason>=0?r.bad[e.reason]:null;
          if(failure){
            const reason=fold('Check the failed use · '+role(failure.use),test);
            reason.append(p(names(failure.group),'mini'),carryTree(failure.failure,failure.use));
          }
          return;
        }
        test.append(p('For this division the second step needs '+noun(e.second.length)+'.','stageKey'));
        const next=fold('What can the second process do?',test);
        next.append(p('It sees exactly the first message and '+list(order.later)+'. It cannot consult the first observation again.','mini'));
        for(const g of e.update){
          const fields=g.y.map((v,i)=>role(order.later[i])+' = '+label(v)).join(', ');
          next.append(p('Receive '+(g.first+1)+' with '+fields+' → send '+(g.second+1)+'.','smallrecord'));
        }
        const finish=fold('What can the last reader do?',test);
        for(const [j,readers]of e.readers.entries()){
          const m=fold('Receive '+(j+1),finish);
          for(const {use,plan}of readers)m.append(cap(role(use)),carryTree(plan,use));
        }
      }
      if(trials.length){
        if(trials.length>1)line.append(p('Choose how to group the first values. A slash separates messages.','mini'),choices);
        if(!row.trials)line.append(p('One of the smallest working designs is shown.','mini'));
        line.append(test);
        select(row.example||trials[0]);
      }
      if(row.firstCount===order.first)line.open=true;
    }
    const reason=fold('How are these counts checked?',pane);
    reason.append(p('Try each way of grouping the first values. Whenever two rows have the same first message and the same next input, the second process must send the same thing. Form blocks of these rows.'),
      p('Use the checks below for which earlier records can share a later message. For each division of the first values, take the fewest permitted groups of whole blocks. Blocks with different first messages are free to join. A single impossible block defeats the division.'),
      p('The final reader sees only the new message, the use and its permitted later readings. Distinct row labels play no role.','mini'));
  }
  show(active);
  if(c.custom&&['pair','seven','repeated'].includes(c.template))part.open=true;
}
