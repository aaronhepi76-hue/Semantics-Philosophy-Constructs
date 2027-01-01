/* Vary only the in-memory catalogue. Verify the answer, scope and review. */
'use strict';
const T=require('./reason'),P=require('./plan'),C=require('./carry'),R=require('./review');
const assert=require('node:assert/strict');
const ed=require('./edition.json');
const find=id=>structuredClone(ed.cases.find(c=>c.id===id));
const inspect=c=>R.scan({...ed,cases:ed.cases.map(k=>k.id===c.id?c:k)}).findings;
for(const record of [[],[null,null,null,null],null,['1/5','1/5','3/10','1/2'],['1','2','3','4']]){
  const c=find('waits'),cell=c.rows[0].cells.retained;
  cell.v=cell.raw=record;
  const q={...T.blank(c),view:['retained']};
  q.carry.before=q.view;q.carry.after=[];q.carry.uses=[q.target];
  const s=T.summary(c,q);
  assert.equal(s.verdict,'open');
  assert.deepEqual(s.originalChecks.map(x=>x.status),['open','fits','open']);
  assert.deepEqual(s.roundFive.map(x=>x.state),['agrees','agrees']);
  assert.equal(P.solve(T,c,q).state,'open');
  assert.equal(C.solve(T,c,q).state,'open');
  const flags=inspect(c);
  assert.deepEqual(flags.map(f=>f.id),['waits-1','waits-3']);
  assert.deepEqual(flags[0].affected.map(x=>x.id),['waits']);
}
{
  const c=find('waits'),row=c.rows[1].cells;
  const separate={...T.blank(c),view:['normal'],target:'edit',hide:['0.effect','1.effect']};
  const s=T.summary(c,separate);
  assert.equal(s.verdict,'conflict');
  assert.match(s.scope,/omit the reported change/);
  assert.ok(s.roundFive.every(r=>r.state==='withheld'));
  row.blocked.raw=row.blocked.v=row.intact.v;
  const r=T.summary(c,T.blank(c));
  assert.equal(r.roundFive[1].state,'disagrees');
  assert.deepEqual(r.originalChecks.map(x=>x.status),['fits','reported-only','reported-only']);
  const flags=inspect(c);
  assert.deepEqual(flags.map(f=>f.id),['waits-effect']);
  assert.deepEqual(flags[0].affected.map(x=>x.id).sort(),['waits','waits-2','waits-3']);
  assert.equal(T.summary(c,separate).verdict,'conflict');
  row.effect.ptr=row.intact.ptr;
  assert.equal(T.roundFive(c,T.blank(c))[1].state,'unavailable');
  row.blocked.raw=row.blocked.v='x1010';
  assert.ok(T.roundFive(c,T.blank(c))[1].invalid.includes('blocked'));
}
{
  const c=find('switches'),row=c.rows[3].cells;
  row.both.v=0;
  const s=T.summary(c,T.blank(c));
  assert.equal(s.verdict,'fits');
  assert.doesNotMatch(s.fields.both,/Right for two highs/);
  assert.match(s.scope,/differ from the original/);
  assert.deepEqual(inspect(c).map(f=>f.id),['switches']);
  // Another contradiction does not guarantee that the original requirements survived.
  c.rows[0].cells.both.v=1;
  assert.equal(T.summary(c,T.blank(c)).verdict,'conflict');
  assert.deepEqual(inspect(c).map(f=>f.id),['switches']);
  row.both.v=null;
  assert.equal(T.summary(c,T.blank(c)).verdict,'open');
  assert.equal(inspect(c)[0].kind,'unavailable');
  assert.equal(T.summary(c,{...T.blank(c),target:'differ'}).verdict,'fits');
}
console.log('Verified missing orders, two uses, named findings, qualified exports and changed requirements.');
{
  const c=find('waits'),[a,b]=c.rows.map(row=>row.cells.retained);
  for(const key of ['raw','v'])[a[key],b[key]]=[b[key],a[key]];
  const s=T.summary(c,T.blank(c));
  assert.deepEqual(s.roundFive.map(x=>x.state),['agrees','agrees']);
  assert.deepEqual(s.originalChecks.map(x=>x.status),['fits','fits','conflict']);
  assert.deepEqual(inspect(c).map(x=>x.id),['waits-3']);
  const q={...T.blank(c),hide:['0.retained','1.retained']};
  assert.deepEqual(T.summary(c,q).originalChecks.map(x=>x.status),['open','fits','open']);
}
