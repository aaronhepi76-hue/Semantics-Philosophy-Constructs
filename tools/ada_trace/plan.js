/* One examiner consulting a finite, static record. No Ada rules are applied. */
'use strict';
const Plan=(()=>{
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const raw=(c,row,key)=>c.rows[row].cells[key].v;
  // At most three successive consultations. A displayed value is not given
  // merely because the analyst knows which row is the actual one.
  function solve(T,c,q){
    T.validate(c,q);
    if(c.modes)return {state:'unavailable'};
    const initial=T.infer(c,q);
    const ids=initial.active;
    if(ids.length<2)return {state:'empty'};
    const fail=initial.conflicts[0];
    if(fail)return {state:'conflict',pair:[fail.i,fail.j]};
    if(ids.some(i=>[q.target,...q.view].some(k=>q.hide.includes(i+'.'+k))))
      return {state:'open'};
    const early=k=>q.early.includes(k);
    const ways=T.minimal(c,q,q.view);
    const eligible=ways.filter(s=>s.filter(early).length<=1).map(a=>[...a].sort((x,y)=>Number(early(y))-Number(early(x))));
    const fixed=eligible.find(row=>row.length<=q.reads);
    const plan=tree(c,q.target,ids,fixed??q.view,q.reads,q.early,!!fixed);
    if(fixed&&plan.state==='blocked')throw Error('Fixed strategy was incorrectly ruled out');
    return {state:fixed?'fixed':plan.state==='blocked'?'blocked':'adaptive',
      separate:ways.length>0,fixed:fixed??null,plan,ways,eligible};
  }
  function tree(c,goal,ids,fields,budget,expires=[],fixed=false){
    const target=i=>raw(c,i,goal);
    const early=k=>expires.includes(k);
    const response=(group,field)=>{
      const groups=new Map();
      for(const i of group){
        const name=JSON.stringify(raw(c,i,field));
        if(!groups.has(name))groups.set(name,[]);
        groups.get(name).push(i);
      }
      return groups;
    };
    function visit(group,remaining,time){
      const i=group[0],j=group.find(x=>!same(target(x),target(i)));
      if(j===undefined)return {state:'settled',result:target(i),rows:group};
      if(!remaining.length||time===0)
        return {state:'blocked',pair:[i,j],cause:time===0?'limit':'expired'};
      const reasons=[];
      for(const k of (fixed?remaining.slice(0,1):remaining)){
        const next=remaining.filter(f=>f!==k&&!early(f));
        const answers=[];
        const branches=response(group,k);
        for(const [code,branch] of branches){
          const step=visit(branch,next,time-1);
          if(step.state==='blocked'){
            reasons.push({field:k,value:JSON.parse(code),step});
            break;
          }
          answers.push({value:JSON.parse(code),step});
        }
        if(answers.length===branches.size)
          return {state:'read',field:k,answers};
      }
      return {state:'blocked',reasons};
    }
    return visit(ids,fields,budget);
  }
  // Extend the exact decisions displayed, including early stops, freely
  // choosing a continuation only after an answer never seen before.
  function extend(T,c,q){
    T.validate(c,q);
    if(!q.skip.length||c.modes)return {state:'inapplicable'};
    const current=solve(T,c,q),full=solve(T,c,{...q,skip:[]});
    const result={state:full.state,original:current.state};
    if(!['adaptive','fixed'].includes(current.state))return result;
    if(c.rows.some((r,i)=>[...q.view,q.target].some(k=>q.hide.includes(i+'.'+k))))
      return {...result,held:{state:full.state==='conflict'?'conflict':'open'}};
    function reuse(step,group,fields,time){
      if(step.state==='settled'){
        const bad=group.find(i=>!same(raw(c,i,q.target),step.result));
        if(bad!==undefined)return {state:'conflict',pair:[step.rows[0],bad],cause:'settled'};
        return {state:'fits'};
      }
      const remaining=fields.filter(k=>k!==step.field&&!q.early.includes(k));
      const observed=new Map();
      for(const i of group){
        const k=JSON.stringify(raw(c,i,step.field));
        if(!observed.has(k))observed.set(k,[]);
        observed.get(k).push(i);
      }
      for(const [key,ids] of observed){
        const old=step.answers.find(s=>JSON.stringify(s.value)===key);
        if(old){
          const res=reuse(old.step,ids,remaining,time-1);if(res.state==='conflict')return res;
        }else{
          const next=tree(c,q.target,ids,remaining,time-1);
          if(next.state==='blocked')return {state:'conflict',cause:'new reply',rows:ids};
        }
      }
      return {state:'fits'};
    }
    result.held=reuse(current.plan,c.rows.map((r,i)=>i),q.view,q.reads);
    if(result.held.state==='fits'&&!['adaptive','fixed'].includes(full.state))
      throw Error('An extended plan cannot be stronger than a new one');
    return result;
  }
  return {solve,tree,extend};
})();
if(typeof module!=='undefined')module.exports=Plan;
