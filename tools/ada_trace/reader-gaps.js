function arrivalTry(n){
  const hide=Array.from({length:n},(_,i)=>i+'.tick');
  edit({...Trace.blank(c),view:['tick'],hide,skip:c.rows.map((_,i)=>i).slice(2)},'gaps',false);
  tabGo('gaps');
}
function cameraTry(){
  const keep=c.rows.map((row,i)=>i).filter(i=>['(504, 455)','(506, 457)'].includes(c.rows[i].name));
  edit({...Trace.blank(c),view:['spacing'],hide:keep.map(i=>i+'.spacing'),skip:c.rows.map((r,i)=>i).filter(i=>!keep.includes(i))},'gaps',false);tabGo('gaps');
}
function railTry(){
  const keys=['0.register','1.register'].filter(s=>!q.skip.includes(Number(s[0])));
  if(!keys.length||(!q.view.includes('register')&&q.target!=='register')||q.skip.length>=c.rows.length-1)
    return button('Inspect the rows',()=>tabGo('rows'));
  return button(keys.length===2?'Hide both empty references':'Hide the included empty reference',
       ()=>{edit({hide:[...new Set([...q.hide,...keys])]},'gaps',false);tabGo('gaps')},'primary');
}
function conditional(a,box){
  box.append(h('h3','','Could any way of filling the blanks work?'),
    p('First leave the missing readings unknown. Then state what each could have been. A possible filling is a logical example. It does not restore a measurement. The counts are of fillings. Several can yield the same table. No probabilities are assigned.','tight'));
  if(c.id==='arrival'){
    box.append(p('Try the two shuffled cases with just the arrival time as input. Each button starts that comparison afresh.','mini tight'),
      line(button('Both times visible',()=>arrivalTry(0)),button('Hide one time',()=>arrivalTry(1)),button('Hide both times',()=>arrivalTry(2),'primary')));
  }
  const options=Gaps.options(c,q);
  if(!options.length){
    box.append(p('Withhold an input or the result in at least one of two included rows. Changing a field or excluding a row asks a different question.','tight'));
    if(c.id==='rail')box.append(railTry());
    else if(c.id==='partners')box.append(button('New question · hide the first act and use A’s final bit',()=>edit({...Trace.blank(c),view:['here'],hide:['0.act']},'gaps',false),'primary'));
    else if(c.id==='camera')box.append(button('New question · compare two copies of one hidden spacing',cameraTry,'primary'));
    else box.append(button('Inspect the rows',()=>tabGo('rows')));
    return;
  }
  const fillText=(fill)=>Object.entries(fill).map(([k,v])=>Trace.locate(c,q,k).label+' → '+raw(v)).join('\n');
  const rowNames=ids=>ids.map(i=>c.rows[i].name).join('  /  ');
  for(const o of options){
    const d=div('hypothesis');
    const status={none:'No filling works',mixed:'Some fillings work',fixed:'One rule works for every filling',
       varies:'Each filling works on its own',limit:'Left open',unknown:'Range missing',inconsistent:'Assumption contradicted'};
    d.append(cap(o.label),h('h3','',status[o.state]),p(o.premise,'mini tight'));
    for(const group of o.copies||[]){
      const label=key=>Trace.locate(c,q,key).label;
      const labels=group.keys.map(label).join(' and ');
      const known=group.visible.length?'The visible copy fixes their value at '+raw(o.domains[group.id][0])+'.':
        'The shared value can be unknown even though the copies must agree.';
      d.append(p(labels+' share one source under this assumption. '+known));
      const evidence=fold('Check the source of these copies',d);
      evidence.append(h('pre','',group.source.join('\n')));
    }
    if(o.proof)showEqualities(o.proof,d,i=>c.rows[i].name,
      term=>Object.hasOwn(term,'gap')?'blank for '+Trace.locate(c,q,term.gap).label:
        term.value==='-'&&c.id==='arrival'?'silence (–)':raw(term.value));
    if(o.branches)showBranches(o.branches,d,i=>c.rows[i].name,
      term=>Object.hasOwn(term,'gap')?'blank for '+Trace.locate(c,q,term.gap).label:raw(term.value),fillText);
    if(o.why){d.append(p(o.why));box.append(d);continue}
    d.append(p(o.possible+' of '+o.count+' '+(o.count===1?'filling admits':'fillings admit')+' a table on these rows.','count'));
    if(o.state==='varies')d.append(p('Every completed record admits some table. The same input would have to give a different answer in two of the completions. One fixed table cannot cover them all.'));
    if(o.state==='none'){
      if(o.prescribedOutputs>o.possibleInputs)d.append(p('The completed inputs allow at most '+o.possibleInputs+' different records. At least '+o.prescribedOutputs+' different answers are already required.'));
      if(!o.unavoidables.length)d.append(p('Every pair can be accommodated separately. The conflict appears when the same filling has to work for everyone.'));
      else d.append(p('One pair fails in every permitted filling. See '+rowNames(o.unavoidables[0])+'.'));
    }
    if(o.state==='mixed')d.append(p('The visible data and this range alone cannot settle which kind of table we have.'));
    if(o.state==='fixed')d.append(p('At every possible input the required answer is the same across all these fillings. This leaves room for other explanations of the mechanism.'));
    const show=fold('Check the possibilities',d);
    show.append(p('Allowed replacements','mini'),h('pre','',fillText(o.domains)));
    for(const [key,id]of Object.entries(o.reuse||{}))
      show.append(p(Trace.locate(c,q,key).label+' uses the same value as '+Trace.locate(c,q,id).label+'.','mini'));
    if(o.firstSuccess)show.append(p('One example that works','mini'),h('pre','',fillText(o.firstSuccess)));
    if(o.firstFailure)show.append(p('One example that fails','mini'),h('pre','',fillText(o.firstFailure.fill)),
           p('These two rows then clash · '+rowNames(o.firstFailure.pair),'mini'));
    if(o.state==='varies'){
      for(const [k,w]of o.across.entries()){
        show.append(p('Example '+(k+1)+' · '+c.rows[w.i].name,'mini'),
            h('pre','',fillText(w.fill)+'\nInput '+raw(w.input)+' → required answer '+raw(w.out)));
      }
    }
    if(o.state==='none'&&o.count>1){
      const bad=fold('Account for every failure',d);
      bad.append(p('Each filling is counted once, under its first conflicting pair.','mini'));
      for(const [key,count]of Object.entries(o.failures))
        bad.append(p(count+' · '+rowNames(key.split(',').map(Number)),'tight'));
    }
    box.append(d);
  }
  box.append(p('Every assumption here belongs to the examiner. Ruling out a table even with extra freedom also rules it out when those choices are restricted. A table fitting a freer model may be impossible under the actual transfer rule.','mini'));
  if(c.id==='rail'){
    const more=fold('Read the selector and slot rules',box);
    more.append(p('The display and selector both add one to an internal index. A displayed entry of 4 already includes that conversion.','mini'));
    for(const src of [c.numbering,c.gapsource,c.gaprange])more.append(p(src.src+' · '+src.ptr,'mini'),h('pre','',src.raw));
    more.append(p('The seven positions are the first part of each stored packet. Use Records to inspect the given lists and references. The position entries themselves are fixed in these six rows.','mini'));
  }
  box.append(button('Back to these rows',()=>tabGo('rows'),'link'));
}

