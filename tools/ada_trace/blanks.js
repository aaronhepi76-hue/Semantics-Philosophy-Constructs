/* A separate worksheet for named unknowns. Tables.parse itself continues
 * to treat every supplied value as literal text in the ordinary reader.
 */
'use strict';
const Blanks=(()=>{
  const tables=typeof module==='undefined'?Tables:require('./tables.js');
  const gaps=typeof module==='undefined'?Gaps:require('./gaps.js');
  const equality=typeof module==='undefined'?Equality:require('./equality.js');
  const examples={
    together:'Row|Step|Reply\nA|?step|North\nB|?step|Silence',
    apart:'Row|Step|Reply\nA|?a|North\nB|?b|Silence',
    chain:'Row|Input|Reply\nA|0|?x\nB|0|0\nC|?x|1',
    range:'Row|Input|Reply\nA|0|0\nB|1|0\nC|?x|1',
    earlier:'Row|Input|Reply\nA|?a|?x\nB|?b|?y\nC|?x|0\nD|?y|1',
  };
  examples.two=examples.range+'\n\n?x|0|1';
  examples.three=examples.range+'\n\n?x|0|1|2';
  examples.partial=examples.range+'\nD|?y|0\n\n?x|0|1';

  // Consequences of papers/which-members-returned.md for four members.
  // Supply the rows of that proof, without simulating the field.
  function returning(mode){
    const a=['Earlier AB','?a','AB','quiet'],b=['Earlier DE','?b','AB','pulse'];
    const extra=['Earlier AB again','?a','AD','quiet'];
    const rows={same:[a,b],changed:[extra,b],all:[a,b,extra]}[mode];
    if(!Array.isArray(rows))throw Error('Select same, changed or all.');
    return ['Row|Memory|Later pair|Reply',...rows.map(row=>row.join('|')),'','?a|0|1','?b|0|1'].join('\n');
  }

  function read(text){
    if(typeof text!=='string'||text.length>30000)throw Error('Use at most 30,000 characters.');
    const clean=text.replace(/\r\n?/g,'\n').replace(/^(?: *\n)+|(?:\n *)+$/g,'');
    const parts=clean.split(/\n *\n/);
    if(parts.length>2)throw Error('Use just one blank line before the optional ranges.');
    const c=tables.parse(parts[0]),names=new Set(),domains={};
    const separator=parts[0].split('\n',1)[0].includes('\t')?'\t':'|';
    const fields=[...c.view,c.target];
    const rows=c.rows.map(({name,cells},i)=>({i,name,cells:Object.fromEntries(fields.map(k=>{
      const value=cells[k].v;
      if(!value.startsWith('?'))return [k,{value}];
      if(!/^\?[A-Za-z][a-zA-Z0-9_]*$/.test(value))
        throw Error('Start each blank with ? and a letter. Use letters, digits and underscores.');
      names.add(value);
      return [k,{gap:value}];
    }))}));
    if(!names.size)throw Error('Give a blank a name such as ?x, or use the ordinary reader for a completed table.');
    if(parts.length>1)for(const line of parts[1].split('\n')){
      if(separator==='|'&&line.includes('\t'))
        throw Error('Use the same separator in the rows and the ranges.');
      const [name,...values]=line.split(separator).map(x=>x.trim());
      if(!names.has(name)||Object.hasOwn(domains,name))
        throw Error('Each range must name a different blank from this table.');
      if(!values.length||values.length>24||new Set(values).size!==values.length||
        values.some(v=>!v||v.length>120||v.startsWith('?')||/[\u0000-\u001f\u007f-\u009f\u2028\u2029\u202a-\u202e\u2066-\u2069\uD800-\uDFFF]/u.test(v)))
        throw Error('Give each range 1 to 24 different literal values of up to 120 characters.');
      domains[name]=values;
    }
    return {rows,view:c.view,target:c.target,columns:c.columns,domains,names:[...names]};
  }
  function evaluate({rows,view,target,domains},allowFresh,visit=null){
    if(!allowFresh)return gaps.reason(rows,view,target,domains,visit);
    const proof=equality.force(rows,view,target,domains,true);
    return {state:proof.refuted?'none':'possible',proof};
  }
  // A contradiction after identifying two names entails a necessary
  // difference only in conjunction with a witness for the original job.
  function examine(text,allowFresh=false,pair=null){
    const data=read(text);
    if(pair!==null&&(!Array.isArray(pair)||pair.length!==2||pair[0]===pair[1]||pair.some(x=>!data.names.includes(x))))
      throw Error('Select two different blank names present in the table.');
    const singles=new Map(data.names.map(k=>[k,new Set()])),pairs=new Map();
    function collect(fill,firstClash){
      if(!firstClash)for(const [k,values] of singles)values.add(fill[k]);
      if(!pair)return;
      const values=pair.map(k=>fill[k]),id=JSON.stringify(values);
      if(!pairs.has(id))pairs.set(id,{values,tried:0,working:0,failures:{},example:null});
      const entry=pairs.get(id);
      entry.tried++;
      if(firstClash)entry.failures[firstClash]=(entry.failures[firstClash]||0)+1;
      else{entry.working++;entry.example??=fill}
    }
    const result=evaluate(data,allowFresh,collect);
    const base={data,allowFresh,result};
    if(result.count!=null&&result.possible>0){
      base.values=Object.fromEntries([...singles].map(([k,set])=>[k,data.domains[k].filter(x=>set.has(x))]));
      if(pair){
        const [a,b]=pair.map(k=>data.domains[k]);
        base.joint={names:pair,entries:a.flatMap(x=>b.map(y=>pairs.get(JSON.stringify([x,y]))))};
      }
    }
    if(pair===null)return base;
    const [left,right]=pair;
    const domains={...data.domains};
    const intersection=equality.meet(domains[left]??null,domains[right]??null);
    if(intersection!==null)domains[left]=intersection;
    delete domains[right];
    const rows=data.rows.map(r=>({...r,cells:Object.fromEntries(Object.entries(r.cells)
      .map(([key,x])=>[key,x.gap===right?{gap:left}:x]))}));
    const missing=allowFresh||intersection===null?[]:pair.filter(k=>!Object.hasOwn(data.domains,k));
    const joined=intersection?.length===0?{state:'none',why:'Their two ranges have no value in common.'}:
      gaps.bounded(evaluate({...data,rows,domains},allowFresh),missing);
    const works=r=>!!(r.firstSuccess||r.proof?.witness);
    const status=result.state==='none'?'impossible':works(joined)?'compatible':
      joined.state!=='none'?'open':works(result)?'different':'conditional';
    return {...base,comparison:{pair,status,joined}};
  }
  return {examples,read,examine,returning};
})();
if(typeof module!=='undefined')module.exports=Blanks;
