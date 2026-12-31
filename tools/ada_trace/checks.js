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
assert.equal(available('access',{hide:['1.first']}).state,'adaptive');
assert.equal(available('access',{hide:['1.kind']}).state,'open');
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

// Verify the earlier-message certificates against the fixed rows. This
// check uses the independent tree checker above, not a model or simulation.
const Carry=require('./carry.js');
function message(c,update={},rest={}){
  const q=T.blank(c);Object.assign(q,rest);Object.assign(q.carry,update);
  const a=Carry.solve(T,c,q),data=Carry.dataset(c,q),H=q.carry;
  if(!a.types)return a;
  const rows=group=>group.flatMap(i=>a.types[i].rows);
  const same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const read=(i,k)=>data.rows[i].cells[k].v;
  const check=(t,goal,group)=>walk(data,{target:goal,early:[]},t,rows(group),H.after,H.budget);
  if(a.state==='impossible'){check(a.failed,a.use,[a.type]);return a}
  if(a.state!=='fits')return a;
  const actual=a.messages.flatMap(m=>m.group).sort((x,y)=>x-y);
  assert.deepEqual(actual,a.types.map((_,i)=>i));
  const seen=new Set();
  for(const t of a.types){
    const name=JSON.stringify(t.values);
    assert.ok(!seen.has(name));seen.add(name);
    for(const i of t.rows)assert.deepEqual(t.values,H.before.map(k=>read(i,k)));
  }
  assert.deepEqual(rows(actual).sort((x,y)=>x-y),data.rows.map((_,i)=>i).filter(i=>!q.skip.includes(i)));
  for(const m of a.messages){
    assert.deepEqual(m.readers.map(r=>r.use),H.uses);
    for(const r of m.readers)check(r.plan,r.use,m.group);
  }
  if(a.old?.redesign){
    require('./transition-checks.js')(a,data,H);
    const z=a.old.redesign;
    function checkAssigned(parts,readers){
      assert.equal(parts.length,readers.length);
      assert.deepEqual(parts.flat().sort((x,y)=>x-y),actual);
      for(const [j,plans] of readers.entries()){
        assert.deepEqual(plans.map(r=>r.use),H.uses);
        for(const r of plans)check(r.plan,r.use,parts[j]);
      }
    }
    if(z.fromOld)checkAssigned(z.fromOld,z.oldReaders);
    for(const [i,v] of z.examples.entries()){
      checkAssigned(v.parts,z.readers[i]);
      const size=a.old.parts.map(g=>v.parts.filter(y=>y.some(k=>g.old.includes(k))).length);
      assert.equal(v.labels,Math.max(...size));
      assert.deepEqual(v.split,size.flatMap((x,j)=>x>1?[j]:[]));
    }
    assert.equal(z.number,z.costs.reduce((a,v)=>a+v[2],0));
  }
  if(a.method==='common'){
    for(const part of [a.joint,...a.separate]){
      const seen=new Set();
      for(const d of part.differences){
        const [i,j]=d.pair;
        assert.ok(!H.budget||H.after.every(k=>same(read(i,k),read(j,k))));
        assert.ok(!same(read(i,d.use),read(j,d.use)));
        if(part.use)assert.equal(d.use,part.use);
        const p=d.types.map((k,l)=>{
          assert.ok(a.types[k].rows.includes(d.pair[l]));
          return part.parts.findIndex(g=>g[0]===k);
        });
        assert.ok(p[0]>p[1]&&p[1]>=0);seen.add(JSON.stringify(p));
      }
      assert.equal(seen.size,part.count*(part.count-1)/2);
    }
  }else{
    for(const b of a.bad)check(b.failure,b.use,b.group);
    // Enumerate partitions directly on the small examples. This bound
    // uses only verified obstructions and no dynamic programming counts.
    if(a.types.length<=7){
      function possible(limit,i=0,groups=[]){
        if(i===a.types.length)return true;
        for(let j=0;j<=groups.length&&j<limit;j++){
          const g=[...(groups[j]||[]),i];
          if(a.bad.some(b=>b.group.every(k=>g.includes(k))))continue;
          const next=groups.slice();next[j]=g;
          if(possible(limit,i+1,next))return true;
        }
        return false;
      }
      assert.ok(!possible(a.joint.count-1));
      assert.ok(possible(a.joint.count));
    }
  }
  return a;
}
const uses=find('uses'),choices=Tables.parse(Tables.sample.three,'three');
for(const full of [false,true]){
  assert.equal(message(uses,{full,budget:0}).state,'impossible');
  for(const budget of [1,2,3]){
    const a=message(uses,{full,budget});
    assert.equal(a.joint.count,full?23:4);
    assert.deepEqual(a.separate.map(s=>s.count),full?[15,15]:[2,2]);
    assert.equal(a.contexts,full?15:4);
  }
}
assert.equal(message(uses,{full:true},{skip:[4]}).state,'masked');
assert.equal(message(uses,{},{hide:['0.kept']}).state,'open');
assert.throws(()=>message(uses,{uses:[]}));
assert.throws(()=>message(uses,{before:['kept','usedE']}));
assert.throws(()=>message(uses,{full:true,after:[]}));
assert.throws(()=>message(choices,{full:true}));
for(const budget of [1,2,3]){
  const a=message(choices,{budget});
  assert.equal(a.joint.count,budget===3?1:2);
  assert.deepEqual(a.bad.map(b=>b.group),budget===3?[]:[[0,1,2]]);
}
const numeric=uses.whole.flatMap(g=>g[5]).sort((a,b)=>a-b);
assert.deepEqual(numeric,Array.from({length:5832},(_,i)=>i+2));
for(const object of edition.cases)if(!object.modes)message(object);
console.log('Verified early messages, later procedures, smaller-code obstructions and coverage of all 5,832 source lines.');

