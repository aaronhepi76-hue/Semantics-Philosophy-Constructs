/* Software regression checks on the reader. No Ada or simulation is run. */
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const T=require('./reason.js'),edition=JSON.parse(fs.readFileSync(path.join(__dirname,'edition.json')));
const find=id=>edition.cases.find(c=>c.id===id);
const edit=(id,opt={})=>({...T.blank(find(id)),...opt});
const verdict=(id,opt={})=>T.infer(find(id),edit(id,opt)).state;
const keysets=(id,opt={})=>T.minimal(find(id),edit(id,opt));
const access=(id,opt={})=>T.access(find(id),edit(id,opt));
for(const c of edition.cases){
  for(const [t,m] of Object.entries(c.permissions)){
    assert.deepEqual([...m.permitted,...m.outside,...m.later,t].sort(),Object.keys(c.columns).sort());
  }
  for(const row of c.rows)for(const item of Object.values(row.cells)){
    assert.ok(edition.sources[item.src]?.length===64);
  }
  if(c.modes)continue;
  // Each reported minimum suffices, but removing any member breaks the fit.
  const q=T.blank(c);
  for(const set of T.minimal(c,q)){
    assert.ok(['constant','fits'].includes(T.infer(c,{...q,view:set}).state));
    for(const bit of set)assert.ok(!['constant','fits'].includes(
      T.infer(c,{...q,view:set.filter(k=>k!==bit)}).state));
  }
}
assert.equal(verdict('rail'),'conflict');
assert.equal(verdict('rail',{target:'out'}),'fits');
assert.equal(verdict('rail',{view:['back'],target:'out'}),'fits');
assert.equal(access('rail',{view:['back'],target:'out'}).kind,'later');
assert.equal(access('rail',{target:'out'}).kind,'listed');
assert.equal(verdict('partners'),'conflict');
assert.equal(verdict('partners',{hide:['0.apart']}),'open');
assert.equal(verdict('partners',{view:[],hide:['0.apart']}),'conflict');
assert.equal(verdict('partners',{skip:[1]}),'empty');
assert.equal(verdict('partners',{view:['back']}),'fits');
assert.deepEqual(keysets('partners'),[['back'],['here']]);
assert.equal(verdict('sender'),'conflict');
assert.equal(verdict('sender',{target:'picked',view:['duration']}),'fits');
assert.equal(verdict('rail',{hide:['0.given']}),'open');
assert.equal(verdict('rail',{hide:['5.given']}),'conflict');
assert.equal(verdict('movement'),'conflict');
assert.equal(verdict('write'),'conflict');
assert.equal(verdict('camera',{view:['spacing']}),'conflict');
const camera=find('camera');
assert.equal(verdict('camera',{view:['spacing'],skip:camera.rows.map((_,i)=>i).filter(i=>!camera.sample.includes(i))}),'fits');
assert.equal(verdict('sample'),'conflict');
assert.equal(verdict('waits'),'conflict');
assert.equal(verdict('arrival'),'conflict');
assert.throws(()=>verdict('movement',{view:['ww']}));
assert.throws(()=>verdict('movement',{view:['fake']}));
assert.throws(()=>verdict('movement',{skip:[9]}));
assert.throws(()=>verdict('movement',{hide:['-1.extra']}));
console.log('Checked source links, recorded comparisons, minimal sets, late access, hidden readings and scope.');
const sw=(opt={})=>T.examine(find('switches'),edit('switches',opt));
assert.deepEqual(sw().certificate,[0,1,2,3]);
assert.equal(sw({target:'differ'}).state,'fits');
for(let i=0;i<4;i++){
  assert.equal(sw({skip:[i]}).state,'fits');
  assert.equal(sw({hide:[i+'.both']}).state,'open');
}
assert.equal(sw({mode:'shared'}).state,'fits');
assert.equal(sw({mode:'pooled'}).state,'fits');
assert.throws(()=>sw({mode:'toString'}));
assert.throws(()=>sw({target:'word'}));
console.log('Checked private switches, permission to share, the joint reader and the four-row contradiction.');

