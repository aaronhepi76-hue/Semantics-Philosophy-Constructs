#!/usr/bin/env node
// Offline companion. Reuses the exact comparison code in Reader.html.
// Only the fixed data block is read from the adjacent reader. No user-supplied code is loaded.
'use strict';
const {Notebook,Review,Tables,Trace,Carry,Plan}=((module)=>{
/* The complete premises of the message comparisons.
   Each row is a requirement, never the output of a simulated system. */
'use strict';
const MessageExamples=(()=>{
  const revision='Record|Earlier|Later|Original use|Further use\n1|A|x|0|0\n2|B|x|1|0\n3|A|y|0|0\n4|C|y|0|1';
  const pair=['Record|Exempt A|Exempt B|A1|A2|A3|B1|B2|B3|Value A|Value B'];
  // The two possible underlying values, each with either allowed reading
  // in the one free position, for each of three possible exempt positions.
  const one=[
    [1,'000',0],[1,'100',0],[1,'111',1],[1,'011',1],
    [2,'000',0],[2,'010',0],[2,'111',1],[2,'101',1],
    [3,'000',0],[3,'001',0],[3,'111',1],[3,'110',1]
  ];
  for(const [i,x,u] of one)for(const [j,y,v] of one)
    pair.push([pair.length,i,j,...x,...y,u,v].join('|'));
  // Every pair of input columns allows all combinations. The triples do not.
  const seven=['Record|First|Next|Late|Result','1|A|0|0|0','2|B|0|0|1',
    '3|C|0|0|0','4|A|1|0|0','5|A|0|1|0','6|C|1|1|1','7|B|1|1|0'].join('\n');
  const repeated=['Record|Position|Two bits|Position again|Bit there',
    '1|1|00|1|0','2|1|01|1|0','3|1|10|1|1','4|1|11|1|1',
    '5|2|00|2|0','6|2|01|2|1','7|2|10|2|0','8|2|11|2|1'].join('\n');
  const repair=['Record|Early case|Later reading|Old message|Answer',
    '1|A|left|P|0','2|B|right|P|1','3|C|right|Q|0','4|C|centre|Q|1',
    '5|D|left|R|1','6|D|centre|R|0'].join('\n');
  // At two positions, the two intact words depend on the new meanings.
  const words=['Record|Word and position|Returning position and bit|Old word|Answer'];
  for(const word of ['00','01','10','11'])for(const i of [0,1])for(const b of [0,1])
    words.push([words.length,word+' at '+(i+1), (i+1)+' with '+b,word,Number(word[i])^b].join('|'));
  // A late mark for each forbidden pair. Its two cases give opposite replies.
  const changes=['Record|Early case|Late mark|Old message|Answer'];
  const edges=['X Y','X Z','Y Z','U Y','U Z','V X','V Z','W X','W D','D Z'];
  const old={X:'1',Y:'2',Z:'3',D:'2',U:'A',V:'A',W:'A'};
  for(const edge of edges)edge.split(' ').forEach((x,i)=>
    changes.push([changes.length,x,edge.replace(' ',''),old[x],i].join('|')));
  // The six possible contrary pairs in three rows and two columns.
  // The first requirement alone can be omitted in Records.
  const rectangle=['Record|Early case|Pair mark|Old message|Answer'];
  for(const pair of ['A1 B2','A2 B1','B1 C2','B2 C1','C1 A2','C2 A1'])
    pair.split(' ').forEach((x,i)=>rectangle.push([rectangle.length,x,pair.replace(' ',' / '),x[0],i].join('|')));
  return {revision,pair:pair.join('\n'),seven,repeated,repair,words:words.join('\n'),
    changes:changes.join('\n'),rectangle:rectangle.join('\n')};
})();
if(typeof module!=='undefined')module.exports=MessageExamples;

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

/* Missing entries in an examiner's table. No transitions of Ada. */
'use strict';
const Gaps=(()=>{
  const records=typeof module==='undefined'?Readings:require('./readings.js');
  const E=typeof module==='undefined'?Equality:require('./equality.js');
  const encode=JSON.stringify;
  const equal=(a,b)=>encode(a)===encode(b);
  const own=(obj,key)=>Object.prototype.hasOwnProperty.call(obj,key);
  function options(c,q){
    if(!c.domains||c.modes)return [];
    const active=c.rows.map((_,i)=>i).filter(i=>!q.skip.includes(i));
    const gaps=active.flatMap(i=>[...q.view,q.target].filter(k=>q.hide.includes(i+'.'+k)).map(k=>({i,k,key:i+'.'+k})));
    if(!gaps.length||active.length<2)return [];
    const opts=[{label:c.id==='rail'?'Allow all seven positions and no reference':'Fill the selected gaps independently',
      premise:c.id==='rail'?'Each hidden reference may take any installed slot or no entry. The selector law is set aside.':
        'Each blank can take any of its listed values independently. This permits tables that a real machine might never produce.',
      mode:'free'}];
    if(c.id==='rail'&&gaps.every(o=>o.k==='register')){
      opts.push({label:'Keep only 4, 7 and no reference',
          premise:'Keep just the three possible messages for this exercise. The individual assignments remain free. This range is an extra assumption.',
          mode:'three'});
      opts.push({label:'Require the selector to be obeyed',
          premise:'A sole entry must be sent. Every other offered list here sends no reference. Transfer is assumed faithful. This uses visible offers and the supplied rule.',
          mode:'selector'});
    }
    // Only the same source entry under the very same projection is a copy.
    // Reused displays must not silently create two independent observations.
    const fields=[...q.view,q.target];
    if(active.some(i=>fields.some(k=>!q.hide.includes(i+'.'+k)&&records.issue(c,i,k))))
      return [{mode:'unavailable',label:'Check the source',premise:'A selected reading could not be extracted.',
        state:'unknown',why:'Withhold it explicitly to consider hypothetical replacements.'}];
    const address=(i,k)=>{
      const x=c.rows[i].cells[k];
      const tuple=[x.src,x.ptr,x.op];
      return tuple.every(v=>typeof v==='string'&&v.trim())?encode(tuple):null;
    };
    const sources=new Map();
    for(const i of active)for(const k of fields){
      const id=address(i,k);
      if(id===null)continue;
      if(!sources.has(id))sources.set(id,[]);
      sources.get(id).push({i,k,key:i+'.'+k});
    }
    const repeated=[...sources.values()].filter(set=>set.length>1&&set.some(g=>q.hide.includes(g.key)));
    if(repeated.length){
      opts.unshift({mode:'shared',label:'Keep copies of one source together',
          premise:'Several cells reproduce the same reading. Give them one common value. A visible copy fixes any hidden copies of that reading.'});
      opts[1].premise='The same source can occur more than once here. For comparison only, let its copies disagree. The results allow fillings that contradict the archive.';
      opts[1].label='Treat copies as independent entries';
    }
    if(c.id==='movement'&&gaps.every(g=>g.k==='ww')&&active.every(i=>!q.hide.includes(i+'.pairs'))){
      opts.unshift({mode:'membership',label:'Respect the definition of the movement pair',
        premise:'West together means WW is present in the saved combination list. This calculation grants the examiner that list.'});
      opts.find(o=>o.mode==='free').premise='Permit the west-together flag to disagree with the list defining it. These alternatives deliberately ignore its definition.';
    }
    if(c.id==='camera'&&gaps.every(g=>g.k==='possible')&&active.every(i=>!q.hide.includes(i+'.shift'))){
      opts.unshift({mode:'shift',label:'Respect the definition of a usable change',
        premise:'With four available sites a nonuniform change is usable after dark. This calculation grants the examiner each visible strength change.'});
      opts.find(o=>o.mode==='free').premise='Allow the usable flag to vary independently of the shifts that define it. This relaxes the original definition.';
    }
    return opts.map(opt=>{
      const domains={},reuse={},copies=[],uncertain=[];
      if(opt.mode==='membership'||opt.mode==='shift'){
        for(const {i,key}of gaps){
          const row=c.rows[i].cells;
          domains[key]=[opt.mode==='membership'?row.pairs.v.includes('WW'):new Set(row.shift.v).size>1];
        }
      }else if(opt.mode==='selector'){
        for(const i of active){
          if(q.hide.includes(i+'.given'))return {...opt,state:'unknown',why:'The rule needs the visible offer for every included row.'};
          const given=c.rows[i].cells.given.v;
          const value=given.length===1?given[0]:null;
          if(!q.hide.includes(i+'.register')&&!equal(c.rows[i].cells.register.v,value))
            return {...opt,state:'inconsistent',why:'The visible entries already violate this assumption.'};
          if(q.hide.includes(i+'.register'))domains[i+'.register']=[value];
        }
      }else{
        for(const g of gaps){
          const range=opt.mode==='three'?[null,4,7]:c.domains[g.k];
          if(range)domains[g.key]=range;
        }
        if(opt.mode==='shared'){
          for(const [source,set] of sources){
            if(set.length<2)continue;
            const visible=set.filter(g=>!q.hide.includes(g.key));
            const group=set.filter(g=>q.hide.includes(g.key));
            let allowed=null;
            for(const g of set)allowed=E.meet(allowed,c.domains[g.k]??null);
            for(const g of visible)allowed=E.meet(allowed,[c.rows[g.i].cells[g.k].v]);
            if(allowed?.length===0)return {...opt,state:'inconsistent',why:'The copies at '+
              set.map(g=>g.key).join(', ')+' have no value in common. Check their visible readings and declared ranges.'};
            if(!group.length)continue;
            const id=group[0].key;
            if(!visible.length&&allowed!==null)
              uncertain.push(...group.filter(g=>c.domains[g.k]==null).map(g=>g.key));
            if(allowed!==null)domains[id]=allowed;
            copies.push({id,keys:set.map(g=>g.key),visible:visible.map(g=>g.key),source:JSON.parse(source)});
            for(const g of group.slice(1)){
              reuse[g.key]=id;delete domains[g.key];
            }
          }
        }
        if(opt.mode==='three'&&active.some(i=>!q.hide.includes(i+'.register')&&![null,4,7].includes(c.rows[i].cells.register.v)))
          return {...opt,state:'inconsistent',why:'A visible reference lies outside the stated range.'};
      }
      const rows=active.map(i=>({i,cells:Object.fromEntries([...q.view,q.target].map(k=>
        [k,q.hide.includes(i+'.'+k)?{gap:reuse[i+'.'+k]||i+'.'+k}:{value:c.rows[i].cells[k].v}]))}));
      return {...opt,domains,reuse,copies,...bounded(reason(rows,q.view,q.target,domains),uncertain)};
    });
  }
  // A known range can bound a shared value. It cannot give a different,
  // previously unspecified entry permission to use that value. Keep a
  // negative result under the relaxation, never its surviving examples.
  function bounded(result,missing){
    if(!missing.length)return result;
    const why='The range for '+missing.join(', ')+' is unknown. The other restrictions can only limit the candidates.';
    if(result.state!=='none')return {state:'unknown',missing,why};
    const {proof,branches}=result;
    const bound=result.count==null?{}:{tested:result.count,failures:result.failures};
    return {state:'none',possible:0,count:null,method:'upper bound',proof,branches,missing,bound,
      why:why+' Even allowing every remaining candidate, no assignment works.'};
  }
  // Check forced equalities even when a range is missing or the search is
  // too large. Keep finite counts separate from conditional deductions.
  function reason(rows,view,target,domains={},visit=null){
    const proof=E.force(rows,view,target,domains);
    const missing=proof.unspecified;
    const result=missing.length?{state:'unknown',why:'No range was supplied for '+missing.join(', ')+'.'}:
      solve(rows,view,target,domains,visit);
    if(proof.refuted){
      if(result.state==='unknown'||result.state==='limit')
        return {state:'none',possible:0,count:null,method:'equality',proof,
          why:missing.length?'The number of possible fillings is unknown. Every filling fails.':
            'The comparison exceeds the search limit. Every filling fails.'};
      if(result.state!=='none')throw Error('Equality proof disagrees with enumeration');
    }
    if(missing.length){
      const cases=split(rows,view,target,domains);
      if(cases)return {state:'none',possible:0,count:null,method:'cases',branches:cases,
        why:'Every choice of the listed values leads to a contradiction. The remaining blanks have no specified range.'};
    }
    return proof.steps.length?{...result,proof}:result;
  }
  // Grant every unspecified blank as many values as needed. If even this
  // relaxation fails on every permitted finite assignment, no restriction
  // of the missing ranges can rescue the rule. One surviving branch alone
  // cannot tell us whether the original unspecified values would suffice.
  function split(rows,view,target,domains){
    const choices=Object.entries(domains).filter(([,d])=>d.length>1);
    const count=choices.reduce((n,[,d])=>n*d.length,1);
    if(count<=1||count>64||count*rows.length**2*(view.length+1)>1600000)return null;
    const cases=[];
    for(let i=0;i<count;i++){
      let j=i;
      const fill=Object.fromEntries(choices.map(([key,values])=>{
        const v=values[j%values.length];j=Math.floor(j/values.length);return [key,v];
      }));
      const restricted=Object.fromEntries(Object.entries(fill).map(([k,v])=>[k,[v]]));
      const proof=E.force(rows,view,target,{...domains,...restricted});
      if(!proof.refuted)return null;
      cases.push({fill,proof});
    }
    return cases;
  }
  // Closed list of admissible values for each gap. A gap may appear repeatedly
  // in the table. Equal IDs then require the same value across those cells.
  function solve(rows,view,target,domains,visit=null){
    const names=Object.keys(domains),ranges=Object.values(domains);
    for(const d of ranges){
      if(!Array.isArray(d)||!d.length||d.length!==new Set(d.map(x=>encode(x))).size)
        throw Error('Specify distinct possible values for each gap');
    }
    for(const row of rows)for(const field of [...view,target]){
      const x=row.cells[field];
      if(!x||own(x,'value')===own(x,'gap')||(own(x,'gap')&&!own(domains,x.gap)))throw Error('Missing range or known value');
    }
    const count=ranges.reduce((x,d)=>x*d.length,1);
    if(count>4096||count*rows.length*rows.length>1600000)return {state:'limit',
        why:'Too many combinations to check here. Restore some cells or restrict the rows.'};
    const overall=new Map(),targets=new Set(),failure=new Map(),sureTargets=new Set();
    const displayed=new Map();
    let possible=0,pass=null,clash=null,across=null,commonPairs=null;
    for(let w=0;w<count;w++){
      let work=w;
      const fill=Object.fromEntries(names.map((id,j)=>{
        const d=ranges[j],v=d[work%d.length];work=Math.floor(work/d.length);return [id,v];
      }));
      const val=x=>own(x,'gap')?fill[x.gap]:x.value;
      const data=rows.map(({i,cells})=>{
        const input=view.map(k=>val(cells[k])),key=encode(input),out=val(cells[target]);
        const record={i,input,out,fill};
        if(!overall.has(key))overall.set(key,record);
        else if(!across&&!equal(overall.get(key).out,out))across=[overall.get(key),record];
        displayed.set(key,input);targets.add(encode(out));
        if(own(cells[target],'value'))sureTargets.add(encode(out));
        return {key,out:encode(out),i};
      });
      const bad=new Set();
      for(const [j,b] of data.entries())for(let k=0;k<j;k++){
        const a=data[k];
        if(a.key===b.key&&a.out!==b.out)bad.add(a.i+','+b.i);
      }
      commonPairs=commonPairs===null?bad:new Set([...commonPairs].filter(k=>bad.has(k)));
      // Only a complete finite search reaches this hook. A worksheet can
      // retain joint possibilities without keeping every completed table.
      if(visit)visit(fill,bad.values().next().value);
      if(!bad.size){
        possible++;
        if(!pass)pass=fill;
      }else{
        const first=[...bad][0];
        failure.set(first,1+(failure.get(first)||0));
        if(!clash)clash={fill,pair:first.split(',').map(Number)};
      }
    }
    const fixed=across===null;
    return {state:!possible?'none':possible<count?'mixed':fixed?'fixed':'varies',count,possible,fixed,
      firstSuccess:pass,firstFailure:clash,across,possibleInputs:displayed.size,
      prescribedOutputs:sureTargets.size,differentOutputs:targets.size,
      unavoidables:[...commonPairs].map(s=>s.split(',').map(Number)),failures:Object.fromEntries(failure)};
  }
  return {solve,reason,options,bounded};
})();
if(typeof module!=='undefined')module.exports=Gaps;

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

/* Fixed binary comparisons for the reader and the accompanying paper.
 * No external input and no model execution. */
'use strict';
const Occasions=(()=>{
  function entry(word,enabled){
    if(!/^[01]{3}$/.test(word)||!/^[01]{2}$/.test(enabled)||
       typeof word!=='string'||typeof enabled!=='string')throw Error('Use three deliveries and two permissions.');
    const changed=[0,1].map(i=>word[i]!==word[i+1]);
    const made=changed.map((c,i)=>c&&enabled[i]==='1');
    const left=made[1]?word[1]:made[0]?word[0]:'None';
    const inferred=changed.includes(true)?String(1-Number(word[2])):'None';
    return {word,enabled,changed,made,left,inferred};
  }
  const words=['000','001','010','011','100','101','110','111'];
  // Compare signatures on both possible later deliveries and, for the
  // third use, all three possible selections. Only k=2 and n=2 are used.
  function groups(use){
    const byReply=new Map();
    for(const w of words){
      const replies=['0','1'].map(end=>{
        if(new Set(w+end).size<2)return 'Open';
        if(use==='latest')return end;
        if(use==='first')return w[0];
        if(use==='any')return w;
        throw Error('Choose latest, first or any.');
      });
      const key=replies.join('/');
      if(!byReply.has(key))byReply.set(key,{replies,words:[]});
      byReply.get(key).words.push(w);
    }
    return [...byReply.values()];
  }
  // Read a supplied log. A dash is the empty store, never a signal.
  // Count completed transmissions, ignoring permissions on nonchanges.
  function writes(deliveries,contents){
    if(typeof deliveries!=='string'||typeof contents!=='string'||
       deliveries.length!==contents.length||!(/^[0-9]{1,256}$/).test(deliveries)||
       !(/^[0-9-]{1,256}$/).test(contents))
      throw Error('Give one digit per reading and one digit or dash per stored value. Use the same length, from 1 to 256.');
    const fail=(i,why)=>({deliveries,contents,possible:false,position:i+1,why});
    if(contents[0]!=='-')return fail(0,'The first reading sets up the comparison. The store must be empty.');
    const forced=[],free=[];
    for(let i=1;i<deliveries.length;i++){
      const prior=deliveries[i-1],old=contents[i-1],now=contents[i];
      if(deliveries[i]===prior){
        if(now!==old)return fail(i,'An unchanged reading cannot offer a write.');
      }else if(now!==old){
        if(now!==prior)return fail(i,'A change can enter only the value just left.');
        forced.push(i+1);
      }else if(prior===old)free.push(i+1);
    }
    const final=forced.at(-1);
    const latest=final?[final,...free.filter(i=>i>final)]:[];
    return {deliveries,contents,possible:true,forced,free,latest,histories:(1n<<BigInt(free.length)).toString()};
  }
  return {entry,groups,writes};
})();
if(typeof module!=='undefined')module.exports=Occasions;

/* Restore excluded requirements while preserving the exact masks and question. */
'use strict';
const Challenge=(()=>{
  const key=r=>JSON.stringify([r.part,r.values]);
  // Freeze exactly the private settings in an exhibited witness. New local
  // records are free. Enumerate the remaining switches in the four-row proof.
  function extend(a,b){
    const chosen=new Map(a.variables.map((r,i)=>[key(r),a.settings[i]]));
    const locked=b.variables.map(r=>chosen.get(key(r)));
    const count=locked.filter(v=>v===undefined).length;
    if(count>12)return {state:'limit'};
    for(let candidate=0;candidate<2**count;candidate++){
      let t=candidate;
      const settings=locked.map(v=>{if(v!==undefined)return v;const bit=t%2;t>>=1;return bit});
      if(b.equations.every(row=>row.bits.reduce((v,i)=>v^settings[i],0)===row.result)){
        return {state:b.unknown.length?'open':'fits',settings};
      }
    }
    return {state:'conflict'};
  }
  function widen(T,c,q){
    T.validate(c,q);
    const current=c.modes?T.policy(c,q):T.infer(c,q);
    if(!q.skip.length||!['fits','constant'].includes(current.state))
      return {state:'inapplicable',current:current.state};
    const expanded={...q,skip:[]};
    const original=new Set(current.active);
    const full=c.modes?T.policy(c,expanded):T.infer(c,expanded);
    const res={state:full.state,original:current.state,restored:q.skip.length};
    if(!c.modes){
      if(full.conflicts.length){
        let winner;
        for(const pair of full.conflicts){
          const ids=[pair.i,pair.j],added=ids.filter(i=>!original.has(i));
          if(!winner||winner.added.length>added.length)winner={ids,added};
          if(added.length===1)break;
        }
        res.witness=winner;
      }
      if(current.state==='constant'){
        const base=current.active[0];
        const r=full.pairs.find(p=>p.req&&(p.i===base||p.j===base));
        res.sameConstant=r?{state:'conflict',rows:[r.i,r.j]}:{state:full.missing.length?'open':'fits'};
      }
      res.missingTargets=full.missing.length;
    }else{
      res.sameSettings=extend(current,full);
      if(full.state==='conflict'){
        if(q.skip.length>12)return {...res,witness:{ids:full.certificate,added:full.certificate.filter(i=>!original.has(i)),smallest:false}};
        let winner;
        for(let m=1;m<2**q.skip.length;m++){
          const selected=q.skip.filter((_,i)=>m&(1<<i));
          if(winner&&selected.length>=winner.added.length)continue;
          const take=T.policy(c,{...q,skip:q.skip.filter(k=>!selected.includes(k))});
          if(take.state==='conflict')winner={ids:take.certificate,added:selected};
        }
        res.witness=winner;
      }
    }
    return res;
  }
  return {widen};
})();
if(typeof module!=='undefined')module.exports=Challenge;

/* One examiner consulting a finite, static record. No Ada rules are applied. */
'use strict';
const Plan=(()=>{
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const raw=(c,row,key)=>c.rows[row].cells[key].v;
  // At most three successive consultations. A displayed value is not given
  // merely because the analyst knows which row is the actual one.
  function solve(T,c,q){
    T.validate(c,q);
    if(c.modes)return {state:'unavailable'};
    const initial=T.infer(c,q);
    const ids=initial.active;
    if(ids.length<2)return {state:'empty'};
    const fail=initial.conflicts[0];
    if(fail)return {state:'conflict',pair:[fail.i,fail.j]};
    const hidden=new Set(q.hide),missing=(i,k)=>hidden.has(i+'.'+k)||!!T.issue(c,i,k);
    const complete=q.view.filter(k=>!ids.some(i=>missing(i,k)));
    const masked=complete.length!==q.view.length||ids.some(i=>missing(i,q.target));
    const early=k=>q.early.includes(k);
    const ways=T.minimal(c,q,complete);
    const eligible=ways.filter(s=>s.filter(early).length<=1).map(a=>[...a].sort((x,y)=>Number(early(y))-Number(early(x))));
    const fixed=eligible.find(row=>row.length<=q.reads);
    const plan=fixed?tree(c,q.target,ids,fixed,q.reads,q.early,true):
      inspect(c,q.target,ids,q.view,q.reads,q.early,missing);
    if(plan.state==='open')return {state:'open',masked};
    if(fixed&&plan.state==='blocked')throw Error('Fixed strategy was incorrectly ruled out');
    return {state:fixed?'fixed':plan.state==='blocked'?'blocked':'adaptive',
      masked,separate:ways.length>0,fixed:fixed??null,plan,ways,eligible};
  }
  // Lower and upper checks. For a positive answer, never read a hidden
  // cell on a reached branch. To refute every possible plan, allow a
  // missing input to give away the entire row when read. Even then each
  // first choice must have a failing branch made of visible replies.
  function inspect(c,goal,ids,fields,time,expires,missing){
    const known=ids.filter(i=>!missing(i,goal));
    if(!known.length)return {state:'open'};
    if(known.length===ids.length){
      const good=tree(c,goal,ids,fields,time,expires,false,missing);
      if(good.state!=='blocked')return good;
      if(!fields.some(k=>ids.some(i=>missing(i,k))))return good;
    }
    const easier=tree(c,goal,known,fields,time,expires,false,missing,true);
    return easier.state==='blocked'?easier:{state:'open'};
  }
  function tree(c,goal,ids,fields,budget,expires=[],fixed=false,missing=null,gift=false){
    const target=i=>raw(c,i,goal);
    const early=k=>expires.includes(k);
    const response=(group,field)=>{
      const groups=new Map();
      for(const i of group){
        if(missing?.(i,field))continue;
        const name=JSON.stringify(raw(c,i,field));
        if(!groups.has(name))groups.set(name,[]);
        groups.get(name).push(i);
      }
      return groups;
    };
    function visit(group,remaining,time){
      const i=group[0],j=group.find(x=>!same(target(x),target(i)));
      if(j===undefined)return {state:'settled',result:target(i),rows:group};
      if(!remaining.length||time===0)
        return {state:'blocked',pair:[i,j],cause:time===0?'limit':'expired'};
      const reasons=[];
      for(const k of (fixed?remaining.slice(0,1):remaining)){
        if(!gift&&missing&&group.some(i=>missing(i,k)))continue;
        const next=remaining.filter(f=>f!==k&&!early(f));
        const answers=[];
        const branches=response(group,k);
        for(const [code,branch] of branches){
          const step=visit(branch,next,time-1);
          if(step.state==='blocked'){
            reasons.push({field:k,value:JSON.parse(code),step});
            break;
          }
          answers.push({value:JSON.parse(code),step});
        }
        if(answers.length===branches.size)
          return {state:'read',field:k,answers};
      }
      return {state:'blocked',reasons};
    }
    return visit(ids,fields,budget);
  }
  // Extend the exact decisions displayed, including early stops, freely
  // choosing a continuation only after an answer never seen before.
  function extend(T,c,q){
    T.validate(c,q);
    if(!q.skip.length||c.modes)return {state:'inapplicable'};
    const current=solve(T,c,q),full=solve(T,c,{...q,skip:[]});
    const result={state:full.state,original:current.state,masked:!!full.masked};
    if(!['adaptive','fixed'].includes(current.state))return result;
    const hidden=new Set(q.hide),missing=(i,k)=>hidden.has(i+'.'+k)||!!T.issue(c,i,k);
    function reuse(step,group,fields,time){
      if(step.state==='settled'){
        const bad=group.find(i=>!missing(i,q.target)&&!same(raw(c,i,q.target),step.result));
        if(bad!==undefined)return {state:'conflict',pair:[step.rows[0],bad],cause:'settled'};
        return {state:group.some(i=>missing(i,q.target))?'open':'fits'};
      }
      const remaining=fields.filter(k=>k!==step.field&&!q.early.includes(k));
      const observed=new Map();
      let uncertain=false;
      for(const i of group){
        if(missing(i,step.field)){uncertain=true;continue}
        const k=JSON.stringify(raw(c,i,step.field));
        if(!observed.has(k))observed.set(k,[]);
        observed.get(k).push(i);
      }
      for(const [key,ids] of observed){
        const old=step.answers.find(s=>JSON.stringify(s.value)===key);
        if(old){
          const res=reuse(old.step,ids,remaining,time-1);
          if(res.state==='conflict')return res;
          if(res.state==='open')uncertain=true;
        }else{
          const next=inspect(c,q.target,ids,remaining,time-1,[],missing);
          if(next.state==='open')uncertain=true;
          if(next.state==='blocked')return {state:'conflict',cause:'new reply',rows:ids};
        }
      }
      return {state:uncertain?'open':'fits'};
    }
    result.held=reuse(current.plan,c.rows.map((r,i)=>i),q.view,q.reads);
    if(['blocked','conflict'].includes(full.state)&&result.held.state==='open')result.held={state:'conflict'};
    if(result.held.state==='fits'&&!['adaptive','fixed'].includes(full.state))
      throw Error('An extended plan cannot be stronger than a new one');
    return result;
  }
  return {solve,tree,extend};
})();
if(typeof module!=='undefined')module.exports=Plan;

/* Keep an old message recoverable, or just keep its earlier use?
   Applies to a successful Keep result, with the same data and access. */
'use strict';
const Refine=(()=>{
  function compare(r){
    if(r.state!=='fits'||r.separate.length<2)return [];
    if(r.method==='common'){
      // Identical late possibilities mean there is exactly one smallest
      // division for each set of required uses, up to renaming.
      return r.separate.map(s=>{
        const choice={parts:s.parts.map(old=>({old,sub:r.joint.parts.filter(g=>old.includes(g[0]))})),count:r.joint.count};
        return {use:s.use,oldCount:s.count,best:choice,worst:choice};
      });
    }
    const all=(1<<r.types.length)-1,newCost=r.joint.counts;
    const members=g=>r.types.map((_,i)=>i).filter(i=>g&(1<<i));
    function choices(cost,m){
      const good=[];
      for(let g=m;g;g=(g-1)&m)
        if((g&(m&-m))&&cost[g]===1&&1+cost[m^g]===cost[m])good.push(g);
      return good;
    }
    const subdivide=m=>{
      const parts=[];
      while(m){const g=choices(newCost,m)[0];parts.push(members(g));m^=g}
      return parts;
    };
    return r.separate.map(s=>{
      const low=[0],high=[0],first=[0],last=[0];
      for(let m=1;m<=all;m++){
        low.push(Infinity);high.push(-1);first.push(0);last.push(0);
        for(const g of choices(s.counts,m)){
          const a=newCost[g]+low[m^g],b=newCost[g]+high[m^g];
          if(a<low[m]){low[m]=a;first[m]=g}
          if(b>high[m]){high[m]=b;last[m]=g}
        }
        if(!first[m]||!last[m])throw Error('No witness to an earlier division');
      }
      const exhibit=(cost,steps)=>{
        const parts=[];
        for(let m=all;m;m^=steps[m])parts.push({old:members(steps[m]),sub:subdivide(steps[m])});
        return {count:cost[all],parts};
      };
      return {use:s.use,oldCount:s.count,best:exhibit(low,first),worst:exhibit(high,last)};
    });
  }
  // This optional field names the actual old message. Its values are
  // supplied constraints and never offered as extra readings.
  function fixed(r,data,h){
    if(!h.legacy||r.state!=='fits')return;
    const byLabel=new Map();
    for(const [i,t] of r.types.entries()){
      const value=j=>data.rows[j].cells[h.legacy].v;
      const first=t.rows[0],label=value(first),key=JSON.stringify(label);
      const diff=t.rows.find(j=>JSON.stringify(value(j))!==key);
      if(diff!==undefined)return {state:'invalid',pair:[first,diff]};
      if(!byLabel.has(key))byLabel.set(key,{old:[],label});
      byLabel.get(key).old.push(i);
    }
    function split(old,goal){
      if(r.method==='common')return goal.parts.map(part=>part.filter(i=>old.includes(i))).filter(g=>g.length);
      let m=old.reduce((b,i)=>b|(1<<i),0);
      const groups=[];
      while(m){
        let g=m;
        for(;g;g=(g-1)&m)if((g&(m&-m))&&goal.counts[g]===1&&1+goal.counts[m^g]===goal.counts[m])break;
        if(!g)throw Error('The old group cannot be subdivided');
        groups.push(old.filter(i=>g&(1<<i)));
        m^=g;
      }
      return groups;
    }
    const parts=[...byLabel.values()].map(({old,label})=>({old,label,sub:split(old,r.joint)}));
    const lost=r.separate.filter(s=>parts.some(p=>split(p.old,s).length>1)).map(s=>s.use);
    return {state:'checked',count:parts.reduce((x,p)=>x+p.sub.length,0),parts,lost};
  }
  return {compare,fixed};
})();
if(typeof module!=='undefined')module.exports=Refine;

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

/* Independent verification. No search for a smallest code and no model.
   Each answer is a digit whose binary places are E mattered, L mattered. */
'use strict';
const AgeCheck=(()=>{
  const yes=(ok,line)=>{if(!ok)throw Error('Age proof does not check · '+line)};
  const key=JSON.stringify;
  const integers=(start,n)=>Array.from({length:n},(_,i)=>start+i);
  const es=integers(4,6),ls=integers(1,6);
  const reflect=s=>s==='-'?s:s.split(' ').map(k=>10-Number(k)).reverse().join(' ');
  const reverse=b=>2*(b%2)+Math.floor(b/2);
  const unique=a=>[...new Set(a)];
  const dis=(a,b)=>a.findIndex((v,i)=>v!==null&&b[i]!==null&&v!==b[i]);
  const code=(groups)=>groups.map(g=>g.slice().sort().join('')).sort().join('/');
  // The supplied CSVs have no multiline fields. Read them separately from
  // the Python projection that generated the 345 groups and line lists.
  function archive({starts,later}){
    function rows(text,header,number){
      const raw=text.replace(/\r\n/g,'\n').replace(/\n$/,'').split('\n');
      yes(raw[0]===header&&raw.length===number+1,'CSV heading and row count');
      const fields=header.split(',');
      return raw.slice(1).map((line,i)=>{
        const out=[];
        for(let k=0;k<line.length;){
          let value='';
          if(line[k]==='"'){
            k++;
            while(k<line.length&&line[k]!=='"')value+=line[k++];
            yes(line[k++]==='"','closing quote');
          }else while(k<line.length&&line[k]!==',')value+=line[k++];
          out.push(value);
          if(k<line.length)yes(line[k++]===',','comma after field');
        }
        yes(out.length===fields.length,'CSV width at '+(i+2));
        return Object.fromEntries(fields.map((name,j)=>[name,out[j]]));
      });
    }
    const first=rows(starts,'episode,gap,source,d,immediate,received,sent',18);
    const grid=rows(later,'first,second,kept,gap,source,d,immediate,received,sent,links,words,edit_E,edit_L,change_B_E,change_B_L',5832);
    function ages(r){
      const ts=t=>Array.from(t.matchAll(/[01]/g),m=>m.index);
      const incoming=ts(r.immediate),replies=ts(r.received);
      yes(incoming.length===2&&replies.length===2&&incoming[1]<replies[0]&&replies[1]-replies[0]===4,
        'two openings and fixed return duration');
      return incoming.map(t=>replies[0]-t);
    }
    const all=first.map((item,i)=>{
      yes(item.episode===String(i),'preparation reference');
      return ages(item);
    });
    const uniqueRows=new Set();
    for(const r of grid){
      const a=all[Number(r.first)],b=all[Number(r.second)];
      yes(!!a&&!!b,'known preparations');
      const shared=a.filter(t=>b.includes(t)).sort((x,y)=>x-y);
      yes((shared.join(' ')||'-')===r.kept,'intersection in preparation');
      const [e,l]=ages(r);
      r.e=e;r.l=l;
      r.u=r.words!==r.edit_E;r.v=r.words!==r.edit_L;
      yes(r.u===r.links.includes('E')&&r.v===r.links.includes('L'),'fixed references and edited expressions');
      uniqueRows.add(key([r.first,r.second,r.gap,r.source,r.d]));
    }
    yes(uniqueRows.size===5832,'distinct original cases');
    return {first,grid,all};
  }
  function verify(c){
    yes(c.id==='uses'&&c.whole.length===345,'case');
    const data=new Map(),lines=new Set(),source=archive(c.ageEvidence);
    const sets=unique(c.whole.map(r=>r[0])).sort();
    yes(sets.length===23,'retained sets');
    const get=(s,e,l)=>data.get(key([s,e,l]));
    for(const [s,e,l,a,b,refs] of c.whole){
      yes(typeof a==='boolean'&&typeof b==='boolean'&&es.includes(e)&&ls.includes(l)&&
        e-l>=1&&e-l<=3&&!get(s,e,l)&&refs.length,'unique comparison');
      yes(a===s.split(' ').includes(String(e))&&b===s.split(' ').includes(String(l)),'recorded membership');
      for(const t of refs){
        yes(Number.isInteger(t)&&t>=2&&t<=5833&&!lines.has(t),'archive line');
        const row=source.grid[t-2];
        yes(row.kept===s&&row.e===e&&row.l===l&&row.u===a&&row.v===b,'source comparison on line '+t);
        lines.add(t);
      }
      data.set(key([s,e,l]),{s,e,l,value:2*Number(a)+Number(b),lines:refs});
    }
    yes(lines.size===5832,'number of lines');
    const positions=[];
    for(const e of es)for(const l of ls)if(l<e&&e-l<=3){
      positions.push([e,l]);
      for(const s of sets){
        const row=get(s,e,l);
        yes(row&&get(reflect(s),10-l,10-e)?.value===reverse(row.value),'crossing and reflected answers');
      }
    }
    const distinct=(ss,what)=>yes(unique(ss.map(key)).length===ss.length,what);
    distinct(sets.map(s=>positions.map(([e,l])=>get(s,e,l).value)),'retained set distinctions');
    distinct(positions.map(([e,l])=>sets.map(s=>get(s,e,l).value)),'age pair distinctions');
    // Compare all assignments up to renaming the first messages. Test
    // compatibility directly on the pair of results. No gap formula needed.
    const clash=(a,b)=>sets.some(s=>ls.some(l=>{
      const x=get(s,a,l),y=get(s,b,l);return x&&y&&x.value!==y.value;
    }));
    const conflicts=new Set();
    for(const x of es)for(const y of es)if(clash(x,y))conflicts.add(x+'-'+y);
    const admissible=new Set();
    let divisions=0;
    function all(i,g){
      if(i===es.length){
        divisions++;
        if(!g.some(p=>p.some(x=>p.some(y=>conflicts.has(x+'-'+y)))))admissible.add(code(g));
        return;
      }
      for(let j=0;j<g.length;j++){
        g[j].push(es[i]);all(i+1,g);g[j].pop();
      }
      all(i+1,[...g,[es[i]]]);
    }
    all(0,[]);
    const proofs=[];
    let totals=0,checks=0;
    for(const certificate of c.ageOrders){
      const {first,messages,apart}=certificate;
      yes(first.every(g=>g.length&&g.every(x=>es.includes(x)))&&first.flat().sort().join('')==='456789','partition');
      yes(admissible.delete(code(first)),'feasible division, once');
      yes(messages.every(x=>typeof x==='string'&&/^[.0123]{6}$/.test(x)),'answer format');
      const records=[];
      let covered=0;
      for(const [i,group] of first.entries())for(const s of sets){
        const table=ls.map(l=>group.map(e=>get(s,e,l)).filter(Boolean));
        const answers=table.map(rows=>{
          if(!rows.length)return null;
          yes(rows.every(row=>row.value===rows[0].value),'same middle input');
          return rows[0].value;
        });
        const output=messages.findIndex(word=>answers.every((v,i)=>v===null||word[i]===String(v)));
        yes(output>=0,'no second message for a block');
        for(const r of table.flat())for(const t of r.lines){
          const row=source.grid[t-2];
          yes(group.includes(row.e)&&row.kept===s&&messages[output][row.l-1]===String(2*Number(row.u)+Number(row.v)),
              'decoder disagrees with original edits on line '+t);
          covered++;
        }
        records.push({i,s,answers,output,table});
      }
      yes(covered===lines.size,'assignment covers every line');
      totals+=covered;
      const separate=apart.map(([i,s])=>records.find(row=>row.i===i&&row.s===s));
      yes(separate.length===messages.length&&separate.every(Boolean),'equal lower and upper counts');
      for(const [i,a]of separate.entries())for(const b of separate.slice(0,i)){
        yes(dis(a.answers,b.answers)>=0,'a pair in the lower witness can actually share');
        checks++;
      }
      const item={first,messages,records,separate,covered};
      if(certificate.earlier)item.change=repair(item,certificate.earlier);
      proofs.push(item);
    }
    yes(!admissible.size,'missing first division');
    proofs.sort((a,b)=>a.first.length-b.first.length||a.messages.length-b.messages.length);
    const choices=unique(proofs.map(r=>r.first.length)).map(n=>{
      const a=proofs.filter(r=>r.first.length===n);
      return {size:n,least:a[0].messages.length,solutions:a};
    });
    const revisions=proofs.filter(p=>p.change);
    yes(revisions.length===1&&code(revisions[0].first)==='48/59/6/7','earlier attempt on 48 and 59');
    const checked={sets,positions,get,choices,divisions,checks,totals,source,revised:revisions[0]};
    // Check all access orders separately. The functions below receive
    // only the value or message available at the relevant handover.
    for(const order of ['eSl','lSe','Sel','Sle','elS','leS']){
      const rows=order[0]==='S'?[choices.at(-1).solutions[0]]:
        order[2]==='S'?[choices[0].solutions[0]]:proofs;
      for(const row of rows){
        const r=reader(checked,order,row);
        for(const record of data.values()){
          const x={S:record.s,l:record.l,e:record.e};
          const a=r.first(x[order[0]]),b=r.next(a,x[order[1]]);
          yes(r.last(b,x[order[2]])===record.value,'handover for '+order);
        }
      }
    }
    return checked;
  }
  function reader(proof,order,choice){
    const mirror=order.indexOf('l')<order.indexOf('e');
    const mapSet=s=>mirror?reflect(s):s;
    const age=v=>mirror?10-v:v;
    const group=e=>choice.first.findIndex(g=>g.includes(e));
    const history=choice.first.map((g,i)=>new Map(choice.records.filter(t=>t.i===i).map(t=>[t.s,t.output])));
    return {
      first:x=>order[0]==='S'?proof.sets.indexOf(mapSet(x)):group(age(x)),
      next:(a,y)=>{
        if(order[0]==='S')return history[group(age(y))].get(proof.sets[a]);
        if(order[1]==='S')return history[a].get(mapSet(y));
        const ok=proof.positions.flatMap(([e,l],j)=>group(e)===a&&l===age(y)?[j]:[]);
        yes(ok.length===1,'possible age pairs at the middle step');
        return ok[0];
      },
      last:(b,z)=>{
        let word;
        if(order[2]==='S'){
          const [e,l]=proof.positions[b],set=mapSet(z).split(' ');
          word=2*Number(set.includes(String(e)))+Number(set.includes(String(l)));
        }else word=Number(choice.messages[b][age(z)-1]);
        yes(Number.isInteger(word)&&word>=0&&word<=3,'unassigned answer');
        return mirror?reverse(word):word;
      }
    };
  }
  // One specific, adequate coding of the information at the second
  // boundary. The old assignment is fixed by the first covering word.
  function repair(proof,earlier){
    const {first,records,messages}=proof;
    yes(earlier.length===messages.length+1&&earlier.every(m=>/^[.0123]{6}$/.test(m)),'older code');
    const all=earlier.map(()=>[]);
    for(const [k,r]of records.entries()){
      const before=earlier.findIndex(w=>r.answers.every((v,j)=>v===null||w[j]===String(v)));
      yes(before>=0,'old instruction omitted a case');
      all[before].push(k);
    }
    yes(all.every(g=>g.length),'every earlier label is actually assigned');
    // Exact conflict witnesses use the rows, not unneeded replies
    // supplied for a branch the earlier record could never reach.
    function objection(a,b){
      for(const x of a)for(const y of b){
        const z=dis(records[x].answers,records[y].answers);
        if(z>=0)return {x,y,z};
      }
      return null;
    }
    const clashes=all.map((a,i)=>all.map((b,j)=>i===j?null:objection(a,b)));
    yes(clashes.every((row,i)=>row.every((v,j)=>i===j||v)),'two old messages can be combined');
    // If only one old group may split, all other groups must be kept
    // distinct. Each freed case can join any compatible group because
    // all members of the split group already agree on common replies.
    const moves=all.map((a,i)=>a.map(x=>({x,into:all.flatMap((b,j)=>
      i!==j&&!objection([x],b)?[j]:[])})));
    const options=moves.flatMap((row,i)=>row.every(r=>r.into.length)?[i]:[]);
    yes(options.length===1,'which old group has a one-group repair');
    const drop=options[0],tags=all.map(g=>g.slice());
    tags[drop]=[];
    for(const {x,into}of moves[drop]){
      yes(into.length===1,'unique destinations');
      tags[into[0]].push(x);
    }
    const next=tags.map(g=>ls.map((_,z)=>{
      const answers=unique(g.map(x=>records[x].answers[z]).filter(v=>v!==null));
      yes(answers.length<=1,'repair changes a required response');
      return answers[0]??null;
    }));
    let count=0;
    for(const [i,g]of tags.entries())for(const x of g)for(const t of records[x].table.flat()){
      yes(next[i][t.l-1]===t.value,'repaired instruction on original row');
      count+=t.lines.length;
    }
    yes(count===proof.covered&&tags.filter(g=>g.length).length===messages.length,'complete repair');
    // Guards for the specific worked explanation, including the two
    // overlap ages and the two particular incompatible destinations.
    yes(all.length===23&&drop===3&&all[drop].length===2,'published old label');
    const [a,b]=moves[drop];
    yes(key([a.into,b.into])==='[[18],[22]]'&&
        key(records[a.x].answers)==='[0,0,0,null,2,3]'&&
        key(records[b.x].answers)==='[null,null,null,2,2,3]'&&
        clashes[drop][18].z===3&&clashes[drop][22].z===2,'published split and witnesses');
    // Prepare each destination while retaining the previous source.
    // Every service still has to work between two changes of the rules.
    const ready=next.map(row=>row.slice());
    ready[drop]=Array.from(earlier[drop],v=>v==='.'?null:Number(v));
    const live=all.map(g=>g.slice()),handover=[];
    function verifyStep(label,reader){
      let lines=0;
      const seen=new Set();
      live.forEach((g,i)=>{
        for(const x of g){
          yes(!seen.has(x),'one address for each earlier situation');
          seen.add(x);
          for(const row of records[x].table.flat()){
            yes(reader[i][row.l-1]===row.value,'intermediate reply on original case');
            lines+=row.lines.length;
          }
        }
      });
      yes(lines===count&&seen.size===records.length,'working intermediate rule');
      handover.push({label,labels:live.filter(g=>g.length).length,lines});
    }
    verifyStep('Reader prepared. Both cases still use 4.',ready);
    for(const {x,into} of moves[drop]){
      live[drop]=live[drop].filter(t=>t!==x);live[into[0]].push(x);
      verifyStep('Sender moved one case to '+(into[0]+1)+'.',ready);
    }
    yes(key(live)===key(tags),'same revised endpoint');
    verifyStep('Retire the old replies to 4.',next);
    const ordinary=standardRoute(proof,all,earlier,tags);
    const replyProof=typeof module==='undefined'?Replies:require('./replies.js');
    const uses=replyProof.archive(records,all,earlier,messages,ordinary);
    return {first,earlier,all,clashes,moves,drop,tags,next,count,ready,handover,ordinary,uses};
  }
  // The certificate of sufficiency for 22 uses another assignment.
  // A slot is a physical channel value. A destination is a group in
  // the certificate. They need not have the same numerical name.
  function standardRoute(proof,old,earlier,repair){
    const {records,messages}=proof;
    const index=old.map(g=>unique(g.map(x=>records[x].output)));
    const split=index.flatMap((g,i)=>g.length>1?[i]:[]);
    const whole=index.flatMap((g,i)=>g.length===1?[i]:[]);
    const here=old.map(g=>g.slice()),readers=earlier.slice(),address=Array(messages.length).fill(null);
    const actions=[],rounds=[];
    function check(op){
      const visited=new Set();
      let lines=0;
      here.forEach((g,i)=>g.forEach(x=>{
        yes(!visited.has(x),'standard route duplicates an early case');visited.add(x);
        for(const row of records[x].table.flat()){
          yes(readers[i][row.l-1]===String(row.value),'standard route changes an answer');
          lines+=row.lines.length;
        }
      }));
      yes(visited.size===records.length&&lines===proof.covered,'full intermediate comparison');
      actions.push({...op,lines,labels:here.filter(g=>g.length).length});
    }
    function prepare(target,i){
      yes(address[target]===null&&!address.includes(i),'assigning a live slot');
      address[target]=i;readers[i]=messages[target];
      check({kind:'reader',slot:i,target});
    }
    for(const i of whole.concat(split)){
      const fresh=index[i].filter(k=>address[k]===null),reuse=fresh.shift();
      // Keep the old reader at i until all cases not staying have left.
      for(const target of fresh){
        const j=here.findIndex((g,a)=>!g.length&&!address.includes(a));
        yes(j>=0,'spare address required on standard route');prepare(target,j);
      }
      for(const x of old[i]){
        const target=records[x].output;
        if(target===reuse)continue;
        const to=address[target];
        yes(to!==null&&i!==to&&here[i].includes(x),'unprepared receiver');
        here[i]=here[i].filter(k=>k!==x);here[to].push(x);
        check({kind:'sender',x,from:i,to});
      }
      if(reuse!==undefined)prepare(reuse,i);
      rounds.push({old:i,after:actions.length,labels:here.filter(g=>g.length).length});
    }
    yes(new Set(address).size===messages.length&&!address.includes(null)&&
      here.every((g,i)=>g.every(x=>address[records[x].output]===i)),'ordinary destination');
    const witness=[357,2752].map(t=>records.findIndex(r=>r.table.flat().some(row=>row.lines.includes(t))));
    yes(witness.every(k=>old[7].includes(k)&&repair[7].includes(k))&&
      key(witness.map(i=>records[i].output+1))==='[16,20]'&&
      key(split.map(i=>i+1))==='[4,8,9,12,15,16]','two distinct endpoints');
    return {split,address,witness,actions,rounds,target:records.map(r=>r.output)};
  }
  function summary(c){
    const a=verify(c);
    return {case:c.id,scope:'Examiner only. Complete retained-age grid. E age, kept set, L age. Opposite order by reflection.',
      key:'Grid entries are set, E age, L age, E changed, L changed, lines in later.csv. A first group is indexed from 0. A second message gives outcomes at L ages 1 to 6. E changed contributes 2 and L changed 1. A dot is unconstrained. Assign each (first group, set) the first compatible message. Each apart list gives equally many such contexts that cannot share.',
      allFirstDivisions:a.divisions,pairChecks:a.checks,lineChecks:a.totals,
      repair:{note:'All array indices here count from zero. Contexts are listed in order. Each label names a list of context indices. tags and handover give the one-group repair. ordinary gives a separate route to the assignment used in the age proof. A reader step puts target replies into a slot. A sender step moves context x. address maps final target to slot. uses gives old and final requirements, exits, blockers and alternative passages. In uses, k is a zero-based L age, x and y are context indices, slot is a fixed physical code, and first counts completed steps from 1. A reader event either prepares the named target or edits only the listed ages. Each slot and age in ever is charged on its first actual different use.',
        contexts:a.revised.records.map(r=>[r.i,r.s,r.answers]),...a.revised.change},
      costs:a.choices.map(({size,least,solutions})=>({first:size,second:least,divisions:solutions.map(r=>
        ({first:r.first,second:r.messages.length}))})),proofs:c.ageOrders,grid:c.whole,source:c.ageEvidence};
  }
  return {verify,reader,summary,reflect,reverse,dis};
})();
if(typeof module!=='undefined')module.exports=AgeCheck;

/* Two transmissions from the same declared early records. Only the
   selected X is available at the first step. The next step sees exactly
   the first message and the remaining early fields Y. No history is run. */
'use strict';
const Stages=(()=>{
  const bits=(n,test)=>Array.from({length:n},(_,i)=>i).filter(i=>test&(1<<i));
  const lowbit=mask=>mask&-mask;
  // A set of pair types may share a second message precisely if it
  // admits each required use under the late permissions of Keep.
  function permissions(r){
    const n=r.types.length,all=1<<n;
    if(r.method==='groups')return r.joint.counts.map(x=>x===1);
    const members=r.joint.parts.map(g=>g.reduce((s,i)=>s|(1<<i),0));
    return Array.from({length:all},(_,m)=>!!m&&members.some(g=>(g&m)===m));
  }
  // The indivisible blocks are the cells of (first message,Y). A second
  // message may combine several of them, including from different first
  // messages. Count every way to choose the group of the first block
  // left over, using downward closure of the permitted groups.
  function divide(units,can){
    const limit=1<<units.length;
    const join=[0],counts=[0],take=[0];
    for(let m=1;m<limit;m++){
      const f=lowbit(m);
      join[m]=join[m^f]|units[31-Math.clz32(f)];
      if(can[join[m]]){counts[m]=1;take[m]=m;continue}
      let fewest=Infinity;
      for(let g=m;g;g=(g-1)&m){
        if(!(g&f)||!can[join[g]])continue;
        const count=1+counts[m^g];
        if(count<fewest){fewest=count;take[m]=g}
        if(fewest===2)break;
      }
      if(!take[m])throw Error('An indivisible block was impossible');
      counts[m]=fewest;
    }
    const parts=[];
    for(let m=limit-1;m;m^=take[m])parts.push(join[take[m]]);
    return parts;
  }
  function order(r,h,field,can,data,P){
    const n=r.types.length;
    const slot=h.before.indexOf(field),later=h.before.filter(k=>k!==field);
    // Map literal values, never line labels, to early input types.
    const xs=[],indices=new Map();
    const pairs=r.types.map(({values},i)=>{
      const x=JSON.stringify(values[slot]);
      if(!indices.has(x)){indices.set(x,xs.length);xs.push(values[slot])}
      return {id:i,x:indices.get(x),y:values.filter((_,k)=>k!==slot)};
    });
    const count=xs.length;
    const rows=Array.from({length:count},(_,i)=>({firstCount:i+1,tried:0,possible:0,least:null,
      forced:0,example:null,...(count<=3?{trials:[]}:{})}));
    const pieces=[null];
    for(let m=1;m<(1<<count);m++){
      const keyed=new Map();
      for(const a of pairs)if(m&(1<<a.x)){
        const key=JSON.stringify(a.y);
        keyed.set(key,(keyed.get(key)||0)|(1<<a.id));
      }
      pieces[m]=[...keyed.values()];
    }
    function cost(list){
      const row=rows[list.length-1];row.tried++;
      const units=[],owner=[];
      for(const [i,group] of list.entries()){
        for(const m of pieces[group]){
          if(!can[m]){
            if(row.trials)row.trials.push({first:list.map(a=>bits(count,a)),blocked:bits(n,m),
              reason:r.bad?.findIndex(g=>(g.mask&m)===g.mask)});
            return;
          }
          units.push(m);owner.push(i);
        }
      }
      row.possible++;
      let forced=true;
      for(let i=0;i<units.length&&forced;i++)for(let j=0;j<i;j++){
        if(owner[i]!==owner[j]&&can[units[i]|units[j]]){forced=false;break}
      }
      if(forced)row.forced++;
      // No staged rule can improve on joint access to X and Y.
      if(!row.trials&&row.least===r.joint.count)return;
      const division=divide(units,can);
      const e={first:list.map(m=>bits(count,m)),second:division.map(m=>bits(n,m)),forced};
      if(row.trials)row.trials.push(e);
      if(row.least!==null&&division.length>=row.least)return;
      row.least=division.length;
      row.example=e;
    }
    // Enumerate unordered partitions once, using the block containing
    // the first remaining value to break the label symmetry.
    function part(left,groups){
      if(!left){cost(groups);return}
      const head=lowbit(left);
      for(let m=left;m;m=(m-1)&left)if(m&head)part(left^m,[...groups,m]);
    }
    part((1<<count)-1,[]);
    const first=rows.find(s=>s.possible);
    if(!first||rows.at(-1).least!==r.joint.count)throw Error('Keeping X must allow joint access');
    for(const s of rows)for(const e of s.trials||[s.example]){
      if(!e||e.blocked)continue;
      const index=pairs.map(({id,x,y})=>({first:e.first.findIndex(g=>g.includes(x)),y,
        second:e.second.findIndex(g=>g.includes(id)),id}));
      const mapping=new Map();
      for(const item of index){
        const label=JSON.stringify([item.first,item.y]);
        if(mapping.has(label)&&mapping.get(label).second!==item.second)throw Error('The second process looked back');
        if(!mapping.has(label))mapping.set(label,{first:item.first,y:item.y,second:item.second,types:[]});
        mapping.get(label).types.push(item.id);
      }
      e.update=[...mapping.values()];
      e.readers=e.second.map(group=>h.uses.map(use=>{
        const ids=group.flatMap(i=>r.types[i].rows);
        const plan=P.tree(data,use,ids,h.after,h.budget);
        if(plan.state==='blocked')throw Error('The proposed second message cannot be used');
        return {use,plan};
      }));
    }
    return {field,later,xs,rows,first:first.firstCount,second:r.joint.count,
      together:first.least===r.joint.count,secondAtFirst:first.least,
      firstAtSecond:rows.find(s=>s.least===r.joint.count).firstCount};
  }
  function compare(r,h,data,P){
    if(h.before.length<2)return {state:'one'};
    if(r.types.length>9)return {state:'limit'};
    const can=permissions(r);
    return {state:'checked',orders:h.before.map(key=>order(r,h,key,can,data,P))};
  }
  // A separate proof, for a position, an arbitrary row of bits, then
  // the same position. The row of bits is read as a single middle input.
  function returning(n,m){
    if(!Number.isInteger(n)||n<1||n>1000000||!Number.isInteger(m)||m<1||m>1000000)
      throw Error('Use whole numbers from 1 to 1,000,000.');
    const size=Math.ceil(n/m);
    return {largest:size,second:size<=40?String(2**size):'2^'+size};
  }
  // Which way can we recode? Preserving an old code asks for old(new).
  // Using only what survived asks for new(old). Access to the original
  // input opens a third comparison. Count old groups split by a redesign.
  function redesign(r,old){
    const n=r.types.length,groups=old.parts.map(g=>g.old);
    let fromOld=null;
    const mask=g=>g.reduce((m,i)=>m|(1<<i),0);
    if(!old.lost.length){
      if(r.method==='common')fromOld=r.joint.parts;
      else fromOld=divide(groups.map(mask),permissions(r)).map(m=>bits(n,m));
    }
    let forced=groups.map((_,i)=>i),number=0;
    // Keep a witness for every combination of costs among smallest rules.
    // Minima taken separately need not belong to any single procedure.
    const variants=new Map();
    function assess(parts){
      const ids=Array(n);parts.forEach((g,j)=>g.forEach(i=>{ids[i]=j}));
      const counts=groups.map(g=>new Set(g.map(i=>ids[i])).size);
      const changed=counts.flatMap((x,i)=>x>1?[i]:[]);
      const side=Math.max(...counts);
      forced=forced.filter(i=>counts[i]>1);number++;
      const k=changed.length+','+side;
      if(!variants.has(k))variants.set(k,{parts,split:changed,labels:side,ways:0});
      ++variants.get(k).ways;
    }
    if(r.method==='common')assess(r.joint.parts);
    else{
      const cost=r.joint.counts;
      function best(left,parts){
        if(!left){assess(parts);return}
        for(let g=left;g;g=(g-1)&left)
          if((g&lowbit(left))&&cost[g]===1&&cost[left^g]+1===cost[left])
            best(left^g,[...parts,bits(n,g)]);
      }
      best((1<<n)-1,[]);
    }
    const costs=[...variants.values()].sort((a,b)=>a.split.length-b.split.length||a.labels-b.labels);
    const alternatives=costs.filter((v,i)=>!costs.slice(0,i).some(w=>w.labels<=v.labels));
    return {fromOld,smallest:r.joint.count,number,minimal:alternatives[0],extra:alternatives.at(-1),
      forced,alternatives,examples:costs,costs:costs.map(v=>[v.split.length,v.labels,v.ways])};
  }
  return {compare,returning,redesign};
})();
if(typeof module!=='undefined')module.exports=Stages;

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

/* A message fixed before the use and the late readings are known.
   This is a finite calculation for the examiner. It never runs a model. */
'use strict';
const Carry=(()=>{
  const P=typeof module==='undefined'?Plan:require('./plan.js');
  const stages=typeof module==='undefined'?Stages:require('./stages.js');
  const transition=typeof module==='undefined'?Transition:require('./transition.js');
  const refine=typeof module==='undefined'?Refine:require('./refine.js');
  const enc=JSON.stringify;
  const same=(x,y)=>enc(x)===enc(y);
  function initial(c){
    return c.modes?null:{legacy:'',...preset(c)};
  }
  function preset(c){
    if(c.modes)return null;
    if(c.defaults)return {...JSON.parse(enc(c.defaults)),legacy:''};
    const is=key=>c.custom&&key===c.template;
    if(is('repair')||is('words')||is('changes')||is('rectangle'))
      return {before:['f1'],after:['f2'],uses:['f4'],budget:1,full:false,legacy:'f3'};
    if(is('revision'))
      return {before:['f1'],after:['f2'],uses:['f3','f4'],budget:1,full:false};
    if(is('pair'))
      return {before:['f1','f2'],after:['f3','f4','f5','f6','f7','f8'],uses:['f9','f10'],budget:1,full:false};
    if(is('later'))
      return {before:['f1','f2'],after:[],uses:['f3','f4'],budget:1,full:false};
    if(is('seven')||is('repeated'))
      return {before:['f1','f2'],after:['f3'],uses:['f4'],budget:1,full:false};
    if(is('three'))
      return {before:['f1'],after:['f2','f3','f4'],uses:['f5'],budget:1,full:false};
    return {before:c.view.slice(0,1),after:c.view.slice(1),uses:[c.target],budget:1,full:false};
  }
  function validate(c,h){
    if(c.modes){if(h!==null)throw Error('No earlier message in this comparison');return}
    if(!h||!same(Object.keys(h).sort(),['after','before','budget','full','legacy','uses'])||typeof h.legacy!=='string'||
       ![0,1,2,3].includes(h.budget)||typeof h.full!=='boolean'||
       ![h.before,h.after,h.uses].every(Array.isArray)||!h.uses.length||h.uses.length>3)
      throw Error('Invalid message comparison');
    const keys=[...h.before,...h.after,...h.uses,...(h.legacy?[h.legacy]:[])];
    if(keys.length!==new Set(keys).size||!keys.every(k=>Object.keys(c.columns).includes(k)))
      throw Error('Each field must have one role');
    if(h.full&&(h.legacy||!c.whole||!same(h.before,c.defaults.before)||!same(h.after,c.defaults.after)||
                 !h.uses.every(k=>c.defaults.uses.includes(k))))throw Error('Unexpected columns for the full grid');
  }
  function dataset(c,q){
    if(!q.carry.full)return c;
    const rows=c.whole.map(([kept,ageE,ageL,usedE,usedL,lines])=>({
      cells:Object.fromEntries(Object.entries({kept,ageE,ageL,usedE,usedL}).map(([k,v])=>[k,{v}])),
      lines,name:'Line '+lines[0]+(lines.length>1?' and '+(lines.length-1)+' more':'')
    }));
    return {rows,columns:c.columns,id:c.id};
  }
  function base(T,c,q){
    T.validate(c,q);
    if(!q.carry)return {state:'unavailable'};
    const {before,uses,budget,full}=q.carry;
    const after=budget?q.carry.after:[];
    if(full&&(q.skip.length||q.hide.length))return {state:'masked'};
    const data=dataset(c,q);
    const active=data.rows.map((r,i)=>i).filter(i=>!q.skip.includes(i));
    if(!active.length)return {state:'empty'};
    const keys=[...before,...after,...uses];
    if(active.some(i=>keys.some(k=>q.hide.includes(i+'.'+k)||T.issue(data,i,k))))return {state:'open'};
    const value=(i,f)=>data.rows[i].cells[f].v;
    const record=(i,fields)=>fields.map(f=>value(i,f));
    const early=new Map(),types=[];
    for(const i of active){
      const values=record(i,before),key=enc(values);
      if(!early.has(key)){
        const item={values,rows:[]};
        early.set(key,item);types.push(item);
      }
      early.get(key).rows.push(i);
    }
    const indexes=types.map((_,i)=>i),n=types.length;
    const rowsOf=group=>group.flatMap(i=>types[i].rows);
    const output={types,records:active.length,lines:full?data.rows.reduce((a,r)=>a+r.lines.length,0):active.length};
    const tree=(group,use)=>P.tree(data,use,rowsOf(group),after,budget);
    // Each earlier record on its own must at least admit a procedure.
    for(const i of indexes)for(const use of uses){
      const failed=tree([i],use);
      if(failed.state==='blocked')return {state:'impossible',...output,failed,type:i,use};
    }
    const pack=(group,goals)=>({group,readers:goals.map(use=>{
      const plan=tree(group,use);
      if(plan.state==='blocked')throw Error('Invalid common procedure');
      return {use,plan};
    })});
    // When every earlier type occurs with precisely the same late vectors,
    // two unequal answer tables cannot share. Equal ones can share a reader.
    const byLate=types.map(t=>new Map(t.rows.map(i=>[enc(record(i,after)),i])));
    const common=[...byLate[0].keys()].sort();
    if(byLate.every(x=>same([...x.keys()].sort(),common))){
      function aligned(goals){
        const groups=new Map();
        for(const i of indexes){
          const key=enc(common.map(late=>record(byLate[i].get(late),goals)));
          if(!groups.has(key))groups.set(key,[]);
          groups.get(key).push(i);
        }
        const parts=[...groups.values()];
        const differences=[];
        for(const [j,g] of parts.entries())for(const h of parts.slice(0,j)){
          for(const late of common){
            const i=byLate[g[0]].get(late),k=byLate[h[0]].get(late);
            const use=goals.find(x=>!same(value(i,x),value(k,x)));
            if(use!==undefined){differences.push({types:[g[0],h[0]],pair:[i,k],use});break}
          }
        }
        return {count:parts.length,parts,differences};
      }
      const joint=aligned(uses);
      return {state:'fits',...output,method:'common',contexts:common.length,
        separate:uses.map(use=>({use,...aligned([use])})),
        joint,messages:joint.parts.map(group=>pack(group,uses))};
    }
    // Otherwise construct the minimal forbidden groups for each use. A
    // proper subset of a successful group can always reuse its procedure.
    if(n>9||after.length>6)return {state:'limit',...output};
    const all=(1<<n)-1;
    const members=m=>indexes.filter(i=>m&(1<<i));
    const bad=[];
    for(const use of uses){
      const forbidden=[];
      for(let m=1;m<=all;m++){
        if(!(m&(m-1))||forbidden.some(f=>(f&m)===f))continue;
        const group=members(m);
        const failure=tree(group,use);
        if(failure.state==='blocked'){
          forbidden.push(m);
          bad.push({use,mask:m,group,failure});
        }
      }
    }
    function divide(goals){
      const masks=bad.filter(f=>goals.includes(f.use)).map(f=>f.mask);
      const good=[false],count=[0],choice=[0];
      for(let m=1;m<=all;m++){
        good.push(!masks.some(f=>(f&m)===f));
        if(good[m]){count.push(1);choice.push(m);continue}
        let best=n+1,part=0;
        // In any partition some block contains the first remaining type.
        for(let g=m;g;g=(g-1)&m){
          if(good[g]&&(g&(m&-m))&&1+count[m^g]<best){best=1+count[m^g];part=g}
        }
        if(!part)throw Error('No code for an individually feasible case');
        count.push(best);choice.push(part);
      }
      const parts=[];
      for(let m=all;m;m^=choice[m])parts.push(members(choice[m]));
      return {count:count[all],parts,counts:count};
    }
    const joint=divide(uses);
    return {state:'fits',method:'groups',...output,bad,
      separate:uses.map(use=>({use,...divide([use])})),
      joint,messages:joint.parts.map(group=>pack(group,uses))};
  }
  function solve(T,c,q){
    const r=base(T,c,q);
    if(r.state==='fits'){
      r.refinement=refine.compare(r);
      r.stages=stages.compare(r,q.carry,dataset(c,q),P);
      if(q.carry.legacy){
        const f=q.carry.legacy,records=dataset(c,q);
        const missing=r.types.some(t=>t.rows.some(i=>q.hide.includes(i+'.'+f)||T.issue(records,i,f)));
        r.old=missing?{state:'open'}:refine.fixed(r,dataset(c,q),q.carry);
        if(r.old.state==='checked'){
          const z=r.old.redesign=stages.redesign(r,r.old);
          // A label is only meaningful with its own late procedure. Generate
          // one for every displayed division, including recoding from old alone.
          const data=dataset(c,q),{after,budget,uses}=q.carry;
          const readers=parts=>parts.map(g=>uses.map(use=>{
            const plan=P.tree(data,use,g.flatMap(i=>r.types[i].rows),after,budget);
            if(plan.state==='blocked')throw Error('The proposed new label has no compatible reader');
            return {use,plan};
          }));
          z.readers=z.examples.map(v=>readers(v.parts));
          z.oldReaders=z.fromOld?readers(z.fromOld):null;
          r.old.passage=transition.passage(r,r.old,g=>readers([g])[0]);
        }
      }
    }
    return r;
  }
  // Separate from the question on the selected rows. Check the original
  // grouping and the actual endpoint of the path, without choosing a new
  // endpoint after observing the omitted cases. The reader may change.
  function rejoin(T,c,q){
    T.validate(c,q);
    if(!q.carry?.legacy||!q.skip.length||q.carry.full)return {state:'inapplicable'};
    const r=solve(T,c,q),a=r.old?.passage;
    if(a?.state!=='path')return {state:'inapplicable'};
    const h=q.carry,fields=h.budget?h.after:[];
    const needed=[...h.before,...fields,...h.uses,h.legacy];
    if(q.skip.some(i=>needed.some(k=>q.hide.includes(i+'.'+k)||T.issue(c,i,k))))return {state:'hidden'};
    const groups=r.types.map(t=>t.rows.slice());
    const match=new Map(r.types.map((t,j)=>[enc(t.values),j]));
    for(const i of q.skip){
      const x=c.rows[i].cells,who=match.get(enc(h.before.map(k=>x[k].v)));
      if(who===undefined)return {state:'unassigned',i};
      const old=r.old.parts.find(p=>p.old.includes(who));
      if(!same(old.label,x[h.legacy].v))return {state:'inconsistent',i,j:r.types[who].rows[0]};
      groups[who].push(i);
    }
    const test=parts=>{
      const readers=parts.map(g=>g.length?h.uses.map(use=>({
        use,plan:P.tree(c,use,g.flatMap(k=>groups[k]),fields,h.budget)
      })):[]);
      return {works:readers.flat().every(t=>t.plan.state!=='blocked'),readers};
    };
    const first=test(a.initial),last=test(a.end);
    const result={state:'checked',groups,first,last,works:first.works&&last.works};
    if(!first.works)return {...result,replanned:{state:'no start'}};
    const all=solve(T,c,{...q,skip:[]});
    if(all.state==='limit')return {...result,replanned:{state:'limit'}};
    if(all.old?.passage?.state!=='path')throw Error('Available old rule was lost on restoration');
    // The first record for a type may have been excluded, changing type
    // order. All returned slot numbers and moves refer to the selected order.
    const renumber=all.types.map(t=>match.get(enc(t.values)));
    if(new Set(renumber).size!==r.types.length||renumber.includes(undefined))
      throw Error('No matching observation on restoration');
    const intact=all.old.redesign.fromOld.map(g=>g.map(k=>renumber[k]));
    const reader=g=>h.uses.map(use=>({use,plan:P.tree(c,use,g.flatMap(i=>r.types[i].rows),fields,h.budget)}));
    function final(mask){
      const big=renumber.reduce((m,x,i)=>(mask&(1<<x))?m|(1<<i):m,0);
      return all.joint.counts[big]===1;
    }
    const path=transition.passage(r,r.old,reader,{goal:all.joint.count,intact,final});
    const end=test(path.end);
    if(!end.works||path.capacity>all.old.passage.capacity)throw Error('Unable to restore a route');
    return {...result,replanned:{state:'path',path,fullCapacity:all.old.passage.capacity,end}};
  }
  function extend(T,c,q){
    T.validate(c,q);
    if(c.modes||!q.skip.length||q.carry.full)return {state:'inapplicable'};
    const old=solve(T,c,q),next=solve(T,c,{...q,skip:[]});
    return {state:next.state,original:old.state,previousCount:old.joint?.count,
      count:next.joint?.count,oldMessage:next.old,
      ...(old.old?.passage?.state==='path'?{endpoints:rejoin(T,c,q)}:{})};
  }
  return {initial,validate,dataset,solve,extend,rejoin};
})();
if(typeof module!=='undefined')module.exports=Carry;

/* Finite reasoning over the supplied archive. No state transition of Ada runs. */
'use strict';
const Trace=(()=>{
  const keep=typeof module==='undefined'?Carry:require('./carry.js');
  const source=typeof module==='undefined'?Readings:require('./readings.js');
  const {issue,fifth:roundFive,labels,description}=source;
  const gapAnalysis=typeof module==='undefined'?Gaps:require('./gaps.js');
  const own=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const equal=(a,b,key)=>same(a.cells[key].v,b.cells[key].v);
  const need=(ok,msg)=>{if(!ok)throw Error(msg)};
  const blank=c=>({case:c.id,carry:keep.initial(c),view:[...c.view],target:c.target,hide:[],skip:[...(c.initialSkip||[])],withhold:[],reads:2,early:[],
                      mode:c.modes?Object.keys(c.modes)[0]:'records'});
  function validate(c,q){
    need(c && q && c.id===q.case,'Unknown comparison');
    need(same(Object.keys(q).sort(),Object.keys(blank(c)).sort()),'Unexpected fields in question');
    keep.validate(c,q.carry);
    need(typeof q.mode==='string','Invalid mode');
    const fields=Object.keys(c.columns);
    need(fields.length<=12 && c.rows.length<=144,'Table too large');
    if(c.modes){
      need(own(c.modes,q.mode)&&c.jobs.includes(q.target)&&same(q.view,c.view),'Invalid switch job');
    }else need(q.mode==='records','Invalid view');
    for(const k of ['view','hide','skip','withhold','early'])need(Array.isArray(q[k])&&q[k].length===new Set(q[k]).size,'Invalid '+k);
    need([1,2,3].includes(q.reads)&&q.early.every(k=>fields.includes(k)),'Invalid consultation grant');
    if(c.modes)need(!q.early.length&&q.reads===2,'No consultation plan for switches');
    need(fields.includes(q.target)&&!q.view.includes(q.target),'A result cannot serve as its own input');
    for(const k of q.view)need(fields.includes(k),'Unknown field');
    for(const k of q.withhold)need(typeof k==='string'&&own(c.extras,k),'Unknown extra reading');
    for(const k of q.skip)need(Number.isInteger(k)&&k>=0&&k<c.rows.length,'Unknown case row');
    for(const k of q.hide)need(typeof k==='string'&&c.rows.some((r,i)=>fields.some(f=>k===i+'.'+f)),'Unknown reading');
  }
  function infer(c,q){
    validate(c,q);
    const active=c.rows.map((r,i)=>i).filter(i=>!q.skip.includes(i));
    const unavailable=new Set(q.hide);
    const hidden=(i,f)=>unavailable.has(i+'.'+f)||!!issue(c,i,f);
    const pairs=[],conflicts=[],gaps=[];
    let different=0;
    for(let u=0;u<active.length;u++)for(let w=u+1;w<active.length;w++){
      const i=active[u],j=active[w],a=c.rows[i],b=c.rows[j],unread=k=>hidden(i,k)||hidden(j,k);
      const diff=k=>!unread(k)&&!equal(a,b,k);
      const keys=q.view.filter(diff);
      const unknown=q.view.filter(unread);
      const req=unread(q.target)?null:diff(q.target);
      let status;
      if(req===false)status='same outcome';
      else if(keys.length)status='separated';
      else if(req===null||unknown.length)status='unresolved';
      else status='collision';
      if(req)different++;
      const pair={i,j,keys,unknown,req,status};
      pairs.push(pair);
      if(status==='collision')conflicts.push(pair);
      if(status==='unresolved')gaps.push(pair);
    }
    // A missing target also prevents displaying a complete lookup table.
    const missing=active.filter(i=>hidden(i,q.target));
    const state=conflicts.length?'conflict':!pairs.length?'empty':
        gaps.length||missing.length?'open':different?'fits':'constant';
    return {state,active,pairs,conflicts,gaps,different,missing};
  }
  function minimal(c,q,allowed=Object.keys(c.columns)){
    // For every unequal target pair keep the set of observed differences.
    // A sufficient set must meet all these sets. Unknown cells never count
    // as differences. Obtain the inclusion-minimal sets by successive joins.
    validate(c,q);
    const keys=allowed.filter(k=>k!==q.target);
    const a=infer(c,{...q,view:keys,early:q.early.filter(k=>keys.includes(k))});
    if(!a.pairs.length||a.missing.length)return [];
    const constraints=[...new Set(a.pairs.filter(p=>p.req).map(
       p=>p.keys.reduce((s,k)=>s|(1<<keys.indexOf(k)),0)))];
    let keep=[0];
    for(const bits of constraints){
      if(bits===0)return [];
      const next=new Set();
      for(const mask of keep){
        if(mask&bits)next.add(mask);
        else for(let m=bits;m;m&=m-1)next.add(mask|(m&-m));
      }
      let entries=[...next];
      keep=entries.filter(m=>!entries.some(n=>n!==m && (m&n)===n));
    }
    return keep.map(m=>keys.filter((k,i)=>m&(1<<i))).sort((a,b)=>a.length-b.length);
  }
  function access(c,q){
    const a=c.permissions[q.target];
    if(!a)return {kind:'examiner',note:'No recipient is assigned this question. The comparison is retrospective.'};
    const outside=q.view.filter(k=>a.outside.includes(k));
    const later=q.view.filter(k=>a.later.includes(k));
    return {...a,outside,later,kind:later.length?'later':outside.length?'elsewhere':
          a.permitted.length?'listed':'examiner',localSets:minimal(c,q,a.permitted)};
  }
  // A local switch must use the same value each time its own record recurs.
  // Combine the settings by parity. Reduce the row equations while retaining
  // the symmetric difference of exactly the rows used in each equation.
  function policy(c,q){
    validate(c,q);
    need(c.modes,'No private switches for these records');
    const groups=c.modes[q.mode].groups,variables=[],index=new Map(),basis=new Map(),unknown=[];
    const active=c.rows.map((r,i)=>i).filter(i=>!q.skip.includes(i)),equations=[];
    const flip=(a,b)=>{for(const x of b)if(a.has(x))a.delete(x);else a.add(x)};
    for(const i of active){
      const r=c.rows[i].cells;
      if([q.target,...groups.flat()].some(f=>q.hide.includes(i+'.'+f)||issue(c,i,f))){unknown.push(i);continue}
      const bits=groups.map((fields,part)=>{
        const values=fields.map(k=>r[k].v);
        const k=JSON.stringify([part,values]);
        if(!index.has(k)){
          index.set(k,variables.length);
          variables.push({part,fields,values});
        }
        return index.get(k);
      });
      const result=r[q.target].v;
      need(result===0||result===1,'A switch target must be 0 or 1');
      equations.push({row:i,bits,result});
    }
    for(const eq of equations){
      const t={bits:new Set(eq.bits),rows:new Set([eq.row]),v:eq.result};
      while(t.bits.size){
        const k=Math.min(...t.bits);
        if(!basis.has(k)){basis.set(k,t);break}
        const from=basis.get(k);
        flip(t.bits,from.bits); flip(t.rows,from.rows); t.v^=from.v;
      }
      if(!t.bits.size&&t.v){
        return {state:'conflict',active,unknown,variables,equations,certificate:[...t.rows].sort((a,b)=>a-b)};
      }
    }
    if(!active.length||unknown.length){
      return {state:active.length?'open':'empty',active,unknown,variables,equations};
    }
    const settings=variables.map(()=>0);
    for(const key of [...basis.keys()].sort((a,b)=>b-a)){
      const line=basis.get(key);let v=line.v;
      for(const other of line.bits)if(key!==other)v^=settings[other];
      settings[key]=v;
    }
    for(const eq of equations)need(eq.bits.reduce((a,k)=>a^settings[k],0)===eq.result,'Bad assignment');
    return {state:'fits',active,variables,settings,equations,unknown,
      assignments:2**(variables.length-basis.size)};
  }
  function examine(c,q){
    if(c.modes)return policy(c,q);
    return {...infer(c,q),constraints:access(c,q),minima:minimal(c,q)};
  }
  function locate(c,q,key){
    if(key.startsWith('@')){
      const label=key.slice(1),src=c.extras[label];
      need(own(c.extras,label),'Missing additional source');
      return {key,label:src.label,hidden:q.withhold.includes(label),cell:src.cell};
    }
    const [row,name]=key.split('.'),r=c.rows[Number(row)];
    need(r&&own(r.cells,name),'Missing data cell');
    return {key,label:r.name+' · '+c.columns[name],cell:r.cells[name],problem:issue(c,Number(row),name),
       hidden:q.hide.includes(key)||q.skip.includes(Number(row))||!!issue(c,Number(row),name),out:q.skip.includes(Number(row))};
  }
  function audit(c,q){
    validate(c,q);
    return c.checks.map(step=>{
      // The other continuation is indexed by the strict pair in placed().
      // A within-row fifth-bit check cannot establish this correspondence.
      const cross=c.id==='waits'&&step.tests.some(([,l])=>l.endsWith('.normal')||l.endsWith('.edit'));
      const premises=cross?[...step.tests,
        ['is','0.retained',['1/5','3/10','1/2','10/21']],
        ['is','1.retained',['3/10','1/5','10/21','1/2']]]:step.tests;
      const tests=premises.map(([op,l,r])=>{
        const left=locate(c,q,l);
        const right=op==='is'?{label:'Specified value',cell:{v:r}}:locate(c,q,r);
        const visible=!left.hidden&&!right.hidden;
        need(['=','≠','is'].includes(op),'Unknown relation');
        const value=!visible?null:same(left.cell.v,right.cell.v)!==(op==='≠');
        return {op,left,right,value};
      });
      const literalState=tests.some(t=>t.value===false)?'conflict':
         tests.some(t=>t.value===null)?'open':'fits';
      const depends=c.id==='waits'&&tests.some(t=>t.left.key.endsWith('.effect'));
      const reported=depends&&literalState==='fits'&&roundFive(c,q).some(r=>r.state!=='agrees');
      return {state:reported?'open':literalState,literalState,reported,label:step.label,note:step.note,tests};
    });
  }
  function save(c,q,logic,note=''){
    validate(c,q);
    need(typeof note==='string'&&note.length<=8000,'Notes must contain at most 8,000 characters');
    need(c.fingerprint&&logic,'Missing comparison version');
    return {format:'fable-question-1',case:c.id,source:c.fingerprint,logic,question:JSON.parse(JSON.stringify(q)),note};
  }
  function open(c,p,logic){
    need(c&&p?.case===c.id&&p.format==='fable-question-1','Choose a saved question for this reader');
    need(same(Object.keys(p).sort(),['case','format','logic','note','question','source']),'Unexpected fields in file');
    need(c.fingerprint===p.source&&p.logic===logic,'The comparison or rules changed. Open this question with its original reader.');
    need(typeof p.note==='string','Missing notes');
    const packet=save(c,p.question,logic,p.note);
    return {q:packet.question,note:packet.note};
  }
  function summary(c,q){
    const a=examine(c,q);
    const pair=!c.modes&&(a.conflicts[0]||a.gaps[0]||a.pairs.find(p=>p.req)||a.pairs[0]);
    const proof=audit(c,q).map(s=>({status:s.reported?'reported-only':s.state,claim:s.label,tests:s.tests.map(t=>{
      const val=e=>!e.key?{required:e.cell.v}:e.hidden?{key:e.key,missing:true}:
          {key:e.key,value:e.cell.v,source:e.cell.src,location:e.cell.ptr,reading:e.cell.op};
      return {op:t.op,left:val(t.left),right:val(t.right),holds:t.value};
    })}));
    return {subject:c.title,grant:c.grant,fields:labels(c),question:q,
          verdict:a.state,included:a.active.length,outOf:c.rows.length,
          ...(c.id==='waits'?{roundFive:roundFive(c,q)}:{}),
          ...(description(c,q)?{scope:description(c,q)}:{}),
          ...(c.modes?{policy:a}:{collisions:a.conflicts.length,unresolved:a.gaps.length,
            first:pair?[pair.i,pair.j].map(i=>({row:c.rows[i].name,
              values:Object.fromEntries([...q.view,q.target].map(x=>[x,q.hide.includes(i+'.'+x)?
              {withheld:true}:issue(c,i,x)?{unavailable:true}:c.rows[i].cells[x].v]))})):undefined,
            atPointOfUse:a.constraints,minimalOnTheseRows:a.minima}),
          missingEntries:gapAnalysis.options(c,q),originalChecks:proof,limit:c.limit};
  }
  return {blank,validate,infer,minimal,access,policy,examine,locate,issue,labels,description,roundFive,audit,save,open,summary};
})();
if(typeof module!=='undefined')module.exports=Trace;


/* Revisit only named public assertions. A user's current question is never a premise. */
'use strict';
const Review=(()=>{
  const T=typeof module==='undefined'?Trace:require('./reason.js');
  const age=typeof module==='undefined'?AgeCheck:require('./age-check.js');
  const ask=typeof module==='undefined'?AskReader:require('./ask-reader.js');
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const need=(test,msg)=>{if(!test)throw Error(msg)};
  const names=['Three slots','Two slots','Fixed at 4','Fixed at 5'];
  const routes=a=>[a.change.uses.second,a.change.uses.first,...a.change.uses.fixedRoutes];

  // The live button and the check use the same selection. At one step there
  // can be two first changes of the same slot, so age is part of the address.
  function pick(a,route,step,slot,age){
    return routes(a)[route].ever.find(t=>t.first===step&&t.slot+1===slot&&t.k+1===age);
  }
  // Use one account of what is highlighted and opened in both places.
  // A copied record with the same key still names the same first change.
  function selection(a,index,step,slot,requested){
    const demands=routes(a)[index].ever.filter(t=>t.first===step&&t.slot+1===slot);
    const opened=requested&&demands.find(t=>t.k===requested.k&&
        t.slot===requested.slot&&t.first===requested.first);
    return {demands,opened,focus:opened||demands[0]};
  }
  function controls(a,index,button,jump,choose=pick){
    return routes(a)[index].ever.map(t=>button((t.slot+1)+' at age '+(t.k+1),
      ()=>jump(t.first,choose(a,index,t.first,t.slot+1,t.k+1)),'link'));
  }
  function pair(a,t){
    return [t.x,t.y].map(x=>a.records[x].table[t.k][0]);
  }

  function registry(ed){
    const r=ed.review,claims=Object.create(null);
    need(r?.format==='trace-claims-1','Missing claim register');
    function add(id,{title,study,depends}){
      need(/^[a-z][a-z0-9-]*$/.test(id)&&!claims[id]&&Object.hasOwn(ed.index,study)
            &&typeof title==='string'&&title&&Array.isArray(depends),'Invalid claim '+id);
      claims[id]={title,study,depends};
    }
    for(const [id,c] of Object.entries(r.cases)){
      need(['fits','conflict'].includes(c.expected),'Unspecified expectation for '+id);
      add(id,c);
      c.checks.forEach((s,i)=>add(id+'-'+(i+1),{title:s.label,study:c.study,depends:s.depends||[]}));
    }
    for(const [id,c] of Object.entries(r.conclusions))add(id,c);
    const checked=new Set(),here=new Set();
    function verify(k){
      if(checked.has(k))return;
      need(claims[k]&&!here.has(k),'Unknown or circular premise '+k);
      here.add(k);claims[k].depends.forEach(verify);here.delete(k);checked.add(k);
    }
    Object.keys(claims).forEach(verify);
    need(r.requests.length===15&&r.requests.every(row=>row.length===6&&row.every(Number.isInteger))
         &&new Set(r.requests.map(row=>row.slice(0,4).join('/'))).size===15,'Incomplete request list');
    return claims;
  }

  // One shortest reason per affected conclusion. Multiple independent findings
  // have separate paths. Study links alone never make a conclusion depend on one.
  function consequences(claims,start){
    const reached=new Map([[start,[start]]]);
    for(const [k,path] of reached)for(const [next,c] of Object.entries(claims)){
      if(c.depends.includes(k)&&!reached.has(next))reached.set(next,[...path,next]);
    }
    reached.delete(start);
    return [...reached].map(([id,path])=>({id,...claims[id],path}));
  }
  function inspect(ed,choose){
    const claims=registry(ed),r=ed.review,findings=[],seen=new Set();
    function check(id,expected,actual,details=[],unavailable=false){
      need(claims[id]&&!seen.has(id),'Unknown or repeated review '+id);seen.add(id);
      if(expected===actual&&!unavailable)return;
      findings.push({id,...claims[id],kind:unavailable?'unavailable':'disagrees',
        expected,actual,details,affected:consequences(claims,id)});
    }
    function present(c,pin,key,x){
      if(!x||x.issue||!Object.hasOwn(x,'v'))return false;
      const v=x.v,field=key.split('.').at(-1);
      if(v===undefined||(typeof v==='string'&&!v.trim()))return false;
      if(v===null&&!(c.id==='rail'&&(['register','out','back'].includes(field)||/^@sent\d+$/.test(key))))return false;
      if(!key.startsWith('@')&&T.issue(c,Number(key.split('.')[0]),field))return false;
      const allowed=pin.values?.[field]||c.domains?.[field];
      if(allowed)return allowed.some(a=>same(a,v));
      const type=Array.isArray(v)?'array':typeof v;
      return !pin.types?.[field]||type===pin.types[field]||v===null;
    }
    const describe=x=>x.key?x.key+' = '+JSON.stringify(x.cell.v):JSON.stringify(x.cell.v);
    for(const [id,pin] of Object.entries(r.cases)){
      const matches=ed.cases.filter(c=>c.id===id&&!c.custom),c=matches[0];
      const missing=matches.length!==1||pin.study!==c?.study||!Array.isArray(c?.rows)||!same(c.rows.map(x=>x?.name),pin.rows);
      if(id==='waits'){
        const rows=missing?[]:T.roundFive(c,{skip:[],hide:[]});
        const failures=rows.filter(row=>row.state!=='agrees');
        const absent=missing||failures.some(row=>row.state==='unavailable');
        const details=failures.map(r=>r.name+(r.invalid?' · check '+r.invalid.join(', '):
          ' · intact '+r.intact+', interrupted '+r.blocked+', so change = '+r.calculated+', reported '+r.reported));
        check('waits-effect','Both orders agree',absent?'Cannot verify the fifth positions':
          failures.length?'Reported change disagrees':'Both orders agree',details,absent);
      }
      if(missing){
        check(id,pin.expected,'Case, study or row identities changed',[],true);
        pin.checks.forEach((_,i)=>check(id+'-'+(i+1),'fits','Case or rows unavailable',[],true));
        continue;
      }
      try{
        const q=T.blank(c);
        const reset=['view','target','mode','skip'].some(k=>!same(q[k],pin[k]))||
          !same(c.modes?.[q.mode]?.groups,pin.groups)||q.hide.length||q.withhold.length;
        const access=c.permissions?.[q.target];
        const changedAccess=pin.mode==='records'&&['at','permitted','outside','later']
          .some(k=>!same(access?.[k],pin.access?.[k]));
        const absent=[];
        for(const [i,row] of c.rows.entries())if(!pin.skip.includes(i))
          for(const key of [...pin.view,pin.target])if(!present(c,pin,i+'.'+key,row.cells?.[key]))absent.push(i+'.'+key);
        if(reset)check(id,pin.expected,'The starting question changed',[],true);
        else if(changedAccess)check(id,pin.expected,'The recipient or its permitted inputs changed',[],true);
        else if(absent.length)check(id,pin.expected,'Missing or invalid recorded value',absent,true);
        else if(pin.requirements&&!same(c.rows.map(row=>row.cells[pin.target].v),pin.requirements)){
          const values=c.rows.map(row=>row.cells[pin.target].v);
          check(id,pin.requirements.join(''),values.join(''),['The requirement row changed. Reconsider the original switch argument.']);
        }
        else{
          const a=c.modes?T.policy(c,q):T.infer(c,q);
          const details=[q.mode+' · '+q.view.join(', ')+' → '+q.target+' · '+(c.rows.length-q.skip.length)+' rows'];
          const pair=a.conflicts?.[0];
          if(pair&&a.state!==pin.expected)details.push('Rows '+c.rows[pair.i].name+' and '+c.rows[pair.j].name);
          check(id,pin.expected,a.state,details,a.state==='open');
        }
      }catch(e){if(seen.has(id))throw e;check(id,pin.expected,'Question unavailable',[],true)}
      pin.checks.forEach((s,i)=>{
        const code=id+'-'+(i+1),now=c.checks?.[i];
        if(now?.label!==s.label||!same(now.tests,s.tests)){
          check(code,'fits','Recorded comparison changed',[],true);return;
        }
        try{
          // The stated record checks cover the whole case, including the
          // three extensions deliberately left out of the first access question.
          const a=T.audit({...c,checks:[now]},{...T.blank(c),skip:[]})[0];
          const absent=a.tests.flatMap(t=>[t.left,t.right]).filter(x=>x.key&&!present(c,pin,x.key,x.cell));
          if(absent.length){
            check(code,'fits','Missing or invalid recorded value',absent.map(x=>x.key),true);return;
          }
          const details=a.tests.filter(t=>!t.value).map(t=>describe(t.left)+' '+t.op+' '+describe(t.right));
          // The reported values and their source have separate named
          // checks. The dependency carries the failure to both uses.
          check(code,'fits',a.literalState,details,a.literalState==='open');
        }catch(e){if(seen.has(code))throw e;check(code,'fits','Recorded evidence unavailable',[],true)}
      });
    }

    const labels={'reply-count':'3, 4, 4, 4','line-table':'15 matching entries','line-choice':'15 matching selections'};
    try{
      const a=age.verify(ed.cases.find(c=>c.id==='uses'&&!c.custom)).revised;
      const counts=routes(a).map(v=>v.ever.length);
      check('reply-count',labels['reply-count'],counts.join(', '));
      function compare(id,read,unit){
        const details=[];
        for(const [route,step,slot,k,old,now] of r.requests){
          const key=[names[route],step,slot,k],got=read(route,key),expected=[k,old,now];
          const show=x=>x?'age '+x[0]+' ('+x[1]+' → '+x[2]+')':'no selection';
          if(!same(got,expected))details.push(key[0]+' · step '+step+' · slot '+slot+
              ' · expected '+show(expected)+', got '+show(got));
        }
        check(id,labels[id],(15-details.length)+' matching '+unit,details);
      }
      try{
        const table=ask.requests(a);
        compare('line-table',(_,key)=>{
          const row=table.find(q=>same(q.key,key));
          if(!row)return;
          const displayed=row.lines.split(' → ').map(Number);
          if(!same(displayed,[row.old.lines[0],row.now.lines[0]]))
            return [row.old.l,'displayed '+row.lines,'different from records'];
          return [row.old.l,...displayed];
        },'entries');
      }catch(e){if(seen.has('line-table'))throw e;check('line-table',labels['line-table'],'Cannot read comparison table',[],true)}
      compare('line-choice',(route,[,step,slot,k])=>{
        // Exercise the actual callbacks. Supplying their arguments by hand
        // would hide a mistake in the request sent by the button.
        const pressed=[];
        const buttons=controls(a,route,(label,click)=>({label,click}),
          (n,hit)=>pressed.push({n,hit}),choose);
        const matches=buttons.filter(b=>b.label===slot+' at age '+k);
        if(matches.length!==1)return;
        matches[0].click();
        if(pressed.length!==1||pressed[0].n!==step)return;
        const {opened,focus}=selection(a,route,step,slot,pressed[0].hit);
        if(!opened||opened!==focus)return;
        return [opened.k+1,...pair(a,opened).map(x=>x.lines[0])];
      },'selections');
    }catch(e){
      for(const [id,label] of Object.entries(labels))if(!seen.has(id))check(id,label,'Route evidence unavailable',[],true);
    }
    for(const [id,c] of Object.entries(claims))need(seen.has(id)||c.depends.length,'Unchecked premise '+id);
    return {format:'trace-review-1',edition:ed.edition,checked:seen.size,checkedIds:[...seen],claims,findings};
  }
  const scan=ed=>inspect(ed,pick);
  // The previous reader chose the first match of step and slot. Keep this
  // demonstration separate from the actual report and any saved notice.
  function previous(ed){
    return inspect(ed,(a,route,step,slot)=>routes(a)[route].ever
      .find(t=>t.first===step&&t.slot+1===slot)).findings;
  }
  function receipt(report){
    return {format:'trace-notice-1',edition:report.edition,flags:report.findings.map(x=>x.id)};
  }
  return {pick,pair,selection,controls,scan,previous,receipt,consequences};
})();
if(typeof module!=='undefined'){
  module.exports=Review;
  if(require.main===module){
    const ed=JSON.parse(require('fs').readFileSync(0,'utf8'));
    process.stdout.write(JSON.stringify(Review.scan(ed))+'\n');
  }
}

/* Bring a saved question into this edition with explicit permission. */
'use strict';
const Recalculate=(()=>{
  const previous='cdc6a01bebbd1b4b6e6813bacc6cd519982e85f859182b29cace1ed3e3ac3dcb';
  const published='953997d00bfe6e456daf757184f300158c05138c1d07f8f04e8ff68737a5849e';
  const supported=stamp=>stamp===previous||stamp===published;
  function question(T,c,packet,logic){
    if(!logic||supported(logic)||packet?.logic===logic||!supported(packet?.logic))
      throw Error('Use an earlier question from 75d2e59 or 0bab416 with this reader. Use Open for current questions.');
    // Pin the supported rules here. Never take the expected version from
    // the file or change its stamp to make it pass the ordinary checks.
    const old=packet.logic===previous,from=old?previous:published;
    const {q,note}=T.open(c,packet,from);
    const intro=old?'The reader can now use a common source when a range is missing. It also checks reported changes at round five and the wording of switch requirements. ':'';
    return {q,note,recalculation:{from,to:logic,revision:old?'75d2e59':'0bab416',
      change:intro+'The worksheet now retains possible pairs after a complete search. An undeclared range stays unknown when compared with a declared one.'+
        (c.custom?' The supplied table has no independent source copy.':'')}};
  }
  return {previous,published,supported,question};
})();
if(typeof module!=='undefined')module.exports=Recalculate;

/* Portable Fable memory. The browser and the command-line reader share these rules.
   The file contains data only. Recompute checks before using the saved expectations. */
const Notebook=(()=>{
  const version='fable-memory-1',modes=['Question','Plan','Keep'],kinds=['Check','Conclusion','Clarification','Note','Fable check'];
  const ok=(test,s)=>{if(!test)throw Error(s)};
  const object=x=>x&&typeof x==='object'&&!Array.isArray(x);
  const own=(x,k)=>Object.prototype.hasOwnProperty.call(x,k);
  function fields(x,names){
    ok(object(x)&&Object.keys(x).sort().join(' ')===names.split(' ').sort().join(' '),'Unexpected or missing fields in memory.');
    for(const k of names.split(' '))ok(own(x,k),'Missing field '+k);
  }
  function string(x,n=4000,empty=false){
    ok(typeof x==='string'&&x.length<=n&&(empty||x.trim().length)&&!(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/.test(x)),'Check for a blank, excessively long or invalid entry.');
    return x;
  }
  const size=x=>new TextEncoder().encode(JSON.stringify(x)).length;
  function fresh(name='My project'){return {format:version,name:string(name,120),events:[]}}
  function calculate(ed,packet,mode){
    ok(modes.includes(mode),'Unknown comparison.');
    ok(object(packet)&&size(packet)<=250000,'Check the saved question size.');
    const subject=packet.case==='custom'?Tables.parse(packet.source):ed.cases.find(x=>x.id===packet.case);
    ok(subject,'The original case is unavailable.');
    const accepted=Trace.open(subject,packet,ed.logic), q=accepted.q;
    ok(!subject.modes||mode==='Question','Only Question applies to the switch case.');
    const a=mode==='Plan'?Plan.solve(Trace,subject,q):mode==='Keep'?Carry.solve(Trace,subject,q):Trace.examine(subject,q);
    let value=a.state;
    if(mode==='Question'&&a.conflicts)value+=' · '+a.conflicts.length+' conflicting '+(a.conflicts.length===1?'pair':'pairs');
    if(mode==='Keep'&&a.joint)value+=' · '+a.joint.count+(a.joint.count===1?' possible message needed':' possible messages needed');
    if(mode==='Keep'&&q.carry.legacy&&a.old)
      value+=' · old summary '+(a.old.state==='checked'?(a.old.lost.length?'loses '+a.old.lost.map(k=>subject.columns[k]||k).join(', '):'suffices'):a.old.state);
    return {subject,accepted,value:mode+' · '+value};
  }
  function actual(d,ed,report){
    if(d.kind==='Check')return calculate(ed,d.packet,d.mode).value;
    if(d.kind==='Fable check'){
      ok(report&&report.checkedIds.includes(d.claim),'The registered check is unavailable.');
      const hit=report.findings.find(f=>f.id===d.claim);
      ok(!hit,hit?hit.title+' · Expected '+hit.expected+'. Found '+hit.actual+'.':'Check unavailable.');
      return 'Matches the registered expectation';
    }
    return '';
  }
  function build(data){
    fields(data,'format name events');string(data.name,120);
    ok(data.format===version&&Array.isArray(data.events)&&data.events.length<=600,'Select a memory file with at most 600 events.');
    ok(size(data)<=6000000,'This memory exceeds 6 MB. Use a new project for additional work.');
    const nodes=Object.create(null), flags=new Map(), stack=[],reviews=[],journal=[];
    let focus=null;
    const known=k=>ok(typeof k==='string'&&own(nodes,k),'Unknown entry '+String(k).slice(0,40));
    function links(arr){
      ok(Array.isArray(arr)&&arr.length<=160&&new Set(arr).size===arr.length,'Check the list of earlier entries.');
      arr.forEach(known);
    }
    function impact(k){known(k);return Review.consequences(nodes,k)}
    function flag(k,reason,root,i){
      known(k);
      const targets=[...(root?[{id:k,path:[k]}]:[]),...impact(k)];
      for(const t of targets){
        const list=flags.get(t.id)||[];
        if(!list.some(x=>x.source===k&&x.reason===reason))list.push({source:k,path:t.path,reason,at:i});
        flags.set(t.id,list);
      }
    }
    function checkStep(s){
      fields(s,'title last next why depends');string(s.title,160);string(s.last);string(s.next);string(s.why,4000,true);links(s.depends);
    }
    for(const [ix,e] of data.events.entries()){
      const n=ix+1;
      ok(e?.n===n,'The event numbers are out of order.');
      string(e.time,36);ok(/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z$/.test(e.time),'Invalid event date.');
      const k=e.id;
      if(e.action==='add'||e.action==='revise'){
        fields(e,'action n time id item reason');
        const d=e.item;
        fields(d,'kind title text depends packet mode claim expected');
        ok(kinds.includes(d.kind),'Invalid record type.');string(d.title,160);
        string(d.text,4000,['Check','Fable check'].includes(d.kind));links(d.depends);
        ok(d.kind==='Check'?(modes.includes(d.mode)&&object(d.packet)):(d.packet===null&&d.mode===''),'Invalid question record.');
        ok(d.kind==='Fable check'?/^[a-z][a-z0-9-]{0,100}$/.test(d.claim):d.claim==='','Invalid registered check.');
        string(d.expected,800,!['Check','Fable check'].includes(d.kind));
        if(e.action==='add'){
          ok(k==='M'+n&&!own(nodes,k)&&e.reason==='','Unexpected entry number.');
        }else{
          known(k);string(e.reason);ok(d.kind===nodes[k].kind,'Add a new entry to change the type.');
          ok(!nodes[k].replaced,'This entry has already been replaced.');
          const after=new Set([k,...impact(k).map(x=>x.id)]);
          ok(!d.depends.some(id=>after.has(id)),'That link would make a circular argument.');
          if(nodes[k].expected!==d.expected)flag(k,'Answer changed from '+nodes[k].expected+' to '+d.expected+'. '+e.reason,true,n);
          else flag(k,'Revised. '+e.reason,false,n);
        }
        ok(!d.depends.some(id=>nodes[id].replaced),'Choose the replacement for a superseded entry.');
        nodes[k]={...d,id:k,revision:n};
        if(d.depends.some(id=>flags.has(id)))flag(k,'A linked premise was already under review when this was recorded.',true,n);
      }else if(e.action==='flag'||e.action==='detected'){
        fields(e,'action n time id reason');string(e.reason);known(k);ok(!nodes[k].replaced,'Use the current replacement.');flag(k,e.reason,true,n);
      }else if(e.action==='resolve'){
        fields(e,'action n time id reason');known(k);string(e.reason);
        ok(flags.has(k),'This entry has no open warning.');
        ok(!nodes[k].depends.some(p=>flags.has(p)),'Review the earlier flagged entries first.');
        ok(!nodes[k].depends.some(p=>nodes[p].replaced),'Update the link to the superseded entry first.');
        reviews.push(e);flags.delete(k);
      }else if(e.action==='replace'){
        fields(e,'action n time id by reason');known(k);known(e.by);string(e.reason);
        ok(k!==e.by&&!nodes[k].replaced&&!nodes[e.by].replaced&&!flags.has(e.by),'Choose a different, current and reviewed replacement.');
        ok(!impact(k).some(x=>x.id===e.by),'A replacement cannot rely on the entry it replaces.');
        flag(k,'Superseded by '+e.by+'. '+e.reason,false,n);nodes[k].replaced=e.by;
        flags.delete(k);
      }else if(e.action==='checkpoint'||e.action==='pause'){
        fields(e,'action n time step');checkStep(e.step);
        if(e.action==='pause'){ok(focus,'Record a stopping point before pausing.');stack.push(focus)}
        focus=e.step;
      }else if(e.action==='resume'){
        fields(e,'action n time reason');string(e.reason);
        ok(stack.length,'No interruption to return from.');
        const latest=id=>{while(nodes[id].replaced)id=nodes[id].replaced;return id};
        ok(![...focus.depends,...stack.at(-1).depends].some(id=>flags.has(latest(id))),'Inspect the changed work before returning.');
        const earlier=stack.pop();focus={...earlier,depends:[...new Set(earlier.depends.map(latest))]};
      }else if(e.action==='rename'){
        fields(e,'action n time name');string(e.name,120);
      }else throw Error('Unrecognised memory action.');
      journal.push(e);
      ok(Object.keys(nodes).length<=160&&stack.length<=24,'This project is full. Keep this file and begin another.');
    }
    const name=journal.filter(e=>e.action==='rename').at(-1)?.name||data.name;
    return {data,name,nodes,flags,stack,focus,journal,reviews,impact};
  }
  function examine(data,ed,report){
    const b=build(data),bad=new Map(),results=new Map(),detected=[];
    for(const d of Object.values(b.nodes)){
      if(d.replaced||!['Check','Fable check'].includes(d.kind))continue;
      let reason;
      try{
        const value=actual(d,ed,report);results.set(d.id,value);
        if(value!==d.expected)reason='Expected '+d.expected+'. Now '+value+'.';
      }catch(e){reason='Cannot confirm this check. '+String(e.message).slice(0,450)}
      if(reason){
        bad.set(d.id,reason);
        if(!(b.flags.get(d.id)||[]).some(f=>f.source===d.id&&f.reason===reason))
          detected.push({action:'detected',id:d.id,reason});
      }
    }
    let updated=data;
    if(detected.length){
      const extra=detected.map((a,i)=>({...a,n:data.events.length+i+1,time:new Date().toISOString()}));
      updated={...data,events:[...data.events,...extra]};
    }
    return {...(updated===data?b:build(updated)),bad,results,added:detected.length};
  }
  function apply(book,op,ed,report){
    ok(object(op)&&typeof op.action==='string','Supply a memory action.');
    const action=op.action,n=book.journal.length+1;
    ok(!['detected'].includes(action),'The reader alone records a failed calculation.');
    let e={...op,n,time:new Date().toISOString()};
    if(['add','revise'].includes(action)){
      if(action==='add'){ok(!op.id,'The reader assigns an entry number.');e.id='M'+n;e.reason=''}
      const d={text:'',depends:[],packet:null,mode:'',claim:'',...op.item};
      d.expected=actual(d,ed,report);e.item=d;
    }else if(action==='resolve')ok(!book.bad.has(op.id),'The calculation still disagrees. Inspect the question before closing this review.');
    return examine({...book.data,events:[...book.journal,e]},ed,report);
  }
  function text(b){
    const a=[b.name,'Revision '+b.journal.length+' · '+b.flags.size+' entries to review',''];
    function step(s,label){
      a.push(label+' · '+s.title,'Last completed — '+s.last,'Next — '+s.next);
      if(s.why)a.push('Reason — '+s.why);
      if(s.depends.length)a.push('Uses '+s.depends.join(', '));
      if(s.depends.some(k=>b.flags.has(k)||b.nodes[k].replaced))a.push('Check the linked entries before continuing.');
      a.push('');
    }
    if(b.focus)step(b.focus,'Current work');
    b.stack.slice().reverse().forEach(s=>step(s,'Return to'));
    for(const [k,list] of b.flags)for(const x of list)a.push('REVIEW · '+x.path.join(' → ')+' · '+x.reason);
    for(const d of Object.values(b.nodes)){
      a.push('',d.id+' · '+d.kind+' · '+d.title+(d.replaced?' · Superseded by '+d.replaced:''));
      if(d.depends.length)a.push('Depends on '+d.depends.join(', '));
      if(d.expected)a.push('Saved result — '+d.expected);
      if(b.bad.has(d.id))a.push('Check failed — '+b.bad.get(d.id));
      if(d.text)a.push(d.text);
    }
    if(b.journal.some(e=>e.action==='resume'))a.push('','Completed interruptions',...b.journal.filter(e=>e.action==='resume').map(e=>e.reason));
    if(b.reviews.length)a.push('','Review decisions',...b.reviews.map(e=>e.id+' · '+e.reason));
    return a.join('\n')+'\n';
  }
  return {version,kinds,modes,size,calculate,actual,fresh,examine,apply,text};
})();

return {Notebook,Review,Tables,Trace,Carry,Plan};
})(undefined);