const otherRule=Tables.parse(Tables.sample.revision,'revision');
const banks=Tables.parse(Tables.sample.pair,'pair');
const options=r=>r.refinement.map(x=>[x.oldCount,x.best.count,x.worst.count]);
const bothSizes=message(otherRule);
assert.deepEqual(options(bothSizes),[[2,2,3],[2,2,3]]);
assert.equal(bothSizes.joint.count,2);
assert.equal(banks.rows.length,144);
for(const budget of [1,2,3]){
  const result=message(banks,{budget});
  const values=budget===3?[1,1,1]:[2,4,4];
  assert.deepEqual(options(result),[values,values]);
  assert.equal(result.joint.count,budget===3?1:3);
  assert.ok(result.bad.every(o=>o.group.length===3));
}
assert.deepEqual(options(message(uses,{full:true})),[[15,23,23],[15,23,23]]);
console.log('Checked recoverability of the old instruction on the two proofs and the full set of retained ages.');
for(const row of ['a|X\tY|Z','a|X|Y\tZ']){
  assert.throws(()=>Tables.parse('r|x|z\n'+row+'\nb|X|Z'),/separator/);
}
for(const template of ['','later']){
  const old=Tables.parse(Tables.sample.later,template);
  const renamed=Tables.parse(Tables.sample.later.replace('\nA|','\nZ|'),template);
  assert.deepEqual(T.blank(old),T.blank(renamed));
  assert.deepEqual(message(old),message(renamed));
}

function named(labels){
  const example=Tables.sample.revision.split('\n');
  const c=Tables.parse(example.map((r,i)=>r+'|'+(i===0?'Instruction':labels[i-1])).join('\n'));
  return message(c,{before:['f1'],after:['f2'],uses:['f3','f4'],legacy:'f5'});
}
const oldAC=named('0100'),oldBC=named('0101'),wrong=named('0111');
assert.equal(oldAC.old.count,3);assert.equal(oldBC.old.count,2);
assert.deepEqual(oldAC.old.lost,['f4']);assert.deepEqual(oldBC.old.lost,[]);
assert.equal(wrong.old.state,'invalid');
assert.equal(oldAC.joint.count,2);
assert.throws(()=>message(otherRule,{legacy:'f1'}));
assert.equal(message(uses,{legacy:'usedL',uses:['usedE']}).old.state,'invalid');
assert.equal(message(uses,{before:['kept','ageE'],after:['ageL'],uses:['usedL'],legacy:'usedE'}).old.count,4);
console.log('Verified old labels, including a label that cannot be made from the earlier data.');

