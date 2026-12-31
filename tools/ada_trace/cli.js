#!/usr/bin/env node
'use strict';
const T=require('./reason.js'),fs=require('node:fs'),path=require('node:path');
const d=JSON.parse(fs.readFileSync(path.join(__dirname,'edition.json'),'utf8'));
const args=process.argv.slice(2);
const put=o=>console.log(JSON.stringify(o,null,2));
const find=id=>{
  const c=d.cases.find(x=>x.id===id);
  if(!c)throw Error('No such case. Run without arguments to see the case IDs.');
  return c;
};
function check(){
  if(!args.length){
    for(const c of d.cases)console.log(c.id,c.title);
    return;
  }
  if(args[0]==='--find'){
    if(!args[1])throw Error('Include a word or phrase');
    const phrase=args.slice(1).join(' ').toLowerCase();
    const results=Object.entries(d.index).filter(([id,r])=>[id,r.title,...r.aliases,r.comparison,...r.paths]
      .join(' ').toLowerCase().includes(phrase));
    return put(Object.fromEntries(results));
  }
  const [keep,plan,full]=['--keep','--plan','--trace'].map(x=>x===args[0]);
  if(keep||plan||full)args.shift();
  if(['--keep','--plan','--trace'].includes(args[0]))throw Error('Select one of --plan, --keep or --trace.');
  if(keep&&args[0]!=='--open'&&args.length>(args[0]==='--table'?2:1))
    throw Error('Use BEFORE, LATER, USES and OLD_MESSAGE with --keep. Positional fields define a different comparison.');
  if(keep&&'FULL_GRID' in process.env&&args[0]!=='--open'&&!['0','1'].includes(process.env.FULL_GRID))
    throw Error('FULL_GRID must be 0 or 1.');
  let c,q;
  if(args[0]==='--open'){
    if(args.length!==2||fs.statSync(args[1]).size>250000)throw Error('Supply one saved question file');
    const p=JSON.parse(fs.readFileSync(args[1],'utf8'));
    c=p.case==='custom'?require('./tables.js').parse(p.source):find(p.case);
    q=T.open(c,p,d.logic).q;
  }else if(args[0]==='--table'){
    if(!args[1]||args.length>4||fs.statSync(args[1]).size>120000)throw Error('Supply a small text table and optional fields, then a target');
    c=require('./tables.js').parse(fs.readFileSync(args[1],'utf8'));
    q=T.blank(c);
    if(args[2])q.view=args[2]==='-'?[]:args[2].split(',');
    if(args[3])q.target=args[3];
  }else{
    const [id,fields,target]=args;
    if(args.length>3)throw Error('Expected case, field list or switch mode, optional result');
    c=find(id);q=T.blank(c);
    if(fields){
      if(c.modes)q.mode=fields;
      else q.view=fields==='-'?[]:fields.split(',');
    }
    if(target)q.target=target;
  }
  if(keep){
    if(!q.carry)throw Error('No earlier message in this case.');
    if(args[0]!=='--open'){
      for(const [e,k] of [['BEFORE','before'],['LATER','after'],['USES','uses']]){
        if(e in process.env)q.carry[k]=process.env[e]?process.env[e].split(','):[];
      }
      if('READ_LIMIT' in process.env)q.carry.budget=Number(process.env.READ_LIMIT);
      q.carry.full=process.env.FULL_GRID==='1';
      q.carry.legacy=process.env.OLD_MESSAGE||'';
    }
    const result=require('./carry.js').solve(T,c,q);
    return put({case:c.id,logic:d.logic,question:q.carry,result,...(q.skip.length?{extension:require('./carry.js').extend(T,c,q)}:{}),...(q.carry.full?{grid:c.whole}:{})});
  }
  if(plan){
    if(args[0]!=='--open'){
      q.reads=Number(process.env.READ_LIMIT||'2');
      q.early=process.env.FIRST_ONLY?process.env.FIRST_ONLY.split(','):[];
    }
    const answer=require('./plan.js').solve(T,c,q);
    return put({case:c.id,logic:d.logic,question:q,consultation:answer,...(q.skip.length?{extension:require('./plan.js').extend(T,c,q)}:{})});
  }
  const result=T.summary(c,q);
  if(full&&!c.modes){
    result.earlierMessage=require('./carry.js').solve(T,c,q);
    if(q.carry.full)result.grid=c.whole;
  }
  if(full&&!c.modes)result.consultation=require('./plan.js').solve(T,c,q);
  result.version={case:c.custom?'supplied':c.fingerprint,logic:d.logic,edition:d.edition};
  if(!full)delete result.originalChecks;
  if(full&&q.skip.length)result.extensions={joint:require('./challenge.js').widen(T,c,q),plan:require('./plan.js').extend(T,c,q),keep:require('./carry.js').extend(T,c,q)};
  put(result);
}
try{check()}catch(error){console.error(error.message);process.exitCode=1}
