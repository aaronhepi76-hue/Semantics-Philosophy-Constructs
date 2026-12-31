let blankDraft=Blanks.examples.chain;
function blankSheet(){
  hideDrawer();
  const d=div('blankSheet'),input=elem('textarea'),out=div('blankResult');
  input.id='blankTable';input.spellcheck=false;input.rows=6;input.value=blankDraft;
  const label=h('label','','Row label  |  Input or inputs  |  Required reply');
  label.htmlFor=input.id;
  out.setAttribute('role','status');
  function check(fresh=false){
    blankDraft=input.value;
    out.replaceChildren();
    try{
      const {data,result:r}=Blanks.examine(input.value,fresh);
      const name=i=>data.rows[i].name;
      const term=v=>Object.hasOwn(v,'gap')?v.gap:JSON.stringify(v.value);
      const assignment=x=>Object.entries(x).map(([k,v])=>k+' = '+JSON.stringify(v)).join('   ·   ');
      const titles={
        none:'No filling works',mixed:'Only some fillings work',fixed:'One rule covers every filling',
        varies:'Each filling works, with different rules',unknown:'The range matters or remains unknown',
        limit:'The search limit was reached',possible:'One permitted example works'
      };
      out.append(cap(fresh?'Extra premise · Unlimited fresh labels':'Only the stated premises'),h('h3','',titles[r.state]));
      if(r.proof?.steps.length)showEqualities(r.proof,out,name,term);
      if(r.state==='unknown')out.append(p('Equality alone gave no contradiction. We cannot assume a blank may take a value outside its actual range.','tight'));
      if(r.why)out.append(p(r.why,'mini tight'));
      if(r.proof?.witness)out.append(p(assignment(r.proof.witness)),
        p('This example uses the extra permission you gave. It does not tell us which readings a real device can produce.','mini'));
      if(r.count!=null){
        out.append(p(r.possible+' of '+r.count+' fillings admit a rule.','count'));
        if(r.firstSuccess)out.append(p('One that works · '+assignment(r.firstSuccess),'mini tight'));
        if(r.firstFailure)out.append(p('One that fails · '+assignment(r.firstFailure.fill)+' · '+r.firstFailure.pair.map(name).join(' and ')+' clash.','mini tight'));
        if(r.state==='none'&&!r.unavoidables.length)out.append(p('Each pair works in some filling. No one filling works for all rows.','tight'));
        if(r.firstFailure){
          const all=fold('Which rows defeated each failed filling?',out);
          all.append(p('Each failed filling appears once, under its first conflicting pair.','mini'));
          for(const [pair,count] of Object.entries(r.failures))
            all.append(p(pair.split(',').map(name).join(' and ')+' · '+count,'tight'));
        }
      }
      if(!fresh&&r.state==='unknown'&&!Object.keys(data.domains).length)
        out.append(button('What if any fresh label is allowed?',()=>check(true),'link'));
      const copy=JSON.stringify({rules:ed.logic,table:input.value,unrestricted:fresh,result:r},null,2);
      out.append(button('Download this derivation',()=>download('blank-derivation.txt',copy+'\n','text/plain;charset=utf-8'),'link'));
    }catch(error){out.append(p(error.message,'warn'))}
  }
  const examples=div('chips');
  for(const [key,title]of Object.entries({chain:'A chain of three',together:'Shared value',apart:'Independent values',
           range:'Unknown range',two:'Two values',three:'Three values'}))
    examples.append(button(title,()=>{input.value=Blanks.examples[key];check()}));
  input.oninput=()=>{blankDraft=input.value;out.replaceChildren(p('Recheck the edited rows to see what follows.','mini'))};
  d.append(p('Could a single rule give these replies? Equal inputs require equal replies. In this exercise alone, ?x is a blank with one value wherever it occurs.','tight'),
    examples,label,input,
    p('Enter values as text. Separate columns with bars. To limit a blank, leave one empty line and add a row such as ?x|0|1. A missing range stays unknown.','mini tight'),
    line(button('Check these rows',()=>check(),'primary'),button('Open the archived arrival example',()=>{close();select('arrival');arrivalTry(2)},'link')),
    out,p('This page is a separate exercise. Changing examples replaces these rows. The other questions, your notes and project memory stay as they were.','mini'));
  modal('What can we infer from a blank?',d);
  check();
}
$('blanks').onclick=blankSheet;
