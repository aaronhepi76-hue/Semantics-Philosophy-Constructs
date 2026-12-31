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
  const steps=T.audit(c,T.blank(c));
  assert.ok(steps.every(s=>s.state==='fits'&&s.tests.length),c.id);
  for(const key of steps.flatMap(x=>x.tests.map(t=>t.left.key))){
    const hidden=key.startsWith('@')?{withhold:[key.slice(1)]}:{hide:[key]};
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
