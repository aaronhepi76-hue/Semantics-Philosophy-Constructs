/* Checks of certificates for transitions of *instructions*. No model runs. */
'use strict';
const assert=require('node:assert/strict');
const Transition=require('./transition.js');
function audit(a,c,H,restored=null){
  const proof=a.old.passage;
  if(a.old.lost.length){assert.equal(proof.state,'no start');return}
  const {old,goal,capacity,initial,closed,start,moves,end}=proof;
  assert.equal(proof.state,'path');
  assert.equal(goal,restored?.joint.count??a.joint.count);
  assert.equal(old,a.old.parts.length);
  assert.deepEqual(initial,a.old.parts.map(row=>row.old));
  assert.ok(capacity>=old&&capacity<=old+goal-1);
  const slots=Array.from({length:capacity},(_,i)=>initial[i]?.slice()??[]);
  const readers=start.slice();
  const all=a.types.map((_,i)=>i);
  // Use the *current* procedures for the whole table, including places
  // which were once occupied and have since lost part of their population.
  const observed=()=>{
    assert.deepEqual(slots.flat().sort((x,y)=>x-y),all);
    slots.forEach((group,j)=>{
      if(!group.length)return;
      assert.deepEqual(readers[j].map(m=>m.use),H.uses);
      for(const {use,plan} of readers[j])for(const type of group)for(const i of a.types[type].rows){
        const values=c.rows[i].cells,fields=new Set(H.after);
        let t=plan,count=0;
        while(t.state==='read'){
          assert.ok(fields.delete(t.field)&&++count<=H.budget);
          const k=t.field;
          const v=t.answers.filter(b=>JSON.stringify(b.value)===JSON.stringify(values[k].v));
          assert.equal(v.length,1);
          t=v[0].step;
        }
        assert.equal(t.state,'settled');
        assert.deepEqual(t.result,values[use].v);
      }
    });
  };
  observed();
  for(const {type,from,to,joined,ready} of moves){
    assert.notEqual(from,to);
    assert.ok(slots[from].includes(type));
    assert.deepEqual(joined,slots[to].concat(type).sort((x,y)=>x-y));
    readers[to]=ready;
    observed();
    slots[from]=slots[from].filter(i=>i!==type);
    slots[to]=joined.slice();
    observed();
  }
  assert.deepEqual(slots,end);
  assert.equal(slots.filter(x=>x.length).length,goal);
  if(capacity===old){assert.deepEqual(closed,[]);return}
  // Independently validate a closed set, using lists and the proven
  // forbidden groups. A move may use an empty slot as well.
  const key=blocks=>blocks.filter(g=>g.length).map(g=>g.slice().sort().join('')).sort().join('/');
  const list=closed.map(groups=>groups.map(m=>all.filter(i=>m&(1<<i))));
  const keys=new Set(list.map(key));
  const good=g=>!a.bad.some(t=>t.group.every(x=>g.includes(x)));
  assert.ok(keys.has(key(initial)));
  for(const cells of list){
    assert.deepEqual(cells.flat().sort(),all);
    assert.ok(cells.every(g=>g.length&&good(g)));
    assert.ok(cells.length<capacity);
    if(restored){
      const remap=restored.types.map(t=>a.types.findIndex(x=>JSON.stringify(x.values)===JSON.stringify(t.values)));
      const goodAfter=g=>!restored.bad.some(t=>t.group.every(x=>g.includes(remap[x])));
      assert.ok(cells.length!==goal||!cells.every(goodAfter));
    }else assert.ok(cells.length>goal);
    const extra=cells.length<capacity-1?[[]]:[];
    for(const type of all)for(const dest of cells.concat(extra)){
      if(dest.includes(type)||!good(dest.concat(type)))continue;
      const next=cells.map(g=>g.filter(x=>x!==type));
      if(cells.includes(dest))next[cells.indexOf(dest)].push(type);
      else next.push([type]);
      assert.ok(keys.has(key(next)));
    }
  }
}
function check(t){
  const p=Transition.overlap(t);
  const r=t.length,c=t[0].length;
  assert.ok(p.capacity>=Math.max(r,c)&&p.capacity<=r+c-1);
  assert.equal(p.path[0],0);
  assert.equal(p.path.at(-1),2**r-1);
  const weight=x=>[...x.toString(2)].filter(d=>d==='1').length;
  for(const {rows,cols,cost} of p.entries){
    const covered=t[0].map((_,j)=>t.some((row,i)=>(rows&(1<<i))&&row[j]));
    assert.equal(cost,r-weight(rows)+covered.filter(Boolean).length);
    assert.deepEqual(covered.map(Boolean),covered.map((_,j)=>!!(cols&(1<<j))));
  }
  assert.equal(Math.max(...p.path.map(x=>p.entries[x].cost)),p.capacity);
  for(let i=1;i<p.path.length;i++)assert.equal(weight(p.path[i-1]^p.path[i]),1);
  if(p.capacity>Math.max(r,c)){
    const closed=new Set(p.closed);
    assert.ok(closed.has(0)&&!closed.has(2**r-1));
    for(const i of p.closed)for(let j=0;j<r;j++){
      const to=i^(1<<j);
      if(p.entries[to].cost<p.capacity)assert.ok(closed.has(to));
    }
  }
  assert.equal(p.capacity===r+c-1,t.every(row=>row.every(Boolean)));
  return p.capacity;
}
const full=(r,c)=>Array.from({length:r},()=>Array(c).fill(1));
assert.equal(check(full(3,2)),4);
assert.equal(check(full(4,3)),6);
assert.equal(check(full(6,6)),11);
assert.equal(check([[1,0],[0,1],[1,1]]),3);
assert.equal(check([[1,1,0],[1,1,1],[1,1,1],[1,1,1]]),5);
assert.equal(check([[1,1],[1,0],[0,1]]),3);
assert.equal(check([[1]]),1);
assert.throws(()=>Transition.overlap([[0,1],[0,1]]));
assert.throws(()=>Transition.overlap([[0],[1]]));
module.exports=audit;
