/* Finite reasoning over the supplied archive. No state transition of Ada runs. */
'use strict';
const Trace=(()=>{
  const own=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const equal=(a,b,key)=>same(a.cells[key].v,b.cells[key].v);
  const need=(ok,msg)=>{if(!ok)throw Error(msg)};
  const blank=c=>({case:c.id,view:[...c.view],target:c.target,hide:[],skip:[]});
  function validate(c,q){
    need(c && c.id===q.case,'Unknown comparison');
    const fields=Object.keys(c.columns);
    for(const k of ['view','hide','skip'])need(Array.isArray(q[k])&&q[k].length===new Set(q[k]).size,'Invalid '+k);
    need(fields.includes(q.target)&&!q.view.includes(q.target),'A result cannot serve as its own input');
    for(const k of q.view)need(fields.includes(k),'Unknown field');
    for(const k of q.skip)need(Number.isInteger(k)&&k>=0&&k<c.rows.length,'Unknown case row');
    for(const k of q.hide)need(typeof k==='string'&&c.rows.some((r,i)=>fields.some(f=>k===i+'.'+f)),'Unknown reading');
  }
  function infer(c,q){
    validate(c,q);
    const active=c.rows.map((r,i)=>i).filter(i=>!q.skip.includes(i));
    const hidden=(i,f)=>q.hide.includes(i+'.'+f);
    const pairs=[],conflicts=[],gaps=[];
    let different=0;
    for(let u=0;u<active.length;u++)for(let w=u+1;w<active.length;w++){
      const i=active[u],j=active[w],a=c.rows[i],b=c.rows[j],unread=k=>hidden(i,k)||hidden(j,k);
      const diff=k=>!unread(k)&&!equal(a,b,k);
      const keys=q.view.filter(diff);
      const unknown=q.view.filter(unread);
      const req=unread(q.target)?null:diff(q.target);
      let status;
      if(req===false)status='same outcome';
      else if(keys.length)status='separated';
      else if(req===null||unknown.length)status='unresolved';
      else status='collision';
      if(req)different++;
      const pair={i,j,keys,unknown,req,status};
      pairs.push(pair);
      if(status==='collision')conflicts.push(pair);
      if(status==='unresolved')gaps.push(pair);
    }
    // A missing target also prevents displaying a complete lookup table.
    const missing=active.filter(i=>hidden(i,q.target));
    const state=conflicts.length?'conflict':!pairs.length?'empty':
        gaps.length||missing.length?'open':different?'fits':'constant';
    return {state,active,pairs,conflicts,gaps,different,missing};
  }
  function minimal(c,q,allowed=Object.keys(c.columns)){
    // For every unequal target pair keep the set of observed differences.
    // A sufficient set must meet all these sets. Unknown cells never count
    // as differences. Obtain the inclusion-minimal sets by successive joins.
    validate(c,q);
    const keys=allowed.filter(k=>k!==q.target);
    const a=infer(c,{...q,view:keys});
    if(!a.pairs.length||a.missing.length)return [];
    const constraints=[...new Set(a.pairs.filter(p=>p.req).map(
       p=>p.keys.reduce((s,k)=>s|(1<<keys.indexOf(k)),0)))];
    let keep=[0];
    for(const bits of constraints){
      if(bits===0)return [];
      const next=new Set();
      for(const mask of keep){
        if(mask&bits)next.add(mask);
        else for(let m=bits;m;m&=m-1)next.add(mask|(m&-m));
      }
      let entries=[...next];
      keep=entries.filter(m=>!entries.some(n=>n!==m && (m&n)===n));
    }
    return keep.map(m=>keys.filter((k,i)=>m&(1<<i))).sort((a,b)=>a.length-b.length);
  }
  function access(c,q){
    const a=c.permissions[q.target];
    if(!a)return {kind:'examiner',note:'No recipient is assigned this question. The comparison is retrospective.'};
    const outside=q.view.filter(k=>a.outside.includes(k));
    const later=q.view.filter(k=>a.later.includes(k));
    return {...a,outside,later,kind:later.length?'later':outside.length?'elsewhere':
          a.permitted.length?'listed':'examiner',localSets:minimal(c,q,a.permitted)};
  }
  return {blank,validate,infer,minimal,access};
})();
if(typeof module!=='undefined')module.exports=Trace;