// The comparison remains untouched until the reader elects to add rows.
function challenge(){
  const a=Challenge.widen(Trace,c,q),holder=div();
  const names=ids=>ids.map(i=>c.rows[i].name).join('   /   ');
  holder.append(cap((c.modes?'Same coupling':'Fields read together')+' · '+a.restored+' excluded rows considered'),
      p(c.modes?c.modes[q.mode].label:'Inputs · '+list(q.view)),
      p('Required result · '+c.columns[q.target],'mini tight'));
  if(a.witness){
    const b=a.witness;
    holder.append(info('A contradiction remains even if we change the rule',
        'The following rows together defeat every allowed rule of this kind. '+names(b.ids)+'.'));
    holder.append(p('Fewest additions needed for a visible contradiction · '+b.added.length,'count'),
        p('Add '+names(b.added)+'.','tight'));
    holder.append(button('Include just these additional rows',()=>{
      close();edit({skip:q.skip.filter(i=>!b.added.includes(i))},'rows');
    },'primary'));
  }else if(a.state==='open'){
    holder.append(info('Still open','The returned rows include a missing reading needed by this check. Any previous masks remain in place. See Gaps where available for conditional comparisons.'));
  }else{
    holder.append(info('Some rule still fits',c.modes?'Some settings fit every row with the same coupling.':'One table fits when the fields are all present together. Plan and Keep have their own tests of the limits on access.'));
  }
  if(a.sameSettings){
    const detail={open:'Some requirements are still open.',limit:'Too many new switches to check here.',
       fits:'One assignment keeps all the private settings shown for your original rows.',
       conflict:a.state==='fits'?'The particular settings on display cannot extend. The full set can be met by changing at least one of those settings.':
                              'The settings on display cannot meet all the visible requirements.'};
    holder.append(p(detail[a.sameSettings.state]));
  }
  if(a.sameConstant?.state==='conflict'){
    holder.append(p('Keeping the same constant answer would fail on '+names(a.sameConstant.rows)+'.'));
  }
  holder.append(p('This check puts back rows. It neither restores hidden cells nor changes who can read which inputs. The current selection remains unchanged until you include rows.','mini tight'),
     button('Include all rows',()=>{close();edit({skip:[]})},'link'));
  modal('Will the rule extend?',holder);
}
function challengeControls(a){
  if(!q.skip.length||!['fits','constant'].includes(a.state))return;
  const bar=div('permission');
  bar.append(h('h3','','What about the cases left out?'),
     p(c.modes?'Keep the same inputs, coupling and requirement.':'Use the same inputs together with no reading limit. To check a limited procedure, challenge it on Plan or Keep.'),
     button('Challenge with excluded rows',challenge,'primary'));
  $('answer').append(bar);
}
// Use the same ordered derivation in the archive and in the blank exercise.
function showEqualities(proof,d,name,term){
  const box=div('forcedSteps');
  box.append(cap(proof.refuted?'Why a single rule fails':'What a single rule would require'));
  const lineFor=values=>values.length?values.map(term).join(' · '):'no inputs';
  for(const [j,s]of proof.steps.entries()){
    const [a,b]=s.pair.map(name);
    const [left,right]=s.inputs.map(lineFor);
    const [u,v]=s.outputs.map(term);
    const text=left===right?'The inputs agree ('+left+').':left+' and '+right+' must agree under the conditions so far.';
    const choices=x=>x.map(v=>term({value:v})).join(' or ');
    let outcome;
    if(s.common===null)outcome='The two blanks would have to take one value.';
    else if(!s.common.length)outcome='One row requires '+choices(s.before[0])+', the other '+choices(s.before[1])+'. No reply meets both requirements.';
    else outcome='They would have to take '+choices(s.common)+'.';
    box.append(h('h4','',String(j+1)+'  /  '+a+' and '+b),
      p(text+' A single rule must give the same reply. '+(s.common?.length===0?'':u+' and '+v+' must agree. ')+outcome,'tight'));
  }
  d.append(box);
}
function showBranches(branches,d,name,term,display){
  d.append(p('All '+branches.length+' choices of listed values fail. Inspect the reasoning for each.','tight'));
  for(const branch of branches){
    const info=fold(display(branch.fill),d);
    showEqualities(branch.proof,info,name,term);
  }
}