// Preserving the answer, the count and the procedure are distinct demands.
const firstFour=edit('uses',{reads:1,skip:Array.from({length:12},(_,i)=>i+4)});
assert.equal(C.widen(T,uses,firstFour).state,'fits');
const restored=P.extend(T,uses,firstFour);
assert.equal(restored.state,'blocked');
assert.equal(restored.original,'fixed');
assert.deepEqual(restored.held,{state:'conflict',pair:[1,9],cause:'settled'});
const twoAllowed=P.extend(T,uses,{...firstFour,reads:2});
assert.equal(twoAllowed.state,'fixed');
assert.deepEqual(twoAllowed.held,restored.held);
assert.equal(P.extend(T,uses,{...firstFour,hide:['9.ageE']}).held.state,'conflict');
assert.equal(P.extend(T,uses,{...firstFour,hide:['9.ageL']}).state,'blocked');
assert.equal(P.extend(T,uses,{...firstFour,reads:2,hide:['9.ageL']}).state,'fixed');
assert.equal(P.extend(T,uses,{...firstFour,reads:2,hide:['9.ageE']}).state,'open');
assert.equal(Carry.extend(T,uses,firstFour).count,4);
const keepOne=Carry.extend(T,uses,{...firstFour,skip:[1,2,3,...firstFour.skip]});
assert.deepEqual([keepOne.previousCount,keepOne.count],[1,4]);
assert.equal(available('access',{early:['sent'],view:['first','again']}).state,'conflict');
assert.equal(available('access',{early:['sent']}).state,'blocked');
assert.equal(truth('write',{skip:[0,1,2,3,4,5,8,9]},4),'open');
assert.equal(truth('waits',{hide:['0.effect','1.effect','0.blocked','1.blocked']},2),'open');
const secondRelease=edit('packet',{skip:[4],view:['out'],target:'back'});
assert.equal(T.infer(find('packet'),secondRelease).state,'fits');
assert.equal(T.access(find('packet'),secondRelease).kind,'listed');
const spacedCosts=Tables.parse(['r|early|late|old|new','A1|A|ab|0|0','B1|B|ab|1|1',
 'C1|C|cd|0|0','D1|D|cd|1|1','A2|A|ad|0|0','D2|D|ad|0|1',
 'B2|B|bc|0|0','C2|C|bc|0|1'].join('\n'),'revision');
assert.deepEqual(options(message(spacedCosts))[0],[2,2,4]);
console.log('Verified permissions, restoration with fixed stopping points, changed costs, route baselines and available inputs.');

// An ignored gap cannot dismiss a visible counterexample. A withheld old
// label restricts only the question about the original instruction.
const unusedReceipt=edit('packet',{view:['out','again','received'],target:'back',reads:1,skip:[4],hide:['4.received']});
const sealed=P.extend(T,find('packet'),unusedReceipt);
assert.equal(sealed.state,'fixed');
assert.deepEqual(sealed.held.pair,[0,4]);
const duration=edit('sender',{hide:['1.duration'],skip:[1]});
duration.carry={...duration.carry,before:['first'],after:['late'],uses:['source'],legacy:'duration'};
assert.deepEqual(P.extend(T,find('sender'),duration).held.pair,[0,1]);
assert.equal(Carry.solve(T,find('sender'),duration).state,'fits');
assert.equal(Carry.extend(T,find('sender'),duration).state,'impossible');
const gapOld={...duration,skip:[],hide:['2.duration']};
gapOld.carry={...duration.carry,uses:['expr']};
assert.equal(Carry.solve(T,find('sender'),gapOld).old.state,'open');
const cliResult=require('./cli.js');
for(const how of ['--plan','--trace']){
  const report=cliResult([how,'access'],{READ_LIMIT:'1',FIRST_ONLY:'sent'});
  assert.equal(report.consultation.state,'blocked');
  assert.deepEqual(report.question.early,['sent']);
  assert.equal(report.question.reads,1);
}
console.log('Verified masked challenges and matching command-line permissions.');

