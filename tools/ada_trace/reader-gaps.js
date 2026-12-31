function railTry(){
  return button('Hide both empty references',()=>edit({...Trace.blank(c),hide:['0.register','1.register']},'gaps',true),'primary');
}
function conditional(a,box){
  box.append(h('h3','','Could any way of filling the blanks work?'),
    p('First leave the missing readings unknown. Then state what each could have been. A possible filling is a logical example. It does not restore a measurement. Counts describe different tables, with no probabilities attached.','tight'));
  const options=Gaps.options(c,q);
  if(!options.length){
    box.append(p('Withhold an input or the result in at least one of two included rows. Changing a field or excluding a row asks a different question.','tight'));
    if(c.id==='rail')box.append(railTry());
    else if(c.id==='partners')box.append(button('Hide the first act but keep A’s two final bits',()=>edit({...Trace.blank(c),view:['here'],hide:['0.act']},'gaps',false),'primary'));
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
    for(const src of [c.gapsource,c.gaprange])more.append(p(src.src+' · '+src.ptr,'mini'),h('pre','',src.raw));
    more.append(p('The seven positions are the first part of each stored packet. Use Records to trace the given lists and references. The position entries themselves are fixed in these six rows.','mini'));
  }
  box.append(button('Back to these rows',()=>tabGo('rows'),'link'));
}
