/* A finite function applied to two starting values. No simulation of Ada.
 * Each affirmative answer includes the whole function on the stated labels.
 * See papers/which-order-survives.md for necessity beyond the finite checks.
 */
'use strict';
const Orders=(()=>{
  const labels=n=>Array.from({length:n},(_,i)=>i);
  function requireSize(n,k){
    if(!Number.isInteger(n)||n<2||n>64||!Number.isInteger(k)||k<1||k>128)
      throw Error('Choose 2 to 64 symbols and 1 to 128 applications.');
  }
  function reversalLength(k){
    let size=2;
    for(;k%2===0;k/=2)size*=2;
    return size;
  }
  // Positions in an ordinary cycle with arrows to the next position.
  function ring(rule,length,placed){
    const rest=labels(rule.length).filter(v=>!placed.includes(v));
    for(let i=0;i<length;i++)if(placed[i]===undefined)placed[i]=rest.shift();
    for(let i=0;i<length;i++)rule[placed[i]]=placed[(i+1)%length];
    return placed;
  }
  function kind(a,b){
    if(a===b)return 'same';
    if(a===1&&b===0)return 'reversed';
    if(a===1||b===0)return 'chain';
    return 'direct';
  }
  function thirdPoint(n,k){
    // Three distinct points x -> t -> z under k steps. An unused point
    // can feed a shorter cycle. Otherwise test a cycle using all labels.
    for(let d=2;d<n;d++)if(k%d)return d;
    return 2*k%n?n:0;
  }
  function test(n,k,a,b,staged=false){
    requireSize(n,k);
    if(![a,b].every(x=>Number.isInteger(x)&&x>=0&&x<n)||typeof staged!=='boolean')
      throw Error('Give two starting symbols from this alphabet.');
    const reason=kind(a,b),first=labels(n);
    const base={n,k,a,b,staged,possible:false,reason};
    if(reason==='same')return base;
    if(staged||reason==='direct'){
      first[a]=0;first[b]=1;
    }else if(reason==='reversed'){
      const d=reversalLength(k);base.minimumCycle=d;
      if(d>n)return base;
      const positions=[0];positions[d/2]=1;
      ring(first,d,positions);
    }else{
      const d=thirdPoint(n,k);
      if(!d)return base;
      base.cycle=d;
      const [x,t,z]=a===1?[b,1,0]:[a,0,1];
      const positions=[t];positions[k%d]=z;
      const entry=(d-k%d)%d;
      if(d===n)positions[entry]=x;
      if(d<n){
        const fill=labels(n).filter(v=>![t,z,x].includes(v));
        for(let j=0;j<d;j++)if(positions[j]===undefined)positions[j]=fill.shift();
      }
      const circle=ring(first,d,positions);
      if(d<n)first[x]=first[circle[entry]];
    }
    const rest=staged?labels(n):first;
    const follow=start=>{
      const path=[start,first[start]];
      while(path.length<=k)path.push(rest[path.at(-1)]);
      return path;
    };
    const paths=[follow(a),follow(b)];
    if(paths.some((path,j)=>path.at(-1)!==j))throw Error('Constructed rule failed the requested replies');
    return {...base,possible:true,first,rest,paths};
  }
  function grid(n,k,staged=false){
    requireSize(n,k);
    const all=labels(n);
    return all.map(a=>all.map(b=>test(n,k,a,b,staged).possible));
  }
  // For small examples give the ordinary worksheet exactly the same job.
  // An explicit stage field admits different rules from stage to stage.
  function sheet(n,k,staged=false){
    requireSize(n,k);
    if(n**(2*k)>4096)return null;
    const rows=[staged?'Row|Stage|Input|Reply':'Row|Input|Reply'],ranges=[];
    let start=['?a','?b'];
    for(let j=1;j<=k;j++){
      const end=j===k?['0','1']:['?x','?y'].map(s=>k===2?s:s+j);
      for(const i of [0,1]){
        rows.push(['AB'[i]+j,...(staged?[j]:[]),start[i],end[i]].join('|'));
        ranges.push([start[i],...labels(n)].join('|'));
      }
      start=end;
    }
    return [...rows,'',...ranges].join('\n');
  }
  return {test,grid,sheet};
})();
if(typeof module!=='undefined')module.exports=Orders;
