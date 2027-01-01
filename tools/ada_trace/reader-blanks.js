let blankDraft=Blanks.examples.chain;
function blankSheet(startPair=null){
  hideDrawer();
  const d=div('blankSheet'),input=elem('textarea'),out=div('blankResult');
  input.id='blankTable';input.spellcheck=false;input.rows=6;input.value=blankDraft;
  const label=h('label','','Row label  |  Input or inputs  |  Required reply');
  label.htmlFor=input.id;
  out.setAttribute('role','status');
  function check(fresh=false,pair=null){
    blankDraft=input.value;
    out.replaceChildren();
    for(const b of examples.children)press(b,b.dataset.rows===input.value);
    try{
      const {data,result:r,comparison,values,joint}=Blanks.examine(input.value,fresh,pair);
      // Keep distinct strings legible even inside native select controls.
      const quote=x=>JSON.stringify(x).replace(/\s{2,}|[^\S ]|[\u200b-\u200f\ufeff]/gu,
        part=>[...part].map(ch=>'\\u'+ch.charCodeAt(0).toString(16).padStart(4,'0')).join(''));
      const name=i=>/\s{2,}|[^\S ]/u.test(data.rows[i].name)?quote(data.rows[i].name):data.rows[i].name;
      const term=v=>Object.hasOwn(v,'gap')?v.gap:quote(v.value);
      const assignment=x=>Object.entries(x).map(([k,v])=>k+' = '+quote(v)).join('   ·   ');
      const titles={
        none:'No filling works',mixed:'Only some fillings work',fixed:'One rule covers every filling',
        varies:'Each filling works. No rule covers them all.',unknown:'The range is unknown',
        limit:'The search limit was reached',possible:'One permitted example works'
      };
      out.append(cap(fresh?'Extra premise · Unlimited fresh labels':'Only the stated premises'),h('h3','',titles[r.state]));
      if(r.proof?.steps.length)showEqualities(r.proof,out,name,term);
      if(r.branches)showBranches(r.branches,out,name,term,assignment);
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
      if(values){
        const singles=div('blankValues');
        singles.append(h('h4','','Which values remain possible?'));
        for(const [key,items] of Object.entries(values)){
          const row=p('','tight');
          row.append(h('b','',key),txt((items.length===1?' must be ':' can be ')+items.map(quote).join(', ')));
          singles.append(row);
        }
        if(data.names.length>1)singles.append(p('These lists show what works separately. Some combinations can still fail.','mini tight'));
        out.append(singles);
      }
      if(data.names.length>=2){
        const selectBlank=(j,title)=>{
          const menu=elem('select');
          menu.setAttribute('aria-label',title);
          for(const text of data.names)menu.append(h('option','',text));
          menu.value=pair?.[j]||data.names[j];
          return menu;
        };
        const a=selectBlank(0,'First blank'),b=selectBlank(1,'Second blank');
        const compare=button('Compare',()=>check(fresh,[a.value,b.value]));
        const guide=p('','mini tight');
        a.onchange=b.onchange=()=>{
          compare.disabled=a.value===b.value;
          guide.textContent=compare.disabled?'Select two different names.':'Press Compare to update the result below.';
        };
        out.append(h('h4','','Could two blanks have the same value?'),line(a,b,compare),guide);
      }
      if(comparison){
        const {joined:j,status}=comparison;
        const conclusion={
          different:'These values have to differ. The original rows work, and no shared value works.',
          conditional:'No shared value works. We still need to know whether any separate values work.',
          compatible:'They can be equal. That is one possibility.',
          impossible:'The original rows already fail. We cannot use this failure to infer a difference.',
          open:'We cannot settle this comparison from these conditions.'
        };
        out.append(h('h4','',pair.join(' and ')),p(conclusion[status],'tight'));
        if(status!=='impossible'){
          out.append(p('For this check, replace every '+pair[1]+' with '+pair[0]+'. Keep all the restrictions on both.','mini'));
          if(j.proof?.steps.length)showEqualities(j.proof,out,name,term);
          if(j.branches)showBranches(j.branches,out,name,term,assignment);
          if(j.why)out.append(p(j.why,'mini'));
          if(j.firstSuccess||j.proof?.witness)out.append(p(assignment(j.firstSuccess||j.proof.witness),'tight'));
          if(j.count!=null)out.append(p(j.possible+' of '+j.count+' fillings with a shared value work.','mini'));
        }
      }
      if(joint){
        const {entries,names}=joint, howMany=entries.filter(e=>e.working).length;
        const block=div('jointValues'),list=elem('select'),answer=div('jointAnswer');
        block.append(h('h4','','In the order '+names.join(', ')),
          p(howMany+' of '+entries.length+' ordered pairs work. Choose one to see why.','tight'));
        list.setAttribute('aria-label','Ordered pairs');
        for(const [i,e] of entries.entries()){
          const opt=h('option','',e.values.map(quote).join(' · ')+'   '+(e.working?'✓':'×'));
          opt.value=i;list.append(opt);
        }
        list.onchange=()=>{
          const e=entries[Number(list.value)];
          answer.replaceChildren(p(e.values.map((x,i)=>names[i]+' = '+quote(x)).join('   ·   '),'tight'),
            p(e.working+' of '+e.tried+' fillings work.','tight'));
          if(e.example)answer.append(p('One example · '+assignment(e.example),'mini tight'));
          if(e.working<e.tried){
            answer.append(p('First conflict for each failed filling','mini tight'));
            for(const [rows,total] of Object.entries(e.failures))answer.append(p(rows.split(',').map(name).join(' and ')+' · '+total,'mini tight'));
          }
        };
        list.onchange();
        block.append(list,answer);
        out.append(block);
      }
      if(!fresh&&r.state==='unknown'&&!Object.keys(data.domains).length)
        out.append(button('What if any fresh label is allowed?',()=>check(true,pair),'link'));
      if(fresh)out.append(button('Remove the extra permission',()=>check(false,pair),'link'));
      const copy=JSON.stringify({rules:ed.logic,table:input.value,unrestricted:fresh,result:r,comparison,values,joint},null,2);
      out.append(button('Download this derivation',()=>download('blank-derivation.txt',copy+'\n','text/plain;charset=utf-8'),'link'));
    }catch(error){out.append(p(error.message,'warn'))}
  }
  const examples=div('chips');
  for(const [key,title]of Object.entries({chain:'A chain of three',together:'Shared value',apart:'Independent values',
           range:'Unknown range',two:'Two values',three:'Three values',partial:'One range missing',earlier:'An earlier difference'}))
  {
    const b=button(title,()=>{input.value=Blanks.examples[key];check(false,key==='earlier'?['?a','?b']:null)});
    b.dataset.rows=Blanks.examples[key];examples.append(b);
  }
  input.oninput=()=>{
    for(const b of examples.children)press(b,false);
    blankDraft=input.value;
    out.replaceChildren(p('Recheck the edited rows to see what follows.','mini'));
  };
  d.append(p('Could a single rule give these replies? Equal inputs require equal replies. In this exercise alone, ?x is a blank with one value wherever it occurs.','tight'),
    examples,label,input,
    p('Use bars between columns, including in ranges. For example, leave an empty line and add ?x|0|1. Or use tabs throughout, in which case bars are literal. A missing range stays unknown.','mini tight'),
    line(button('Check these rows',()=>{check();out.scrollIntoView({block:'nearest'})},'primary'),button('Open the archived arrival example',()=>{close();select('arrival');arrivalTry(2)},'link')),
    out,p('This page is a separate exercise. Changing examples replaces these rows. The other questions, your notes and project memory stay as they were.','mini'));
  modal('What can we infer from a blank?',d);
  check(false,startPair);
}
$('blanks').onclick=()=>blankSheet();
// Two rows can appear to require a memory until we inspect what arrives later.
function pairSheet(){
  hideDrawer();
  const d=div('pairSheet'),controls=div('pairChoices'),box=div('pairAnswer');
  box.setAttribute('aria-live','polite');
  function put(mode){
    for(const b of controls.children)press(b,b.dataset.key===mode);
    const text=Blanks.returning(mode);
    const {data,result,comparison}=Blanks.examine(text,false,['?a','?b']);
    const table=elem('table'),head=elem('tr');
    for(const x of ['Earlier pair','Memory','Later pair','Reply'])head.append(h('th','',x));
    table.append(head);
    for(const row of data.rows){
      const cells=row.cells,tr=elem('tr');
      tr.append(h('td','past',row.name.split(' ')[1]),h('td','',cells.f1.gap),
        h('td','',cells.f2.value),h('td',cells.f3.value==='pulse'?'fires':'',cells.f3.value));
      table.append(tr);
    }
    const possible=comparison.status==='compatible',joined=comparison.joined;
    const card=div('pairVerdict');
    card.append(cap('If we keep exactly the same memory'),
      h('h3','',possible?'Yes, these rows still work.':'No, the replies would have to agree.'),
      p(possible?'Let both memories be 0. Give a pulse for later AB and stay quiet for later AD. The later pair alone now separates these rows.':
        'Look at the two rows with later AB. With the same memory both inputs would match. One rule cannot give silence and a pulse from those same inputs. More possible labels would make no difference.','tight'),
      p('Allow either memory · '+result.possible+' of '+result.count+' assignments work. Require one shared value · '+joined.possible+' of '+joined.count+' work.','mini'));
    const note=fold('What was given to this reader?',card);
    note.append(p('We supply the pair arriving later and whatever survives of the earlier pair. The first column labels our cases. The reader cannot consult it. For the count, each earlier pair can leave 0 or 1. Repeated names must keep the same value. We ask if a fixed rule can give the requested replies.','mini'),
      p('The original field compares loads on connections to particular members. It need never use our two labels. These replies follow from the four-member preparation in “Which members returned?” The disjoint-pair rule fails for larger groups in general.','mini'));
    box.replaceChildren(table,card,
      button('Inspect the calculation as rows',()=>{blankDraft=text;blankSheet(['?a','?b'])},'link'),
      button('Save these rows',()=>download('returning-'+mode+'.txt',text+'\n','text/plain;charset=utf-8'),'link'));
  }
  for(const [key,title]of [['same','Same later pair'],['changed','Change one input'],['all','All three rows']]){
    const b=button(title,()=>put(key));b.dataset.key=key;controls.append(b);
  }
  d.append(p('C has four neighbours, A, B, D and E. Under the earlier preparation, C pulses just when the two pairs have no member in common. Can we reproduce those replies if the earlier pair leaves exactly the same memory?','tight'),
    controls,box,p('Change only the later pair in the first case. The two replies stay the same. What the replies require of memory changes.','mini tight'));
  put('same');
  modal('Do these replies require a memory?',d);
}
$('pairs').onclick=pairSheet;
