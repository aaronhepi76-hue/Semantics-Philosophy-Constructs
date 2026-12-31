/* External probes. Call the released reader as supplied. No Ada module runs. */
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(process.argv[2]||path.join(__dirname,'../../..'));
const home=path.join(root,'tools/ada_trace');
const load=name=>require(path.join(home,name));
const T=load('reason'),K=load('carry'),P=load('plan'),L=load('tables'),R=load('review'),ed=load('edition.json');
const answers={},questions={};
const find=id=>ed.cases.find(c=>c.id===id);
const take=(c,ids)=>c.rows.map((_,i)=>i).filter(i=>!ids.includes(i));
const form=(before,after,uses,legacy='')=>({before,after,uses,legacy,budget:1,full:false});
const save=(name,c,q,note)=>{
  const p=T.save(c,q,ed.logic,note);
  const reopened=p.case==='custom'?L.parse(p.source):find(p.case);
  assert.deepEqual(T.open(reopened,p,ed.logic).q,q);
  questions[name]=p;
};
assert.equal(ed.logic,'cdc6a01bebbd1b4b6e6813bacc6cd519982e85f859182b29cace1ed3e3ac3dcb');
const scan=R.scan(ed);
answers.baseline={checked:scan.checked,flags:scan.findings.map(f=>f.id)};
answers.copies={};
for(const [id,field,a,b] of [['arrival','tick',0,1],['camera','spacing',4,6]]){
  const c=find(id),x=c.rows[a].cells[field],y=c.rows[b].cells[field];
  assert.deepEqual([x.src,x.ptr,x.op],[y.src,y.ptr,y.op]);
  const base={...T.blank(c),skip:take(c,[a,b]),view:[field]};
  const data={rows:[a,b].map(i=>c.rows[i].name),shared:[x.src,x.ptr,x.op],value:x.v,
    demands:[a,b].map(i=>c.rows[i].cells[base.target].v),questions:[]};
  for(const hidden of [[],[a],[a,b]]){
    const q={...base,hide:hidden.map(i=>i+'.'+field)},r=T.summary(c,q);
    data.questions.push({hidden:hidden.length,question:r.verdict,
      gaps:r.missingEntries.map(({mode,state,count,possible,why})=>({mode,state,count,possible,why}))});
    if(hidden.length)save(id+'-'+hidden.length,c,q,'Open Gaps. Compare one common source with independently variable values.');
  }
  answers.copies[id]=data;
}
function parts(z,groups){
  return groups.filter(g=>g.length).map(g=>g.map(i=>z.types[i].values[0]).sort().join(' ')).sort();
}
{
  const rows=L.sample.repair.split('\n');
  answers.repair=[];
  for(const order of ['123456','134256']){
    const c=L.parse([rows[0],...[...order].map(k=>rows[k])].join('\n'),'repair');
    for(const omit of ['46','4','6','']){
      const q={...T.blank(c),skip:[...omit].map(k=>order.indexOf(k))};
      const z=K.solve(T,c,q),p=z.old.passage,v=K.rejoin(T,c,q);
      const record={order,omit,minimum:z.joint.count,
        minimalFailures:parts(z,z.bad.map(t=>t.group)),example:parts(z,z.joint.parts),
        reached:parts(z,p.end),restoredEnd:v.last?.works,restoredStart:v.first?.works};
      answers.repair.push(record);
      if(order==='123456'&&(omit==='46'||!omit))save('repair-'+(omit?'four':'six'),c,q,
        'Open Keep. Compare the freely chosen rule with the end of the route from the old labels.');
    }
  }
}
{
  const s=fs.readFileSync(path.join(__dirname,'eight.txt'),'utf8'),c=L.parse(s);
  const carry=form(['f1'],['f2','f3','f4'],['f6'],'f5');
  answers.eight=[];
  for(const skip of [[],[0]]){
    const q={...T.blank(c),skip,carry},z=K.solve(T,c,q),p=z.old.passage,v=K.rejoin(T,c,q);
    answers.eight.push({removed:skip.length,counts:z.joint.counts,minimum:z.joint.count,
      oldLabels:z.old.count,fromOld:z.old.redesign.fromOld?.length,capacity:p.capacity,
      start:parts(z,p.initial),end:parts(z,p.end),restored:v.works,
      moves:p.moves.map(m=>[z.types[m.type].values[0],m.from+1,m.to+1])});
    save('eight-'+(skip.length?'released':'complete'),c,q,
      'Open Keep and follow the change of assignments. The only difference between the questions is row 1.');
  }
}
{
  const words=['PPQQ','PQPQ','PQQP','QPPQ','QPQP','QQPP'];
  const together=w=>Number(w[0]===w[1]);
  answers.cuts=[];
  for(let t=0;t<=4;t++){
    const c=L.parse(['Row|Before|After|Together',...words.map((s,i)=>
        [i+1,s.slice(0,t)||'empty',s.slice(t)||'empty',together(s)].join('|'))].join('\n'));
    const q={...T.blank(c),carry:form(['f1'],['f2'],['f3'])};
    const z=K.solve(T,c,q);
    answers.cuts.push({cut:t,minimum:z.joint.count,example:parts(z,z.joint.parts)});
    if(t===2||t===3)save('cut-'+t,c,q,'Open Keep. This is just one boundary. The remainder is a single readable field.');
  }
  const c=L.parse(['Row|First two|Third|Fourth|Together',...words.map((s,i)=>
      [i+1,s.slice(0,2),s[2],s[3],together(s)].join('|'))].join('\n'));
  const q={...T.blank(c),carry:form(['f1','f2'],['f3'],['f4'])};
  const z=K.solve(T,c,q);
  const label=groups=>groups.map(g=>g.map(i=>z.types[i].values.join('')).sort());
  const stage=z.stages.orders.find(x=>x.field==='f1').rows[0];
  answers.staged={first:stage.firstCount,second:stage.least,independent:label(z.joint.parts),sequential:label(stage.example.second)};
  save('cuts-together',c,q,'Open Keep. Choose First two as the first field. Compare the second message with the freely chosen example.');
}
{
  const rows=['0000','0101','1100','2100','2111'];
  const c=L.parse(['Row|Gate|A|B|Result',...rows.map((r,i)=>[i+1,...r].join('|'))].join('\n'));
  answers.schedules=[];
  for(const early of [[],['f3']]){
    const q={...T.blank(c),skip:[3,4],early,reads:2};
    const x=P.extend(T,c,q);
    answers.schedules.push({early,previous:P.solve(T,c,q).state,after:P.solve(T,c,{...q,skip:[]}).state,held:x.held.state});
    save('schedule-'+(early.length?'expires':'ordinary'),c,q,'Open Plan and challenge the displayed procedure by restoring the last two rows.');
  }
}
{
  const c=L.parse(L.sample.pair,'pair'),q=T.blank(c),z=K.solve(T,c,q);
  answers.overlap={rows:c.rows.length,types:z.types.map(t=>t.values.join('')),
    failures:q.carry.uses.map(use=>z.bad.filter(b=>b.use===use).map(b=>b.group)),
    minimum:z.joint.count,separately:z.separate.map(t=>t.count)};
}
{
  const rows=fs.readFileSync(path.join(__dirname,'eight.txt'),'utf8').trim().split('\n');
  answers.contact=[];
  for(const condition of ['mixed','unused','protected','two']){
    const expanded=rows.slice(2).flatMap(r=>[0,1].map(pulse=>{
      const f=r.split('|');
      f[0]='row'+f[0]+(pulse?'b':'a');
      if(pulse && condition!=='protected') f[4]='0';
      return f.join('|');
    }));
    const c=L.parse([rows[0],...expanded].join('\n'));
    const carry=form(['f1'],condition==='unused'?['f2','f3']:['f2','f3','f4'],['f6'],'f5');
    if(condition==='two')carry.budget=2;
    const q={...T.blank(c),carry},z=K.solve(T,c,q),p=z.old.passage;
    answers.contact.push({condition,rows:c.rows.length,counts:z.joint.counts,minimum:z.joint.count,
      capacity:p.capacity,start:parts(z,p.initial),end:parts(z,p.end),
      moves:p.moves.map(m=>[z.types[m.type].values[0],m.from+1,m.to+1])});
    save('contact-'+condition,c,q,'Open Keep. Every row remains required. Only the late fields listed in Keep are available to its reader.');
  }
}
{
  const c=L.parse(['case|A|B|C|D|E|F|G|H|I|reply',
    ...['0000000000','1110000001','0001110001','0000001111'].map((r,i)=>[i+1,...r].join('|'))].join('\n'));
  const q=T.blank(c);
  answers.selections=T.minimal(c,q).map(x=>x.map(k=>c.columns[k]).join('')).sort();
  save('three-triples',c,q,'Compare the minimal selections. There are three disjoint sets of possible distinguishing fields.');
}
{
  const base=fs.readFileSync(path.join(__dirname,'eight.txt'),'utf8').trim().split('\n');
  function solve(code,saveAs=''){
    const rows=base.slice(2).flatMap(r=>[0,1].map(pulse=>{
      const f=r.split('|'),x=Number(f[4]);
      f[0]='row'+f[0]+(pulse?'b':'a');
      f[4]=String(code[2*x+pulse]);
      f.push(String(Number(x>0&&!pulse)));
      return f.join('|');
    }));
    const c=L.parse([base[0]+'|other branch',...rows].join('\n'));
    const q={...T.blank(c),carry:form(['f1'],['f2','f3','f4'],['f6','f7'],'f5')};
    const z=K.solve(T,c,q),p=z.old?.passage;
    if(saveAs){
      answers.twoJobs.push({kind:saveAs,state:z.state,minimum:z.joint?.count,capacity:p?.capacity,
        counts:z.joint?.counts,moves:p?.moves.map(m=>[z.types[m.type].values[0],m.from+1,m.to+1])});
      save('both-'+saveAs,c,q,'Open Keep. The same message has to work for either use, with at most one late reading once the use is known.');
    }
    if(z.state==='impossible')return 'no';
    assert.equal(z.state,'fits');
    if(p?.state==='no start')return 'no-start-'+z.joint.count;
    assert.equal(p?.state,'path');
    return p.capacity+'-'+z.joint.count;
  }
  answers.twoJobs=[];
  for(const [name,code] of Object.entries({one:'000000',two:'001010',ordinary:'001020',
       protected:'001122',four:'001323',five:'001324'}))solve(code,name);
  function* partitions(word,high){
    if(word.length===6){yield word;return}
    for(let k=0;k<=high+1;k++)yield* partitions(word+String(k),Math.max(k,high));
  }
  answers.bySignal={};
  for(const code of partitions('0',0))answers.bySignal[code]=solve(code);
}
if(process.argv.includes('--check')){
  const folder=path.join(__dirname,'../questions');
  assert.deepEqual(fs.readdirSync(folder).filter(x=>x.endsWith('.json')).sort(),Object.keys(questions).map(x=>x+'.json').sort());
  for(const [name,p] of Object.entries(questions))assert.deepEqual(JSON.parse(fs.readFileSync(path.join(folder,name+'.json'),'utf8')),p);
}
if(process.argv.includes('--save')){
  for(const [name,p] of Object.entries(questions))fs.writeFileSync(path.join(__dirname,'../questions/'+name+'.json'),JSON.stringify(p,null,2)+'\n');
}
console.log(JSON.stringify(answers,null,2));
