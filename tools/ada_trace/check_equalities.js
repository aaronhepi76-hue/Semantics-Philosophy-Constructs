/* Static logical checks. Do not execute the machine that produced the archive. */
'use strict';
const assert=require('node:assert/strict');
const E=require('./equality'),G=require('./gaps'),B=require('./blanks'),T=require('./reason');
const raw=JSON.stringify;
const clone=o=>JSON.parse(raw(o));
const arrival=require('./edition.json').cases.find(c=>c.id==='arrival');
const original=[1,2].map(n=>require('../../reports/breaking-trace/questions/arrival-'+n+'.json').question);
const [one,both]=original;
for(const [j,q] of original.entries()){
  const [same,apart]=G.options(arrival,q);
  assert.equal(T.infer(arrival,q).state,'open');
  assert.equal(same.mode,'shared');
  assert.equal(same.state,'none');
  assert.equal(same.possible,0);
  assert.equal(same.count,j?null:1);
  assert.deepEqual(same.proof.steps[0].pair,[0,1]);
  assert.deepEqual(same.proof.steps[0].before,[['N'],['-']]);
  assert.equal(apart.state,'unknown');
  const c=clone(arrival);
  for(const i of [0,1])if(q.hide.includes(i+'.tick')){
    const cell=c.rows[i].cells.tick;
    cell.v='hidden '+i;cell.raw='another secret';
  }
  for(const r of c.rows)r.cells.last=clone(c.rows[1].cells.tick);
  c.rows[2].cells.tick=clone(c.rows[0].cells.tick);
  c.rows[2].cells.tick.v=25;
  assert.deepEqual(G.options(c,q),[same,apart],'skipped, unselected and hidden values must not matter');
  if(j)assert.ok(!raw(same).includes('24'));
  else assert.deepEqual(same.domains,{'0.tick':[24]});
}
for(const field of ['src','ptr','op']){
  for(const change of ['distinct','','missing']){
    const c=clone(arrival),cell=c.rows[1].cells.tick;
    if(change==='missing')delete cell[field];else cell[field]=change;
    assert.deepEqual(G.options(c,both).map(s=>[s.mode,s.state]),[['free','unknown']]);
    if(change!=='distinct'){
      delete c.rows[0].cells.tick[field];delete cell[field];
      assert.deepEqual(G.options(c,both).map(s=>s.mode),['free']);
    }
  }
}
{
  const c=clone(arrival);
  c.domains.tick=[11,12];
  assert.equal(G.options(c,one)[0].state,'inconsistent');
  const [shared,free]=G.options(c,both);
  assert.deepEqual([shared.state,shared.possible,shared.count],['none',0,2]);
  assert.deepEqual([free.state,free.possible,free.count],['mixed',2,4]);
  for(const [i,r]of c.rows.entries())r.cells.last=clone(r.cells.tick);
  c.domains.last=[12,13];
  const multi={...both,view:['tick','last'],hide:[...both.hide,'0.last','1.last']};
  assert.equal(G.options(c,multi)[0].count,1);
  c.domains.last=[13,14];
  assert.equal(G.options(c,multi)[0].state,'inconsistent');
  delete c.domains.last;delete c.domains.tick;
  c.rows[0].cells.last.v=13;
  assert.equal(G.options(c,{...multi,hide:both.hide})[0].state,'inconsistent');
  c.rows[0].cells.last.v=24;
  assert.equal(G.options(c,{...multi,hide:both.hide})[0].count,1);
}
const cases=B.examples;
assert.deepEqual(B.examine(cases.chain).result.proof.steps.map(s=>s.common),[['0'],[]]);
assert.equal(B.examine(cases.range).result.state,'unknown');
assert.equal(B.examine(cases.range,true).result.state,'possible');
assert.equal(B.examine(cases.two).result.state,'none');
assert.equal(B.examine(cases.three).result.possible,1);
assert.equal(B.examine(cases.range.replaceAll('0','fresh1'),true).result.proof.witness['?x'],'fresh2');
assert.throws(()=>B.examine(cases.two,true));
for(const d of ['?x|0|0','?x|1\n?x|2','?y|1','?x|','?x|?y','?x|a\u0001b','?x|0\n\n?x|1'])
  assert.throws(()=>B.examine(cases.chain+'\n\n'+d));
