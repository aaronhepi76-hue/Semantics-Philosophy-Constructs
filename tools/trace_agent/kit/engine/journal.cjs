'use strict';
const Trace=require('./reason.js'), Tables=require('./tables.js'), Carry=require('./carry.js'), Plan=require('./plan.js'), Review=require('./review.js');
/* Portable Fable memory. The browser and the command-line reader share these rules.
   The file contains data only. Recompute checks before using the saved expectations. */
const Notebook=(()=>{
  const version='fable-memory-1',modes=['Question','Plan','Keep'],kinds=['Check','Conclusion','Clarification','Note','Fable check'];
  const ok=(test,s)=>{if(!test)throw Error(s)};
  const object=x=>x&&typeof x==='object'&&!Array.isArray(x);
  const own=(x,k)=>Object.prototype.hasOwnProperty.call(x,k);
  function fields(x,names){
    ok(object(x)&&Object.keys(x).sort().join(' ')===names.split(' ').sort().join(' '),'Unexpected or missing fields in memory.');
    for(const k of names.split(' '))ok(own(x,k),'Missing field '+k);
  }
  function string(x,n=4000,empty=false){
    ok(typeof x==='string'&&x.length<=n&&(empty||x.trim().length)&&!(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/.test(x)),'Check for a blank, excessively long or invalid entry.');
    return x;
  }
  const size=x=>new TextEncoder().encode(JSON.stringify(x)).length;
  function fresh(name='My project'){return {format:version,name:string(name,120),events:[]}}
  function calculate(ed,packet,mode){
    ok(modes.includes(mode),'Unknown comparison.');
    ok(object(packet)&&size(packet)<=250000,'Check the saved question size.');
    const subject=packet.case==='custom'?Tables.parse(packet.source):ed.cases.find(x=>x.id===packet.case);
    ok(subject,'The original case is unavailable.');
    const accepted=Trace.open(subject,packet,ed.logic), q=accepted.q;
    ok(!subject.modes||mode==='Question','Only Question applies to the switch case.');
    const a=mode==='Plan'?Plan.solve(Trace,subject,q):mode==='Keep'?Carry.solve(Trace,subject,q):Trace.examine(subject,q);
    let value=a.state;
    if(mode==='Question'&&a.conflicts)value+=' · '+a.conflicts.length+' conflicting '+(a.conflicts.length===1?'pair':'pairs');
    if(mode==='Keep'&&a.joint)value+=' · '+a.joint.count+(a.joint.count===1?' possible message needed':' possible messages needed');
    if(mode==='Keep'&&q.carry.legacy&&a.old)
      value+=' · old summary '+(a.old.state==='checked'?(a.old.lost.length?'loses '+a.old.lost.map(k=>subject.columns[k]||k).join(', '):'suffices'):a.old.state);
    return {subject,accepted,value:mode+' · '+value};
  }
  function actual(d,ed,report){
    if(d.kind==='Check')return calculate(ed,d.packet,d.mode).value;
    if(d.kind==='Fable check'){
      ok(report&&report.checkedIds.includes(d.claim),'The registered check is unavailable.');
      const hit=report.findings.find(f=>f.id===d.claim);
      ok(!hit,hit?hit.title+' · Expected '+hit.expected+'. Found '+hit.actual+'.':'Check unavailable.');
      return 'Matches the registered expectation';
    }
    return '';
  }
  function build(data){
    fields(data,'format name events');string(data.name,120);
    ok(data.format===version&&Array.isArray(data.events)&&data.events.length<=600,'Select a memory file with at most 600 events.');
    ok(size(data)<=6000000,'This memory exceeds 6 MB. Use a new project for additional work.');
    const nodes=Object.create(null), flags=new Map(), stack=[],reviews=[],journal=[];
    let focus=null;
    const known=k=>ok(typeof k==='string'&&own(nodes,k),'Unknown entry '+String(k).slice(0,40));
    function links(arr){
      ok(Array.isArray(arr)&&arr.length<=160&&new Set(arr).size===arr.length,'Check the list of earlier entries.');
      arr.forEach(known);
    }
    function impact(k){known(k);return Review.consequences(nodes,k)}
    function flag(k,reason,root,i){
      known(k);
      const targets=[...(root?[{id:k,path:[k]}]:[]),...impact(k)];
      for(const t of targets){
        const list=flags.get(t.id)||[];
        if(!list.some(x=>x.source===k&&x.reason===reason))list.push({source:k,path:t.path,reason,at:i});
        flags.set(t.id,list);
      }
    }
    function checkStep(s){
      fields(s,'title last next why depends');string(s.title,160);string(s.last);string(s.next);string(s.why,4000,true);links(s.depends);
    }
    for(const [ix,e] of data.events.entries()){
      const n=ix+1;
      ok(e?.n===n,'The event numbers are out of order.');
      string(e.time,36);ok(/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z$/.test(e.time),'Invalid event date.');
      const k=e.id;
      if(e.action==='add'||e.action==='revise'){
        fields(e,'action n time id item reason');
        const d=e.item;
        fields(d,'kind title text depends packet mode claim expected');
        ok(kinds.includes(d.kind),'Invalid record type.');string(d.title,160);
        string(d.text,4000,['Check','Fable check'].includes(d.kind));links(d.depends);
        ok(d.kind==='Check'?(modes.includes(d.mode)&&object(d.packet)):(d.packet===null&&d.mode===''),'Invalid question record.');
        ok(d.kind==='Fable check'?/^[a-z][a-z0-9-]{0,100}$/.test(d.claim):d.claim==='','Invalid registered check.');
        string(d.expected,800,!['Check','Fable check'].includes(d.kind));
        if(e.action==='add'){
          ok(k==='M'+n&&!own(nodes,k)&&e.reason==='','Unexpected entry number.');
        }else{
          known(k);string(e.reason);ok(d.kind===nodes[k].kind,'Add a new entry to change the type.');
          ok(!nodes[k].replaced,'This entry has already been replaced.');
          const after=new Set([k,...impact(k).map(x=>x.id)]);
          ok(!d.depends.some(id=>after.has(id)),'That link would make a circular argument.');
          if(nodes[k].expected!==d.expected)flag(k,'Answer changed from '+nodes[k].expected+' to '+d.expected+'. '+e.reason,true,n);
          else flag(k,'Revised. '+e.reason,false,n);
        }
        ok(!d.depends.some(id=>nodes[id].replaced),'Choose the replacement for a superseded entry.');
        nodes[k]={...d,id:k,revision:n};
        if(d.depends.some(id=>flags.has(id)))flag(k,'A linked premise was already under review when this was recorded.',true,n);
      }else if(e.action==='flag'||e.action==='detected'){
        fields(e,'action n time id reason');string(e.reason);known(k);ok(!nodes[k].replaced,'Use the current replacement.');flag(k,e.reason,true,n);
      }else if(e.action==='resolve'){
        fields(e,'action n time id reason');known(k);string(e.reason);
        ok(flags.has(k),'This entry has no open warning.');
        ok(!nodes[k].depends.some(p=>flags.has(p)),'Review the earlier flagged entries first.');
        ok(!nodes[k].depends.some(p=>nodes[p].replaced),'Update the link to the superseded entry first.');
        reviews.push(e);flags.delete(k);
      }else if(e.action==='replace'){
        fields(e,'action n time id by reason');known(k);known(e.by);string(e.reason);
        ok(k!==e.by&&!nodes[k].replaced&&!nodes[e.by].replaced&&!flags.has(e.by),'Choose a different, current and reviewed replacement.');
        ok(!impact(k).some(x=>x.id===e.by),'A replacement cannot rely on the entry it replaces.');
        flag(k,'Superseded by '+e.by+'. '+e.reason,false,n);nodes[k].replaced=e.by;
        flags.delete(k);
      }else if(e.action==='checkpoint'||e.action==='pause'){
        fields(e,'action n time step');checkStep(e.step);
        if(e.action==='pause'){ok(focus,'Record a stopping point before pausing.');stack.push(focus)}
        focus=e.step;
      }else if(e.action==='resume'){
        fields(e,'action n time reason');string(e.reason);
        ok(stack.length,'No interruption to return from.');
        const latest=id=>{while(nodes[id].replaced)id=nodes[id].replaced;return id};
        ok(![...focus.depends,...stack.at(-1).depends].some(id=>flags.has(latest(id))),'Inspect the changed work before returning.');
        const earlier=stack.pop();focus={...earlier,depends:[...new Set(earlier.depends.map(latest))]};
      }else if(e.action==='rename'){
        fields(e,'action n time name');string(e.name,120);
      }else throw Error('Unrecognised memory action.');
      journal.push(e);
      ok(Object.keys(nodes).length<=160&&stack.length<=24,'This project is full. Keep this file and begin another.');
    }
    const name=journal.filter(e=>e.action==='rename').at(-1)?.name||data.name;
    return {data,name,nodes,flags,stack,focus,journal,reviews,impact};
  }
  function examine(data,ed,report){
    const b=build(data),bad=new Map(),results=new Map(),detected=[];
    for(const d of Object.values(b.nodes)){
      if(d.replaced||!['Check','Fable check'].includes(d.kind))continue;
      let reason;
      try{
        const value=actual(d,ed,report);results.set(d.id,value);
        if(value!==d.expected)reason='Expected '+d.expected+'. Now '+value+'.';
      }catch(e){reason='Cannot confirm this check. '+String(e.message).slice(0,450)}
      if(reason){
        bad.set(d.id,reason);
        if(!(b.flags.get(d.id)||[]).some(f=>f.source===d.id&&f.reason===reason))
          detected.push({action:'detected',id:d.id,reason});
      }
    }
    let updated=data;
    if(detected.length){
      const extra=detected.map((a,i)=>({...a,n:data.events.length+i+1,time:new Date().toISOString()}));
      updated={...data,events:[...data.events,...extra]};
    }
    return {...(updated===data?b:build(updated)),bad,results,added:detected.length};
  }
  function apply(book,op,ed,report){
    ok(object(op)&&typeof op.action==='string','Supply a memory action.');
    const action=op.action,n=book.journal.length+1;
    ok(!['detected'].includes(action),'The reader alone records a failed calculation.');
    let e={...op,n,time:new Date().toISOString()};
    if(['add','revise'].includes(action)){
      if(action==='add'){ok(!op.id,'The reader assigns an entry number.');e.id='M'+n;e.reason=''}
      const d={text:'',depends:[],packet:null,mode:'',claim:'',...op.item};
      d.expected=actual(d,ed,report);e.item=d;
    }else if(action==='resolve')ok(!book.bad.has(op.id),'The calculation still disagrees. Inspect the question before closing this review.');
    return examine({...book.data,events:[...book.journal,e]},ed,report);
  }
  function text(b){
    const a=[b.name,'Revision '+b.journal.length+' · '+b.flags.size+' entries to review',''];
    function step(s,label){
      a.push(label+' · '+s.title,'Last completed — '+s.last,'Next — '+s.next);
      if(s.why)a.push('Reason — '+s.why);
      if(s.depends.length)a.push('Uses '+s.depends.join(', '));
      if(s.depends.some(k=>b.flags.has(k)||b.nodes[k].replaced))a.push('Check the linked entries before continuing.');
      a.push('');
    }
    if(b.focus)step(b.focus,'Current work');
    b.stack.slice().reverse().forEach(s=>step(s,'Return to'));
    for(const [k,list] of b.flags)for(const x of list)a.push('REVIEW · '+x.path.join(' → ')+' · '+x.reason);
    for(const d of Object.values(b.nodes)){
      a.push('',d.id+' · '+d.kind+' · '+d.title+(d.replaced?' · Superseded by '+d.replaced:''));
      if(d.depends.length)a.push('Depends on '+d.depends.join(', '));
      if(d.expected)a.push('Saved result — '+d.expected);
      if(b.bad.has(d.id))a.push('Check failed — '+b.bad.get(d.id));
      if(d.text)a.push(d.text);
    }
    if(b.journal.some(e=>e.action==='resume'))a.push('','Completed interruptions',...b.journal.filter(e=>e.action==='resume').map(e=>e.reason));
    if(b.reviews.length)a.push('','Review decisions',...b.reviews.map(e=>e.id+' · '+e.reason));
    return a.join('\n')+'\n';
  }
  return {version,kinds,modes,size,calculate,actual,fresh,examine,apply,text};
})();

module.exports=Notebook;