// Two-step records. Read the exhibited messages like an outsider who
// receives only the stated inputs. Every row must get one permitted path.
function stageProof(c,H={}){
  const setup=T.blank(c);Object.assign(setup.carry,H);
  const h=setup.carry,eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const a=message(c,H);
  assert.equal(a.stages.state,'checked');
  for(const o of a.stages.orders){
    const counts=[1,1,2,5,15,52,203,877,4140,21147];
    assert.equal(o.rows.reduce((s,x)=>s+x.tried,0),counts[o.xs.length]);
    assert.equal(o.rows.at(-1).least,a.joint.count);
    let prev=Infinity;
    for(const s of o.rows){
      if(!s.possible){assert.equal(s.least,null);assert.equal(prev,Infinity)}
      else {assert.ok(s.least<=prev);prev=s.least}
      if(s.trials){
        assert.equal(s.trials.length,s.tried);
        assert.equal(s.trials.filter(z=>!z.blocked).length,s.possible);
      }
      for(const e of s.trials||[s.example]){
        if(!e)continue;
        const groups=e.first.flat();
        assert.equal(groups.length,o.xs.length);
        assert.deepEqual(new Set(groups),new Set(o.xs.keys()));
        assert.equal(e.first.length,s.firstCount);
        const first=i=>e.first.findIndex(g=>g.some(x=>eq(o.xs[x],c.rows[i].cells[o.field].v)));
        const middle=i=>o.later.map(k=>c.rows[i].cells[k].v);
        if(e.blocked){
          const rows=e.blocked.flatMap(t=>a.types[t].rows);
          for(const i of rows){
            assert.equal(first(i),first(rows[0]));
            assert.deepEqual(middle(i),middle(rows[0]));
          }
          assert.ok(h.uses.some(k=>P.tree(c,k,rows,h.after,h.budget).state==='blocked'));
          continue;
        }
        const sites=e.second.map(()=>[]);
        for(let i=0;i<c.rows.length;i++){
          const step=e.update.filter(g=>g.first===first(i)&&eq(g.y,middle(i)));
          assert.equal(step.length,1);
          const after=step[0].second;
          assert.ok(e.second[after].some(t=>a.types[t].rows.includes(i)));
          sites[after].push(i);
        }
        for(const [j,readers]of e.readers.entries()){
          assert.ok(sites[j].length);
          if(e.forced)assert.equal(new Set(sites[j].map(first)).size,1);
          assert.deepEqual(readers.map(x=>x.use),h.uses);
          for(const p of readers){
            const ids=e.second[j].flatMap(t=>a.types[t].rows);
            assert.deepEqual(new Set(ids),new Set(sites[j]));
            walk(c,{target:p.use,early:[]},p.plan,ids,h.after,h.budget);
          }
        }
      }
    }
  }
  return a.stages.orders;
}
const price=o=>o.rows.map(x=>x.least);
const jointRecords=Tables.parse(Tables.sample.seven,'seven');
const repeatRecords=Tables.parse(Tables.sample.repeated,'repeated');
for(const cap of [1,2,3])for(const o of stageProof(banks,{budget:cap})){
  assert.deepEqual(price(o),cap<3?[null,4,3]:[1,1,1]);
  if(cap<3)assert.equal(o.rows[1].forced,3);
}
const sevenOrders=stageProof(jointRecords);
assert.deepEqual(price(sevenOrders[0]),[null,3,2]);
assert.equal(sevenOrders[0].rows[1].possible,1);
assert.deepEqual(price(sevenOrders[1]),[3,2]);
assert.deepEqual(stageProof(repeatRecords).map(price),[[4,2],[null,null,null,2]]);
const flags=Tables.parse(Tables.sample.later,'later');
assert.deepEqual(stageProof(flags).map(price),[[null,4],[null,4]]);
const Stages=require('./stages.js');
assert.deepEqual(Stages.returning(9,3),{largest:3,second:'8'});
assert.deepEqual(Stages.returning(9,1),{largest:9,second:'512'});
assert.equal(Stages.returning(1000000,2).second,'2^500000');
assert.equal(Stages.returning(3,4).second,'2');
assert.throws(()=>Stages.returning(1,0));
console.log('Verified that every displayed two-stage rule uses only its actual inputs, and supplies every required use.');

const AgeCheck=require('./age-check.js');
const proof=AgeCheck.verify(uses);
assert.deepEqual(proof.choices.map(o=>[o.size,o.least,o.solutions.length]),[[3,37,1],[4,22,7],[5,16,6],[6,11,1]]);
assert.deepEqual([proof.divisions,proof.checks,proof.totals],[203,4429,87480]);
for(const mutate of [
 c=>c.ageOrders.pop(),c=>c.ageOrders.push(c.ageOrders[0]),
 c=>{
   const places=n=>c.whole.find(x=>x[5].includes(n))[5],a=places(20),b=places(27);
   [a[a.indexOf(20)],b[b.indexOf(27)]]=[27,20];
 },
 c=>{
   for(const w of c.whole)if(w[0]==='-')w[0]='0 10';
   for(const p of c.ageOrders)for(const w of p.apart)if(w[1]==='-')w[1]='0 10';
 },
 c=>c.ageEvidence.starts=c.ageEvidence.starts.replace('01.......','0.1......'),
 c=>c.ageEvidence.later=c.ageEvidence.later.replace('eq(0,1)','eq(1,1)'),
 c=>c.ageOrders[0].apart[0]=c.ageOrders[0].apart[1],
 c=>c.ageOrders[0].messages[0]='......',
 c=>c.whole[0][5].pop(),c=>c.whole[0][3]=!c.whole[0][3],
 c=>c.ageOrders[0].first[0][1]=6
]){
  const altered=JSON.parse(JSON.stringify(uses));mutate(altered);
  assert.throws(()=>AgeCheck.verify(altered));
}
assert.equal(cliResult(['--ages'],{}).pairChecks,4429);
console.log('Separately checked all 203 first divisions, 4,429 forced differences, every working second code, all six access orders and all 5,832 line references.');

