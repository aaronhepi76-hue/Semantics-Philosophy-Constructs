// What can change while every intermediate arrangement still works?
function passageCard(box,r,cases,tree){
  const a=r.old?.passage;
  if(!a)return;
  const part=fold('Can the two parts change separately?',box,'passage');
  part.open=c.template==='rectangle';
  if(a.state!=='path'){
    part.append(p('The supplied old messages already fail a required use. Changing the rules under uninterrupted service requires a working starting point.'));
    return;
  }
  const spare=a.capacity-a.old;
  const name=i=>'M'+(i+1);
  const stage=div('changePage');
  const early=i=>c.template==='rectangle'&&r.types[i].values.length===1?String(r.types[i].values[0]):cases([i]);
  const group=g=>g.map(i=>early(i)).join(' / ');
  const bit=k=>Math.ceil(Math.log2(k));
  part.append(p('Between completed uses change one part at a time. Keep every required reply correct throughout. The sender still has the original early inputs. The reader can be rewritten for each message.'),
    h('h3','transitionCost',a.old+' at first → '+a.capacity+' needed during the change → '+a.goal+' at the end'),
    p(spare===0?'There is a way through with the original number of available messages.':
      'The change needs '+spare+(spare===1?' extra message.':' extra messages.')+(bit(a.old)===bit(a.capacity)?' Both fit in '+bit(a.old)+' bits.':' The original labels fit in '+bit(a.old)+' bits. The change requires '+bit(a.capacity)+'.'),'stageKey'),
    p('The aim here is to reach any division with the fewest possible final messages. The numbers count different messages, including spare capacity. Every change below preserves the assigned uses.','mini'));
  if(c.template==='rectangle'&&c.fingerprint===Tables.parse(Tables.sample.rectangle).fingerprint&&
    raw(q.carry)===raw(Carry.initial(c))&&!q.hide.length&&(q.skip.length===0||q.skip.length===1&&q.skip[0]===0)){
    part.append(p('A1 and B2 can both face the first pair mark. Try removing just the obligation to give the reply for A1 on that mark. Nothing else changes.','tight'),
      button(q.skip.length?'Require record 1 again':'Set aside record 1',()=>edit({skip:q.skip.length?[]:[0]},'keep',true),'link'));
  }
  const keep=fold('Which message means what at the start?',part,'changeStart');
  for(const [i,g]of a.initial.entries()){
    const v=fold(name(i)+' originally '+raw(r.old.parts[i].label),keep);
    v.append(p(group(g),'tight'));
    for(const {use,plan}of a.start[i])v.append(cap(c.columns[use]),tree(plan,use));
  }
  if(a.moves.length){
    let at=0;
    const prev=button('Previous',()=>show(at-1)),next=button('Next move',()=>show(at+1));
    const step=div('mini');step.setAttribute('aria-live','polite');
    const bar=div('passNav');bar.append(prev,step,next);
    part.append(bar,stage);
    function show(k){
      at=k;
      prev.disabled=k===0;next.disabled=k===a.moves.length-1;
      const current=Array.from({length:a.capacity},(_,i)=>a.initial[i]?.slice()??[]);
      for(const move of a.moves.slice(0,k)){
        current[move.from]=current[move.from].filter(i=>i!==move.type);
        current[move.to]=move.joined;
      }
      const m=a.moves[k];
      step.textContent='Move '+(k+1)+' of '+a.moves.length;
      const now=div('passSlots');
      for(const [i,g]of current.entries()){
        const d=div(i===m.to?'arriving':i===m.from?'leaving':'');
        const members=h('span');
        function mark(j,kind){
          const tag=h('span',kind,early(j));members.append(tag);
        }
        g.forEach(j=>mark(j,j===m.type?'gone':''));
        if(i===m.to)mark(m.type,'coming');
        else if(!g.length)members.append(h('span','mini','unused'));
        d.append(h('b','',name(i)),members);now.append(d);
      }
      const explain=div();
      explain.append(p('First prepare '+name(m.to)+' to handle '+early(m.type)+' as well. Keep '+name(m.from)+' working as before.','tight'));
      const procedure=fold('See the prepared reader for '+name(m.to),explain,'prepared');
      for(const {use,plan}of m.ready)procedure.append(cap(c.columns[use]),tree(plan,use));
      explain.append(p('Now change the sender for this case only. Both before and after this move, that same reader works.','mini tight'));
      stage.replaceChildren(h('h3','',name(m.from)+' → '+name(m.to)),explain,now,
        p('Crossed out · leaving this group. In green with + · joining this group.','mini'));
    }
    show(0);
  }else part.append(p('The old division already uses the fewest possible labels.'));
  const final=fold('The resulting arrangement',part);
  a.end.forEach((g,i)=>{if(g.length)final.append(p(name(i)+' · '+group(g),'tight'))});
  const why=fold('Why can’t the change use fewer messages?',part,'passWhy');
  if(!a.closed.length)why.append(p('The starting arrangement itself needs '+a.old+' messages. The steps above require no more than this.'));
  else{
    const count=a.closed.length;
    why.append(p('Allow only '+(a.capacity-1)+' labels. There '+(count===1?'is only one reachable division.':'are '+count+' reachable divisions.')+' None reaches '+a.goal+' groups.'),
      p('Keeping the reader fixed permits even a large sender change to be made one earlier case at a time. For a single move the destination must be able to receive the new case as well as its existing cases. Conversely, if it can, the reader for that destination can be prepared first.','mini'),
      p('The list starts with the old grouping and includes every legal one-case move from every division on it. The message names are interchangeable. Earlier cases are numbered as on this page. The export contains all groups as masks, with case 1 in the lowest position.','mini'));
    let at=0;
    const view=div();
    const left=button('Back',()=>see(at-1)),right=button('Forward',()=>see(at+1));
    if(count>1)why.append(line(left,right));
    why.append(view);
    function see(i){
      at=i;left.disabled=i===0;right.disabled=i===count-1;
      const parts=a.closed[i].map(mask=>r.types.map((v,k)=>k).filter(k=>mask&(1<<k)));
      view.replaceChildren(p('Division '+(i+1)+' of '+count,'cap'));
      for(const g of parts)view.append(p(group(g),'tight'));
      const moves=fold('Try moving one case',view,'possibleMoves');
      for(const [s,g]of parts.entries())for(const x of g){
        const b=fold('Move '+early(x),moves);
        for(const [d,h]of parts.entries()){
          if(d===s)continue;
          const blocked=r.bad.find(t=>t.group.every(k=>k===x||h.includes(k)));
          b.append(p('Into '+group(h),'tight'));
          if(blocked){
            const e=fold('Blocked for '+c.columns[blocked.use],b);
            e.append(p('This subset already fails · '+group(blocked.group),'mini'),tree(blocked.failure,blocked.use));
          }else b.append(p('Allowed. The resulting division is in the list.','mini'));
        }
        if(parts.length<a.capacity-1&&g.length>1)b.append(p('An unused message can take this case on its own.','mini'));
      }
    }
    see(0);
  }
  if(q.skip.length){
    const result=div('rejoined');
    function restore(){
      const v=Carry.rejoin(Trace,c,q);
      result.replaceChildren();
      if(v.state!=='checked'){
        const info={hidden:'A necessary column for this check is withheld. No conclusion about the omitted obligation.',
          unassigned:'A restored case has no early assignment in this path. No completion has been assumed.',
          inconsistent:'The restored label and a label already in use disagree for the same early observation.'};
        result.append(p(info[v.state]||'This check requires a working old message and excluded records.','tight'));return;
      }
      result.append(p(v.works?'Both endpoints can handle all the rows.':'At least one of these two endpoints cannot handle all the rows.','stageKey'),
        p('Keep the two sender assignments of this route. For each, allow the reader to prepare for the restored cases. This does not require their replies between the two endpoints. Other routes are not examined here.','mini'));
      for(const [s,vv] of [['Starting assignment',v.first],['Final assignment',v.last]]){
        const item=fold(s+(vv.works?' · works':' · blocked'),result);
        vv.readers.forEach((checks,i)=>{
          if(!checks.length)return;
          const label=fold(name(i),item);
          for(const {use,plan}of checks)label.append(cap(c.columns[use]),tree(plan,use));
        });
      }
      const plan=v.replanned;
      const other=fold('What if we plan for restoration from the start?',result,'returnPlan');
      if(plan.state==='no start')other.append(p('The old sender cannot support the complete activity at the start.'));
      else if(plan.state==='limit')other.append(p('The full irregular table exceeds the limit for a fresh search.'));
      else{
        const {path,fullCapacity,end}=plan;
        other.append(p('A separate calculation. Finish with '+path.goal+' messages for the full task. The grouping at the end can change. Excluded replies may lapse only between the two ends.'),
          h('h3','',fullCapacity+' required throughout if nothing may lapse. '+path.capacity+' if the excluded replies may lapse.'),
          p('Keep the initial sender shown above. Prepare the reader for the reduced task. For each move, first extend the destination reader and then move the indicated case. Only after the final reader is ready do we reinstate the excluded replies.','mini'));
        if(!path.moves.length)other.append(p('The starting assignment is already a smallest one for the full task.'));
        for(const [i,m] of path.moves.entries()){
          const d=fold((i+1)+' · '+name(m.from)+' → '+name(m.to)+' · '+early(m.type),other);
          for(const {use,plan}of m.ready)d.append(cap(c.columns[use]),tree(plan,use));
        }
        const finish=fold('The final reader after restoration',other);
        end.readers.forEach((checks,i)=>{
          if(!checks.length)return;
          const label=fold(name(i)+' · '+group(path.end[i]),finish);
          for(const {use,plan}of checks)label.append(cap(c.columns[use]),tree(plan,use));
        });
      }
    }
    part.append(button('Can both ends still serve the excluded rows?',restore,'link'),result);
  }
  if(a.intersections){
    const y=a.intersections;
    const check=fold('What could we tell from just the two divisions?',part,'passUpper');
    check.append(p('For the particular start and finish above, seeing only which groups overlap would guarantee a way through with '+y.capacity+' possible messages.'),
      p(y.capacity===a.capacity?'The actual requirements lead to the same number here.':'The actual requirements allow an intermediate grouping which we could not have inferred from the two divisions alone.','tight'));
    if(y.old<=6&&y.end<=6)check.append(button('Inspect their intersections',()=>passageLab(y.table),'link'));
  }
}

