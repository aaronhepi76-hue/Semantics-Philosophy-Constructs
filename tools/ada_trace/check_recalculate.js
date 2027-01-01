/* Replay the saved questions only. Requiring the CLI skips the project journal. */
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const T=require('./reason.js'),R=require('./recalculate.js'),Tables=require('./tables.js'),cli=require('./cli.js');
const load=file=>JSON.parse(fs.readFileSync(file,'utf8'));
const ed=load(path.join(__dirname,'edition.json')),dir=path.join(__dirname,'../../reports/breaking-trace/questions');
const baseline=load(path.join(dir,'../checks/frozen.json'));
assert.equal(R.previous,baseline.logic);
for(const [id,source] of Object.entries(baseline.cases))
  assert.equal(ed.cases.find(c=>c.id===id)?.fingerprint,source,id);
const files=fs.readdirSync(dir).filter(s=>s.endsWith('.json'));
assert.equal(files.length,24);
assert.notEqual(ed.logic,R.previous,'Rebuild the revised reader before testing recalculation.');
const env={FIRST_ONLY:'unknown',BEFORE:'unknown',READ_LIMIT:'9',FULL_GRID:'wrong'};
for(const name of files){
  const file=path.join(dir,name),p=load(file);
  const c=p.case==='custom'?Tables.parse(p.source):ed.cases.find(x=>x.id===p.case);
  assert.equal(p.logic,R.previous);
  assert.throws(()=>T.open(c,p,ed.logic));
  assert.throws(()=>cli(['--open',file],{}),/rules changed/);
  const {q,note,recalculation}=R.question(T,c,p,ed.logic);
  assert.equal(recalculation.from,p.logic);
  assert.equal(recalculation.to,ed.logic);
  const current=T.save(c,q,ed.logic,note);
  assert.deepEqual(current,{...load(file),logic:ed.logic});
  assert.deepEqual(T.open(c,current,ed.logic),{q,note});
  assert.throws(()=>R.question(T,c,current,ed.logic));
  const result=cli(['--recalculate',file],env);
  assert.deepEqual(result.question,p.question);
  assert.deepEqual(result.recalculation,recalculation);
  assert.equal(result.version.logic,ed.logic);
  assert.deepEqual(result.missingEntries,T.summary(c,q).missingEntries);
  const published={...p,logic:R.published};
  assert.throws(()=>T.open(c,published,ed.logic));
  const moved=R.question(T,c,published,ed.logic);
  assert.equal(moved.recalculation.revision,'0bab416');
  assert.equal(moved.recalculation.from,R.published);
  assert.deepEqual(moved.q,p.question);
  assert.equal(moved.note,p.note);
  assert.throws(()=>R.question(T,c,{...published,source:'another source'},ed.logic));
}
const file=path.join(dir,'arrival-2.json'),p=load(file),c=ed.cases.find(x=>x.id===p.case);
for(const flag of ['--keep','--plan','--trace']){
  const result=cli([flag,'--recalculate',file],env);
  assert.equal(result.recalculation.from,R.previous);
  assert.equal(result.recalculation.to,ed.logic);
  assert.deepEqual(result.question,flag==='--keep'?p.question.carry:p.question);
}
const bad=patch=>assert.throws(()=>R.question(T,c,{...p,...patch},ed.logic));
for(const patch of [{logic:'0'.repeat(64)},{source:'0'.repeat(64)},{case:'camera'},
                    {format:'unknown'},{verdict:'fits'},{note:null},{note:'x'.repeat(8001)}])bad(patch);
for(const patch of [{hide:['0.unknown']},{skip:[1,1]},{withhold:['unknown']},{verdict:'fits'},
                    {carry:{...p.question.carry,answer:42}}])bad({question:{...p.question,...patch}});
assert.throws(()=>R.question(T,{...c,fingerprint:'changed'},p,ed.logic));
assert.throws(()=>R.question(T,c,p,R.previous));
const custom=load(path.join(dir,'cut-2.json'));
const padded={...custom,source:custom.source+'\n'};
assert.throws(()=>R.question(T,Tables.parse(padded.source),padded,ed.logic));
console.log('Recalculated all 24 archived questions. Checked their equivalent 0bab416 packets, masks, notes, versions and refusals.');