// A smaller arrangement may need to split a working group first.
const recast=Tables.parse(Tables.sample.repair,'repair');
const smallChange=message(recast).old;
assert.deepEqual(smallChange.lost,[]);
assert.equal(smallChange.count,3);
assert.deepEqual(smallChange.redesign.fromOld,[[0,1],[2],[3]]);
assert.equal(smallChange.redesign.smallest,2);
assert.equal(smallChange.redesign.number,1);
assert.deepEqual(smallChange.redesign.minimal.parts,[[0,2],[1,3]]);
assert.deepEqual(smallChange.redesign.forced,[0]);
assert.equal(smallChange.redesign.extra.labels,2);
assert.equal(oldAC.old.redesign.fromOld,null);
assert.equal(oldBC.old.redesign.fromOld.length,2);
assert.equal(message(recast,{budget:0}).state,'impossible');
const forward=message(recast,{budget:0},{skip:[3,5]}).old;
assert.deepEqual(forward.lost,['f4']);
assert.equal(forward.redesign.fromOld,null);
const fix=proof.revised.change;
assert.equal(fix.clashes.flat().filter(Boolean).length,2*253);
assert.equal(fix.tags.flat().length,92);
assert.equal(fix.moves.filter(g=>g.every(q=>q.into.length)).length,1);
assert.equal(fix.drop+1,4);
assert.deepEqual(fix.moves[3].map(a=>a.into[0]+1),[19,23]);
assert.equal(fix.count,5832);
assert.deepEqual(fix.next[18],[0,0,0,0,2,3]);
assert.deepEqual(fix.next[22],[null,null,2,2,2,3]);
console.log('Verified the change of grouping, all 253 original clashes, the two new destinations and every case after the repair.');
const wordChoice=message(Tables.parse(Tables.sample.words,'words')).old.redesign;
assert.equal(wordChoice.fromOld.length,4);
assert.equal(wordChoice.smallest,2);
assert.equal(wordChoice.number,2);
assert.equal(wordChoice.minimal.split.length,2);
assert.deepEqual(wordChoice.forced,[]);
assert.equal(wordChoice.extra.labels,2);
const alternative=message(Tables.parse(Tables.sample.changes,'changes')).old.redesign;
assert.equal(alternative.fromOld.length,4);
assert.equal(alternative.smallest,3);
assert.equal(alternative.number,3);
assert.deepEqual(alternative.costs,[[1,3,1],[2,2,1],[2,3,1]]);
assert.equal(alternative.minimal.split.length,1);
assert.equal(alternative.minimal.labels,3);
assert.equal(alternative.extra.split.length,2);
assert.equal(alternative.extra.labels,2);
assert.equal(alternative.alternatives.length,2);
console.log('Checked which groups must split, how much additional information is required, and when the two limits conflict.');
for(const skip of [[3],[2,3,5],[3,4,5]]){
  const z=message(recast,{},{skip}).old.redesign;
  assert.deepEqual(z.costs,[[0,1,1],[1,2,1]]);
}
console.log('Verified the corresponding reader for every proposed conversion, even with an intact optimum.');
const rectangle=Tables.parse(Tables.sample.rectangle,'rectangle');
const activePath=message(rectangle).old.passage;
assert.deepEqual([activePath.old,activePath.goal,activePath.capacity],[3,2,4]);
assert.equal(activePath.closed.length,1);
assert.equal(activePath.intersections.capacity,4);
for(let i=0;i<rectangle.rows.length;i++){
  const released=message(rectangle,{},{skip:[i]}).old.passage;
  assert.deepEqual([released.old,released.goal,released.capacity],[3,2,3]);
  assert.equal(released.intersections.capacity,4);
}
assert.equal(message(recast).old.passage.capacity,3);
assert.equal(message(recast,{},{skip:[3,4,5]}).old.passage.capacity,2);
console.log('Checked compatible readers before and after each change, closed sets and the two divisions alone.');
assert.deepEqual(fix.handover.map(h=>h.labels),[23,23,22,22]);
assert.ok(fix.handover.every(h=>h.lines===5832));
assert.ok(fix.ready[3].some(v=>v!==null)&&fix.next[3].every(v=>v===null));
const plusOne=Tables.parse(Tables.sample.rectangle+'\n13|X|alone|A|1','rectangle');
const locked=message(plusOne).old.passage;
assert.equal(locked.capacity,4);
assert.equal(locked.closed.length,3);
const demo=cliResult(['--passage'],{});
assert.equal(demo.all.capacity,4);
assert.equal(demo.withoutFirst.capacity,3);
assert.equal(cliResult(['--overlap','111','111','111','111'],{}).capacity,6);
assert.equal(cliResult(['--overlap','101','111','111','111'],{}).capacity,5);
assert.throws(()=>cliResult(['--overlap','110','1?1'],{}));
assert.ok(demo.reinstated.works);
function rejoin(c,skip,extra={}){
  const q={...T.blank(c),skip,...extra};
  const v=Carry.rejoin(T,c,q),a=Carry.solve(T,c,q).old.passage;
  if(v.state==='checked')for(const [parts,at] of [[a.initial,v.first],[a.end,v.last]]){
    at.readers.forEach((trials,k)=>{
      if(!parts[k].length)return;
      for(const {use,plan} of trials)
        walk(c,{target:use,early:[]},plan,parts[k].flatMap(i=>v.groups[i]),q.carry.after,q.carry.budget);
    });
    assert.deepEqual(v.groups.flat().sort((x,y)=>x-y),c.rows.map((_,i)=>i));
  }
  if(v.replanned?.state==='path'){
    const reduced=Carry.solve(T,c,q),full=Carry.solve(T,c,{...q,skip:[]});
    const path=v.replanned.path;
    const substituted={...reduced,old:{...reduced.old,passage:path}};
    require('./transition-checks.js')(substituted,c,q.carry,full);
    v.replanned.end.readers.forEach((trials,k)=>{
      if(!path.end[k].length)return;
      for(const {use,plan}of trials)
        walk(c,{target:use,early:[]},plan,path.end[k].flatMap(i=>v.groups[i]),q.carry.after,q.carry.budget);
    });
    assert.equal(v.replanned.fullCapacity,full.old.passage.capacity);
  }
  return v;
}
for(let i=0;i<12;i++)assert.equal(rejoin(rectangle,[i]).works,true);
assert.equal(rejoin(rectangle,[0],{hide:['0.f2']}).state,'hidden');
assert.equal(rejoin(rectangle,[0,11]).state,'unassigned');
const declined=rejoin(recast,[3]);
assert.equal(declined.first.works,true);
assert.equal(declined.last.works,false);
console.log('Verified each endpoint when excluded rows return, including a route whose final assignment would fail.');
assert.equal(declined.replanned.end.works,true);
assert.equal(declined.replanned.path.goal,2);
const firstLoose=demo.reinstated.replanned;
assert.equal(firstLoose.path.capacity,3);
assert.equal(firstLoose.fullCapacity,4);
const pairsRemoved=[1,3,5,7,9,11];
assert.equal(message(rectangle,{},{skip:pairsRemoved}).joint.count,1);
assert.equal(rejoin(rectangle,pairsRemoved).replanned.path.goal,2);
const extraRows=['A1','A2','B1','B2','C1','C2'].map((k,i)=>[13+i,k,'all',k[0],0].join('|'));
const shared=Tables.parse([Tables.sample.rectangle,...extraRows].join('\n'),'rectangle');
const justNeutral=Array.from({length:12},(_,i)=>i);
assert.equal(message(shared,{},{skip:justNeutral}).method,'common');
assert.equal(rejoin(shared,justNeutral).replanned.path.capacity,3);
assert.equal(rejoin(shared,[12]).replanned.path.capacity,4);
const conflicting=Tables.parse(Tables.sample.rectangle+'\n13|A1|X|A|0\n14|A2|X|A|1','rectangle');
assert.equal(rejoin(conflicting,[13]).replanned.state,'no start');
const falseName=Tables.parse(Tables.sample.rectangle+'\n13|A1|X|B|0','rectangle');
assert.equal(rejoin(falseName,[12]).state,'inconsistent');
console.log('Distinguished testing a fixed destination from requiring restoration during planning.');
// Verify the second route by mapping cases to physical labels, keeping
// unassigned replies unconstrained. Message order need not be preserved.
{
  const a=proof.revised,z=fix.ordinary,prep=fix.earlier.slice();
  const slot=a.records.map((r,i)=>fix.all.findIndex(g=>g.includes(i)));
  assert.deepEqual(z.witness.map(i=>slot[i]),[7,7]);
  assert.deepEqual(z.witness.map(i=>z.target[i]),[15,19]);
  assert.deepEqual(z.rounds.slice(-6).map(r=>r.labels),[22,22,23,23,23,22]);
  assert.equal(z.actions.length,50);
  for(const event of z.actions){
    if(event.kind==='reader')prep[event.slot]=a.messages[event.target];
    else{
      assert.equal(slot[event.x],event.from);
      slot[event.x]=event.to;
    }
    assert.equal(new Set(slot).size,event.labels);
    assert.ok(event.labels<=23&&event.lines===5832);
    for(const [i,r] of a.records.entries())
      r.answers.forEach((v,j)=>{if(v!==null)assert.equal(prep[slot[i]][j],String(v))});
  }
  assert.deepEqual(slot,a.records.map(r=>z.address[r.output]));
  assert.equal(new Set(slot).size,22);
  console.log('Distinguished the two 22-message rules and checked the complete path to each one.');
}

