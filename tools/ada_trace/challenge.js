/* Restore excluded requirements while preserving the exact masks and question. */
'use strict';
const Challenge=(()=>{
  const key=r=>JSON.stringify([r.part,r.values]);
  // Freeze exactly the private settings in an exhibited witness. New local
  // records are free. Enumerate the remaining switches in the four-row proof.
  function extend(a,b){
    const chosen=new Map(a.variables.map((r,i)=>[key(r),a.settings[i]]));
    const locked=b.variables.map(r=>chosen.get(key(r)));
    const count=locked.filter(v=>v===undefined).length;
    if(count>12)return {state:'limit'};
    for(let candidate=0;candidate<2**count;candidate++){
      let t=candidate;
      const settings=locked.map(v=>{if(v!==undefined)return v;const bit=t%2;t>>=1;return bit});
      if(b.equations.every(row=>row.bits.reduce((v,i)=>v^settings[i],0)===row.result)){
        return {state:b.unknown.length?'open':'fits',settings};
      }
    }
    return {state:'conflict'};
  }
  function widen(T,c,q){
    T.validate(c,q);
    const current=c.modes?T.policy(c,q):T.infer(c,q);
    if(!q.skip.length||!['fits','constant'].includes(current.state))
      return {state:'inapplicable',current:current.state};
    const expanded={...q,skip:[]};
    const original=new Set(current.active);
    const full=c.modes?T.policy(c,expanded):T.infer(c,expanded);
    const res={state:full.state,original:current.state,restored:q.skip.length};
    if(!c.modes){
      if(full.conflicts.length){
        let winner;
        for(const pair of full.conflicts){
          const ids=[pair.i,pair.j],added=ids.filter(i=>!original.has(i));
          if(!winner||winner.added.length>added.length)winner={ids,added};
          if(added.length===1)break;
        }
        res.witness=winner;
      }
      if(current.state==='constant'){
        const base=current.active[0];
        const r=full.pairs.find(p=>p.req&&(p.i===base||p.j===base));
        res.sameConstant=r?{state:'conflict',rows:[r.i,r.j]}:{state:full.missing.length?'open':'fits'};
      }
      res.missingTargets=full.missing.length;
    }else{
      res.sameSettings=extend(current,full);
      if(full.state==='conflict'){
        if(q.skip.length>12)return {...res,witness:{ids:full.certificate,added:full.certificate.filter(i=>!original.has(i)),smallest:false}};
        let winner;
        for(let m=1;m<2**q.skip.length;m++){
          const selected=q.skip.filter((_,i)=>m&(1<<i));
          if(winner&&selected.length>=winner.added.length)continue;
          const take=T.policy(c,{...q,skip:q.skip.filter(k=>!selected.includes(k))});
          if(take.state==='conflict')winner={ids:take.certificate,added:selected};
        }
        res.witness=winner;
      }
    }
    return res;
  }
  return {widen};
})();
if(typeof module!=='undefined')module.exports=Challenge;
