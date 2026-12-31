/* Keep an old message recoverable, or just keep its earlier use?
   Applies to a successful Keep result, with the same data and access. */
'use strict';
const Refine=(()=>{
  function compare(r){
    if(r.state!=='fits'||r.separate.length<2)return [];
    if(r.method==='common'){
      // Identical late possibilities mean there is exactly one smallest
      // division for each set of required uses, up to renaming.
      return r.separate.map(s=>{
        const choice={parts:s.parts.map(old=>({old,sub:r.joint.parts.filter(g=>old.includes(g[0]))})),count:r.joint.count};
        return {use:s.use,oldCount:s.count,best:choice,worst:choice};
      });
    }
    const all=(1<<r.types.length)-1,newCost=r.joint.counts;
    const members=g=>r.types.map((_,i)=>i).filter(i=>g&(1<<i));
    function choices(cost,m){
      const good=[];
      for(let g=m;g;g=(g-1)&m)
        if((g&(m&-m))&&cost[g]===1&&1+cost[m^g]===cost[m])good.push(g);
      return good;
    }
    const subdivide=m=>{
      const parts=[];
      while(m){const g=choices(newCost,m)[0];parts.push(members(g));m^=g}
      return parts;
    };
    return r.separate.map(s=>{
      const low=[0],high=[0],first=[0],last=[0];
      for(let m=1;m<=all;m++){
        low.push(Infinity);high.push(-1);first.push(0);last.push(0);
        for(const g of choices(s.counts,m)){
          const a=newCost[g]+low[m^g],b=newCost[g]+high[m^g];
          if(a<low[m]){low[m]=a;first[m]=g}
          if(b>high[m]){high[m]=b;last[m]=g}
        }
        if(!first[m]||!last[m])throw Error('No witness to an earlier division');
      }
      const exhibit=(cost,steps)=>{
        const parts=[];
        for(let m=all;m;m^=steps[m])parts.push({old:members(steps[m]),sub:subdivide(steps[m])});
        return {count:cost[all],parts};
      };
      return {use:s.use,oldCount:s.count,best:exhibit(low,first),worst:exhibit(high,last)};
    });
  }
  // This optional field names the actual old message. Its values are
  // supplied constraints and never offered as extra readings.
  function fixed(r,data,h){
    if(!h.legacy||r.state!=='fits')return;
    const byLabel=new Map();
    for(const [i,t] of r.types.entries()){
      const value=j=>data.rows[j].cells[h.legacy].v;
      const first=t.rows[0],label=value(first),key=JSON.stringify(label);
      const diff=t.rows.find(j=>JSON.stringify(value(j))!==key);
      if(diff!==undefined)return {state:'invalid',pair:[first,diff]};
      if(!byLabel.has(key))byLabel.set(key,{old:[],label});
      byLabel.get(key).old.push(i);
    }
    function split(old,goal){
      if(r.method==='common')return goal.parts.map(part=>part.filter(i=>old.includes(i))).filter(g=>g.length);
      let m=old.reduce((b,i)=>b|(1<<i),0);
      const groups=[];
      while(m){
        let g=m;
        for(;g;g=(g-1)&m)if((g&(m&-m))&&goal.counts[g]===1&&1+goal.counts[m^g]===goal.counts[m])break;
        if(!g)throw Error('The old group cannot be subdivided');
        groups.push(old.filter(i=>g&(1<<i)));
        m^=g;
      }
      return groups;
    }
    const parts=[...byLabel.values()].map(({old,label})=>({old,label,sub:split(old,r.joint)}));
    const lost=r.separate.filter(s=>parts.some(p=>split(p.old,s).length>1)).map(s=>s.use);
    return {state:'checked',count:parts.reduce((x,p)=>x+p.sub.length,0),parts,lost};
  }
  return {compare,fixed};
})();
if(typeof module!=='undefined')module.exports=Refine;
