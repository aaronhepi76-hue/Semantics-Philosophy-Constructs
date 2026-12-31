/* Use Trace on the requests addressed to Trace itself. These are selected
   receipts for a mathematical argument, never additional observations. */
'use strict';
const AskReader=(()=>{
  const cols=['Route','Step','Slot','L age'];
  const outputs={case:'Situation moved',effect:'Old and new replies',lines:'Selected source lines'};
  const answer=n=>['neither','L','E','both'][n];
  const check=(ok,why)=>{if(!ok)throw Error('Receipt question · '+why)};
  function requests(a){
    const u=a.change.uses;
    const menu=['Three slots','Two slots','Fixed at 4','Fixed at 5'];
    const rows=[u.second,u.first,...u.fixedRoutes].flatMap((v,i)=>v.ever.map(t=>{
      const op=v.events[t.first-1];
      check(op.kind==='sender'&&op.to===t.slot&&op.x===t.y,'no single arrival');
      check(a.change.all[t.slot].includes(t.x),'original demand absent');
      const old=a.records[t.x].table[t.k][0],now=a.records[t.y].table[t.k][0];
      check(old.l===t.k+1&&now.l===old.l&&old.value===t.was&&now.value===t.now,'misplaced line');
      const y=a.records[t.y],earlier=a.first[y.i].join(' or ');
      return {key:[menu[i],t.first,t.slot+1,t.k+1],old,now,t,
        case:'E '+earlier+' / kept '+(y.s==='-'?'none':y.s),
        effect:answer(t.was)+' → '+answer(t.now),
        lines:old.lines[0]+' → '+now.lines[0]};
    }));
    check(rows.length===15&&new Set(rows.map(q=>JSON.stringify(q.key))).size===15,'not fifteen separate requests');
    // Allow any supporting pair in the fixed archive. Before the move
    // the old case can be any original occupant needing this age. On first
    // different use only the arriving case can require that new reply.
    for(const row of rows){
      row.eligible=[a.change.all[row.t.slot],[row.t.y]].map(group=>
        group.flatMap(i=>a.records[i].table[row.t.k].flatMap(r=>r.lines)));
      check(row.eligible[0].includes(row.old.lines[0])&&row.eligible[1].includes(row.now.lines[0]),'invalid line choice');
    }
    for(const [i,x]of rows.entries())for(const y of rows.slice(0,i)){
      const share=[0,1].every(k=>x.eligible[k].some(line=>y.eligible[k].includes(line)));
      check(share===(x.lines===y.lines),'line representatives affect the comparison');
    }
    return rows;
  }
  function question(Trace,Tables,rows,task='lines',visible=[0,1,2]){
    check(Object.hasOwn(outputs,task)&&Array.isArray(visible)&&
       visible.every(j=>Number.isInteger(j)&&j>=0&&j<4)&&new Set(visible).size===visible.length,'task or fields');
    const src=[['Row',...cols,outputs[task]],...rows.map((x,i)=>[i+1,...x.key,x[task]])];
    const c=Tables.parse(src.map(r=>r.join('|')).join('\n')),q=Trace.blank(c);
    q.view=visible.map(j=>'f'+(j+1));
    const a=Trace.examine(c,q);
    const note='The 15 first different demands from the four routes in Which replies have to change? This comparison asks for '+outputs[task].toLowerCase()+'. These are Trace’s instructions, not Ada’s history. Source numbers identify the selected lines of later.csv. A different valid representative may exist. Change the visible fields in Question.';
    return {c,q,a,note};
  }
  return {cols,outputs,requests,question};
})();
if(typeof module!=='undefined')module.exports=AskReader;
