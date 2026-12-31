/* Necessary equalities for a single function on finite rows. All terms
 * are given literals or names of blanks. An absent range is not a licence
 * to choose a fresh physical value. Only a contradiction settles that case.
 */
'use strict';
const Equality=(()=>{
  const enc=JSON.stringify;
  const own=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
  function meet(a,b){
    if(a===null)return b;
    if(b===null)return a;
    const seen=new Set(b.map(v=>enc(v)));
    return a.filter(v=>seen.has(enc(v)));
  }
  function force(rows,view,target,domains={},allowFresh=false){
    if(allowFresh&&Object.keys(domains).length)throw Error('Remove the ranges before granting unrestricted fresh labels.');
    const nodes=[],ids=new Map(),unspecified=new Set();
    function term(cell){
      if(!cell||own(cell,'value')===own(cell,'gap'))throw Error('Expected a literal or a named blank');
      const blank=own(cell,'gap'),name=blank?cell.gap:cell.value;
      if(blank&&(typeof name!=='string'||!name))throw Error('A blank needs a name');
      const id=enc([blank,name]);
      if(ids.has(id))return ids.get(id);
      const range=blank?(own(domains,name)?domains[name]:null):[name];
      if(range===null)unspecified.add(name);
      else if(!Array.isArray(range)||!range.length||new Set(range.map(v=>enc(v))).size!==range.length)
        throw Error('Specify distinct possible values for each blank');
      const ix=nodes.length;
      nodes.push({parent:ix,range,cell});ids.set(id,ix);
      return ix;
    }
    const table=rows.map(({i,cells})=>({i,input:view.map(k=>term(cells[k])),output:term(cells[target])}));
    const root=i=>{
      while(i!==nodes[i].parent)i=nodes[i].parent;
      return i;
    };
    // Singletons also agree with the corresponding visible literal even
    // when the two terms have never been explicitly joined.
    const sign=i=>{
      const ix=root(i),d=nodes[ix].range;
      return d?.length===1?'='+enc(d[0]):'?'+ix;
    };
    const steps=[];
    for(;;){
      const first=new Map();
      let merged=false;
      for(const b of table){
        const key=enc(b.input.map(sign)),a=first.get(key);
        if(!a){first.set(key,b);continue}
        if(sign(a.output)===sign(b.output))continue;
        const left=root(a.output),right=root(b.output);
        const x=nodes[left].range,y=nodes[right].range;
        const common=meet(x,y);
        steps.push({pair:[a.i,b.i],inputs:[a,b].map(r=>r.input.map(ix=>nodes[ix].cell)),
          outputs:[nodes[a.output].cell,nodes[b.output].cell],before:[x,y],common});
        if(common?.length===0)return {refuted:true,steps,unspecified:[...unspecified]};
        nodes[right].parent=left;
        nodes[left].range=common;
        merged=true;
        // A target may occur as an input elsewhere. Recompute the partition.
        break;
      }
      if(!merged)break;
    }
    const answer={refuted:false,steps,unspecified:[...unspecified]};
    if(allowFresh){
      // Distinct classes use distinct values. Avoid every literal, including
      // strings supplied by the reader that look like generated names.
      const taken=new Set(nodes.filter(n=>own(n.cell,'value')).map(n=>enc(n.cell.value)));
      const names=new Map();
      let next=0;
      const choose=i=>{
        const ix=root(i),d=nodes[ix].range;
        if(d!==null)return d[0];
        if(!names.has(ix)){
          let value;
          do{value='fresh'+(++next)}while(taken.has(enc(value)));
          names.set(ix,value);
        }
        return names.get(ix);
      };
      const fill=Object.fromEntries(nodes.flatMap(({cell},i)=>own(cell,'gap')?[[cell.gap,choose(i)]]:[]));
      const val=cell=>own(cell,'gap')?fill[cell.gap]:cell.value;
      const lookup=new Map();
      for(const row of rows){
        const key=enc(view.map(k=>val(row.cells[k]))),v=enc(val(row.cells[target]));
        if(lookup.has(key)&&lookup.get(key)!==v)throw Error('An unrestricted witness does not fit');
        lookup.set(key,v);
      }
      answer.witness=fill;
    }
    return answer;
  }
  return {force,meet};
})();
if(typeof module!=='undefined')module.exports=Equality;
