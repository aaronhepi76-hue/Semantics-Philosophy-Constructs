function regroupAge(proof,subject,receipt,choose,outcome,set){
  const {change:r,records}=proof.revised;
  const box=div('ages revision');
  const names=r.all.map((_,i)=>[i,'Message '+(i+1)]);
  const index=i=>r.first[i].join(' or ');
  const label=x=>'E age '+index(records[x].i)+' · kept '+set(records[x].s);
  const choices=r.moves[r.drop],n=names.length;
  const first=choices[0].into[0],second=choices[1].into[0];
  const marks=a=>a.map(t=>t===null?'–':['0','L','E','EL'][t]);
  box.append(p('The original reader could give every required answer with 23 messages. No two whole messages could be merged. Could 22 still suffice?'),
    p('This is an earlier design of Trace. Ada was never given this task. The proof uses all 5,832 archived rows, including any hidden in another view.'),
    p('The examiner sees the age of E, then the ages kept, then the age of L. The first message groups E ages as 4 or 8, 5 or 9, 6 alone or 7 alone. We are changing only the second set of messages.','mini'),
    info('One old group has to come apart if all others stay whole','Old message '+(r.drop+1)+' arose in two situations. We can send one situation to group '+(first+1)+' and the other to group '+(second+1)+'. All other situations keep their old groups.'));
  const chart=div('ageMatrix');
  function matrixRow(title,values){
    const d=div('pattern');d.append(h('b','',title));
    for(const t of values)d.append(h('span',t==='–'?'dim':t==='0'?'zero':'active',t));
    chart.append(d);
  }
  matrixRow('L age',['1','2','3','4','5','6']);
  choices.forEach(({x,into},i)=>matrixRow((r.drop+1)+(i?'b':'a')+' → '+(into[0]+1),marks(records[x].answers)));
  function actual(g){
    return [0,1,2,3,4,5].map(k=>g.map(x=>records[x].answers[k]).find(v=>v!==null)??null);
  }
  for(const j of [first,second])matrixRow('Old '+(j+1),marks(actual(r.all[j])));
  for(const j of [first,second])matrixRow('New '+(j+1),marks(r.next[j]));
  box.append(chart,p('E or L means that edit changed the expression. EL means both edits mattered separately. 0 means neither. A dash marks an age that never occurs in that situation.','mini'),
    p((r.drop+1)+'a · '+label(choices[0].x)+'.','tight'),
    p((r.drop+1)+'b · '+label(choices[1].x)+'.','tight'),
    p('At ages 5 and 6 the two situations agree. These are the only ages they share. Yet combining both with the old '+(first+1)+' would fail at age 4, and combining both with '+(second+1)+' would fail at age 3.','stageKey'),
    p('The old message alone can never tell the middle process which situation it is in. With the original inputs, or a single extra distinction there, it can make the change. The last reader still sees just one new message and the final age.','tight'));
  const check=fold('Try any two old messages',box,'mergeOld'),both=div();
  let a=r.drop,b=first;
  check.append(p('We checked all '+n*(n-1)/2+' pairs. Compare what each requires of a reader receiving the same L age.','mini'));
  choose(check,'Old message A',names,a,v=>{a=+v;compare()});
  choose(check,'Old message B',names,b,v=>{b=+v;compare()});
  check.append(both);
  function compare(){
    both.replaceChildren();
    if(a===b){both.append(p('Choose two different old messages.'));return}
    const {x,y,z}=r.clashes[a][b];
    both.append(p('A shared message fails when the last reading is '+(z+1)+'.','stageKey'));
    for(const [k,m] of [[x,a],[y,b]]){
      const row=records[k].table[z][0];
      both.append(p('Old '+(m+1)+' · '+label(k)+'. '+outcome(row.value)+'.','tight'));receipt(both,row);
    }
  }
  compare();
  const part=fold('Could we split a different group instead?',box,'splitOld');
  const moved=div();
  part.append(p('If all the other 22 groups stay whole, each must keep a distinct label. Every case from the remaining group must fit somewhere among them.','mini'));
  choose(part,'Try dissolving',names,r.drop,t=>split(+t));part.append(moved);
  function split(j){
    moved.replaceChildren();
    const can=r.moves[j].every(o=>o.into.length);
    moved.append(p(can?'The 22 remaining groups can accept all these cases.':'At least one case fits nowhere.','stageKey'));
    for(const {x,into}of r.moves[j]){
      moved.append(p(label(x)+' → '+(into.length?'old '+into.map(i=>i+1).join(' or '):'no compatible destination'),'smallrecord'));
    }
    moved.append(p('The cases from a single old message agree wherever their last readings overlap. A case fits a destination if its replies agree with every case already there at each common last reading.','mini tight'));
  }
  split(r.drop);
  const passage=fold('Can one part change at a time?',box,'agePassage');
  passage.append(p('First change only the reader. Prepare 19 and 23 for the additional cases. Keep the original replies to 4 in place. Then let the sender move the two cases, one at a time.'));
  for(const step of r.handover)passage.append(p(step.label,'tight'),p(step.labels+' messages in use · all '+step.lines.toLocaleString('en')+' archived replies retained.','mini tight'));
  passage.append(p('A channel with 23 labels suffices throughout. Other arrangements can require an extra one while the change is in progress.','stageKey'),button('See a change that needs more room',()=>passageLab(),'link'));
  const alt=r.ordinary,compareRules=fold('Do both rules with 22 messages use the same groups?',box,'twoCodes');
  compareRules.append(p('No. The repair here splits only 4. The separate working rule under The order of access splits old '+alt.split.map(j=>j+1).join(', ')+'.'),
    p('These two cases still share 8 after the repair. The other working rule keeps them apart. Renaming messages cannot account for that.','stageKey'));
  for(const [i,x] of alt.witness.entries()){
    compareRules.append(p(label(x)+' → message '+(alt.target[x]+1)+' in the other rule.','tight'));
    receipt(compareRules,records[x].table.flat().find(t=>t.lines.includes([357,2752][i])));
  }
  const route=fold('Can we reach this other rule with 23 labels too?',compareRules);
  route.append(p('Yes. First take the 17 old groups which stay whole. Then transfer the other six in the order below. Every change to either the reader or sender is checked against all 5,832 replies.'));
  for(const row of alt.rounds.slice(-6))
    route.append(p('After old '+(row.old+1)+' · '+row.labels+' messages in use.','tight'));
  const actions=fold('Inspect all '+alt.actions.length+' checked steps',route);
  actions.append(p('A slot is one of the 23 existing channel values. A destination is a group in the other rule. Their numbers can differ. Each move of a case keeps the reader fixed.','mini'));
  actions.append(p('28 moves of an earlier case. Of the 22 reader preparations, 13 keep the table identical, 5 fill gaps, 2 remove entries and 2 replace at least one written reply.','tight'));
  for(const [i,op] of r.uses.first.events.entries())actions.append(p((i+1)+'. '+(op.kind==='reader'?
    'Prepare slot '+(op.slot+1)+' for destination '+(op.target+1)+' · '+({same:'identical',extend:'fill gaps',withdraw:'remove entries',replace:'replace replies'})[op.writing]+'.':
    label(op.x)+' · slot '+(op.from+1)+' → '+(op.to+1)+'.'),'smallrecord'));
  box.append(p('The corrected assignments preserve all required replies. The separate working rule in The order of access reaches 22 another way. The lower bound applies to both. The proof for this first division has 22 situations that force different second messages. It is a different argument from the 253 pairwise checks on the old labels.'),
    button('Which replies have to change?',()=>ages('replies'),'primary'),
    button('Check the two bounds for 22',()=>ages('repaired'),'primary'),
    button('Try the small editable example',()=>{close();hideDrawer();paste('repair')},'link'),
    button('Download the three rules and source records',()=>download('ages-repair.json',raw(AgeCheck.summary(subject))+'\n','application/json'),'link'));
  modal('Why did we need to split a group?',box);
}