// An editable proof of the worst case given ONLY the pattern of overlaps.
function passageLab(given){
  const panel=div('ages transitLab'),grid=div('crossGrid'),facts=div(),motion=div(),proof=div();
  const make=(r,c)=>Array.from({length:r},()=>Array(c).fill(1));
  let cells=given?given.map(g=>g.slice()):make(3,2);
  const choices=div('chips'),notice=p('','mini');
  notice.setAttribute('role','status');
  const all=[[3,2],[4,3],[5,4],[6,5]];
  for(const [r,c]of all)choices.append(button(r+' × '+c,()=>{cells=make(r,c);show()}));
  if(given)choices.append(button('Original',()=>{cells=given.map(g=>g.slice());show()}));
  const labels=i=>'ABCDEF'[i];
  const total=div('passTotal');total.setAttribute('aria-live','polite');
  const draw=div('passDraw');
  const back=button('Previous',()=>step(at-1)),forward=button('Next step',()=>step(at+1));
  const bar=div('passNav');bar.append(back,total,forward);
  const help=p('Each square is a possible overlap. A letter groups by old message and a number groups by intended message. Tap a square to remove or restore that overlap. Keep each row and column nonempty.','mini');
  const intro=p('There are two parts, a sender and a reader. Can one change at a time, while every reply stays right? Here we know only two arrangements that work. How much room guarantees the change?');
  panel.append(intro,choices,help,notice,draw,facts,bar,motion,proof);
  draw.append(grid);
  let at=0,z,buttons;
  function step(s){
    at=s;
    const x=z.entries[z.path[s]];
    total.textContent=(s===0?'Start':s===z.path.length-1?'End':'Step '+s)+'  ·  '+x.cost+' in use';
    back.disabled=!s;forward.disabled=s===z.path.length-1;
    const byRow=[],byCol=[];
    buttons.forEach((row,i)=>{
      const acted=x.rows&(1<<i);
      if(!acted)byRow.push(labels(i));
      row.forEach((b,j)=>{
        b.className=!cells[i][j]?'vacant':acted?'byColumn':'byRow';
        b.textContent=!cells[i][j]?'·':acted?String(j+1):labels(i);
        b.setAttribute('aria-label',labels(i)+(j+1)+(!cells[i][j]?', absent':acted?', now in column '+(j+1):', now in row '+labels(i)));
        b.setAttribute('aria-pressed',String(!!cells[i][j]));
      });
    });
    for(let j=0;j<z.end;j++)if(x.cols&(1<<j))byCol.push(String(j+1));
    motion.replaceChildren(p('Old row groups · '+(byRow.join(', ')||'none')+'   /   New column groups · '+(byCol.join(', ')||'none'),'mini tight'));
    if(s===0)motion.append(p('At first each occupied row uses one message. Empty groups require no message.','tight'));
    if(s>0){
      const y=z.entries[z.path[s-1]],i=Math.log2(y.rows^x.rows);
      motion.append(p((x.rows&(1<<i))?'Transfer row '+labels(i)+' to its columns.':'Gather the cases of row '+labels(i)+' back from their columns.','tight'));
    }
    if(s===z.path.length-1)motion.append(p('At the end each column has its own message. The largest number in use along this route is '+z.capacity+'.','stageKey'));
  }
  function show(focus){
    z=Transition.overlap(cells);
    const r=z.old,n=z.end;
    notice.textContent='';
    grid.style.gridTemplateColumns='1.2rem repeat('+n+',minmax(0,1fr))';
    grid.replaceChildren(h('span'));
    for(let j=0;j<n;j++)grid.append(h('b','',String(j+1)));
    buttons=cells.map((row,i)=>{
      grid.append(h('b','',labels(i)));
      return row.map((v,j)=>{
        const b=button('',()=>{
          cells[i][j]=1-cells[i][j];
          if(!row.some(Boolean)||!cells.some(t=>t[j])){
            cells[i][j]=1-cells[i][j];
            notice.textContent='Keep at least one occupied square for each message.';return;
          }
          show([i,j]);
        });
        grid.append(b);return b;
      });
    });
    const p0=Math.ceil(Math.log2(Math.max(r,n))),p1=Math.ceil(Math.log2(z.capacity));
    facts.replaceChildren(h('h3','transitionCost',r+' at first → '+z.capacity+' can be necessary → '+n+' at the end'),
      p((p1===p0?'No extra binary place is needed.':'One more binary place can be necessary.')+' For these intersections, some possible requirements need exactly '+z.capacity+' available messages. Every such change can be made with that many.','mini'));
    proof.replaceChildren();
    const detail=fold('How can we know that much?',proof,'labWhy');
    detail.append(p('At each step leave some old rows alone. Put the remaining cases together by their intended columns. Count one message for each old row still in use and one for each new column already needed.'),
      p('A row can release cases one by one to those columns. Keep its own message for the last new column, if any. Before each transfer, prepare the corresponding replies. The reverse steps also work.','tight'),
      p('For the hardest allowed requirement, make any two squares outside a common row or column disagree at their own shared late mark. Then cases from different rows and columns cannot share. A row which still shares a label between columns needs a message of its own. The other rows together need at least as many as the columns they touch.','tight'));
    if(z.closed.length){
      const ids=z.closed.map(m=>cells.map((_,i)=>m&(1<<i)?labels(i):'').join('')||'none');
      detail.append(p('Allow only '+(z.capacity-1)+' messages. Starting at no rows transferred, try adding or undoing one transfer without exceeding that number. These are all reachable sets of transferred rows. The complete set is missing.','mini'),p(ids.join(' · '),'tight'));
    }else detail.append(p('One of the two given arrangements itself already needs this much room.','mini'));
    proof.append(p('Additional information can reveal other ways through. The display above concerns guarantees from intersections alone. Editing a square changes those intersections. Omitting one required reply in the example below leaves them unchanged.','mini'),
      button('Try six cases with actual reply rules',()=>{close();hideDrawer();paste('rectangle')},'link'),
      p('Accept the table, open Keep, then try setting aside record 1. These are stated requirements, independent of Ada.','mini'));
    step(0);
    if(focus)buttons[focus[0]][focus[1]].focus({preventScroll:true});
  }
  show();
  modal('Can one part change at a time?',panel);
}