for(const c of edition.cases){
  const steps=T.audit(c,{...T.blank(c),skip:[]});
  assert.ok(steps.every(s=>s.state==='fits'&&s.tests.length),c.id);
  for(const key of steps.flatMap(x=>x.tests.map(t=>t.left.key))){
    const hidden=key.startsWith('@')?{withhold:[key.slice(1)],skip:[]}:{hide:[key],skip:[]};
    assert.ok(T.audit(c,edit(c.id,hidden)).some(s=>s.state==='open'),key);
  }
}
assert.equal(T.audit(find('arrival'),edit('arrival',{withhold:['shuffledok']}))[3].state,'open');
assert.equal(T.audit(find('partners'),edit('partners',{hide:['0.back']}))[0].state,'fits');
assert.equal(T.audit(find('partners'),edit('partners',{hide:['0.back']}))[1].state,'open');
console.log('Every cited comparison matches its stated values. Removing a required cell reopens its exact step.');
for(const c of edition.cases){
  const q=T.blank(c),comment='Check this against a changed claim <em>first</em>';
  const saved=T.save(c,q,edition.logic,comment);
  const restored=T.open(c,JSON.parse(JSON.stringify(saved)),edition.logic);
  assert.deepEqual(restored,{q,note:comment});
  assert.equal(T.summary(c,q).verdict,T.examine(c,q).state);
  assert.throws(()=>T.open(c,{...saved,verdict:'fits'},edition.logic));
  assert.throws(()=>T.open(c,saved,edition.logic+'1'));
  assert.throws(()=>T.open(c,{...saved,source:'unseen'},edition.logic));
  assert.throws(()=>T.open(c,{...saved,question:{...q,skip:[0,0]}},edition.logic));
  assert.throws(()=>T.open(c,{...saved,question:{...q,view:[q.target]}},edition.logic));
  assert.throws(()=>T.open(c,{...saved,question:{...q,hide:[42]}},edition.logic));
  assert.throws(()=>T.open(c,{...saved,question:{...q,withhold:['constructor']}},edition.logic));
}
console.log('Saved questions recheck. Refused changes to versions, selections and imported verdicts.');

const Gap=require('./gaps.js');
const gaps=(id,param)=>Gap.options(find(id),edit(id,param));
const railMissing={hide:['0.register','1.register']};
let [broad,narrow,fixed]=gaps('rail',railMissing);
assert.deepEqual([broad.count,broad.possible,broad.state],[64,30,'mixed']);
assert.deepEqual([narrow.count,narrow.possible,narrow.state,narrow.unavoidables],[9,0,'none',[]]);
assert.deepEqual([fixed.count,fixed.possible,fixed.unavoidables],[1,0,[[0,1]]]);
assert.equal(Object.values(narrow.failures).reduce((x,y)=>x+y,0),9);
for(const o of [broad,narrow,fixed]){
  assert.equal(Object.values(o.failures).reduce((x,y)=>x+y,0)+o.possible,o.count);
}
const loose=gaps('rail',{hide:[...railMissing.hide,'1.given'],target:'out'});
assert.equal(loose[2].state,'unknown');
assert.equal(gaps('partners',{view:['here'],hide:['0.act']})[0].state,'varies');
assert.equal(gaps('partners',{view:['here'],hide:['0.here']})[0].state,'mixed');
assert.equal(gaps('partners',{view:['here','old'],hide:['0.old']})[0].state,'fixed');
assert.equal(gaps('partners',{view:['here'],hide:['0.apart']}).length,0);
assert.equal(gaps('camera',{hide:camera.rows.map((_,i)=>i+'.weight')})[0].state,'limit');
assert.equal(gaps('arrival',{hide:['0.last']})[0].state,'unknown');
// Changing the underlying masked entries does not alter any claimed fillings.
const copy=JSON.parse(JSON.stringify(find('rail')));
copy.rows[0].cells.register.v=5;copy.rows[1].cells.register.v=4;
assert.deepEqual(Gap.options(copy,edit('rail',railMissing)),[broad,narrow,fixed]);
console.log('Checked all three rail grants, fixed versus separately possible tables, gaps, scope and masking.');

