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
    const hidden=new Set(q.hide),missing=(i,k)=>hidden.has(i+'.'+k)||!!c.rows[i].cells[k].issue;
    const complete=q.view.filter(k=>!ids.some(i=>missing(i,k)));
    const masked=complete.length!==q.view.length||ids.some(i=>missing(i,q.target));
    const early=k=>q.early.includes(k);
    const ways=T.minimal(c,q,complete);
    const eligible=ways.filter(s=>s.filter(early).length<=1).map(a=>[...a].sort((x,y)=>Number(early(y))-Number(early(x))));
    const fixed=eligible.find(row=>row.length<=q.reads);
    const plan=fixed?tree(c,q.target,ids,fixed,q.reads,q.early,true):
      inspect(c,q.target,ids,q.view,q.reads,q.early,missing);
    if(plan.state==='open')return {state:'open',masked};
    if(fixed&&plan.state==='blocked')throw Error('Fixed strategy was incorrectly ruled out');
    return {state:fixed?'fixed':plan.state==='blocked'?'blocked':'adaptive',
      masked,separate:ways.length>0,fixed:fixed??null,plan,ways,eligible};
  }
  // Lower and upper checks. For a positive answer, never read a hidden
  // cell on a reached branch. To refute every possible plan, allow a
  // missing input to give away the entire row when read. Even then each
  // first choice must have a failing branch made of visible replies.
  function inspect(c,goal,ids,fields,time,expires,missing){
    const known=ids.filter(i=>!missing(i,goal));
    if(!known.length)return {state:'open'};
    if(known.length===ids.length){
      const good=tree(c,goal,ids,fields,time,expires,false,missing);
      if(good.state!=='blocked')return good;
      if(!fields.some(k=>ids.some(i=>missing(i,k))))return good;
    }
    const easier=tree(c,goal,known,fields,time,expires,false,missing,true);
    return easier.state==='blocked'?easier:{state:'open'};
  }
  function tree(c,goal,ids,fields,budget,expires=[],fixed=false,missing=null,gift=false){
    const target=i=>raw(c,i,goal);
    const early=k=>expires.includes(k);
    const response=(group,field)=>{
      const groups=new Map();
      for(const i of group){
        if(missing?.(i,field))continue;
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
        if(!gift&&missing&&group.some(i=>missing(i,k)))continue;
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
    const result={state:full.state,original:current.state,masked:!!full.masked};
    if(!['adaptive','fixed'].includes(current.state))return result;
    const hidden=new Set(q.hide),missing=(i,k)=>hidden.has(i+'.'+k)||!!c.rows[i].cells[k].issue;
    function reuse(step,group,fields,time){
      if(step.state==='settled'){
        const bad=group.find(i=>!missing(i,q.target)&&!same(raw(c,i,q.target),step.result));
        if(bad!==undefined)return {state:'conflict',pair:[step.rows[0],bad],cause:'settled'};
        return {state:group.some(i=>missing(i,q.target))?'open':'fits'};
      }
      const remaining=fields.filter(k=>k!==step.field&&!q.early.includes(k));
      const observed=new Map();
      let uncertain=false;
      for(const i of group){
        if(missing(i,step.field)){uncertain=true;continue}
        const k=JSON.stringify(raw(c,i,step.field));
        if(!observed.has(k))observed.set(k,[]);
        observed.get(k).push(i);
      }
      for(const [key,ids] of observed){
        const old=step.answers.find(s=>JSON.stringify(s.value)===key);
        if(old){
          const res=reuse(old.step,ids,remaining,time-1);
          if(res.state==='conflict')return res;
          if(res.state==='open')uncertain=true;
        }else{
          const next=inspect(c,q.target,ids,remaining,time-1,[],missing);
          if(next.state==='open')uncertain=true;
          if(next.state==='blocked')return {state:'conflict',cause:'new reply',rows:ids};
        }
      }
      return {state:uncertain?'open':'fits'};
    }
    result.held=reuse(current.plan,c.rows.map((r,i)=>i),q.view,q.reads);
    if(['blocked','conflict'].includes(full.state)&&result.held.state==='open')result.held={state:'conflict'};
    if(result.held.state==='fits'&&!['adaptive','fixed'].includes(full.state))
      throw Error('An extended plan cannot be stronger than a new one');
    return result;
  }
  return {solve,tree,extend};
})();
if(typeof module!=='undefined')module.exports=Plan;