// Check each policy independently, following the raw source indices through
// sender moves. Count actual uses. Entries written but never read are free.
{
  const {records,messages}=proof.revised;
  const u=fix.uses;
  const initial=records.map((r,x)=>fix.all.findIndex(g=>g.includes(x)));
  const old=fix.earlier.map(s=>[...s].map(v=>v==='.'?null:+v));
  assert.deepEqual(u.initial.map(g=>g.map(t=>t?.value??null)),old);
  const classOf=(g,k)=>records[g].table[k].map(t=>t.lines);
  const weights=records.map((r,x)=>r.answers.map((_,k)=>classOf(x,k).flat().length));
  assert.equal(weights.flat().reduce((s,t)=>s+t),5832);
  const all=new Set(records.flatMap(r=>r.table.flatMap(g=>g.flatMap(t=>t.lines))));
  assert.equal(all.size,5832);
  for(const [v,deltas,ends,steps,edits] of [
    [u.first,4,4,50,22],[u.second,3,3,37,9],
    [u.fixedRoutes[0],4,2,37,8],[u.fixedRoutes[1],4,2,34,8]
  ]){
    const live=initial.slice(),prep=old.map(g=>g.slice()),changed=new Map();
    assert.equal(v.events.length,steps);
    assert.equal(v.events.filter(e=>e.kind==='reader').length,edits);
    let batch;
    for(let t=0;t<=steps;t++){
      const e=v.events[t-1];
      if(e?.kind==='sender'){
        assert.equal(e.from,live[e.x]);live[e.x]=e.to;
      }else if(e){
        const i=e.slot;
        if(e.edits)for(const d of e.edits){
          assert.equal(d.before,prep[i][d.k]);prep[i][d.k]=d.after;
        }else prep[i]=[...messages[e.target]].map(x=>x==='.'?null:+x);
      }
      batch=new Set();
      let total=0;
      for(const [x,i]of live.entries())for(const [k,list]of records[x].table.entries()){
        for(const item of list){
          total+=item.lines.length;
          assert.equal(prep[i][k],item.value);
          if(old[i][k]===null||old[i][k]===item.value)continue;
          const key=i+'/'+k;
          batch.add(key);
          if(!changed.has(key))changed.set(key,t);
        }
      }
      assert.equal(total,5832);
      if(v===u.second)for(const slot of [3,14,18])assert.ok(live.includes(slot));
    }
    assert.deepEqual(live,records.map(r=>v.address[r.output]));
    assert.equal(new Set(live).size,22);
    assert.equal(changed.size,deltas);assert.equal(batch.size,ends);
    assert.deepEqual(changed,new Map(v.ever.map(d=>[d.slot+'/'+d.k,d.first])));
    assert.deepEqual(batch,new Set(v.endpoint.map(d=>d.slot+'/'+d.k)));
  }
  // Verify witnesses of the lower bounds using only the original profiles.
  assert.equal(u.objections.length,88);
  for(const {moving,to,x,k}of u.objections){
    assert.equal(initial[x],to);assert.notEqual(initial[moving],to);
    if([14,15].includes(to))assert.ok(u.xs.includes(x));
    assert.ok(weights[x][k]&&weights[moving][k]);
    assert.notEqual(records[x].answers[k],records[moving].answers[k]);
  }
  const blocked=new Map(u.blockers.map(({x,i})=>[i,x]));
  assert.equal(blocked.size,7);
  const disagree=(i,x)=>records[x].answers.flatMap((v,k)=>v===null||old[i][k]===null||v===old[i][k]?[]:[k]);
  for(const [i,x]of blocked){
    assert.equal(initial[x],i);
    for(const j of old.keys())if(j!==i)assert.ok(disagree(j,x).some(k=>![14,15].includes(j)||![3,4].includes(k)));
  }
  for(const x of u.xs)for(const i of old.keys())if(![14,15].includes(i)){
    const d=disagree(i,x);
    assert.ok(d.length>1||(d.length===1&&weights[blocked.get(i)][d[0]]>0));
  }
  const P=require('./replies.js');
  const pats=['0.0.','.0.0','1.0.','.1.0','..11','..11'].map(s=>[...s].map(x=>x==='.'?null:+x));
  const mini=P.prepare(pats,[[0,1],[2,3],[4],[5]],[[2,1],[0,3],[4,5]]);
  const move=(x,from,to)=>({kind:'sender',x,from,to});
  const example=mini.route([0,1,3],[move(4,2,3),move(0,0,2),move(2,1,0),move(0,2,1)]);
  assert.equal(example.ever.length,3);assert.equal(example.endpoint.length,2);
  assert.throws(()=>mini.route([0,1,3],[move(0,0,1)]),/reader did not work/);
  assert.throws(()=>mini.price([0,0,3]),/distinct slot/);
  console.log('Checked four routes, including every intermediate obligation, each first new demand, the seven exit obstructions and the six-case deduction.');
}

