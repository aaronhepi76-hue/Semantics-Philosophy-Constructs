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
    const plan=tree(c,q.target,ids,q.view,q.reads,q.early);
    if(fixed&&plan.state==='blocked')throw Error('Fixed strategy was incorrectly ruled out');
    return {state:fixed?'fixed':plan.state==='blocked'?'blocked':'adaptive',
      separate:ways.length>0,fixed:fixed??null,plan,ways,eligible};
  }
  function tree(c,goal,ids,fields,budget,expires=[]){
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
      for(const k of remaining){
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
  return {solve,tree};
})();
if(typeof module!=='undefined')module.exports=Plan;
