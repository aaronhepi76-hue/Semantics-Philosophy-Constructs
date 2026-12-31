// Only the packaged public edition is examined. Pasted tables and notes
// are never sent to the project or included in a notice.
const savedReview=(()=>{
  try{return Review.scan(ed)}catch(e){return null}
})();
function reviewMemory(){
  const r=savedReview,box=div('reviewPanel');
  if(!r){
    modal('The registered checks could not finish',p('Keep the affected conclusions open. Check the claim register and run the project memory check.'));return;
  }
  box.append(cap('Edition '+ed.edition.slice(0,12)+' · '+r.checked+' checks'),
    p('A claim is checked with the inputs it originally allowed. A conflict can be precisely what we expected. Changing the question in this reader leaves the claim alone.'));
  if(!r.findings.length)box.append(p('All registered checks agree with this copy. An earlier warning stays open in the project until someone reviews it.','permission'));
  function card(f,parent){
    const section=div('reviewCard');
    section.append(cap((f.kind==='unavailable'?'Cannot check':'Disagreement')+' · '+f.id),h('h3','',f.title),
      p('Expected '+f.expected+'. Found '+f.actual+'.'));
    for(const x of f.details)section.append(p(x,'mini'));
    if(f.affected.length)section.append(h('h4','','Reconsider these uses'));
    for(const item of f.affected)section.append(p(item.title),p(item.path.join(' → '),'mini'));
    const id=Object.keys(ed.review.cases).find(k=>f.id===k||f.id.startsWith(k+'-'));
    if(id)section.append(button('Open original case',()=>{close();select(id)},'link'));
    else section.append(button('Inspect the route controls',()=>{close();ages('replies')},'link'));
    parent.append(section);
  }
  for(const f of r.findings)card(f,box);
  if(!r.findings.length){
    const demo=fold('What did the old reader get wrong?',box,'reviewDemo');
    demo.append(p('The old rule went to the first change of the requested slot at that step. What if two ages changed together? Open this example to see which conclusions would need another look. The example stays out of the saved notice.'));
    demo.ontoggle=()=>{
      if(!demo.open||demo.querySelector('.reviewCard'))return;
      const old=Review.previous(ed);
      for(const f of old)card(f,demo);
      if(old.length===1&&old[0].id==='line-choice')demo.append(
        p('The four counts still agree. The separate table also has the right lines. The mistake comes when we ask to see them.','permission'));
    };
  }
  box.append(h('h3','','What reaches project memory'),
    p('In the project, running Trace or checking project status repeats the checks and saves new warnings in memory/trace. A browser copy runs offline. It cannot write to the project by itself.','mini'));
  box.append(button('Download a review notice',()=>download('trace-notice.json',raw(Review.receipt(r))+'\n','application/json')),
    p('The notice contains the edition and the identifiers of failed checks only. In the project folder run the following command to verify it against the current sources.','mini'),
    h('code','','python3 -ISB tools/memory.py trace import trace-notice.json'));
  const catalog=fold('Which conclusions are covered?',box);
  for(const [id,item] of Object.entries(r.claims)){
    catalog.append(p(item.title,'tight'),p([id,item.study,...(item.depends.length?['uses '+item.depends.join(', ')]:[])].join(' · '),'mini'));
  }
  modal('Project memory',box);
}
$('reviewButton').onclick=reviewMemory;
if(!savedReview||savedReview.findings.length){
  const banner=$('reviewWarning');
  banner.hidden=false;
  banner.append(button(savedReview?'Review '+savedReview.findings.length+' flagged claims in project memory':'Project checks unavailable',reviewMemory));
}
// Keep examination of the evidence distinct from solving the printed table.
function showRoundFive(){
  const rows=Trace.roundFive(c,q);
  if(!rows.length)return;
  const failed=rows.some(r=>['unavailable','disagrees'].includes(r.state));
  const d=div('permission evidenceCheck');
  d.append(h('h3','',failed?'Check the reported change':'Did the fifth bit change?'));
  for(const r of rows){
    const text=r.invalid?'Cannot verify '+r.invalid.join(', ')+'.':
      r.state==='withheld'?'The comparison needs a withheld reading.':
      'Intact '+r.intact+' · Interrupted '+r.blocked+' · Calculated change '+r.calculated+' · Reported '+r.reported+
        (r.state==='agrees'?' · Match':' · Disagreement');
    d.append(p(r.name+'   /   '+text,'mini tight'));
  }
  const sentence=failed?'Keep the claim about round five open. The table still uses the reported change. The comparison on the other continuation is separate.':
    'The examiner compares two sequences in each order. The table uses the reported change. The comparison itself is separate from the recipient’s activity.';
  d.append(p(sentence,'mini'));
  if(failed)d.append(button('See conclusions to reconsider',reviewMemory,'link'));
  $('answer').prepend(d);
}
function showRequirements(){
  const pin=ed.review.cases.switches;
  if(q.target!==pin.target)return;
  const out=c.rows.some((r,i)=>!q.skip.includes(i)&&!q.hide.includes(i+'.'+q.target)&&
    r.cells[q.target].v!==pin.requirements[i]);
  if(!out)return;
  const message=info('Check the switch requirements',
    'At least one included sentence changed the original requirement or could not be read. The calculation below uses the rows that could be read. Inspect the source before applying the original conclusion.');
  message.append(button('See project memory',reviewMemory,'link'));
  $('answer').prepend(message);
}
