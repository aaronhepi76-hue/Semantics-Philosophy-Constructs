/* Missing entries in an examiner's table. No transitions of Ada. */
'use strict';
const Gaps=(()=>{
  const records=typeof module==='undefined'?Readings:require('./readings.js');
  const E=typeof module==='undefined'?Equality:require('./equality.js');
  const encode=JSON.stringify;
  const equal=(a,b)=>encode(a)===encode(b);
  const own=(obj,key)=>Object.prototype.hasOwnProperty.call(obj,key);
  function options(c,q){
    if(!c.domains||c.modes)return [];
    const active=c.rows.map((_,i)=>i).filter(i=>!q.skip.includes(i));
    const gaps=active.flatMap(i=>[...q.view,q.target].filter(k=>q.hide.includes(i+'.'+k)).map(k=>({i,k,key:i+'.'+k})));
    if(!gaps.length||active.length<2)return [];
    const opts=[{label:c.id==='rail'?'Allow all seven positions and no reference':'Fill the selected gaps independently',
      premise:c.id==='rail'?'Each hidden reference may take any installed slot or no entry. The selector law is set aside.':
        'Each blank can take any of its listed values independently. This permits tables that a real machine might never produce.',
      mode:'free'}];
    if(c.id==='rail'&&gaps.every(o=>o.k==='register')){
      opts.push({label:'Keep only 4, 7 and no reference',
          premise:'Keep just the three possible messages for this exercise. The individual assignments remain free. This range is an extra assumption.',
          mode:'three'});
      opts.push({label:'Require the selector to be obeyed',
          premise:'A sole entry must be sent. Every other offered list here sends no reference. Transfer is assumed faithful. This uses visible offers and the supplied rule.',
          mode:'selector'});
    }
    // Only the same source entry under the very same projection is a copy.
    // Reused displays must not silently create two independent observations.
    const fields=[...q.view,q.target];
    if(active.some(i=>fields.some(k=>!q.hide.includes(i+'.'+k)&&records.issue(c,i,k))))
      return [{mode:'unavailable',label:'Check the source',premise:'A selected reading could not be extracted.',
        state:'unknown',why:'Withhold it explicitly to consider hypothetical replacements.'}];
    const address=(i,k)=>{
      const x=c.rows[i].cells[k];
      const tuple=[x.src,x.ptr,x.op];
      return tuple.every(v=>typeof v==='string'&&v.trim())?encode(tuple):null;
    };
    const sources=new Map();
    for(const i of active)for(const k of fields){
      const id=address(i,k);
      if(id===null)continue;
      if(!sources.has(id))sources.set(id,[]);
      sources.get(id).push({i,k,key:i+'.'+k});
    }
    const repeated=[...sources.values()].filter(set=>set.length>1&&set.some(g=>q.hide.includes(g.key)));
    if(repeated.length){
      opts.unshift({mode:'shared',label:'Keep copies of one source together',
          premise:'Several cells reproduce the same reading. Give them one common value. A visible copy fixes any hidden copies of that reading.'});
      opts[1].premise='The same source can occur more than once here. For comparison only, let its copies disagree. The results allow fillings that contradict the archive.';
      opts[1].label='Treat copies as independent entries';
    }
    if(c.id==='movement'&&gaps.every(g=>g.k==='ww')&&active.every(i=>!q.hide.includes(i+'.pairs'))){
      opts.unshift({mode:'membership',label:'Respect the definition of the movement pair',
        premise:'West together means WW is present in the saved combination list. This calculation grants the examiner that list.'});
      opts.find(o=>o.mode==='free').premise='Permit the west-together flag to disagree with the list defining it. These alternatives deliberately ignore its definition.';
    }
    if(c.id==='camera'&&gaps.every(g=>g.k==='possible')&&active.every(i=>!q.hide.includes(i+'.shift'))){
      opts.unshift({mode:'shift',label:'Respect the definition of a usable change',
        premise:'With four available sites a nonuniform change is usable after dark. This calculation grants the examiner each visible strength change.'});
      opts.find(o=>o.mode==='free').premise='Allow the usable flag to vary independently of the shifts that define it. This relaxes the original definition.';
    }
    return opts.map(opt=>{
      const domains={},reuse={},copies=[],uncertain=[];
      if(opt.mode==='membership'||opt.mode==='shift'){
        for(const {i,key}of gaps){
          const row=c.rows[i].cells;
          domains[key]=[opt.mode==='membership'?row.pairs.v.includes('WW'):new Set(row.shift.v).size>1];
        }
      }else if(opt.mode==='selector'){
        for(const i of active){
          if(q.hide.includes(i+'.given'))return {...opt,state:'unknown',why:'The rule needs the visible offer for every included row.'};
          const given=c.rows[i].cells.given.v;
          const value=given.length===1?given[0]:null;
          if(!q.hide.includes(i+'.register')&&!equal(c.rows[i].cells.register.v,value))
            return {...opt,state:'inconsistent',why:'The visible entries already violate this assumption.'};
          if(q.hide.includes(i+'.register'))domains[i+'.register']=[value];
        }
      }else{
        for(const g of gaps){
          const range=opt.mode==='three'?[null,4,7]:c.domains[g.k];
          if(range)domains[g.key]=range;
        }
        if(opt.mode==='shared'){
          for(const [source,set] of sources){
            if(set.length<2)continue;
            const visible=set.filter(g=>!q.hide.includes(g.key));
            const group=set.filter(g=>q.hide.includes(g.key));
            let allowed=null;
            for(const g of set)allowed=E.meet(allowed,c.domains[g.k]??null);
            for(const g of visible)allowed=E.meet(allowed,[c.rows[g.i].cells[g.k].v]);
            if(allowed?.length===0)return {...opt,state:'inconsistent',why:'The copies at '+
              set.map(g=>g.key).join(', ')+' have no value in common. Check their visible readings and declared ranges.'};
            if(!group.length)continue;
            const id=group[0].key;
            if(!visible.length&&allowed!==null)
              uncertain.push(...group.filter(g=>c.domains[g.k]==null).map(g=>g.key));
            if(allowed!==null)domains[id]=allowed;
            copies.push({id,keys:set.map(g=>g.key),visible:visible.map(g=>g.key),source:JSON.parse(source)});
            for(const g of group.slice(1)){
              reuse[g.key]=id;delete domains[g.key];
            }
          }
        }
        if(opt.mode==='three'&&active.some(i=>!q.hide.includes(i+'.register')&&![null,4,7].includes(c.rows[i].cells.register.v)))
          return {...opt,state:'inconsistent',why:'A visible reference lies outside the stated range.'};
      }
      const rows=active.map(i=>({i,cells:Object.fromEntries([...q.view,q.target].map(k=>
        [k,q.hide.includes(i+'.'+k)?{gap:reuse[i+'.'+k]||i+'.'+k}:{value:c.rows[i].cells[k].v}]))}));
      return {...opt,domains,reuse,copies,...bounded(reason(rows,q.view,q.target,domains),uncertain)};
    });
  }
  // A known range can bound a shared value. It cannot give a different,
  // previously unspecified entry permission to use that value. Keep a
  // negative result under the relaxation, never its surviving examples.
  function bounded(result,missing){
    if(!missing.length)return result;
    const why='The range for '+missing.join(', ')+' is unknown. The other restrictions can only limit the candidates.';
    if(result.state!=='none')return {state:'unknown',missing,why};
    const {proof,branches}=result;
    const bound=result.count==null?{}:{tested:result.count,failures:result.failures};
    return {state:'none',possible:0,count:null,method:'upper bound',proof,branches,missing,bound,
      why:why+' Even allowing every remaining candidate, no assignment works.'};
  }
  // Check forced equalities even when a range is missing or the search is
  // too large. Keep finite counts separate from conditional deductions.
  function reason(rows,view,target,domains={},visit=null){
    const proof=E.force(rows,view,target,domains);
    const missing=proof.unspecified;
    const result=missing.length?{state:'unknown',why:'No range was supplied for '+missing.join(', ')+'.'}:
      solve(rows,view,target,domains,visit);
    if(proof.refuted){
      if(result.state==='unknown'||result.state==='limit')
        return {state:'none',possible:0,count:null,method:'equality',proof,
          why:missing.length?'The number of possible fillings is unknown. Every filling fails.':
            'The comparison exceeds the search limit. Every filling fails.'};
      if(result.state!=='none')throw Error('Equality proof disagrees with enumeration');
    }
    if(missing.length){
      const cases=split(rows,view,target,domains);
      if(cases)return {state:'none',possible:0,count:null,method:'cases',branches:cases,
        why:'Every choice of the listed values leads to a contradiction. The remaining blanks have no specified range.'};
    }
    return proof.steps.length?{...result,proof}:result;
  }
  // Grant every unspecified blank as many values as needed. If even this
  // relaxation fails on every permitted finite assignment, no restriction
  // of the missing ranges can rescue the rule. One surviving branch alone
  // cannot tell us whether the original unspecified values would suffice.
  function split(rows,view,target,domains){
    const choices=Object.entries(domains).filter(([,d])=>d.length>1);
    const count=choices.reduce((n,[,d])=>n*d.length,1);
    if(count<=1||count>64||count*rows.length**2*(view.length+1)>1600000)return null;
    const cases=[];
    for(let i=0;i<count;i++){
      let j=i;
      const fill=Object.fromEntries(choices.map(([key,values])=>{
        const v=values[j%values.length];j=Math.floor(j/values.length);return [key,v];
      }));
      const restricted=Object.fromEntries(Object.entries(fill).map(([k,v])=>[k,[v]]));
      const proof=E.force(rows,view,target,{...domains,...restricted});
      if(!proof.refuted)return null;
      cases.push({fill,proof});
    }
    return cases;
  }
  // Closed list of admissible values for each gap. A gap may appear repeatedly
  // in the table. Equal IDs then require the same value across those cells.
  function solve(rows,view,target,domains,visit=null){
    const names=Object.keys(domains),ranges=Object.values(domains);
    for(const d of ranges){
      if(!Array.isArray(d)||!d.length||d.length!==new Set(d.map(x=>encode(x))).size)
        throw Error('Specify distinct possible values for each gap');
    }
    for(const row of rows)for(const field of [...view,target]){
      const x=row.cells[field];
      if(!x||own(x,'value')===own(x,'gap')||(own(x,'gap')&&!own(domains,x.gap)))throw Error('Missing range or known value');
    }
    const count=ranges.reduce((x,d)=>x*d.length,1);
    if(count>4096||count*rows.length*rows.length>1600000)return {state:'limit',
        why:'Too many combinations to check here. Restore some cells or restrict the rows.'};
    const overall=new Map(),targets=new Set(),failure=new Map(),sureTargets=new Set();
    const displayed=new Map();
    let possible=0,pass=null,clash=null,across=null,commonPairs=null;
    for(let w=0;w<count;w++){
      let work=w;
      const fill=Object.fromEntries(names.map((id,j)=>{
        const d=ranges[j],v=d[work%d.length];work=Math.floor(work/d.length);return [id,v];
      }));
      const val=x=>own(x,'gap')?fill[x.gap]:x.value;
      const data=rows.map(({i,cells})=>{
        const input=view.map(k=>val(cells[k])),key=encode(input),out=val(cells[target]);
        const record={i,input,out,fill};
        if(!overall.has(key))overall.set(key,record);
        else if(!across&&!equal(overall.get(key).out,out))across=[overall.get(key),record];
        displayed.set(key,input);targets.add(encode(out));
        if(own(cells[target],'value'))sureTargets.add(encode(out));
        return {key,out:encode(out),i};
      });
      const bad=new Set();
      for(const [j,b] of data.entries())for(let k=0;k<j;k++){
        const a=data[k];
        if(a.key===b.key&&a.out!==b.out)bad.add(a.i+','+b.i);
      }
      commonPairs=commonPairs===null?bad:new Set([...commonPairs].filter(k=>bad.has(k)));
      // Only a complete finite search reaches this hook. A worksheet can
      // retain joint possibilities without keeping every completed table.
      if(visit)visit(fill,bad.values().next().value);
      if(!bad.size){
        possible++;
        if(!pass)pass=fill;
      }else{
        const first=[...bad][0];
        failure.set(first,1+(failure.get(first)||0));
        if(!clash)clash={fill,pair:first.split(',').map(Number)};
      }
    }
    const fixed=across===null;
    return {state:!possible?'none':possible<count?'mixed':fixed?'fixed':'varies',count,possible,fixed,
      firstSuccess:pass,firstFailure:clash,across,possibleInputs:displayed.size,
      prescribedOutputs:sureTargets.size,differentOutputs:targets.size,
      unavoidables:[...commonPairs].map(s=>s.split(',').map(Number)),failures:Object.fromEntries(failure)};
  }
  return {solve,reason,options,bounded};
})();
if(typeof module!=='undefined')module.exports=Gaps;
