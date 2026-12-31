/* Evaluate the two proved formulae. This is arithmetic, not an Ada run. */
'use strict';
const Bounds=(()=>{
  function earlier(n,t,b){
    if(![n,t,b].every(Number.isInteger)||n<1||n>1000000||t<0||t>=n||b<1||b>n)
      throw Error('Use 1 to 1,000,000 sites, fewer exceptions than sites and 1 to n readings.');
    const r=Math.ceil(b/2),reading=Math.ceil((t+1)/r),coverage=2*(t+1)-n;
    const m=Math.max(reading,coverage),bits=Math.ceil(Math.log2(m));
    const d=Math.floor((t+1)/m),wide=(t+1)%m;
    // Split t+1 into m positive numbers as evenly as possible.
    const blocks=[];
    if(wide)blocks.push({count:wide,width:2*d+1});
    if(m>wide)blocks.push({count:m-wide,width:2*d-1});
    const used=2*(t+1)-m;
    return {n,t,b,r,m,bits,reading,coverage,blocks,used};
  }
  function first(n){
    if(!Number.isInteger(n)||n<3||n>128)throw Error('Use 3 to 128 sites here.');
    return {n,raw:n,messages:n===3?'4':String((1n<<BigInt(n))-BigInt(n)),bits:n===3?2:n};
  }
  return {earlier,first};
})();
if(typeof module!=='undefined')module.exports=Bounds;