assert.deepEqual(gaps('rail',{...railMissing,target:'out'}).map(o=>o.possible),[36,1,1]);
const dup={view:['spacing'],hide:['4.spacing','6.spacing'],skip:camera.rows.map((_,i)=>i).filter(i=>![4,6].includes(i))};
const [tied,apart]=gaps('camera',dup);
assert.deepEqual([tied.state,tied.possible,tied.count,tied.unavoidables],['none',0,2,[[4,6]]]);
assert.deepEqual([apart.state,apart.possible,apart.count],['mixed',2,4]);
assert.equal(gaps('camera',{...dup,hide:['4.spacing']})[0].count,1);
assert.equal(gaps('camera',{...dup,hide:['4.possible']})[0].state,'none');
assert.deepEqual(gaps('movement',{view:['pairs'],hide:['0.ww']}).map(x=>x.state),['fixed','varies']);
assert.equal(access('arrival',{view:['drive'],target:'firing',skip:[0,3]}).kind,'elsewhere');
assert.equal(verdict('packet'),'conflict');
assert.equal(verdict('packet',{view:['received'],target:'back'}),'conflict');
assert.equal(verdict('packet',{view:['received'],target:'back',skip:[3,4]}),'fits');
assert.equal(verdict('write',{view:['load']}),'conflict');
assert.equal(verdict('write',{view:['load'],skip:[8,9]}),'fits');
const truth=(name,question,idx)=>T.audit(find(name),edit(name,question))[idx].state;
assert.equal(truth('return',{hide:['2.back']},1),'open');
assert.equal(truth('return',{hide:['6.back']},3),'open');
assert.equal(truth('write',{skip:[2,3]},3),'open');
assert.equal(truth('rail',{skip:[3]},3),'open');
assert.deepEqual(['split','shared','pooled'].map(mode=>sw({mode}).assignments??0),[0,4,1]);
assert.deepEqual(['split','shared','pooled'].map(mode=>sw({mode,target:'differ'}).assignments),[2,4,1]);
console.log('Verified shared readings, retained preparation, delivery, intervening changes and the number of switch assignments.');

const C=require('./challenge.js');
const expanded=(id,fields)=>C.widen(T,find(id),edit(id,fields));
const selection=camera.rows.map((_,i)=>i).filter(i=>!camera.sample.includes(i));
const photo=expanded('camera',{skip:selection,view:['spacing']});
assert.deepEqual(photo.witness,{ids:[6,11],added:[6]});
const unequal=expanded('switches',{target:'differ',skip:[0,3]});
assert.equal(unequal.state,'fits');
assert.equal(unequal.sameSettings.state,'conflict');
assert.equal(expanded('switches',{skip:[0,3],hide:['3.both']}).state,'open');
for(let mask=1;mask<15;mask++){
  const skip=Array.from({length:4},(_,i)=>i).filter(i=>mask&(1<<i));
  assert.deepEqual(expanded('switches',{skip}).witness.added,skip);
}
for(const c of edition.cases){
  if(c.modes||c.rows.length<3)continue;
  for(const [i,row] of c.rows.entries()){
    const q=edit(c.id,{skip:[i]});
    const w=C.widen(T,c,q);
    if(w.state==='conflict')assert.deepEqual(w.witness.added,[i]);
  }
}
console.log('A failed extension of one setting and impossibility of all settings give distinct answers.');

