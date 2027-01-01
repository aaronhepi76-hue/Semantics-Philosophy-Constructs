#!/usr/bin/env node
"use strict";
// The offline GPT entry point. All finite comparisons use the original modules.
const fs=require("node:fs"), path=require("node:path"), crypto=require("node:crypto");
const core=require("./engine/reason.js"), tables=require("./engine/tables.js"),
  plan=require("./engine/plan.js"), carry=require("./engine/carry.js"),
  review=require("./engine/review.js"), memory=require("./engine/journal.cjs");
const ed=require("./engine/edition.json");
const need=(v,s)=>{if(!v)throw Error(s)};
const file=(name,max=6100000)=>{
  const st=fs.statSync(name); need(st.isFile() && st.size<=max,"Choose a smaller regular file.");
  return fs.readFileSync(name,"utf8");
};
const json=(name,max)=>JSON.parse(file(name,max).replace(/^\uFEFF/,""));
const here=x=>path.join(__dirname,x);
const source=text=>crypto.createHash("sha256").update(text,"utf8").digest("hex");
const write=(name,data)=>{
  const s=JSON.stringify(data)+"\n";need(Buffer.byteLength(s)<=6100000,"Output file too large.");
  fs.writeFileSync(name,s,{encoding:"utf8",flag:"wx",mode:0o600});
};
const version={tool:"Trace for GPT",release:"2027-01-01",base:"6db32fc",runtime:"Node",logic:ed.logic,edition:ed.edition,memory:memory.version};
let catalog;
const checks=()=>catalog??=review.scan(ed);
function make(text,roles={}){
  need(roles&&typeof roles==="object"&&!Array.isArray(roles),"Supply a JSON object containing field roles.");
  const c=tables.parse(text),q=core.blank(c);
  for(const [k,v] of Object.entries(roles)){
    if(k==="note")continue;
    need(["view","target","carry","reads","early","hide","skip"].includes(k),"Unknown field setting "+k);
    q[k]=v;
  }
  const packet=core.save(c,q,ed.logic,roles.note===undefined?"":roles.note);
  need(memory.size(packet)<=250000,"Reduce the saved question size.");
  return packet;
}
function calculate(packet,mode="Question"){
  const {subject:c,accepted:{q},value}=memory.calculate(ed,packet,mode);
  const result=mode==="Question"?core.examine(c,q):mode==="Plan"?plan.solve(core,c,q):carry.solve(core,c,q);
  return {value,result};
}
function report(packet,mode="Question"){
  const {subject:c,accepted:{q}}=memory.calculate(ed,packet,mode);
  const {value,result:r}=calculate(packet,mode);
  const output={answer:value,state:r.state,fields:c.columns};
  if(mode==="Question"&&!c.modes){
    output.visible=q.view;output.target=q.target;output.active=r.active.length;
    output.conflicts=r.conflicts.length;output.unresolved=r.gaps.length;
    const pair=r.conflicts[0]||r.gaps[0];
    if(pair)output.witness=[pair.i,pair.j].map(i=>({row:c.rows[i].name,values:Object.fromEntries([...q.view,q.target].map(f=>[f,q.hide.includes(i+"."+f)||core.issue(c,i,f)?{unknown:true}:c.rows[i].cells[f].v]))}));
    output.minimalWithinView=core.minimal(c,q,q.view);
  }else if(mode==="Keep"){
    output.roles=q.carry;
    if(r.joint){
      output.messages=r.joint.count;
      output.partition=r.joint.parts.map(g=>g.map(i=>r.types[i].values));
    }
    if(r.failed)output.failure=r.failed;
  }else output.detail=r;
  return output;
}
function inspect(data){return memory.examine(data,ed,checks())}
function revise(data,actions){
  let b=inspect(data);
  need(!b.added,"Save the new warnings first with check and a new output path.");
  need(Array.isArray(actions)&&actions.length>0&&actions.length<=80,"Supply 1 to 80 actions.");
  for(const a of actions)b=memory.apply(b,a,ed,checks());
  return b;
}
function metadata(b){
  return {name:b.name,at:b.journal.length,entries:Object.keys(b.nodes).length,checks:b.results.size,
    flags:Object.fromEntries(b.flags),failed:Object.fromEntries(b.bad),detected:b.added,focus:b.focus,paused:b.stack};
}
function demo(){
  const q=json(here("examples/repeat.json"));
  return {question:report(q),plan:report(q,"Plan").state,keep:report(q,"Keep"),
      writes:require("./engine/occasion.js").writes("0101","-000"),
      scope:"These are finite requirements. No Ada experiment runs."};
}
function test(){
  const x=require("node:assert/strict"),a=checks();
  x.equal(a.checked,68);x.equal(a.findings.length,0);
  const d=demo();x.equal(d.question.state,"conflict");x.equal(d.keep.messages,3);x.deepEqual(d.writes.latest,[2,4]);
  const q=make("Case|Visible|Answer\nOne|A|X\nTwo|B|Y");
  const makeItem=()=>({kind:"Check",title:"Can we distinguish the rows?",mode:"Question",packet:structuredClone(q)});
  let b=revise(memory.fresh("Check"),[{action:"add",item:makeItem()},{action:"add",item:{kind:"Conclusion",title:"Working use",text:"Inspect both rows.",depends:["M1"]}},{action:"add",item:{kind:"Note",title:"Independent",text:"Same table."}}]);
  q.question.view=[];
  b=revise(b.data,[{action:"revise",id:"M1",item:makeItem(),reason:"Withheld the field."}]);
  x.deepEqual([...b.flags.keys()].sort(),["M1","M2"]);
  x.throws(()=>revise(b.data,[{action:"resolve",id:"M2",reason:"Premature."}]));
  x.equal(inspect(json(here("memory/Ada.json"))).flags.size,0);
  return {passed:true,version,archivedChecks:a.checked,examples:["conflict","3 summaries","last write at 2 or 4","M1 and M2 flagged, M3 clear","review order enforced"]};
}
module.exports={version,ed,make,calculate,report,inspect,revise,metadata,memory,checks,core};
const help=`Trace for GPT • 1 January 2027 • offline
node trace.cjs version | self-test | demo | cases
node trace.cjs make table.txt roles.json question.json
node trace.cjs run question.json [Question|Plan|Keep]
node trace.cjs detail question.json [Question|Plan|Keep]
node trace.cjs new "Project" project.json
node trace.cjs status|stamp|check project.json [copy.json for check]
node trace.cjs find project.json words
node trace.cjs impact project.json M1
node trace.cjs question project.json M2 saved.json
node trace.cjs apply project.json edits.json next.json
node trace.cjs writes 0101 -000
node trace.cjs starts 2 2 0 1 [--stages]
node trace.cjs blanks|unrestricted worksheet.txt [a b]
node engine/cli.js     (original research command line)
See HANDOVER.md and SKILL.md. Use new output names.`;
function main(args){
  const [cmd,f,x,y]=args;
  if(!cmd||["help","--help","-h"].includes(cmd))return help;
  if(cmd==="version")return version;
  if(cmd==="self-test")return test();
  if(cmd==="demo")return demo();
  if(cmd==="cases")return {cases:ed.cases.map(({id,title})=>({id,title})),registered:checks().checkedIds,findings:checks().findings};
  if(["writes","starts","blanks","unrestricted"].includes(cmd)){
    const r=require("./engine/cli.js")(["--"+cmd,...args.slice(1)],{});
    return cmd==="writes"?r.record:cmd==="starts"?r.comparison:r;
  }
  const arity={"make":[4],"run":[2,3],"detail":[2,3],"new":[3],"check":[2,3],"status":[2],"stamp":[2],"impact":[3],"question":[4],"apply":[4]};
  if(cmd==="find")need(args.length>=3,"Supply a project and search terms.");
  else need(Object.hasOwn(arity,cmd)&&arity[cmd].includes(args.length),help);
  if(cmd==="new"){write(x,memory.fresh(f));return {wrote:x}}
  if(cmd==="make"){write(y,make(file(f,120000),json(x,120000)));return {wrote:y}}
  if(cmd==="run"||cmd==="detail")return (cmd==="run"?report:calculate)(json(f,250000),x);
  const raw=file(f), stamp=source(raw), b=inspect(JSON.parse(raw.replace(/^\uFEFF/,"")));
  if(cmd==="stamp")return {at:b.journal.length,source:stamp,actions:[]};
  if(cmd==="status")return memory.text(b)+"Source ID "+stamp+(b.added?"\nPreserve new warnings with check and a new file.":"");
  if(cmd==="check"){
    if(x)write(x,b.data);
    if(b.flags.size||checks().findings.length)process.exitCode=2;
    return {...metadata(b),archived:checks().checked,archiveFindings:checks().findings,...(x?{wrote:x}:{})};
  }
  if(cmd==="find"){
    const term=args.slice(2).join(" ").toLowerCase();
    return Object.values(b.nodes).filter(d=>[d.id,d.title,d.kind,d.text,d.expected].join(" ").toLowerCase().includes(term)).map(({id,title,text,expected,replaced})=>({id,title,text,expected,replaced,review:b.flags.has(id)}));
  }
  if(cmd==="impact"){need(b.nodes[x],"Unknown entry.");return b.impact(x).map(({id,title,path})=>({id,title,path}))}
  if(cmd==="question"){need(b.nodes[x]?.packet,"Choose a saved check.");write(y,b.nodes[x].packet);return {wrote:y}}
  const edits=json(x);
  need(edits.at===b.journal.length&&edits.source===stamp,"Edits refer to another revision. Get a fresh stamp.");
  const changed=revise(b.data,edits.actions);
  need(source(file(f))===stamp,"The project changed during review.");
  write(y,changed.data);return {...metadata(changed),wrote:y};
}
if(require.main===module)try{
  const r=main(process.argv.slice(2));
  if(r!==undefined)console.log(typeof r==="string"?r:JSON.stringify(r,null,2));
}catch(e){console.error(e.message);process.exitCode=1}
