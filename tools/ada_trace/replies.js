/* Compare actual requirements on a fixed slot and a later input.
   An empty place in a table imposes no obligation. Count a change
   only if a new occupant actually needs a different pair of replies. */
'use strict';
const Replies=(()=>{
  const check=(ok,msg)=>{if(!ok)throw Error('Change of reply · '+msg)};
  const key=JSON.stringify;
  const idx=n=>Array.from({length:n},(_,i)=>i);
  function table(patterns,groups){
    return groups.map(g=>idx(patterns[0].length).map(k=>{
      const x=g.find(i=>patterns[i][k]!==null);
      if(x===undefined)return null;
      const value=patterns[x][k];
      check(g.every(i=>patterns[i][k]===null||patterns[i][k]===value),'occupied group conflict');
      return {value,x};
    }));
  }
  // Each difference carries a pair of early cases and the same late input.
  function changes(a,b){
    const diff=[];
    a.forEach((p,k)=>{
      const q=b[k];
      if(p&&q&&p.value!==q.value)diff.push({k,was:p.value,now:q.value,x:p.x,y:q.x});
    });
    return diff;
  }
  function prepare(patterns,old,target){
    const initial=table(patterns,old),final=table(patterns,target);
    const diffs=final.map(t=>initial.map(o=>changes(o,t)));
    const fits=diffs.map(row=>row.flatMap((v,i)=>v.length?[]:[i]));
    const original=patterns.map((_,x)=>old.findIndex(g=>g.includes(x)));
    const intention=patterns.map((_,x)=>target.findIndex(g=>g.includes(x)));
    check(old.flat().length===patterns.length&&target.flat().length===patterns.length&&
      original.concat(intention).every(i=>i>=0),'partitions');
    function price(address){
      check(address.length===target.length&&new Set(address).size===target.length&&
        address.every(i=>initial[i]),'one distinct slot per end group');
      return address.flatMap((i,t)=>diffs[t][i].map(d=>({...d,slot:i})));
    }
    function stuck(xs,rows){
      const evidence=[];
      for(const x of xs){
        const from=original[x],t=table(patterns,[[x]])[0];
        for(const i of idx(old.length)){
          if(i===from)continue;
          const blocked=rows.includes(i)?table(patterns,[xs.filter(j=>original[j]===i)])[0]:initial[i];
          const reason=changes(blocked,t)[0];
          check(reason,'no obstruction to a first departure');
          evidence.push({moving:x,to:i,...reason});
        }
      }
      // Not moving all of these observations is incompatible with the end.
      for(const i of rows)check(new Set(xs.filter(x=>original[x]===i).map(x=>intention[x])).size>1,
        'the trapped cases have to separate');
      return evidence;
    }
    // Verify proposed instructions by evaluating their required replies.
    // A sender move carries the entire observation including every late option.
    function route(address,sequence,printed){
      const endpoint=price(address),where=original.slice(),events=[],affected=new Map();
      const occupied=i=>idx(where.length).filter(x=>where[x]===i);
      const replies=initial.map(g=>g.map(t=>t?.value??null));
      function valid(){
        for(const [x,i] of where.entries())for(const [k,v]of patterns[x].entries()){
          if(v===null)continue;
          check(replies[i][k]===v,'reader did not work on both sides of the move');
          const old=initial[i][k],id=i+','+k;
          if(old&&old.value!==v&&!affected.has(id))
            affected.set(id,{slot:i,k,x:old.x,y:x,was:old.value,now:v,first:events.length});
        }
      }
      valid();
      for(const op of sequence){
        if(op.kind==='reader'){
          const before=occupied(op.slot);
          replies[op.slot]=printed[op.target].split('').map(x=>x==='.'?null:Number(x));
          events.push({...op,occupied:before});
        }else{
          const x=op.x,from=where[x],to=op.to;
          check(from!==to&&op.kind==='sender'&&from===op.from,'case starts at wrong slot');
          // In the second plan extend the destination for this case only.
          // Keep every existing reply unless the new case actually needs it.
          if(!printed){
            const occupiedBefore=occupied(to),edits=[];
            patterns[x].forEach((v,k)=>{
              if(v!==null&&replies[to][k]!==v){
                edits.push({k,before:replies[to][k],after:v});
                replies[to][k]=v;
              }
            });
            if(edits.length){
              events.push({kind:'reader',slot:to,edits,occupied:occupiedBefore});
              valid();
            }
          }
          where[x]=to;events.push(op);
        }
        valid();
      }
      check(where.every((i,x)=>i===address[intention[x]]),'wrong final grouping');
      const ever=[...affected.values()],slots=new Set(ever.map(t=>t.slot)).size;
      return {address,events,endpoint,ever,slots};
    }
    function ordered(order,address){
      const sequence=[];
      for(const from of order)for(const x of old[from]){
        const to=address[intention[x]];
        if(to!==from)sequence.push({kind:'sender',from,to,x});
      }
      return route(address,sequence);
    }
    return {original,intention,initial,final,diffs,fits,stuck,price,route,ordered};
  }
  function archive(records,old,earlier,messages,ordinary){
    const targets=messages.map((_,t)=>idx(records.length).filter(i=>records[i].output===t));
    const r=prepare(records.map(x=>x.answers),old,targets);
    const blank=r.fits.flatMap((g,i)=>g.length?[]:[i+1]);
    const free=idx(old.length).filter(i=>!r.fits.flat().includes(i));
    check(r.initial.flat().filter(Boolean).length===126,'initial demands');
    check(key(blank)==='[5,19]'&&key(free)==='[3,14,15]'&&
      r.fits.every(g=>g.length<=1)&&r.fits.flat().length===20,'forced assignments');
    check(key([4,18].map(t=>free.map(i=>r.diffs[t][i].length)))==='[[3,1,1],[3,1,1]]',
      'how many shared ages differ');
    const endpoint=r.fits.map(g=>g[0]);endpoint[4]=15;endpoint[18]=14;
    const staticPrice=r.price(endpoint);
    check(staticPrice.length===2,'two at end only');
    const xs=[[0,'-'],[1,'-'],[0,'5'],[1,'1 4']].map(([i,s])=>records.findIndex(x=>x.i===i&&x.s===s));
    check(key(xs.map(x=>r.original[x]))==='[14,14,15,15]'&&
      key(xs.map(x=>r.intention[x]))==='[18,4,4,18]','four cases');
    const objections=r.stuck(xs,[14,15]);
    check(objections.length===88,'four times twenty-two destinations');
    const first=r.route(ordinary.address,ordinary.actions,messages);
    const secondAddress=ordinary.address.slice();secondAddress[11]=3;secondAddress[4]=18;
    const staged=r.ordered([4,19,8,9,12,15,16].map(x=>x-1),secondAddress);
    const seq=staged.events.filter(x=>x.kind==='sender');
    const front=seq.findIndex(op=>op.from===8&&op.to===18&&
      key(records[op.x].answers)==='[null,null,0,0,1,null]');
    check(front>=0,'forward case from 9');
    seq.unshift(...seq.splice(front,1));
    const second=r.route(secondAddress,seq);
    const slots=old.map(g=>g.length);
    for(const {from,to,kind} of second.events)if(kind==='sender'){
      slots[from]--;slots[to]++;
      check([3,14,18].every(i=>slots[i]>0),'an affected slot went empty');
    }
    const keys=result=>result.ever.map(u=>(u.slot+1)+'/'+(u.k+1)).sort().join(' ');
    check(first.slots===2&&keys(first)==='15/4 4/4 4/5 4/6','two affected slots');
    check(second.slots===3&&keys(second)==='15/4 19/6 4/4','three affected slots');
    const setup=earlier.slice(),counts={same:0,extend:0,withdraw:0,replace:0};
    for(const op of first.events)if(op.kind==='reader'){
      const a=setup[op.slot],b=messages[op.target];setup[op.slot]=b;
      const conflict=[...a].some((x,k)=>x!=='.'&&b[k]!=='.'&&b[k]!==x);
      const kind=a===b?'same':conflict?'replace':[...a].some((x,k)=>x==='.'&&b[k]!=='.')?'extend':'withdraw';
      if(kind==='extend')check([...a].every((x,k)=>x==='.'||x===b[k]),'pure additions');
      if(kind==='withdraw')check([...b].every((x,k)=>x==='.'||x===a[k]),'pure removals');
      op.writing=kind;counts[kind]++;
    }
    check(key(Object.values(counts))==='[13,5,2,2]','preparations including unchanged words');
    const event=first.events[42];
    check(event.slot===14&&event.occupied.length===2&&
      event.occupied.every(x=>records[x].answers[3]===null),'slot 15 in use without age 4');
    // If the physical assignment is one of the two cheapest endpoints,
    // only one extra old slot/age could be changed within a budget of three.
    // At every putative exit a blocking occupant has no possible departure.
    const lines=[697,128,751,2396,2186,4454,5833];
    const fixed=lines.map(line=>records.findIndex(q=>q.table.flat().some(v=>v.lines.includes(line))));
    const blockers=fixed.map((x,j)=>{
      const i=r.original[x];
      const elsewhere=r.initial.map((v,l)=>{
        if(i===l)return null;
        const clash=changes(v,table(records.map(t=>t.answers),[[x]])[0]).find(d=>
          ![14,15].includes(l)||![3,4].includes(d.k));
        check(clash,'a blocking case has another slot');return clash;
      });
      return {x,i,line:lines[j],elsewhere};
    });
    const detours=[];
    for(const x of xs)for(const [i,g] of r.initial.entries()){
      if([14,15].includes(i))continue;
      const d=changes(g,table(records.map(t=>t.answers),[[x]])[0]);
      if(d.length>1)continue;
      const block=blockers.find(v=>v.i===i);
      check(d.length===1&&block&&records[block.x].table[d[0].k].some(t=>t.lines.includes(block.line))&&
        records[block.x].answers[d[0].k]===d[0].was,'unblocked first move');
      detours.push({x,i,k:d[0].k,block:block.x});
    }
    check(new Set(detours.map(t=>t.i)).size===7,'seven possible exits');
    const fixedRoutes=[false,true].map(reverse=>{
      const addr=endpoint.slice();
      if(reverse){addr[4]=14;addr[18]=15}
      const moves=[],parked=[];
      const move=(from,x,to)=>{if(from!==to)moves.push({kind:'sender',from,x,to})};
      for(const i of [3,7,11,14,15,8])for(const x of old[i]){
        const to=addr[r.intention[x]];
        if(i===14&&to===15){move(i,x,3);parked.push(x)}
        else move(i,x,to);
      }
      for(const x of parked)move(3,x,15);
      const v=r.route(addr,moves);
      check(v.endpoint.length===2&&v.ever.length===4,'return from temporary slot');
      return v;
    });
    return {initial:r.initial,final:r.final,diffs:r.diffs,fits:r.fits,xs,objections,
      endpoint,staticPrice,counts,first,second,blockers,detours,fixedRoutes};
  }
  return {archive,prepare};
})();
if(typeof module!=='undefined')module.exports=Replies;
