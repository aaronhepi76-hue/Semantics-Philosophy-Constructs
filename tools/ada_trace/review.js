/* Revisit only named public assertions. A user's current question is never a premise. */
'use strict';
const Review=(()=>{
  const T=typeof module==='undefined'?Trace:require('./reason.js');
  const age=typeof module==='undefined'?AgeCheck:require('./age-check.js');
  const ask=typeof module==='undefined'?AskReader:require('./ask-reader.js');
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const need=(test,msg)=>{if(!test)throw Error(msg)};
  const names=['Three slots','Two slots','Fixed at 4','Fixed at 5'];
  const routes=a=>[a.change.uses.second,a.change.uses.first,...a.change.uses.fixedRoutes];

  // The live button and the check use the same selection. At one step there
  // can be two first changes of the same slot, so age is part of the address.
  function pick(a,route,step,slot,age){
    return routes(a)[route].ever.find(t=>t.first===step&&t.slot+1===slot&&t.k+1===age);
  }
  function pair(a,t){
    return [t.x,t.y].map(x=>a.records[x].table[t.k][0]);
  }

  function registry(ed){
    const r=ed.review,claims=Object.create(null);
    need(r?.format==='trace-claims-1','Missing claim register');
    function add(id,{title,study,depends}){
      need(/^[a-z][a-z0-9-]*$/.test(id)&&!claims[id]&&Object.hasOwn(ed.index,study)
            &&typeof title==='string'&&title&&Array.isArray(depends),'Invalid claim '+id);
      claims[id]={title,study,depends};
    }
    for(const [id,c] of Object.entries(r.cases)){
      need(['fits','conflict'].includes(c.expected),'Unspecified expectation for '+id);
      add(id,c);
      c.checks.forEach((s,i)=>add(id+'-'+(i+1),{title:s.label,study:c.study,depends:[]}));
    }
    for(const [id,c] of Object.entries(r.conclusions))add(id,c);
    const checked=new Set(),here=new Set();
    function verify(k){
      if(checked.has(k))return;
      need(claims[k]&&!here.has(k),'Unknown or circular premise '+k);
      here.add(k);claims[k].depends.forEach(verify);here.delete(k);checked.add(k);
    }
    Object.keys(claims).forEach(verify);
    need(r.requests.length===15&&r.requests.every(row=>row.length===6&&row.every(Number.isInteger))
         &&new Set(r.requests.map(row=>row.slice(0,4).join('/'))).size===15,'Incomplete request list');
    return claims;
  }

  // One shortest reason per affected conclusion. Multiple independent findings
  // have separate paths. Study links alone never make a conclusion depend on one.
  function consequences(claims,start){
    const reached=new Map([[start,[start]]]);
    for(const [k,path] of reached)for(const [next,c] of Object.entries(claims)){
      if(c.depends.includes(k)&&!reached.has(next))reached.set(next,[...path,next]);
    }
    reached.delete(start);
    return [...reached].map(([id,path])=>({id,...claims[id],path}));
  }
  function scan(ed){
    const claims=registry(ed),r=ed.review,findings=[],seen=new Set();
    function check(id,expected,actual,details=[],unavailable=false){
      need(claims[id]&&!seen.has(id),'Unknown or repeated review '+id);seen.add(id);
      if(expected===actual&&!unavailable)return;
      findings.push({id,...claims[id],kind:unavailable?'unavailable':'disagrees',
        expected,actual,details,affected:consequences(claims,id)});
    }
    const describe=x=>x.key?x.key+' = '+JSON.stringify(x.cell.v):JSON.stringify(x.cell.v);
    for(const [id,pin] of Object.entries(r.cases)){
      const matches=ed.cases.filter(c=>c.id===id&&!c.custom),c=matches[0];
      const missing=matches.length!==1||pin.study!==c.study||!same(c.rows.map(x=>x.name),pin.rows);
      if(missing){
        check(id,pin.expected,'Case, study or row identities changed',[],true);
        pin.checks.forEach((_,i)=>check(id+'-'+(i+1),'fits','Case or rows unavailable',[],true));
        continue;
      }
      try{
        const q=T.blank(c);
        const reset=['view','target','mode','skip'].some(k=>!same(q[k],pin[k]))||
          !same(c.modes?.[q.mode]?.groups,pin.groups)||q.hide.length||q.withhold.length;
        if(reset)check(id,pin.expected,'The starting question changed',[],true);
        else{
          const a=c.modes?T.policy(c,q):T.infer(c,q);
          const details=[q.mode+' · '+q.view.join(', ')+' → '+q.target+' · '+(c.rows.length-q.skip.length)+' rows'];
          const pair=a.conflicts?.[0];
          if(pair&&a.state!==pin.expected)details.push('Rows '+c.rows[pair.i].name+' and '+c.rows[pair.j].name);
          check(id,pin.expected,a.state,details,a.state==='open');
        }
      }catch(e){if(seen.has(id))throw e;check(id,pin.expected,'Question unavailable',[],true)}
      pin.checks.forEach((s,i)=>{
        const code=id+'-'+(i+1),now=c.checks[i];
        if(now?.label!==s.label||!same(now.tests,s.tests)){
          check(code,'fits','Recorded comparison changed',[],true);return;
        }
        try{
          // The stated record checks cover the whole case, including the
          // three extensions deliberately left out of the first access question.
          const a=T.audit({...c,checks:[now]},{...T.blank(c),skip:[]})[0];
          const details=a.tests.filter(t=>!t.value).map(t=>describe(t.left)+' '+t.op+' '+describe(t.right));
          check(code,'fits',a.state,details,a.state==='open');
        }catch(e){if(seen.has(code))throw e;check(code,'fits','Recorded evidence unavailable',[],true)}
      });
    }

    const labels={'reply-count':'3, 4, 4, 4','line-table':'15 matching entries','line-choice':'15 matching selections'};
    try{
      const a=age.verify(ed.cases.find(c=>c.id==='uses'&&!c.custom)).revised;
      const counts=routes(a).map(v=>v.ever.length);
      check('reply-count',labels['reply-count'],counts.join(', '));
      function compare(id,read,unit){
        const details=[];
        for(const [route,step,slot,k,old,now] of r.requests){
          const key=[names[route],step,slot,k],got=read(route,key),expected=[k,old,now];
          const show=x=>x?'age '+x[0]+' ('+x[1]+' → '+x[2]+')':'no selection';
          if(!same(got,expected))details.push(key[0]+' · step '+step+' · slot '+slot+
              ' · expected '+show(expected)+', got '+show(got));
        }
        check(id,labels[id],(15-details.length)+' matching '+unit,details);
      }
      try{
        const table=ask.requests(a);
        compare('line-table',(_,key)=>{
          const row=table.find(q=>same(q.key,key));
          return row&&[row.old.l,row.old.lines[0],row.now.lines[0]];
        },'entries');
      }catch(e){if(seen.has('line-table'))throw e;check('line-table',labels['line-table'],'Cannot read comparison table',[],true)}
      compare('line-choice',(route,[,step,slot,k])=>{
        const t=pick(a,route,step,slot,k);
        if(!t)return;
        return [t.k+1,...pair(a,t).map(x=>x.lines[0])];
      },'selections');
    }catch(e){
      for(const [id,label] of Object.entries(labels))if(!seen.has(id))check(id,label,'Route evidence unavailable',[],true);
    }
    for(const [id,c] of Object.entries(claims))need(seen.has(id)||c.depends.length,'Unchecked premise '+id);
    return {format:'trace-review-1',edition:ed.edition,checked:seen.size,claims,findings};
  }
  function receipt(report){
    return {format:'trace-notice-1',edition:report.edition,flags:report.findings.map(x=>x.id)};
  }
  return {pick,pair,scan,receipt};
})();
if(typeof module!=='undefined'){
  module.exports=Review;
  if(require.main===module){
    const ed=JSON.parse(require('fs').readFileSync(0,'utf8'));
    process.stdout.write(JSON.stringify(Review.scan(ed))+'\n');
  }
}