const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const N=Notebook;
const instructions=[
  'node Memory/memory.cjs new "My project" project.json',
  'node Memory/memory.cjs status project.json',
  'node Memory/memory.cjs check project.json [new-memory.json]',
  'node Memory/memory.cjs find project.json words to find',
  'node Memory/memory.cjs impact project.json M1',
  'node Memory/memory.cjs question project.json M1 new-question.json',
  'node Memory/memory.cjs apply project.json actions.json new-memory.json',
  'node Memory/memory.cjs cases',
  'node Memory/memory.cjs run question.json [Question|Plan|Keep]',
  'node Memory/memory.cjs make table.txt roles.json new-question.json',
  'node Memory/memory.cjs self-test'
].join('\n');
function need(v,s){if(!v)throw Error(s)}
function read(file,max=6100000){
  const st=fs.statSync(file);
  need(st.isFile()&&st.size<=max,'Choose a smaller regular input file.');
  return fs.readFileSync(file,'utf8').replace(/^\uFEFF/,'');
}
function json(file,n){return JSON.parse(read(file,n))}
function fingerprint(x){return crypto.createHash('sha256').update(x).digest('hex')}
function out(file,data){
  const s=JSON.stringify(data)+'\n';
  need(Buffer.byteLength(s)<6100000,'This file is too large.');
  fs.writeFileSync(file,s,{encoding:'utf8',mode:0o600,flag:'wx'});
  console.log('Wrote',file);
}
function message(b){
  console.log(b.name+' · revision '+b.journal.length+' · '+Object.keys(b.nodes).length+' entries · '+b.flags.size+' to review');
  for(const [k,flags] of b.flags)for(const a of flags)console.log('Review',a.path.join(' → '),a.reason);
}
function main(args){
  const [cmd,file,param,dest]=args;
  if(!cmd||['help','--help','-h'].includes(cmd)){console.log(instructions);return}
  const src=read(path.join(__dirname,'..','Reader.html'),4500000);
  const raw=src.match(/<script type="application\/json" id="dataset">([\s\S]+?)<\/script>/)?.[1];
  need(raw&&fingerprint(raw)==='36e6ccce0148b0e81cf6f0fc9552d12d8dce377e80800dd5b0a823c7c0e6c9b5','The reader and companion do not have the same data. Use a matched pair.');
  const ed=JSON.parse(raw),audit=Review.scan(ed);
  if(cmd==='cases'){
    for(const k of audit.checkedIds)console.log(k,audit.claims[k].title);
    console.log(audit.checked,'packaged checks,',audit.findings.length,'findings.');
    if(audit.findings.length)process.exitCode=2;
    return;
  }
  if(cmd==='self-test'){
    const x=require('node:assert/strict');
    x.equal(audit.checked,68);x.equal(audit.findings.length,0);
    const c=Tables.parse('Example|Visible|Answer\nOne|A|X\nTwo|B|Y');
    const q=Trace.blank(c);
    let b=N.examine(N.fresh('Check on disposable data'),ed,audit);
    const apply=op=>{b=N.apply(b,op,ed,audit)};
    const item=()=>({title:'Can the visible field suffice?',kind:'Check',packet:Trace.save(c,q,ed.logic),mode:'Question'});
    apply({action:'add',item:item()});
    apply({action:'add',item:{title:'Use the visible field',kind:'Conclusion',text:'Check conditions.',depends:['M1']}});
    apply({action:'add',item:{title:'Separate premise',kind:'Clarification',text:'Keep all rows.'}});
    q.view=[];apply({action:'revise',id:'M1',item:item(),reason:'Remove the input'});
    x.deepEqual([...b.flags.keys()].sort(),['M1','M2']);
    x.throws(()=>apply({action:'resolve',id:'M2',reason:'Premature'}));
    apply({action:'resolve',id:'M1',reason:'Verified the conflict.'});x.equal(b.flags.size,1);
    apply({action:'resolve',id:'M2',reason:'The earlier use applies only with the field available.'});
    x.equal(b.flags.size,0);
    const other=JSON.parse(JSON.stringify(b.data));other.events.at(-3).item.expected='A fabricated result';
    b=N.examine(other,ed,audit);x.equal(b.flags.size,2);x.equal(b.bad.size,1);
    x.throws(()=>apply({action:'resolve',id:'M1',reason:'Premature'}));
    console.log('Passed · 68 packaged checks, linked revision, independent note, review order and altered saved answer. No files changed.');return;
  }
  if(cmd==='new'){need(args.length===3,instructions);out(param,N.fresh(file));return}
  if(cmd==='make'){
    need(args.length===4,instructions);
    const c=Tables.parse(read(file,120000)),patch=json(param,120000);
    const q=Trace.blank(c);
    const {note='',...settings}=patch;
    for(const k of Object.keys(settings))need(['view','target','carry','reads','early','hide','skip'].includes(k),'Unknown field setting '+k);
    Object.assign(q,settings);
    const packet=Trace.save(c,q,ed.logic,note);
    N.calculate(ed,packet,'Question');need(N.size(packet)<=250000,'Saved question too large.');out(dest,packet);return;
  }
  if(cmd==='run'){
    need(args.length===2||args.length===3,instructions);
    const {value}=N.calculate(ed,json(file,250000),param||'Question');
    console.log(value);return;
  }
  need(['find','status','check','impact','apply','question'].includes(cmd)&&file,instructions);
  const original=read(file),stamp=fingerprint(original);let b=N.examine(JSON.parse(original),ed,audit);
  if(cmd==='status'||cmd==='check'){
    if(cmd==='status'){console.log(N.text(b));console.log('Source ID',stamp)}
    else{
      message(b);
      console.log(audit.checked,'built-in checks ·',audit.findings.length,'built-in findings ·',b.results.size,'replayed project checks ·',b.bad.size,'differences or unavailable checks');
      if(param)out(param,b.data);
      if(b.flags.size||audit.findings.length)process.exitCode=2;
    }
    if(b.added&&!param)console.error('New warnings found. Use check with a new output path to preserve them.');
    return;
  }
  if(cmd==='find'){
    need(param,instructions);const needle=args.slice(2).join(' ').toLowerCase();
    for(const d of Object.values(b.nodes))if([d.title,d.text,d.expected,d.kind,d.id].join(' ').toLowerCase().includes(needle))
      console.log(d.id,d.title,d.text,d.expected,d.replaced?'Replaced by '+d.replaced:b.flags.has(d.id)?'Review':'');
    return;
  }
  if(cmd==='impact'){
    need(param,instructions);const uses=b.impact(param);
    console.log(param,b.nodes[param].title);
    for(const d of uses)console.log(d.path.join(' → '),d.title);
    if(!uses.length)console.log('No explicitly linked entries.');
    return;
  }
  if(cmd==='question'){
    need(dest&&b.nodes[param]?.packet,'Choose a saved check and a new question filename.');
    out(dest,b.nodes[param].packet);return;
  }
  need(args.length===4,instructions);
  need(!b.added,'Preserve new warnings first with check and a new output file.');
  const edit=json(param);
  need(edit.at===b.journal.length&&edit.source===stamp,'This edit refers to another revision. Read status again.');
  need(Array.isArray(edit.actions)&&edit.actions.length&&edit.actions.length<=80,'Supply one to 80 actions.');
  for(const action of edit.actions)b=N.apply(b,action,ed,audit);
  need(fingerprint(read(file))===stamp,'Source changed. Review before applying.');
  out(dest,b.data);message(b);
}
try{main(process.argv.slice(2))}catch(e){console.error('Could not complete this operation.',e.message);process.exitCode=1}
