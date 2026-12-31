// A separate proof. Never inherits or changes a saved comparison's masks.
function ages(regroup=false){
  const subject=cases.find(d=>d.id==='uses');
  const proof=AgeCheck.verify(subject);
  const box=div('ages'),body=div(),name={e:'Age of E',l:'Age of L',S:'Ages kept'};
  let order='eSl',capacity=regroup==='repaired'?4:3,current=0;
  const set=s=>s==='-'?'none':s.replaceAll(' ', ', ');
  const num=(n)=>n.toLocaleString('en');
  const outcome=word=>'E '+(word>=2?'yes':'no')+' · L '+(word%2?'yes':'no');
  function choose(root,title,items,current,fn){
    const label=h('label','picker',title),select=elem('select');
    select.setAttribute('aria-label',title);
    for(const [id,text] of items){
      const option=h('option','',text);option.value=id;select.append(option);
    }
    select.value=String(current);
    select.onchange=()=>fn(select.value);
    label.append(select);root.append(label);
    return select;
  }
  const file='experiments/late-reading/evidence/pairs/later.csv';
  function receipt(root,row){
    root.append(p('Source · later.csv, line '+row.lines[0]+'. Ages kept · '+set(row.s)+'. Age of E · '+row.e+'. Age of L · '+row.l+'.','mini tight'));
    if(typeof showInBook==='function')root.append(button('Read line '+row.lines[0]+' in the book',()=>showInBook(file,'/'+(row.lines[0]-1)+'/2,6,7,10,11,12'),'link'));
    const input=proof.source.grid[row.lines[0]-2];
    const show=fold('Inspect the earlier examples and both edits',root,'detailsAge');
    for(const k of ['first','second']){
      const i=Number(input[k]),r=proof.source.first[i];
      show.append(p((k==='first'?'First':'Second')+' example · starts.csv, line '+(i+2)+'. Ages '+proof.source.all[i].join(' and ')+'.','mini tight'),
        h('pre','',r.immediate+'\n'+r.received));
      if(typeof showInBook==='function')show.append(button('See preparation line '+(i+2),()=>showInBook(file.replace('later.csv','starts.csv'),'/'+(i+1)+'/0,4,5'),'link'));
    }
    show.append(p('Keep ages present in both examples · '+set(row.s)+'. Each first line shows the two openings. The line under it shows the delayed reading and its return. A dot means no pulse.','mini'),
      p('At the later encounter','cap'),h('pre','',input.immediate+'\n'+input.received),
      p('Subtract each opening time from the first delayed receipt. The ages are '+row.e+' and '+row.l+'.','mini'),
      p('Original · '+input.words,'smallrecord'),
      p('Edit E · '+input.edit_E,'smallrecord'),
      p('Edit L · '+input.edit_L,'smallrecord'),
      p('A dash in an expression list means no expression. These edits leave the selected references fixed.','mini'));
    if(row.lines.length>1)fold('All '+row.lines.length+' matching lines',root).append(p(row.lines.join(', '),'mini'));
  }
  if(regroup==='lookup'){lookupAge(proof,receipt,choose);return}
  if(regroup==='replies'){replyAge(proof,subject,receipt,choose,outcome,set);return}
  if(regroup===true){regroupAge(proof,subject,receipt,choose,outcome,set);return}
  box.append(p('We have three entries from an earlier study. A set of ages was kept. Two new entries, E and L, had ages when the delayed reading arrived. Would editing E change the expression? Would editing L?'),
    p('Give an examiner one entry at a time. Only a message survives each handover. The final reader receives the second message, the last entry and which edit to report on. No label or line number reaches the reader.'),
    p('This proof uses all 5,832 saved rows, including any set aside in another view. It changes only the examiner’s access. In the original study the two ages became available together.','mini'));
  choose(box,'Which record reaches us when?',['eSl','lSe','Sel','Sle','elS','leS'].map(k=>[k,[...k].map(t=>name[t]).join(' → ')]),
    order,v=>{order=v;current=0;draw()});
  box.append(body);
  function draw(){
    body.replaceChildren();
    const mirror=order.indexOf('l')<order.indexOf('e');
    const agesLast=order.endsWith('S'),setFirst=order.startsWith('S');
    const e=v=>mirror?10-v:v;
    const s=t=>mirror?AgeCheck.reflect(t):t;
    const actual=t=>mirror?proof.get(s(t.s),10-t.l,10-t.e):t;
    const value=v=>mirror?AgeCheck.reverse(v):v;
    const firstName=mirror?'L':'E',lastName=mirror?'E':'L';
    const labelGroup=g=>g.map(e).sort((x,y)=>x-y).join(' or ');
    const labelDivision=a=>a.first.map(labelGroup).join(' / ');
    const picks=proof.choices;
    const orderText=[...order].map(k=>name[k]);
    if(!agesLast&&!setFirst){
      body.append(cap('How many different first messages?'));
      const band=div('chips');
      for(const p of picks)band.append(press(button(p.size+' → '+p.least,()=>{capacity=p.size;current=0;draw()}),capacity===p.size));
      body.append(band,p('Each button shows first messages → fewest possible second messages. You can inspect every first division with that size.','mini'));
    }
    const opt=picks.find(s=>s.size===(setFirst?6:agesLast?3:capacity));
    const first=setFirst?proof.sets.length:opt.size,second=agesLast?proof.positions.length:opt.least;
    const headline=info(first+' first → '+second+' next',
      setFirst?'Every set of retained ages can be told apart by some later pair. Keep the whole set at first. The second process then has the set and the age of '+firstName+' together.':
      agesLast?'At the second step the two ages together can be reconstructed. Any two of the age pairs can be distinguished by some retained set. Different comparisons can require different sets. The second message must distinguish all 15 pairs.':
      'With '+first+' possible first messages, the second process needs at least '+second+'. With both earlier records available together it would need 11.');
    const proofAt=opt.solutions[current];
    body.append(headline);
    if(order==='eSl'&&proofAt===proof.revised)
      body.append(p('This proof of sufficiency for 22 uses a rule that splits six of the 23 earlier groups. The separate one-group repair also uses 22 messages, with a different assignment.','stageKey'));
    if(!agesLast&&!setFirst&&opt.solutions.length>1)
      choose(body,'Choose a first division · alternatives separated by a slash',
        opt.solutions.map((r,i)=>[i,labelDivision(r)+' → '+r.messages.length]),current,k=>{current=+k;draw()});
    if(!setFirst)body.append(p('Group the '+firstName+' ages · '+labelDivision(proofAt)+'. Each group sends a different message.','tight'));
    if(!setFirst&&!agesLast&&proofAt.messages.length!==opt.least)body.append(p('Your selected division requires '+proofAt.messages.length+' at the next step. The limit above allows choosing the first division again.','alertAge'));
    const stepsFor=AgeCheck.reader(proof,order,proofAt);
    const path=fold('Follow one saved comparison',body,'flowProof');
    const panel=div();
    let example=1;
    const rows=subject.whole;
    const summary=([t,a,b])=>'E '+a+' · L '+b+' · kept '+set(t);
    choose(path,'Earlier comparison',rows.map((r,i)=>[i,summary(r)]),example,k=>{example=+k;show()});
    path.append(panel);
    function show(){
      panel.replaceChildren();
      const [t,a,b]=rows[example];
      const old=proof.get(t,a,b),fields={S:t,e:a,l:b};
      const one=stepsFor.first(fields[order[0]]);
      const out=stepsFor.next(one,fields[order[1]]),index=one+1;
      const answer=stepsFor.last(out,fields[order[2]]);
      const payload={e:String(a),l:String(b),S:set(t)};
      const block=(k,v)=>{const d=div();d.append(cap(k),p(v,'tight'));return d};
      const steps=div('follow');
      steps.append(block('1 · '+orderText[0],payload[order[0]]+'  →  send '+index),
        block('2 · '+orderText[1],'Receive '+index+' and '+payload[order[1]]+'  →  send '+(out+1)),
        block('3 · '+orderText[2],'Receive '+(out+1)+' and '+payload[order[2]]+'  →  '+outcome(answer)));
      panel.append(steps,p('Either use can be requested. Both answers are shown so they can be checked against the earlier edits.','mini'));
      receipt(panel,old);
    }
    show();
    if(!agesLast){
      const lower=fold('Why fewer than '+proofAt.messages.length+' cannot work',body,'lowerAge');
      lower.append(p('Each entry below is one possible situation at the second step. Pick any two. There is always a common last reading for which the required answers differ. The second process must send different messages for them.'),
        p('Checked all '+num(proofAt.separate.length*(proofAt.separate.length-1)/2)+' pairs in this list.','mini'));
      const labels=proofAt.separate.map((r,i)=>[i,(i+1)+' · '+firstName+' '+labelGroup(proofAt.first[r.i])+' · kept '+set(s(r.s))]);
      let left=0,right=1;
      const detail=div();
      choose(lower,'Situation A',labels,0,k=>{left=+k;duel()});
      choose(lower,'Situation B',labels,1,k=>{right=+k;duel()});
      lower.append(detail);
      function duel(){
        detail.replaceChildren();
        if(left===right){detail.append(p('Choose two different entries.'));return}
        const x=proofAt.separate[left],y=proofAt.separate[right];
        const z=AgeCheck.dis(x.answers,y.answers);
        detail.append(p('Same final reading · '+lastName+' has age '+e(z+1)+'.','stageKey'));
        for(const [r,t]of [[x,'A'],[y,'B']]){
          const origin=actual(r.table[z][0]);
          detail.append(p(t+' · '+outcome(origin.value),'tight'));
          receipt(detail,origin);
        }
      }
      duel();
      const upper=fold('Read all '+proofAt.messages.length+' second messages',body);
      upper.append(p('Each line gives the two results a message makes possible, in order of the final '+lastName+' age. The first digit is for E, the second for L. 1 means yes. A dash means this message need give no result there.','mini'));
      const ends=mirror?'4   5   6   7   8   9':'1   2   3   4   5   6';
      const words=proofAt.messages.map((w,i)=>{
        const pairs=[...w].map(v=>v==='.'?'– ':value(+v).toString(2).padStart(2,'0'));
        return String(i+1).padStart(2,' ')+'   '+(mirror?pairs.reverse():pairs).join('  ');
      });
      upper.append(h('pre','','     '+ends+'\n'+words.join('\n')),
        p('For each input the second process may send the first message that gives every required result for the possible last readings. The reader has checked that this works on all '+num(proofAt.covered)+' source lines for this division.','mini tight'));
    }
    const check=fold('How do the checks work?',body);
    check.append(p('The two CSVs are included. The reader recalculates the retained sets from the earlier signals. It checks the later ages and both expression edits on each original line before counting messages. The files themselves are the premises.'),
      p('The reader checks all '+proof.divisions+' ways of grouping six possible ages, ignoring the names of messages. Only 15 survive. For each one there is a working code and an equally large list of situations that must be kept apart.'),
      p('Across those divisions it checks '+num(proof.checks)+' pairwise disagreements and '+num(proof.totals)+' line assignments. Each uses the earlier table again. These counts are mathematical checks on one body of data.'),
      p('The same calculation works with the opposite age first. Replace each age in the record by 10 minus that age and exchange E and L. The reader checks that every required comparison has its counterpart.'));
    if(agesLast)check.append(p('For given first message and second age, only one first age in that group is possible. The second message names the pair. Every two possible age pairs have different answers for some retained set.'));
    if(setFirst)check.append(p('The 23 first messages are the 23 retained sets. Each can still be distinguished from every other by some admitted pair of ages. The 11 second messages are checked using all six possibilities for the next age.'));
  }
  draw();
  box.append(button('How 23 working messages became 22',()=>ages(true),'primary'));
  box.append(p('A change under editing the immediate entry does not identify which earlier delivery caused the late reading. The original recipient had a different task.','mini tight'),
    button('Download the complete proof table',()=>download('ages-proof.json',raw(AgeCheck.summary(subject))+'\n','application/json'),'link'));
  modal('Does the order of access matter?',box);
}
