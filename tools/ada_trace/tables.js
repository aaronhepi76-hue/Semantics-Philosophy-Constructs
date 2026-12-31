/* Complete, literal requirements at the point of comparison. No expressions. */
'use strict';
const Tables=(()=>{
  const limits={rows:144,fields:10,characters:30000};
  function parse(text,template=''){
    const need=(ok,why)=>{if(!ok)throw Error(why)};
    need(typeof text==='string'&&text.length<=limits.characters,'Use at most 30,000 characters.');
    text=text.replace(/^\uFEFF/,'').replace(/\r\n?/g,'\n').replace(/^\n+|\n+$/g,'');
    need(!/[\u0000-\u0008\u000B-\u001F\u007F-\u009F\u2028\u2029\u202A-\u202E\u2066-\u2069\uD800-\uDFFF]/u.test(text),'Remove control characters and keep each row on one line.');
    const lines=text.split('\n');
    need(lines.length>=3&&lines.length<=limits.rows+1,'Give a heading and 2 to 144 complete rows.');
    const separator=lines[0].includes('\t')?'\t':'|';
    need(separator!=='|'||!text.includes('\t'),'Use one separator. A table headed with vertical bars cannot contain tabs.');
    const rows=lines.map(line=>line.split(separator).map(x=>x.trim()));
    const fields=rows[0].length-1;
    need(fields>=2&&fields<=limits.fields,'Use one label column and 2 to 10 fields. Separate them with tabs or vertical bars.');
    for(const [i,row] of rows.entries()){
      need(row.length===fields+1,'Line '+(i+1)+' needs '+(fields+1)+' entries.');
      need(row.every(x=>x.length>0&&x.length<=120),'Line '+(i+1)+' needs 1 to 120 characters per entry. Include each value and withhold it later if needed.');
    }
    need(new Set(rows[0]).size===fields+1,'Give each column a different heading.');
    const names=rows.slice(1).map(r=>r[0]);
    need(new Set(names).size===names.length,'Give each row a different label. The label cannot be an input.');
    const labels=rows[0].slice(1),ids=labels.map((_,j)=>'f'+(j+1));
    if(template){
      need(Object.prototype.hasOwnProperty.call(sample,template),'Unknown set of field roles.');
      const headings=sample[template].split('\n')[0].split('|').slice(1);
      need(fields===headings.length,'The selected example expects '+headings.length+' fields. Select “Use my own roles” to change the number of fields.');
    }
    // The saved source IS the canonical table. There is no second copy
    // that could disagree, no supplied verdict and no executable formula.
    const source=rows.map(r=>r.join('\t')).join('\n');
    return {id:'custom',study:null,custom:true,template,title:'Your comparison',fingerprint:source,
      about:'These requirements came from a table supplied here. Can one rule give the requested result on every included row?',
      grant:'All cells are literal text. A row label tells us where a case came from. It never goes to the reader.',
      limit:'The table is a premise. A fit holds for this selection. Nothing here establishes who made these observations or used a rule.',
      who:'You supplied the rows, their requirements and any interpretation. The reader compared their consequences.',
      columns:Object.fromEntries(ids.map((id,j)=>[id,labels[j]])),
      view:ids.slice(0,-1),target:ids.at(-1),extras:{},checks:[],permissions:{},
      rows:rows.slice(1).map(([name,...values],i)=>({name,cells:Object.fromEntries(ids.map((id,j)=>[id,
        {v:values[j],src:'Supplied table',ptr:'line '+(i+2)+', column '+(j+2),op:'value'}]))}))};
  }
  // Requirements in two elementary proofs. No measurement or simulation.
  const sample={
    ...(typeof module==='undefined'?MessageExamples:require('./examples.js')),
    later:'Record|First|Second|Use first|Use second\nA|0|0|0|0\nB|0|1|0|1\nC|1|0|1|0\nD|1|1|1|1',
    three:'Record|Exempt|A|B|C|Common value\n'+[
      'A|0|0|0|0','A|1|0|0|0','A|1|1|1|1','A|0|1|1|1',
      'B|0|0|0|0','B|0|1|0|0','B|1|1|1|1','B|1|0|1|1',
      'C|0|0|0|0','C|0|0|1|0','C|1|1|1|1','C|1|1|0|1'
    ].map((v,i)=>String(i+1)+'|'+v).join('\n')
  };
  return {parse,sample,limits};
})();
if(typeof module!=='undefined')module.exports=Tables;
