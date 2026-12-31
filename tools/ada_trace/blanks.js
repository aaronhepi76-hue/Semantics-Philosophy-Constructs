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
  };
  examples.two=examples.range+'\n\n?x|0|1';
  examples.three=examples.range+'\n\n?x|0|1|2';

  function read(text){
    if(typeof text!=='string'||text.length>30000)throw Error('Use at most 30,000 characters.');
    const parts=text.replace(/\r\n?/g,'\n').trim().split(/\n[ \t]*\n/);
    if(parts.length>2)throw Error('Use just one blank line before the optional ranges.');
    const c=tables.parse(parts[0]),names=new Set(),domains={};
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
      const [name,...values]=line.split(/[|\t]/).map(x=>x.trim());
      if(!names.has(name)||Object.hasOwn(domains,name))
        throw Error('Each range must name a different blank from this table.');
      if(!values.length||values.length>24||new Set(values).size!==values.length||
        values.some(v=>!v||v.length>120||v.startsWith('?')||/[\u0000-\u001f\u007f-\u009f\u2028\u2029\u202a-\u202e\u2066-\u2069\uD800-\uDFFF]/u.test(v)))
        throw Error('Give each range 1 to 24 different literal values of up to 120 characters.');
      domains[name]=values;
    }
    return {rows,view:c.view,target:c.target,columns:c.columns,domains};
  }
  function examine(text,allowFresh=false){
    const data=read(text),{rows,view,target,domains}=data;
    if(!allowFresh)return {data,allowFresh:false,result:gaps.reason(rows,view,target,domains)};
    const proof=equality.force(rows,view,target,domains,true);
    return {data,allowFresh:true,result:{state:proof.refuted?'none':'possible',proof}};
  }
  return {examples,read,examine};
})();
if(typeof module!=='undefined')module.exports=Blanks;
