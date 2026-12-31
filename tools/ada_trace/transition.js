/* A path through arrangements that continue to serve the same table.
   No Ada steps occur here. All moves concern proposed *rules* for the
   examiner, with no message still in transit at a change. */
'use strict';
const Transition=(()=>{
  const range=n=>Array.from({length:n},(_,i)=>i);
  const pop=m=>{let n=0;for(;m;m&=m-1)n++;return n};
  const mask=g=>g.reduce((u,i)=>u|(1<<i),0);
  const bits=(m,n)=>range(n).filter(i=>m&(1<<i));
  const yes=(ok,why)=>{if(!ok)throw Error('Change of grouping · '+why)};
  function seek(root,goal,expand){
    const prev=new Map([[root,null]]),open=[root];
    for(let k=0;k<open.length;k++){
      const x=open[k];
      if(goal(x)){
        const path=[];
        for(let y=x;y!==null;y=prev.get(y).from){
          if(prev.get(y)===null)break;
          path.push({to:y,via:prev.get(y).via});
        }
        return {path:path.reverse()};
      }
      expand(x,(y,via)=>{
        if(!prev.has(y)){prev.set(y,{from:x,via});open.push(y)}
      });
    }
    return {closed:open};
  }
  // Every proposed intermediate group stays inside either a start
  // group or an end group. No other groups need be known to work.
  function overlap(rows){
    yes(Array.isArray(rows)&&rows.length>0&&rows.length<=12,'use 1 to 12 rows');
    const r=rows.length,c=rows[0].length;
    yes(c>=1&&c<=12&&rows.every(row=>row.length===c&&row.every(v=>v===0||v===1)&&row.includes(1))&&
      range(c).every(j=>rows.some(row=>row[j])),'nonempty rows and columns of zeros and ones');
    const touched=rows.map(row=>mask(range(c).filter(j=>row[j]))),all=(1<<r)-1;
    const entries=range(all+1).map(m=>{
      const cols=bits(m,r).reduce((u,i)=>u|touched[i],0);
      return {rows:m,cols,cost:r-pop(m)+pop(cols)};
    });
    let closed=[];
    for(let K=Math.max(r,c);K<=r+c-1;K++){
      const result=seek(0,x=>x===all,(x,add)=>{
        for(let i=0;i<r;i++){
          const y=x^(1<<i);
          if(entries[y].cost<=K)add(y,i);
        }
      });
      if(result.path){
        const path=[0,...result.path.map(d=>d.to)];
        return {capacity:K,table:rows,old:r,end:c,path,entries,closed};
      }
      closed=result.closed;
    }
    throw Error('No admissible order for the intersections');
  }
  // Report who actually changes labels. Sorting for the search must
  // never be confused with a relabelling of wires during a revision.
  function actions(old,capacity,route,reader){
    const slots=Array.from({length:capacity},(_,i)=>old[i]?.slice()??[]);
    const start=slots.map(g=>g.length?reader(g):[]);
    const moves=[];
    for(const {type,partner} of route){
      const from=slots.findIndex(g=>g.includes(type));
      const to=slots.findIndex(g=>partner===null?!g.length:g.includes(partner));
      yes(from>=0&&to>=0&&from!==to,'source and destination');
      const joined=slots[to].concat(type).sort((i,j)=>i-j);
      const ready=reader(joined);
      slots[from]=slots[from].filter(k=>k!==type);
      slots[to]=joined;
      moves.push({type,from,to,joined,ready});
    }
    return {start,moves,end:slots};
  }
  function changes(groups,n,K,can,add){
    for(let a=0;a<groups.length;a++)for(const i of bits(groups[a],n)){
      const last=groups.length+(groups.length<K?1:0);
      for(let b=0;b<last;b++){
        if(a===b)continue;
        const dest=groups[b]||0;
        if(!dest&&groups[a]===(1<<i))continue;
        if(!can[dest|(1<<i)])continue;
        const next=groups.slice();
        next[a]^=1<<i;next[b]=dest|(1<<i);
        const ids=next.filter(Boolean).sort((p,q)=>p-q);
        add(ids,{type:i,partner:dest?bits(dest,n)[0]:null});
      }
    }
  }
  function passage(r,old,reader,restore=null){
    if(old.lost.length)return {state:'no start',lost:old.lost};
    const n=r.types.length,initial=old.parts.map(p=>p.old);
    const goal=restore?.goal??r.joint.count,k=initial.length;
    yes(k>=goal,'old labels insufficient');
    function finish(K,route,closed){
      const proof=actions(initial,K,route,reader);
      const chosen=proof.end.filter(g=>g.length);
      yes(chosen.length===goal,'end count');
      let intersections=null;
      if(k<=12){
        intersections=overlap(initial.map(g=>chosen.map(h=>Number(h.some(x=>g.includes(x))))));
        yes(intersections.capacity>=K,'impossible relation between capacities');
      }
      return {state:'path',old:k,goal,capacity:K,initial,closed,...proof,intersections};
    }
    // Is a coarsening enough? In particular, on common late domains
    // every working old group refines the unique smallest division.
    const intact=restore?restore.intact:old.redesign.fromOld;
    if(intact&&intact.length===goal){
      const moves=[];
      for(const g of intact){
        const to=initial.find(h=>h.includes(g[0]));
        yes(to.every(i=>g.includes(i)),'intact target');
        for(const i of g)if(!to.includes(i))moves.push({type:i,partner:g[0]});
      }
      return finish(k,moves,[]);
    }
    yes(n<=9,'irregular table outside exact limit');
    // A release may make all late domains common, even when restoration
    // reintroduces different domains. Keep the two tests distinct.
    const can=r.method==='groups'?r.joint.counts.map(q=>q===1):
      range(1<<n).map(m=>m!==0&&r.joint.parts.some(g=>(mask(g)&m)===m));
    const root=initial.map(mask).sort((a,b)=>a-b).join(',');
    const unpack=x=>x.split(',').map(Number);
    let closed=[];
    for(let K=k;K<=Math.min(n,k+goal-1);K++){
      const accept=v=>{
        const parts=unpack(v);
        return parts.length===goal&&(!restore||parts.every(m=>restore.final(m)));
      };
      const result=seek(root,accept,(key,add)=>{
        changes(unpack(key),n,K,can,(ids,via)=>add(ids.join(','),via));
      });
      if(result.path)return finish(K,result.path.map(s=>s.via),closed);
      // With one fewer slot every way out of these partitions stays
      // inside the displayed set, and none is an eligible destination.
      closed=result.closed.map(unpack);
    }
    throw Error('Failed to reach a known sufficient bound');
  }
  return {passage,overlap};
})();
if(typeof module!=='undefined')module.exports=Transition;
