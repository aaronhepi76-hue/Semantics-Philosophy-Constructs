/* Missing entries in an examiner's table. No transitions of Ada. */
'use strict';
const Gaps=(()=>{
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
    const address=(i,k)=>{
      const x=c.rows[i].cells[k];
      return encode([x.src,x.ptr,x.op]);
    };
    const sources=new Map();
    for(const i of active)for(const k of fields){
      const id=address(i,k);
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
      opts[1].premise='Permit the west-together flag to disagree with the list defining it. These alternatives deliberately ignore its definition.';
    }
    if(c.id==='camera'&&gaps.every(g=>g.k==='possible')&&active.every(i=>!q.hide.includes(i+'.shift'))){
      opts.unshift({mode:'shift',label:'Respect the definition of a usable change',
        premise:'With four available sites a nonuniform change is usable after dark. This calculation grants the examiner each visible strength change.'});
      opts[1].premise='Allow the usable flag to vary independently of the shifts that define it. This relaxes the original definition.';
    }
    return opts.map(opt=>{
      let fail='';
      const domains={},reuse={};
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
          if(!range)fail='No range is specified for “'+c.columns[g.k]+'”.';
          else domains[g.key]=range;
        }
        if(opt.mode==='shared'){
          for(const set of repeated){
            const visible=set.find(g=>!q.hide.includes(g.key));
            const group=set.filter(g=>q.hide.includes(g.key));
            const id=group[0].key;
            if(visible)domains[id]=[c.rows[visible.i].cells[visible.k].v];
            for(const g of group.slice(1)){
              reuse[g.key]=id;delete domains[g.key];
            }
          }
        }
        if(opt.mode==='three'&&active.some(i=>!q.hide.includes(i+'.register')&&![null,4,7].includes(c.rows[i].cells.register.v)))
          return {...opt,state:'inconsistent',why:'A visible reference lies outside the stated range.'};
      }
      if(fail)return {...opt,state:'unknown',why:fail};
      const rows=active.map(i=>({i,cells:Object.fromEntries([...q.view,q.target].map(k=>
        [k,q.hide.includes(i+'.'+k)?{gap:reuse[i+'.'+k]||i+'.'+k}:{value:c.rows[i].cells[k].v}]))}));
      return {...opt,domains,reuse,...solve(rows,q.view,q.target,domains)};
    });
  }
  // Closed list of admissible values for each gap. A gap may appear repeatedly
  // in the table. Equal IDs then require the same value across those cells.
  function solve(rows,view,target,domains){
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
  return {solve,options};
})();
if(typeof module!=='undefined')module.exports=Gaps;
