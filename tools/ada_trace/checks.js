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
