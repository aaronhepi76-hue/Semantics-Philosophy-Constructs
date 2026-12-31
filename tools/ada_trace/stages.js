/* Two transmissions from the same declared early records. Only the
   selected X is available at the first step. The next step sees exactly
   the first message and the remaining early fields Y. No history is run. */
'use strict';
const Stages=(()=>{
  const bits=(n,test)=>Array.from({length:n},(_,i)=>i).filter(i=>test&(1<<i));
  const lowbit=mask=>mask&-mask;
  // A set of pair types may share a second message precisely if it
  // admits each required use under the late permissions of Keep.
  function permissions(r){
    const n=r.types.length,all=1<<n;
    if(r.method==='groups')return r.joint.counts.map(x=>x===1);
    const members=r.joint.parts.map(g=>g.reduce((s,i)=>s|(1<<i),0));
    return Array.from({length:all},(_,m)=>!!m&&members.some(g=>(g&m)===m));
  }
  // The indivisible blocks are the cells of (first message,Y). A second
  // message may combine several of them, including from different first
  // messages. Count every way to choose the group of the first block
  // left over, using downward closure of the permitted groups.
  function divide(units,can){
    const limit=1<<units.length;
    const join=[0],counts=[0],take=[0];
    for(let m=1;m<limit;m++){
      const f=lowbit(m);
      join[m]=join[m^f]|units[31-Math.clz32(f)];
      if(can[join[m]]){counts[m]=1;take[m]=m;continue}
      let fewest=Infinity;
      for(let g=m;g;g=(g-1)&m){
        if(!(g&f)||!can[join[g]])continue;
        const count=1+counts[m^g];
        if(count<fewest){fewest=count;take[m]=g}
        if(fewest===2)break;
      }
      if(!take[m])throw Error('An indivisible block was impossible');
      counts[m]=fewest;
    }
    const parts=[];
    for(let m=limit-1;m;m^=take[m])parts.push(join[take[m]]);
    return parts;
  }
  function order(r,h,field,can,data,P){
    const n=r.types.length;
    const slot=h.before.indexOf(field),later=h.before.filter(k=>k!==field);
    // Map literal values, never line labels, to early input types.
    const xs=[],indices=new Map();
    const pairs=r.types.map(({values},i)=>{
      const x=JSON.stringify(values[slot]);
      if(!indices.has(x)){indices.set(x,xs.length);xs.push(values[slot])}
      return {id:i,x:indices.get(x),y:values.filter((_,k)=>k!==slot)};
    });
    const count=xs.length;
    const rows=Array.from({length:count},(_,i)=>({firstCount:i+1,tried:0,possible:0,least:null,
      forced:0,example:null,...(count<=3?{trials:[]}:{})}));
    const pieces=[null];
    for(let m=1;m<(1<<count);m++){
      const keyed=new Map();
      for(const a of pairs)if(m&(1<<a.x)){
        const key=JSON.stringify(a.y);
        keyed.set(key,(keyed.get(key)||0)|(1<<a.id));
      }
      pieces[m]=[...keyed.values()];
    }
    function cost(list){
      const row=rows[list.length-1];row.tried++;
      const units=[],owner=[];
      for(const [i,group] of list.entries()){
        for(const m of pieces[group]){
          if(!can[m]){
            if(row.trials)row.trials.push({first:list.map(a=>bits(count,a)),blocked:bits(n,m),
              reason:r.bad?.findIndex(g=>(g.mask&m)===g.mask)});
            return;
          }
          units.push(m);owner.push(i);
        }
      }
      row.possible++;
      let forced=true;
      for(let i=0;i<units.length&&forced;i++)for(let j=0;j<i;j++){
        if(owner[i]!==owner[j]&&can[units[i]|units[j]]){forced=false;break}
      }
      if(forced)row.forced++;
      // No staged rule can improve on joint access to X and Y.
      if(!row.trials&&row.least===r.joint.count)return;
      const division=divide(units,can);
      const e={first:list.map(m=>bits(count,m)),second:division.map(m=>bits(n,m)),forced};
      if(row.trials)row.trials.push(e);
      if(row.least!==null&&division.length>=row.least)return;
      row.least=division.length;
      row.example=e;
    }
    // Enumerate unordered partitions once, using the block containing
    // the first remaining value to break the label symmetry.
    function part(left,groups){
      if(!left){cost(groups);return}
      const head=lowbit(left);
      for(let m=left;m;m=(m-1)&left)if(m&head)part(left^m,[...groups,m]);
    }
    part((1<<count)-1,[]);
    const first=rows.find(s=>s.possible);
    if(!first||rows.at(-1).least!==r.joint.count)throw Error('Keeping X must allow joint access');
    for(const s of rows)for(const e of s.trials||[s.example]){
      if(!e||e.blocked)continue;
      const index=pairs.map(({id,x,y})=>({first:e.first.findIndex(g=>g.includes(x)),y,
        second:e.second.findIndex(g=>g.includes(id)),id}));
      const mapping=new Map();
      for(const item of index){
        const label=JSON.stringify([item.first,item.y]);
        if(mapping.has(label)&&mapping.get(label).second!==item.second)throw Error('The second process looked back');
        if(!mapping.has(label))mapping.set(label,{first:item.first,y:item.y,second:item.second,types:[]});
        mapping.get(label).types.push(item.id);
      }
      e.update=[...mapping.values()];
      e.readers=e.second.map(group=>h.uses.map(use=>{
        const ids=group.flatMap(i=>r.types[i].rows);
        const plan=P.tree(data,use,ids,h.after,h.budget);
        if(plan.state==='blocked')throw Error('The proposed second message cannot be used');
        return {use,plan};
      }));
    }
    return {field,later,xs,rows,first:first.firstCount,second:r.joint.count,
      together:first.least===r.joint.count,secondAtFirst:first.least,
      firstAtSecond:rows.find(s=>s.least===r.joint.count).firstCount};
  }
  function compare(r,h,data,P){
    if(h.before.length<2)return {state:'one'};
    if(r.types.length>9)return {state:'limit'};
    const can=permissions(r);
    return {state:'checked',orders:h.before.map(key=>order(r,h,key,can,data,P))};
  }
  // A separate proof, for a position, an arbitrary row of bits, then
  // the same position. The row of bits is read as a single middle input.
  function returning(n,m){
    if(!Number.isInteger(n)||n<1||n>1000000||!Number.isInteger(m)||m<1||m>1000000)
      throw Error('Use whole numbers from 1 to 1,000,000.');
    const size=Math.ceil(n/m);
    return {largest:size,second:size<=40?String(2**size):'2^'+size};
  }
  // Which way can we recode? Preserving an old code asks for old(new).
  // Using only what survived asks for new(old). Access to the original
  // input opens a third comparison. Count old groups split by a redesign.
  function redesign(r,old){
    const n=r.types.length,groups=old.parts.map(g=>g.old);
    let fromOld=null;
    const mask=g=>g.reduce((m,i)=>m|(1<<i),0);
    if(!old.lost.length){
      if(r.method==='common')fromOld=r.joint.parts;
      else fromOld=divide(groups.map(mask),permissions(r)).map(m=>bits(n,m));
    }
    let forced=groups.map((_,i)=>i),number=0;
    // Keep a witness for every combination of costs among smallest rules.
    // Minima taken separately need not belong to any single procedure.
    const variants=new Map();
    function assess(parts){
      const ids=Array(n);parts.forEach((g,j)=>g.forEach(i=>{ids[i]=j}));
      const counts=groups.map(g=>new Set(g.map(i=>ids[i])).size);
      const changed=counts.flatMap((x,i)=>x>1?[i]:[]);
      const side=Math.max(...counts);
      forced=forced.filter(i=>counts[i]>1);number++;
      const k=changed.length+','+side;
      if(!variants.has(k))variants.set(k,{parts,split:changed,labels:side,ways:0});
      ++variants.get(k).ways;
    }
    if(r.method==='common')assess(r.joint.parts);
    else{
      const cost=r.joint.counts;
      function best(left,parts){
        if(!left){assess(parts);return}
        for(let g=left;g;g=(g-1)&left)
          if((g&lowbit(left))&&cost[g]===1&&cost[left^g]+1===cost[left])
            best(left^g,[...parts,bits(n,g)]);
      }
      best((1<<n)-1,[]);
    }
    const costs=[...variants.values()].sort((a,b)=>a.split.length-b.split.length||a.labels-b.labels);
    const alternatives=costs.filter((v,i)=>!costs.slice(0,i).some(w=>w.labels<=v.labels));
    return {fromOld,smallest:r.joint.count,number,minimal:alternatives[0],extra:alternatives.at(-1),
      forced,alternatives,examples:costs,costs:costs.map(v=>[v.split.length,v.labels,v.ways])};
  }
  return {compare,returning,redesign};
})();
if(typeof module!=='undefined')module.exports=Stages;
