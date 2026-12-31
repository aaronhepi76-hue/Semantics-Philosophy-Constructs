function refinementCard(box,r,cases){
  if(!r.refinement?.length)return;
  const ask=fold('Keep the old result or keep the old instruction?',box,'oldcode');
  ask.append(p('Suppose the original design served just one of these uses. Consider every design using the fewest messages for that use. Can we add the other uses and still recover exactly which earlier message it would have sent?'),
    p('We can redesign while the original early observations are available. The old instruction must be recoverable from the new one alone. Each new group must lie within one old group. We count distinct messages.','mini'));
  const word=n=>n+(n===1?' message':' messages');
  for(const s of r.refinement){
    const least=s.best.count,most=s.worst.count;
    const msg=least===most?word(least):'at least '+least+' and at most '+word(most);
    const part=div('permission');
    part.append(h('h3','','Original use · '+c.columns[s.use]),
      p('Originally '+word(s.oldCount)+'. With all uses open, '+word(r.joint.count)+'. To recover an old instruction as well, '+msg+'.'));
    if(least>r.joint.count)part.append(p('Every smallest original design requires more messages if the old instruction must stay recoverable.','tight'));
    if(least!==most)part.append(p('Equally small old rules can differ here. The two limits do not imply every number between them occurs.'));
    const notice=least>s.oldCount?'No smallest old rule can serve all these uses if its message is all that remains of the early record.':
      most===s.oldCount?'Every smallest old division can serve all the specified uses. The later procedure may have to change.':
      'Some smallest old divisions are still adequate. Others have already lost a needed distinction.';
    part.append(p(notice,'mini tight'));
    for(const [what,example]of least===most?[['Show how to keep the old instruction',s.best]]:
      [['Show a least costly division',s.best],['Show a most costly division',s.worst]]){
      const eg=fold(what,part);
      for(const [j,cell]of example.parts.entries()){
        const detail=fold('Old message '+(j+1)+'  ·  '+word(cell.sub.length)+' after the change',eg);
        detail.append(p('Old grouping · '+cases(cell.old),'tight'));
        cell.sub.forEach((g,i)=>detail.append(p((j+1)+'.'+(i+1)+'  ·  '+cases(g),'mini')));
      }
    }
    ask.append(part);
  }
  const check=fold('How is the comparison made?',ask);
  check.append(p('Take an old division. Inside each of its groups, count the new messages needed for all uses. These counts add because records from different old groups cannot share a new message. Compare these sums across all divisions requiring the fewest old messages.','tight'),
    p(r.method==='common'?'Every earlier record has the same possibilities for permitted later readings here. The smallest old division is fixed, up to the names of the messages.':'For any set remaining, consider each feasible old group containing the first record that leaves a remainder needing exactly one fewer old message. Combine its count with the smallest and largest sums for that remainder.','mini'));
}