// Compare the reader with a direct test of every field subset.
// Do not give the requested answer or the row label to the lookup.
{
  const A=require('./ask-reader.js'),rows=A.requests(proof.revised);
  const subsets=Array.from({length:16},(_,n)=>[0,1,2,3].filter(j=>n&(1<<j)));
  const cases={case:['12','134'],effect:['24','134'],lines:['124','134']};
  const digits=keys=>keys.map(j=>j+1).join('');
  for(const [target,sets] of Object.entries(cases)){
    for(const input of subsets){
      const {a,c,q,note}=A.question(T,Tables,rows,target,input);
      const clashes=[];
      for(let i=0;i<15;i++)for(let j=i+1;j<15;j++){
        if(input.every(k=>rows[i].key[k]===rows[j].key[k])&&rows[i][target]!==rows[j][target])clashes.push([i,j]);
      }
      assert.deepEqual(a.conflicts.map(x=>[x.i,x.j]),clashes);
      assert.deepEqual(a.minima.map(v=>v.map(k=>k.slice(1)).join('')).sort(),sets.slice().sort());
      assert.equal(!clashes.length,sets.some(s=>[...s].every(k=>digits(input).includes(k))));
      const packet=T.save(c,q,edition.logic,note);
      assert.deepEqual(T.open(Tables.parse(packet.source),packet,edition.logic).q,q);
    }
    const file=cliResult(['--lookup',target,'234'],{});
    const subject=Tables.parse(file.source),question=T.open(subject,file,edition.logic);
    assert.equal(T.infer(subject,question.q).conflicts.length,target==='effect'?0:1);
  }
  const left=rows[1],right=rows[5];
  for(const k of ['case','effect'])assert.equal(left[k],right[k]);
  assert.equal(left.now.lines[0],right.now.lines[0]);
  assert.equal(left.t.k,right.t.k);
  assert.deepEqual(left.eligible[0],[5833]);
  assert.deepEqual([...right.eligible[0]].sort((x,y)=>x-y),[1717,3775]);
  for(const v of rows)for(const [k,refs]of v.eligible.entries())for(const n of refs){
    const item=proof.source.grid[n-2];
    assert.equal(item.l,v.t.k+1);
    assert.equal(2*Number(item.u)+Number(item.v),k?v.t.now:v.t.was);
  }
  const x=rows[8],y=rows[12];
  assert.deepEqual([x.lines,y.lines],['3775 → 55','3775 → 49']);
  assert.deepEqual([x.now.e,y.now.e],[9,8]);
  assert.equal(x.effect,y.effect);
  assert.deepEqual(x.key.slice(1),y.key.slice(1));
  assert.equal(x.eligible[1].length,128);assert.equal(y.eligible[1].length,128);
  assert.ok(x.eligible[1].every(t=>!y.eligible[1].includes(t)));
  assert.throws(()=>cliResult(['--lookup','lines','112'],{}),/task or fields/);
  assert.throws(()=>cliResult(['--lookup','lines','5'],{}),/1234/);
  assert.throws(()=>cliResult(['--lookup','effectively'],{}),/task or fields/);
  console.log('Verified all 48 lookup questions, their sufficient field sets, the 105 pairs of source requests and the disjoint line sets.');
}