const P=require('./plan.js');
const available=(id,opt={})=>P.solve(T,find(id),edit(id,opt));
assert.equal(available('access').state,'adaptive');
assert.equal(available('access',{reads:1}).state,'blocked');
assert.equal(available('access',{early:['sent']}).state,'blocked');
assert.equal(available('access',{reads:3,early:['sent']}).state,'fixed');
assert.equal(available('access',{reads:3,early:['sent','first']}).state,'blocked');
assert.equal(available('access',{hide:['1.first']}).state,'open');
assert.throws(()=>available('access',{early:['absent']}));
assert.throws(()=>available('access',{reads:4}));
// Verify every leaf of an exhibited plan on the actual records. In a
// refutation, every next field has its own possible defeating response.
function walk(c,q,node,ids,fields,reads){
  const value=(i,k)=>c.rows[i].cells[k].v;
  const keep=(k,r)=>ids.filter(i=>JSON.stringify(value(i,k))===JSON.stringify(r));
  assert.ok(ids.length);
  if(node.state==='settled'){
    assert.deepEqual(node.rows,ids);
    ids.forEach(i=>assert.deepEqual(value(i,q.target),node.result));
    return;
  }
  if(node.pair){
    assert.ok(!fields.length||reads===0);
    node.pair.forEach(i=>assert.ok(ids.includes(i)));
    const [i,j]=node.pair;
    assert.notDeepEqual(value(i,q.target),value(j,q.target));
    return;
  }
  assert.ok(reads&&fields.length);
  const drop=k=>fields.filter(x=>x!==k&&!q.early.includes(x));
  if(node.reasons){
    assert.deepEqual(node.reasons.map(t=>t.field).sort(),[...fields].sort());
    node.reasons.forEach(t=>{
      assert.equal(t.step.state,'blocked');
      walk(c,q,t.step,keep(t.field,t.value),drop(t.field),reads-1);
    });
  }else{
    assert.ok(fields.includes(node.field));
    const used=[];
    for(const a of node.answers){
      assert.notEqual(a.step.state,'blocked');
      const members=keep(node.field,a.value);used.push(...members);
      walk(c,q,a.step,members,drop(node.field),reads-1);
    }
    assert.deepEqual(used.sort(),[...ids].sort());
  }
}
for(const c of edition.cases.filter(c=>!c.modes)){
  for(const reads of [1,2,3]){
    const q={...T.blank(c),reads};
    for(const early of [[],q.view,...q.view.map(v=>[v])]){
      const r={...q,early},a=P.solve(T,c,r);
      if(a.plan)walk(c,r,a.plan,c.rows.map((_,i)=>i).filter(i=>!r.skip.includes(i)),q.view,reads);
    }
  }
}
console.log('Checked plans and blocking answers with and without expiring records.');
for(const extra of [6,7,8]){
  const test=edit('access',{skip:[6,7,8].filter(x=>x!==extra)});
  assert.equal(P.solve(T,find('access'),test).state,'conflict');
}
assert.equal(expanded('access',{}).witness.added.length,1);

const B=require('./bounds.js');
for(const [n,t,b,m] of [[1,0,1,1],[3,1,1,2],[3,1,2,2],[3,1,3,1],[7,3,4,2],[5,3,5,3],[10,9,10,10],[1000,1,1,2],[1000000,990000,22,980002]]){
  const a=B.earlier(n,t,b);
  assert.equal(a.m,m);
  assert.equal(a.bits,Math.ceil(Math.log2(m)));
  assert.ok(a.used<=n&&a.blocks.every(g=>g.width<=b&&g.width%2));
  assert.equal(a.blocks.reduce((s,g)=>s+g.count*g.width,0),a.used);
  assert.equal(a.blocks.reduce((s,g)=>s+g.count*(g.width+1)/2,0),t+1);
}
assert.equal(B.first(3).messages,'4');
assert.equal(B.first(4).messages,'12');
assert.equal(B.first(7).messages,'121');
assert.throws(()=>B.earlier(1,1,1));
assert.throws(()=>B.earlier(1,0,0));
console.log('Checked the two arithmetic displays against the proofs and endpoint cases.');

const Tables=require('./tables.js');
const custom=Tables.parse('\uFEFFLabel|Value|Outcome\r\nL | 01|<b>first</b>\r\nR|1|Other\n');
assert.equal(T.examine(custom,T.blank(custom)).state,'fits');
assert.equal(T.infer(custom,{...T.blank(custom),view:[]}).state,'conflict');
assert.equal(custom.rows[0].cells.f2.v,'<b>first</b>');
const file=T.save(custom,T.blank(custom),edition.logic,'Withhold?');
assert.deepEqual(T.open(Tables.parse(file.source),file,edition.logic).q,T.blank(custom));
assert.equal(Tables.parse(Tables.sample.three).rows.length,12);
for(const bad of [null,'','h|i|j\na|a|a\nb|b','h|i|i\na|1|x\nb|1|x','h|i|r\na|1|x\na|1|y',
    'h|i|r\na||x\nb|1|x','h|i|r\na|1|x\nb|1|\u202Ex','h|i|r\na|1|x\nb|1|'+('x'.repeat(121))])
  assert.throws(()=>Tables.parse(bad));
console.log('Checked literal table entry, limits, row labels, exact text and round trips.');