function fixedMessage(box,r,cases,data,carryTree){
  const part=div('permission');
  part.append(h('h3','','Check the old message you supplied'));
  if(r.old.state==='open'){
    part.append(p('A supplied old label is hidden. The free redesign above remains independent of that label. This extra comparison requires the whole old column.'));
  }else if(r.old.state==='invalid'){
    part.append(p('The same earlier record has different old labels in '+r.old.pair.map(i=>data.rows[i].name).join(' and ')+'. This is not a deterministic function of the earlier fields. The result above allows redesign and leaves this field out.'));
  }else{
    const {parts,lost,count}=r.old;
    part.append(p(lost.length?'With only the old message, at least one use fails. Lost uses · '+list(lost)+'.':
      'This division already lets the later reader perform all the requested uses.'));
    part.append(p('To recover the supplied message as well as provide all uses, the least number of distinct messages is '+count+'. With free redesign it is '+r.joint.count+'.','tight'));
    const z=r.old.redesign;
    const text=g=>g.map(i=>raw(parts[i].label)).join(', ');
    const panel=fold('What if the old message is all we have?',part,'fromOld');
    panel.open=['repair','words','changes'].includes(c.template);
    panel.append(p(z.fromOld?'To make a new message from the old one alone, we need at least '+z.fromOld.length+' different values. With the original inputs we need '+z.smallest+'.':
      'No conversion of the old message can recover all these uses. With the original inputs we need '+z.smallest+' distinct values.'),
      p('We can allow a different late procedure. It must still respect the same limit on readings.','mini tight'));
    if(z.minimal.split.length){
      panel.append(p('Any design with just '+z.smallest+' possible new messages must split at least '+z.minimal.split.length+(z.minimal.split.length===1?' old group.':' old groups.')),
        p(z.forced.length?'Always split · '+text(z.forced):'Every best design splits a group, but no particular group splits in all of them.','tight'),
        p('With the old message we could also supply a further signal based on the original early inputs. To reach '+z.smallest+' new messages that signal needs at least '+z.extra.labels+' possible values.','mini'),
        p(z.alternatives.length>1?'These two limits cannot be reached together. Changing more groups can reduce what has to travel with the old message.':'One division reaches both limits together.','stageKey'));
    }
    function plan(title,list,readers,values,extra){
      const part=fold(title,panel,'changeRule');
      if(extra)part.append(p(extra,'mini tight'));
      const address=Array(r.types.length);
      for(const [j,g] of list.entries()){
        g.forEach(i=>address[i]=j+1);
        const reply=fold('New '+(j+1)+' · '+cases(g),part,'changeReply');
        for(const {use,plan} of readers[j])
          reply.append(cap(c.columns[use]),carryTree(plan,use));
      }
      const recode=fold('How to convert the old message',part);
      for(const old of parts){
        const ids=[...new Set(old.old.map(i=>address[i]))].sort((a,b)=>a-b);
        if(!values||values===1){
          recode.append(p('Old '+raw(old.label)+' → new '+ids[0],'tight'));
          continue;
        }
        recode.append(p('Old '+raw(old.label),'mini tight'));
        ids.forEach((k,j)=>recode.append(p('Signal '+(j+1)+' → new '+k+' · '+cases(old.old.filter(i=>address[i]===k)),'tight')));
      }
    }
    panel.append(p('Open any arrangement and then a new message to see its reader. The same number can mean something different in another arrangement.','mini tight'));
    if(z.fromOld&&z.fromOld.length>z.smallest)
      plan('Using only the old message',z.fromOld,z.oldReaders,1);
    const label=(n,k)=>n+(n===1?' group split':' groups split')+' · '+k+(k===1?' signal value':' signal values');
    for(const [i,v] of z.examples.entries()){
      const extra=v.split.length?'Groups split · '+text(v.split)+'.':'The old message alone suffices. No further signal is needed.';
      plan(label(v.split.length,v.labels),v.parts,z.readers[i],v.labels,extra);
    }
    if(z.examples.some(v=>v.labels>1))
      panel.append(p('Within each old label, list the new messages used by its rows. The further signal tells us which position in this list to take. We count the longest list. A sender must still be able to see the earlier differences when it makes that signal.','mini tight'));
    const totals=fold(z.number===1?'One smallest division':'All '+z.number+' smallest divisions, grouped by what they require',panel,'changeCosts');
    for(const [n,k,w] of z.costs)totals.append(p(label(n,k)+' · '+w+(w===1?' division':' divisions'),'tight'));
    totals.append(p('The examples give one working arrangement for each pair of counts. Renaming messages does not count as a new division. One signal value carries no further information.','mini'));
    for(const {label,old,sub} of parts){
      const detail=fold('Old message '+raw(label)+'  ·  '+sub.length+(sub.length===1?' group':' groups'),part);
      detail.append(p('Earlier records · '+cases(old)));
      sub.forEach((g,i)=>detail.append(p('Part '+(i+1)+' · '+cases(g),'mini')));
    }
    if(lost.length)part.append(p('Dividing an old group requires renewed access to the original observations or an equivalent distinction. The old message alone cannot do it.','mini tight'));
  }
  box.append(part);
}