assert.throws(()=>B.examine(cases.chain.replaceAll('?x','?1')));
assert.equal(require('./tables.js').parse(cases.together).rows[0].cells.f1.v,'?step');
const big=['Row|A|B|Result','a|?x|0|0','b|?x|0|1'];
const decls=['?x|0|1'];
for(let i=0;i<16;i++){big.push('c'+i+'|?z'+i+'|1|0');decls.push('?z'+i+'|0|1')}
const wide=big.join('\n')+'\n\n'+decls.join('\n');
assert.equal(B.examine(wide).result.method,'equality');
assert.equal(B.examine(wide.replace('b|?x|0|1','b|?x|1|1')).result.state,'limit');
console.log('Archive masks, copy identity, known and unknown ranges, worksheet and search ceiling checked.');
// All three-row one-field tables over 0,1,?x,?y. A separate examiner
// enumerates concrete assignments and compares every pair directly. Two
// extra literal values suffice to realise all equality patterns on x,y.
const symbols=[{value:0},{value:1},{gap:'x'},{gap:'y'}];
const ranges=[null,[0],[1],[0,1],[1,2]],pool=[0,1,2,3,4];
let absentName=0;
let readings=0,negative=0,chains=0,finite=0,missed=0,splitCases=0,unrestricted=0,examples=0;
function verify(rows,domains,fresh){
  const proof=E.force(rows,['a'],'b',domains,fresh);
  const val=(cell,f)=>Object.hasOwn(cell,'gap')?f[cell.gap]:cell.value;
  const same=(i,j,k,f)=>val(rows[i].cells[k],f)===val(rows[j].cells[k],f);
  const works=f=>[[0,1],[0,2],[1,2]].every(([i,j])=>!same(i,j,'a',f)||same(i,j,'b',f));
  const fills=(domains.x||pool).flatMap(x=>(domains.y||pool).map(y=>({x,y})));
  const accepted=fills.filter(works);
  // Recheck the writer's ordered justification using assignments instead
  // of equivalence classes. At each step, all surviving assignments must
  // have the stated input equality before their outputs can be restricted.
  let alive=fills;
  for(const step of proof.steps){
    const [i,j]=step.pair;
    assert.deepEqual(step.inputs,[[rows[i].cells.a],[rows[j].cells.a]]);
    assert.deepEqual(step.outputs,[rows[i].cells.b,rows[j].cells.b]);
    assert.ok(alive.length&&alive.every(f=>same(i,j,'a',f)));
    for(const [k,term]of step.outputs.entries())if(step.before[k]!==null)
      assert.deepEqual(new Set(alive.map(f=>val(term,f))),new Set(step.before[k]));
    alive=alive.filter(f=>same(i,j,'b',f));
    if(step.common!==null)assert.deepEqual(new Set(alive.map(f=>val(step.outputs[0],f))),new Set(step.common));
  }
  assert.equal(!alive.length,proof.refuted);
  if(proof.refuted){
    negative++;if(proof.steps.length>1)chains++;
    assert.equal(accepted.length,0);
   }else if(!accepted.length){
    missed++;
    for(const r of rows)for(const c of Object.values(r.cells))
      if(c.gap)assert.ok(domains[c.gap]);
    if(!domains.x||!domains.y)absentName++;
    const closed=G.reason(rows,['a'],'b',domains);
    assert.equal(closed.state,'none');
    if(closed.method==='cases')splitCases++;
  }
  if(fresh){
    unrestricted++;
    assert.equal(proof.refuted,accepted.length===0);
    if(!proof.refuted){
      examples++;
      assert.ok(works(proof.witness));
      for(const x of rows.flatMap(r=>Object.values(r.cells)))if(x.gap)assert.ok(Object.hasOwn(proof.witness,x.gap));
    }
  }
  if(domains.x&&domains.y){
    finite++;
    const r=G.reason(rows,['a'],'b',domains);
    assert.equal(r.count,fills.length);
    assert.equal(r.possible,accepted.length);
    const combined=accepted.flatMap(f=>rows.map(r=>[val(r.cells.a,f),val(r.cells.b,f)]));
    const fixed=combined.every(([i,v])=>combined.every(([j,w])=>i!==j||v===w));
    assert.equal(r.state,!accepted.length?'none':accepted.length<fills.length?'mixed':fixed?'fixed':'varies');
  }
  readings++;
}
for(let pattern=0;pattern<4**6;pattern++){
  const at=n=>symbols[(pattern>>(2*n))&3];
  const rows=[0,1,2].map(i=>({i,cells:{a:at(2*i),b:at(2*i+1)}}));
  for(const x of ranges)for(const y of ranges)verify(rows,{...(x?{x}:{}),...(y?{y}:{})},!x&&!y);
}
assert.deepEqual([missed-absentName,absentName],[900,60]);
console.log({readings,negative,chains,finite,missed,absentName,splitCases,unrestricted,examples});
{
  const ask=(s,fresh=false,pair=['?a','?b'])=>B.examine(s,fresh,pair).comparison.status;
  assert.equal(ask(cases.earlier),'conditional');
  assert.equal(ask(cases.earlier,true),'different');
  assert.equal(ask(cases.earlier.slice(0,-1)+'0',true),'compatible');
  assert.equal(ask(cases.earlier.slice(0,-1)+'0'),'open');
  assert.equal(ask(cases.apart+'\n\n?a|0\n?b|0'),'impossible');
  assert.equal(ask(cases.apart+'\n\n?a|0\n?b|1'),'different');
  assert.equal(ask(cases.apart+'\n\n?a|0|1\n?b|0|1'),'different');
  assert.equal(ask(cases.apart.replace('North','Silence')+'\n\n?a|1|2\n?b|0|1'),'compatible');
  assert.throws(()=>ask(cases.apart,false,['?a','?a']));
  assert.throws(()=>ask(cases.apart,true,['?a','?z']));
  assert.equal(B.examine(cases.partial).result.method,'cases');
  assert.deepEqual(B.examine(cases.partial).result.branches.map(x=>x.proof.steps.at(-1).pair),[[0,2],[1,2]]);
  assert.equal(B.examine(cases.partial+'|2').result.state,'unknown');
  assert.equal(B.examine(cases.partial+'|2\n?y|1').result.possible,1);
  assert.equal(B.examine(cases.partial+'|2\n?y|2').result.possible,0);
}
let pairs=0;
for(let mask=0;mask<4096;mask++){
  const at=i=>['0','1','?x','?y'][(mask>>(2*i))&3];
  const table=['Row|In|Out',...[0,1,2].map(i=>[i,at(2*i),at(2*i+1)].join('|'))].join('\n');
  if(!table.includes('?x')||!table.includes('?y'))continue;
  for(const fresh of [false,true]){
    const values=fresh?['0','1','2','3']:['0','1'];
    const example=fresh?table:table+'\n\n?x|0|1\n?y|0|1';
    const expected=[];
    for(const x of values)for(const y of values){
      const label=i=>({'?x':x,'?y':y}[at(i)]??at(i));
      const f=new Map([0,2,4].map(k=>[label(k),label(k+1)]));
      if([0,2,4].every(k=>f.get(label(k))===label(k+1)))expected.push(x===y);
    }
    const answer=B.examine(example,fresh,['?x','?y']).comparison;
    assert.equal(answer.status,!expected.length?'impossible':expected.includes(true)?'compatible':'different');
    pairs++;
  }
}
console.log('Checked',pairs,'necessary-difference questions and the limits of incomplete ranges.');
for(const [mode,n,p] of [['same',2,0],['changed',4,2],['all',2,0]]){
  const text=B.returning(mode);
  const a=B.examine(text,false,['?a','?b']);
  assert.deepEqual([a.result.possible,a.comparison.joined.possible],[n,p]);
  const sets=text.trim().split('\n\n')[0];
  assert.equal(B.examine(sets,true,['?a','?b']).comparison.status,p?'compatible':'different');
  for(const line of sets.split('\n').slice(1)){
    const [,mem,g,reply]=line.split('|'),h=mem==='?a'?'AB':'DE';
    assert.equal(reply,[...g].every(m=>!h.includes(m))?'pulse':'quiet');
  }
}
console.log('Checked all three applications of the four-member pair deduction.');
// Compare a declared blank to a different blank with a missing range.
// The known range supplies a necessary condition, never a licence to fill.
let partial=0;
for(let mask=0;mask<4096;mask++){
  const at=i=>['0','1','?x','?y'][(mask>>(2*i))&3];
  const table=['Row|In|Out',...[0,1,2].map(i=>[i,at(2*i),at(2*i+1)].join('|'))].join('\n');
  if(!table.includes('?x')||!table.includes('?y'))continue;
  for(const given of [['0'],['0','1']]){
    const example=table+'\n\n?x|'+given.join('|');
    for(const pair of [['?x','?y'],['?y','?x']]){
      const {result,comparison}=B.examine(example,false,pair);
      const {joined,status}=comparison;
      const possible=given.some(v=>{
        const val=i=>at(i).startsWith('?')?v:at(i);
        const f=new Map([0,2,4].map(i=>[val(i),val(i+1)]));
        return [0,2,4].every(i=>f.get(val(i))===val(i+1));
      });
      assert.equal(joined.state,possible?'unknown':'none');
      assert.equal(status,result.state==='none'?'impossible':possible?'open':'conditional');
      assert.ok(joined.count==null&&joined.firstSuccess==null&&joined.proof?.witness==null);
      assert.deepEqual(joined.missing,['?y']);
      partial++;
    }
  }
}
const incomplete='R|I|O\nA|?a|0\nB|?b|0\n\n?a|0';
for(const names of [['?a','?b'],['?b','?a']]){
  for(const [extra,status] of [['','open'],['\n?b|1','different'],['\n?b|0','compatible']])
    assert.equal(B.examine(incomplete+extra,false,names).comparison.status,status);
}
{
  // Multiple projected fields with one common source, no visible copy.
  const c=clone(arrival);
  for(const r of c.rows){
    r.cells.last=clone(r.cells.tick);
    r.cells[one.target]=clone(c.rows[0].cells[one.target]);
  }
  c.domains.last=[12,13];delete c.domains.tick;
  const multi={...both,view:['tick','last'],hide:[...both.hide,'0.last','1.last']};
  const s=G.options(c,multi)[0];
  assert.equal(s.mode,'shared');
  assert.equal(s.state,'unknown');
  assert.equal(s.firstSuccess,undefined);
}
console.log('Checked',partial,'comparisons with only one supplied range.');
{
  const header='R\tI\tO\nA\t?a\t0\nB\t?b\t1',p=['?a','?b'];
  const tab=header+'\n\n?a\tx|y\n?b\tx|y';
  assert.deepEqual(B.read(tab).domains,{'?a':['x|y'],'?b':['x|y']});
  assert.equal(B.examine(tab,false,p).comparison.status,'impossible');
  const equal=header.slice(0,-1)+'0\n\n?a\tx|y\n?b\tx';
  assert.equal(B.examine(equal,false,p).comparison.status,'different');
  assert.throws(()=>B.read('R|I|O\nA|?a|0\nB|?b|1\n\n?a\tx|y'));
}
assert.throws(()=>B.read('R|I|O\nA|?x|0\nB|y|1\n\n?x|y\t'));
assert.throws(()=>B.read('R\tI\tO\nA\t?x\t0\nB\ty\t1\n\n?x\ty\t\n'));
assert.throws(()=>B.read('R|I|O\nA|?x|0\nB|y|1\n\t\n?x|y'));
assert.equal(B.read('\nR|I|O\nA|?x|0\nB|y|1\n\n?x|y\n\n').domains['?x'][0],'y');
