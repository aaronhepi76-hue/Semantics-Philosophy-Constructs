/* Independent finite checks by listing functions, not running any Ada. */
'use strict';
const O=require('./orders'),B=require('./blanks'),assert=require('node:assert/strict');
const list=n=>Array.from({length:n},(_,i)=>i);
const pow=(f,x,k)=>{for(let j=0;j<k;j++)x=f[x];return x};
function count(n,a,b){
  if(a===b)return {ways:0,rules:0};
  const free=(n-2)*(n-3);
  const single=(n-2)*(Number(a===0)+Number(b===1))+Number(![a,b].includes(0))+Number(![a,b].includes(1));
  const both=(a===0&&b===1)?2:0;
  return {ways:free+single+both,rules:free*n**(n-4)+single*n**(n-3)+both*n**(n-2)};
}
let maps=0,questions=0,worksheets=0,paths=0;
function check(n){
  const vals=list(n),longest=24;
  const possible=list(longest+1).map(()=>vals.map(()=>vals.map(()=>0)));
  const witnesses=vals.map(()=>vals.map(()=>new Set()));
  for(let z=0;z<n**n;z++){
    const f=vals.map(i=>Math.floor(z/(n**i))%n);
    maps++;
    let current=vals;
    for(let k=1;k<=longest;k++){
      current=current.map(i=>f[i]);
      for(const a of vals)if(current[a]===0)for(const b of vals)if(current[b]===1){
        possible[k][a][b]++;
        if(k===2)witnesses[a][b].add(f[a]+','+f[b]);
      }
    }
  }
  for(let k=1;k<=longest;k++)for(const staged of [false,true]){
    const table=O.grid(n,k,staged);
    const sheet=O.sheet(n,k,staged);
    const q=sheet?B.examine(sheet,false,['?a','?b']):null;
    if(q){
      worksheets++;
      assert.equal(q.joint.entries.length,n*n);
      assert.equal(q.result.possible,q.joint.entries.reduce((s,e)=>s+e.working,0));
      assert.equal(q.result.count,n**(2*k));
      if(k===2&&!staged)
        assert.equal(q.result.possible,n*(n-1)*(n-2)*(n-3)+4*(n-1)*(n-2)+2);
    }
    for(const a of vals)for(const b of vals){
      const expected=staged?a!==b:possible[k][a][b]>0;
      assert.equal(table[a][b],expected,[n,k,a,b,staged].join(' '));
      const w=O.test(n,k,a,b,staged);
      questions++;
      if(w.possible){
        assert.ok([...w.first,...w.rest].every(v=>vals.includes(v)));
        if(!staged)assert.deepEqual(w.first,w.rest);
        for(const [i,x] of [a,b].entries()){
          assert.equal(pow(w.rest,w.first[x],k-1),i);
          const p=w.paths[i];
          assert.equal(p.length,k+1);assert.equal(p[0],x);
          for(let j=0;j<k;j++)assert.equal((j?w.rest:w.first)[p[j]],p[j+1]);
          paths++;
        }
      }
      if(k===2&&!staged){
        const {ways,rules}=count(n,a,b);
        assert.equal(possible[k][a][b],rules);
        assert.equal(witnesses[a][b].size,ways);
      }
      if(!q)continue;
      const e=q.joint.entries.find(e=>e.values.join(',')===a+','+b);
      assert.equal(e.working>0,expected);
      assert.equal(e.working+Object.values(e.failures).reduce((s,t)=>s+t,0),e.tried);
      if(k===2&&!staged)assert.equal(e.working,witnesses[a][b].size);
      if(expected){
        assert.deepEqual([e.example['?a'],e.example['?b']],[String(a),String(b)]);
        const lookup=new Map();
        for(const row of q.data.rows){
          const value=k=>row.cells[k].value??e.example[row.cells[k].gap];
          const key=JSON.stringify(q.data.view.map(value)),out=value(q.data.target);
          if(lookup.has(key))assert.equal(lookup.get(key),out);
          lookup.set(key,out);
        }
      }else assert.equal(e.example,null);
    }
  }
}
for(let n=2;n<=7;n++)check(n);
const binary=B.examine(O.sheet(2,2),false,['?a','?b']);
assert.deepEqual(binary.values,{'?a':['0'],'?b':['1'],'?x':['0','1'],'?y':['0','1']});
assert.equal(B.examine(O.sheet(2,2,true),false,['?a','?b']).comparison.status,'different');
for(const t of [B.examples.earlier,B.examples.together,B.examples.two,
  O.sheet(2,2).split('\n\n')[0]+'\n\n?a|0\n?b|0\n?x|0|1\n?y|0|1']){
  const o=B.examine(t);assert.equal(o.values,undefined);assert.equal(o.joint,undefined);
}
assert.equal(B.examine(B.examples.earlier,true,['?a','?b']).joint,undefined);
assert.deepEqual(B.examine('Row|In|Out\nA|?a|?b\nB|?a|?b\n\n?a|01|1\n?b|1|01',false,['?a','?b']).values,{'?a':['01','1'],'?b':['1','01']});
for(const n of [8,16,24,32,64])for(const k of [3,4,6,12,24,64,127,128]){
  const x=O.grid(n,k);
  for(const a of list(n))assert.equal(x[a][a],false);
}
console.log({maps,questions,worksheets,paths});
const A=require('./occasion');
for(let i=0;i<8;i++){
  const word=i.toString(2).padStart(3,'0');
  let all;
  for(let j=0;j<4;j++){
    const enabled=j.toString(2).padStart(2,'0');
    const r=A.entry(word,enabled);
    let missed='None';all='None';
    for(let k=1;k<=2;k++)if(word[k-1]!==word[k]){
      all=word[k-1];
      if(enabled[k-1]==='1')missed=all;
    }
    assert.equal(r.left,missed);
    assert.equal(r.inferred,all);
  }
  for(const [kind,count] of [['first',4],['latest',3],['any',8]]){
    const table=A.groups(kind);
    assert.equal(table.length,count);
    const group=table.filter(row=>row.words.includes(word));
    assert.equal(group.length,1);
    for(const end of ['0','1']){
      const expected=[...word].every(x=>x===end)?'Open':kind==='first'?word[0]:kind==='any'?word:end;
      assert.equal(group[0].replies[Number(end)],expected);
    }
  }
}
console.log('32 registration patterns and all eight histories for each of the three uses passed.');
// Exhaustive binary records, including infeasible reported register histories.
// Produce the possible records from the permitted write sets, independently
// of the worksheet's inference from a record to the acts it could conceal.
let visible=0,admitted=0;
for(let t=1;t<=6;t++){
  for(const mask of list(2**t)){
    const word=mask.toString(2).padStart(t,'0');
    const possible=new Map();
    const offers=list(t).filter(i=>i&&word[i]!==word[i-1]);
    for(const selection of list(2**offers.length)){
      const acts=offers.filter((_,i)=>selection>>i&1);
      let old='-',record='';
      for(const i of list(t)){
        if(acts.includes(i))old=word[i-1];
        record+=old;
      }
      if(!possible.has(record))possible.set(record,[]);
      possible.get(record).push(acts.map(i=>i+1));
    }
    for(const code of list(3**t)){
      const log=code.toString(3).padStart(t,'0').replaceAll('2','-');
      const ans=A.writes(word,log),all=possible.get(log);
      assert.equal(ans.possible,!!all);
      visible++;
      if(!all)continue;
      admitted++;
      assert.equal(ans.histories,String(all.length));
      assert.deepEqual(ans.forced,all[0].filter(i=>all.every(seq=>seq.includes(i))));
      const set=xs=>[...new Set(xs)].sort((a,b)=>a-b);
      assert.deepEqual(ans.free,set(all.flat()).filter(i=>!ans.forced.includes(i)));
      assert.deepEqual(ans.latest,set(all.filter(x=>x.length).map(x=>x.at(-1))));
    }
  }
}
const many=A.writes('01'.repeat(128),'-'+'0'.repeat(255));
assert.equal(many.histories,String(1n<<127n));
assert.deepEqual(A.writes('01201','-0000').latest,[2,5]);
assert.deepEqual(A.writes('01010','-0001').latest,[5]);
for(const pair of [['',''],['01','-'],['a','-'],['010','-0a'],['1'.repeat(257),'-'.repeat(257)]])
  assert.throws(()=>A.writes(...pair));
console.log({visible,admitted});
