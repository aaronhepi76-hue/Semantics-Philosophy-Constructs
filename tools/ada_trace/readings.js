/* Validate the parts of the two source readings under reconsideration.
 * Equality of two values alone does not identify the source of either.
 */
'use strict';
const Readings=(()=>{
  const same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const file='experiments/wait-placement/evidence/placement.json';
  const factors=['1/5','3/10','1/2','10/21'];
  function issue(c,i,k){
    const cell=c.rows[i]?.cells?.[k];
    if(!cell)return 'Missing record';
    if(cell.issue)return cell.issue;
    if(c.custom)return null;
    if(c.id==='switches'){
      if(cell.v!==0&&cell.v!==1)return 'The switch value is not available.';
      if(k==='mark'&&cell.v!==Math.floor(i/2)||k==='word'&&cell.v!==i%2)
        return 'The labelled switch row does not match the extracted inputs.';
      return null;
    }
    if(c.id!=='waits')return null;
    const head='/comparisons/0/sides/'+i+'/',other='/other_use/inputs/'+i+'/';
    const ptr={retained:head+'retained',intact:head+'received/AB/b',blocked:head+'received/A/b',
        effect:head+'b_effect',normal:other+'0',edit:other+'1'}[k];
    if(cell.src!==file||cell.ptr!==ptr||cell.op!==(k==='effect'?'char 4':'value'))
      return 'Check the projection and its position in this order.';
    const raw=cell.raw;
    if(k==='retained'){
      // placement.py, placed(), strict comparison. Do not grant an order
      // to an empty, incomplete, duplicated or unrelated collection.
      if(!Array.isArray(raw)||raw.length!==4||!factors.every(v=>raw.includes(v)))
        return 'The strict comparison needs each of the four stated retention values once.';
    }else if(k==='normal'||k==='edit'){
      if(typeof raw!=='string'||!/^-?(0|[1-9][0-9]*)(\/[1-9][0-9]*)?$/.test(raw))
        return 'Expected the recorded comparison as a fraction.';
    }else if(typeof raw!=='string'||raw.length<5||/[^01]/.test(raw))
      return 'Expected a binary sequence through round five.';
    return same(cell.v,k==='effect'?raw[4]:raw)?null:'The reported value differs from its source entry.';
  }
  function fifth(c,q){
    if(c.id!=='waits'||c.custom)return [];
    const fields=['intact','blocked','effect'];
    return c.rows.flatMap(({name,cells},i)=>{
      if(q.skip.includes(i))return [];
      if(fields.some(k=>q.hide.includes(i+'.'+k)))return [{i,name,state:'withheld'}];
      const invalid=fields.filter(k=>issue(c,i,k));
      if(invalid.length)return [{i,name,state:'unavailable',invalid}];
      const intact=cells.intact.v[4],blocked=cells.blocked.v[4],reported=cells.effect.v;
      const calculated=intact===blocked?'0':'1';
      return [{i,name,state:calculated===reported?'agrees':'disagrees',intact,blocked,calculated,reported}];
    });
  }
  function labels(c){
    if(c.id==='switches')return {...c.columns,both:'Required direction in the switch table'};
    if(c.id==='waits')return {...c.columns,effect:'Reported change at round 5'};
    return c.columns;
  }
  function description(c,q){
    if(c.custom)return 'The supplied table is its own source. Trace cannot independently verify its earlier contents.';
    if(c.id==='switches'&&q.target==='both'){
      const changes=c.rows.some((row,i)=>!q.skip.includes(i)&&!q.hide.includes(i+'.both')&&
        (issue(c,i,'both')||row.cells.both.v!==Number(i===3)));
      return changes?'The extracted directions differ from the original task or are incomplete. Do not transfer this answer to the original two-high requirement.':
        'This calculation concerns the selected requirements from the switch table.';
    }
    if(c.id!=='waits')return '';
    return [...q.view,q.target].includes('effect')?
        'The selected effect is the reported change. Verify that claim separately against the two fifth bits.':
        'The selected inputs and result omit the reported change. The round-five check concerns a separate claim.';
  }
  return {issue,fifth,labels,description};
})();
if(typeof module!=='undefined')module.exports=Readings;
