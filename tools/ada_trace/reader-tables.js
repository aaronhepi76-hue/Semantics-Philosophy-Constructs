function installTable(subject){
  const old=cases.findIndex(x=>x.custom);
  if(old===-1)cases.push(subject);else cases[old]=subject;
  query.delete(subject.id);notes.delete(subject.id);
  $('find').value='';
  $('customize').textContent='Edit your own table';
}
function paste(){
  const old=cases.find(x=>x.custom);
  const area=elem('textarea');area.id='tableData';area.spellcheck=false;area.autocomplete='off';
  area.wrap='off';area.setAttribute('aria-label','Table of requirements');
  area.value=old?.fingerprint??'';
  area.placeholder='Case|Reading|Result\nFirst|Low|Wait\nSecond|High|Go';
  const warn=p('','tight');warn.id='table-error';warn.setAttribute('role','alert');
  area.oninput=()=>{warn.textContent=''};
  const examples=div('call');
  const put=key=>{area.value=Tables.sample[key];warn.textContent='';area.focus()};
  examples.append(button('Example · three senses',()=>put('three')),button('Example · two uses',()=>put('later')));
  function use(){
    try{
      const subject=Tables.parse(area.value);
      const existing=subject.fingerprint===old?.fingerprint;
      if(!existing)installTable(subject);
      close();select(subject.id);
      report(existing?'Reopened your comparison.':'These rows are your assumptions. Nothing has been added to the archive.');
    }catch(e){warn.textContent=e.message}
  }
  const actions=div('call');
  actions.append(button(old?'Use this table':'Compare my rows',use,'primary'));
  if(old)actions.append(button('Forget this table',()=>{
    query.delete('custom');notes.delete('custom');cases.splice(cases.indexOf(old),1);
    $('customize').textContent='Add your own table';
    close();select(c.custom?'partners':c.id);
    report('The table and its note were removed from this tab. Any files you downloaded remain on your device.');
  },'link'));
  modal('Bring a comparison of your own',
     p('Paste a heading and 2–64 complete rows. Separate fields with tabs or vertical bars. The first column labels the rows. It cannot be used as evidence. The last is the result to explain.'),
     p('Use 2–10 fields after the label. Values are literal text, including “?” and “–”. Leading and trailing spaces are ignored. To hide a reading, withhold its cell later in Records. The examples are requirements from proofs.','mini tight'),
     examples,area,warn,actions,
     p('Only one supplied table is kept in this tab. A new table or opening a different saved table replaces it. Save first to keep your question and note. Saved files include the complete table, even rows or cells you exclude.','mini tight'));
}
$('customize').onclick=paste;

// Show why the current question succeeds or fails using only the visible
// entries. Never treat the investigator's old checks as a proof of a new fit.
function currentTrace(a,box){
  const d=fold('Check the current question, pair by pair',box,'direct');
  d.open=!!c.custom;
  d.append(p('Every pair that needs two different answers must differ on at least one usable field. A single pair with equal inputs and different results prevents any such rule.','mini tight'));
  const b={collision:[],unresolved:[],separated:[],'same outcome':[]};
  for(const r of a.pairs)b[r.status].push(r);
  d.append(p(b.collision.length+' collisions · '+b.unresolved.length+' undecided pairs · '+b.separated.length+' separated · '+b['same outcome'].length+' with the same result.','tight'));
  if(a.missing.length)d.append(p('At least one required value is withheld. Pairs already separated by a visible input can be told apart, but the answer there may still be unknown.'));
  const pages=div('pairsteps');
  const rows=Object.values(b).flat();
  let offset=0;
  function print(){
    pages.replaceChildren();pages.scrollTop=0;
    const last=Math.min(offset+12,rows.length);
    if(rows.length>12){
      const controls=div('line');
      controls.append(cap('Pairs '+(offset+1)+'–'+last+' of '+rows.length));
      if(offset)controls.append(button('Previous',()=>{offset-=12;print()}));
      if(last<rows.length)controls.append(button('More pairs',()=>{offset+=12;print()}));
      pages.append(controls);
    }
    for(const {i,j,keys,status,unknown,req} of rows.slice(offset,last)){
      const mark={collision:'Same inputs, different results',unresolved:'Missing evidence',separated:'Different inputs','same outcome':'Same result'}[status];
      const bar=div('rung');
      bar.append(h('b','',mark),p(c.rows[i].name+' / '+c.rows[j].name,'mini'));
      pages.append(bar);
      if(keys.length)pages.append(p('Differences · '+list(keys),'mini'));
      if(unknown.length)pages.append(p('Withheld inputs · '+list(unknown),'mini'));
      if(req===null)pages.append(p('A result is missing.','mini'));
      const detail=fold('Compare selected fields',pages);
      detail.ontoggle=()=>{
        if(!detail.open||detail.children.length!==1)return;
        for(const f of [...q.view,q.target]){
          const entry=div('rung');entry.append(p(c.columns[f],'mini'));
          for(const row of [i,j]){
            const key=row+'.'+f,ref=Trace.locate(c,q,key);
            entry.append(button(ref.hidden?'Withheld':raw(ref.cell.v),()=>inspect(key)));
          }
          detail.append(entry);
        }
      };
    }
  }
  print();d.append(pages);
}
