/* A message fixed before the use and the late readings are known.
   This is a finite calculation for the examiner. It never runs a model. */
'use strict';
const Carry=(()=>{
  const P=typeof module==='undefined'?Plan:require('./plan.js');
  const stages=typeof module==='undefined'?Stages:require('./stages.js');
  const refine=typeof module==='undefined'?Refine:require('./refine.js');
  const enc=JSON.stringify;
  const same=(x,y)=>enc(x)===enc(y);
  function initial(c){
    return c.modes?null:{legacy:'',...preset(c)};
  }
  function preset(c){
    if(c.modes)return null;
    if(c.defaults)return {...JSON.parse(enc(c.defaults)),legacy:''};
    const is=key=>c.custom&&key===c.template;
    if(is('repair')||is('words')||is('changes'))
      return {before:['f1'],after:['f2'],uses:['f4'],budget:1,full:false,legacy:'f3'};
    if(is('revision'))
      return {before:['f1'],after:['f2'],uses:['f3','f4'],budget:1,full:false};
    if(is('pair'))
      return {before:['f1','f2'],after:['f3','f4','f5','f6','f7','f8'],uses:['f9','f10'],budget:1,full:false};
    if(is('later'))
      return {before:['f1','f2'],after:[],uses:['f3','f4'],budget:1,full:false};
    if(is('seven')||is('repeated'))
      return {before:['f1','f2'],after:['f3'],uses:['f4'],budget:1,full:false};
    if(is('three'))
      return {before:['f1'],after:['f2','f3','f4'],uses:['f5'],budget:1,full:false};
    return {before:c.view.slice(0,1),after:c.view.slice(1),uses:[c.target],budget:1,full:false};
  }
  function validate(c,h){
    if(c.modes){if(h!==null)throw Error('No earlier message in this comparison');return}
    if(!h||!same(Object.keys(h).sort(),['after','before','budget','full','legacy','uses'])||typeof h.legacy!=='string'||
       ![0,1,2,3].includes(h.budget)||typeof h.full!=='boolean'||
       ![h.before,h.after,h.uses].every(Array.isArray)||!h.uses.length||h.uses.length>3)
      throw Error('Invalid message comparison');
    const keys=[...h.before,...h.after,...h.uses,...(h.legacy?[h.legacy]:[])];
    if(keys.length!==new Set(keys).size||!keys.every(k=>Object.keys(c.columns).includes(k)))
      throw Error('Each field must have one role');
    if(h.full&&(h.legacy||!c.whole||!same(h.before,c.defaults.before)||!same(h.after,c.defaults.after)||
                 !h.uses.every(k=>c.defaults.uses.includes(k))))throw Error('Unexpected columns for the full grid');
  }
  function dataset(c,q){
    if(!q.carry.full)return c;
    const rows=c.whole.map(([kept,ageE,ageL,usedE,usedL,lines])=>({
      cells:Object.fromEntries(Object.entries({kept,ageE,ageL,usedE,usedL}).map(([k,v])=>[k,{v}])),
      lines,name:'Line '+lines[0]+(lines.length>1?' and '+(lines.length-1)+' more':'')
    }));
    return {rows,columns:c.columns,id:c.id};
  }
  function base(T,c,q){
    T.validate(c,q);
    if(!q.carry)return {state:'unavailable'};
    const {before,uses,budget,full}=q.carry;
    const after=budget?q.carry.after:[];
    if(full&&(q.skip.length||q.hide.length))return {state:'masked'};
    const data=dataset(c,q);
    const active=data.rows.map((r,i)=>i).filter(i=>!q.skip.includes(i));
    if(!active.length)return {state:'empty'};
    const keys=[...before,...after,...uses];
    if(active.some(i=>keys.some(k=>q.hide.includes(i+'.'+k))))return {state:'open'};
    const value=(i,f)=>data.rows[i].cells[f].v;
    const record=(i,fields)=>fields.map(f=>value(i,f));
    const early=new Map(),types=[];
    for(const i of active){
      const values=record(i,before),key=enc(values);
      if(!early.has(key)){
        const item={values,rows:[]};
        early.set(key,item);types.push(item);
      }
      early.get(key).rows.push(i);
    }
    const indexes=types.map((_,i)=>i),n=types.length;
    const rowsOf=group=>group.flatMap(i=>types[i].rows);
    const output={types,records:active.length,lines:full?data.rows.reduce((a,r)=>a+r.lines.length,0):active.length};
    const tree=(group,use)=>P.tree(data,use,rowsOf(group),after,budget);
    // Each earlier record on its own must at least admit a procedure.
    for(const i of indexes)for(const use of uses){
      const failed=tree([i],use);
      if(failed.state==='blocked')return {state:'impossible',...output,failed,type:i,use};
    }
    const pack=(group,goals)=>({group,readers:goals.map(use=>{
      const plan=tree(group,use);
      if(plan.state==='blocked')throw Error('Invalid common procedure');
      return {use,plan};
    })});
    // When every earlier type occurs with precisely the same late vectors,
    // two unequal answer tables cannot share. Equal ones can share a reader.
    const byLate=types.map(t=>new Map(t.rows.map(i=>[enc(record(i,after)),i])));
    const common=[...byLate[0].keys()].sort();
    if(byLate.every(x=>same([...x.keys()].sort(),common))){
      function aligned(goals){
        const groups=new Map();
        for(const i of indexes){
          const key=enc(common.map(late=>record(byLate[i].get(late),goals)));
          if(!groups.has(key))groups.set(key,[]);
          groups.get(key).push(i);
        }
        const parts=[...groups.values()];
        const differences=[];
        for(const [j,g] of parts.entries())for(const h of parts.slice(0,j)){
          for(const late of common){
            const i=byLate[g[0]].get(late),k=byLate[h[0]].get(late);
            const use=goals.find(x=>!same(value(i,x),value(k,x)));
            if(use!==undefined){differences.push({types:[g[0],h[0]],pair:[i,k],use});break}
          }
        }
        return {count:parts.length,parts,differences};
      }
      const joint=aligned(uses);
      return {state:'fits',...output,method:'common',contexts:common.length,
        separate:uses.map(use=>({use,...aligned([use])})),
        joint,messages:joint.parts.map(group=>pack(group,uses))};
    }
    // Otherwise construct the minimal forbidden groups for each use. A
    // proper subset of a successful group can always reuse its procedure.
    if(n>9||after.length>6)return {state:'limit',...output};
    const all=(1<<n)-1;
    const members=m=>indexes.filter(i=>m&(1<<i));
    const bad=[];
    for(const use of uses){
      const forbidden=[];
      for(let m=1;m<=all;m++){
        if(!(m&(m-1))||forbidden.some(f=>(f&m)===f))continue;
        const group=members(m);
        const failure=tree(group,use);
        if(failure.state==='blocked'){
          forbidden.push(m);
          bad.push({use,mask:m,group,failure});
        }
      }
    }
    function divide(goals){
      const masks=bad.filter(f=>goals.includes(f.use)).map(f=>f.mask);
      const good=[false],count=[0],choice=[0];
      for(let m=1;m<=all;m++){
        good.push(!masks.some(f=>(f&m)===f));
        if(good[m]){count.push(1);choice.push(m);continue}
        let best=n+1,part=0;
        // In any partition some block contains the first remaining type.
        for(let g=m;g;g=(g-1)&m){
          if(good[g]&&(g&(m&-m))&&1+count[m^g]<best){best=1+count[m^g];part=g}
        }
        if(!part)throw Error('No code for an individually feasible case');
        count.push(best);choice.push(part);
      }
      const parts=[];
      for(let m=all;m;m^=choice[m])parts.push(members(choice[m]));
      return {count:count[all],parts,counts:count};
    }
    const joint=divide(uses);
    return {state:'fits',method:'groups',...output,bad,
      separate:uses.map(use=>({use,...divide([use])})),
      joint,messages:joint.parts.map(group=>pack(group,uses))};
  }
  function solve(T,c,q){
    const r=base(T,c,q);
    if(r.state==='fits'){
      r.refinement=refine.compare(r);
      r.stages=stages.compare(r,q.carry,dataset(c,q),P);
      if(q.carry.legacy){
        const f=q.carry.legacy;
        const missing=r.types.some(t=>t.rows.some(i=>q.hide.includes(i+'.'+f)));
        r.old=missing?{state:'open'}:refine.fixed(r,dataset(c,q),q.carry);
        if(r.old.state==='checked'){
          const z=r.old.redesign=stages.redesign(r,r.old);
          // A label is only meaningful with its own late procedure. Generate
          // one for every displayed division, including recoding from old alone.
          const data=dataset(c,q),{after,budget,uses}=q.carry;
          const readers=parts=>parts.map(g=>uses.map(use=>{
            const plan=P.tree(data,use,g.flatMap(i=>r.types[i].rows),after,budget);
            if(plan.state==='blocked')throw Error('The proposed new label has no compatible reader');
            return {use,plan};
          }));
          z.readers=z.examples.map(v=>readers(v.parts));
          z.oldReaders=z.fromOld?readers(z.fromOld):null;
        }
      }
    }
    return r;
  }
  function extend(T,c,q){
    T.validate(c,q);
    if(c.modes||!q.skip.length||q.carry.full)return {state:'inapplicable'};
    const old=solve(T,c,q),next=solve(T,c,{...q,skip:[]});
    return {state:next.state,original:old.state,previousCount:old.joint?.count,
      count:next.joint?.count,oldMessage:next.old};
  }
  return {initial,validate,dataset,solve,extend};
})();
if(typeof module!=='undefined')module.exports=Carry;
