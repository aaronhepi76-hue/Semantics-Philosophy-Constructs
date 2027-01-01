#!/usr/bin/env node
'use strict';
const T=require('./reason.js'),fs=require('node:fs'),path=require('node:path');
if(require.main===module){
  // In a project checkout the registered claims are checked independently
  // of the question being asked. No arguments or notes go to the journal.
  const memory=path.resolve(__dirname,'../memory.py');
  if(fs.existsSync(memory)&&fs.existsSync(path.resolve(__dirname,'../../memory'))){
    const s=require('node:child_process').spawnSync('python3',['-ISB',memory,'trace','scan','--quiet'],{encoding:'utf8'});
    if(s.stdout)process.stderr.write(s.stdout);
    if(s.stderr)process.stderr.write(s.stderr);
    if(s.status!==0){
      if(s.error)console.error('Project memory could not be checked.',s.error.message);
      process.exitCode=2;
    }
  }
}
const d=JSON.parse(fs.readFileSync(path.join(__dirname,'edition.json'),'utf8'));
const find=id=>{
  const c=d.cases.find(x=>x.id===id);
  if(!c)throw Error('No such case. Run without arguments to see the case IDs.');
  return c;
};
function check(argv,env){
  const args=argv.slice();
  if(args[0]==='--writes'){
    if(args.length!==3)throw Error('Use --writes followed by the deliveries and stored values.');
    return {rules:d.logic,record:require('./occasion.js').writes(args[1],args[2])};
  }
  if(args[0]==='--starts'){
    if(![5,6].includes(args.length)||(args.length===6&&args[5]!=='--stages'))
      throw Error('Use --starts n k a b and optionally --stages.');
    const [n,k,a,b]=args.slice(1,5).map(x=>/^\d+$/.test(x)?Number(x):NaN);
    return {rules:d.logic,comparison:require('./orders.js').test(n,k,a,b,args.length===6)};
  }
  if(['--blanks','--unrestricted'].includes(args[0])){
    if(![2,4].includes(args.length)||fs.statSync(args[1]).size>120000)
      throw Error('Supply one worksheet and optionally the names of two blanks to compare.');
    return {logic:d.logic,...require('./blanks.js').examine(fs.readFileSync(args[1],'utf8'),
      args[0]==='--unrestricted',args.length===4?args.slice(2):null)};
  }
  if(!args.length){
    for(const c of d.cases)console.log(c.id,c.title);
    return;
  }
  if(args[0]==='--passage'){
    if(args.length!==1)throw Error('Use --passage alone to compare the fixed six-case requirements.');
    const tables=require('./tables.js'),c=tables.parse(tables.sample.rectangle,'rectangle');
    const path=skip=>require('./carry.js').solve(T,c,{...T.blank(c),skip}).old.passage;
    return {case:'rectangle',logic:d.logic,requirements:c.fingerprint,roles:T.blank(c).carry,
      scope:'One part at a time. Both endpoints use every record. Released path sets aside record 1 during the change.',
      indexes:'Moves index types by their order of first appearance in the included rows. Message indices start at zero.',
      all:path([]),withoutFirst:path([0]),
      reinstated:require('./carry.js').rejoin(T,c,{...T.blank(c),skip:[0]})};
  }
  if(args[0]==='--overlap'){
    if(args.length<2||args.slice(1).some(x=>!/^[01]{1,12}$/.test(x)))
      throw Error('Give one string of zeros and ones per old message.');
    return require('./transition.js').overlap(args.slice(1).map(x=>Array.from(x,Number)));
  }
  if(args[0]==='--lookup'){
    if(args.length>3||!/^(?:[1234]{1,4}|-)$/.test(args[2]??'123'))
      throw Error('Use --lookup followed by case, effect or lines and a selection of 1234 (route, step, slot, age) or - for none.');
    const A=require('./ask-reader.js'),proof=require('./age-check.js').verify(find('uses'));
    const rows=A.requests(proof.revised),visible=Array.from(args[2]==='-'?'':args[2]??'123',k=>+k-1);
    const {c,q,note}=A.question(T,require('./tables.js'),rows,args[1]??'lines',visible);
    return T.save(c,q,d.logic,note);
  }
  if(args[0]==='--ages'){
    if(args.length!==1)throw Error('This proof uses the complete archive and fixed roles. Use --ages alone.');
    return require('./age-check.js').summary(find('uses'));
  }
  if(args[0]==='--find'){
    if(!args[1])throw Error('Include a word or phrase');
    const phrase=args.slice(1).join(' ').toLowerCase();
    const results=Object.entries(d.index).filter(([id,r])=>[id,r.title,...r.aliases,r.comparison,...r.paths]
      .join(' ').toLowerCase().includes(phrase));
    return (Object.fromEntries(results));
  }
  const [keep,plan,full]=['--keep','--plan','--trace'].map(x=>x===args[0]);
  if(keep||plan||full)args.shift();
  if(['--keep','--plan','--trace'].includes(args[0]))throw Error('Select one of --plan, --keep or --trace.');
  const saved=['--open','--recalculate'].includes(args[0]);
  if(keep&&!saved&&args.length>(args[0]==='--table'?2:1))
    throw Error('Use BEFORE, LATER, USES and OLD_MESSAGE with --keep. Positional fields define a different comparison.');
  if((keep||full)&&'FULL_GRID' in env&&!saved&&!['0','1'].includes(env.FULL_GRID))
    throw Error('FULL_GRID must be 0 or 1.');
  let c,q,recalculation;
  if(saved){
    if(args.length!==2||fs.statSync(args[1]).size>250000)throw Error('Supply one saved question file');
    const p=JSON.parse(fs.readFileSync(args[1],'utf8'));
    c=p?.case==='custom'?require('./tables.js').parse(p.source):find(p?.case);
    ({q,recalculation}=args[0]==='--recalculate'?require('./recalculate.js').question(T,c,p,d.logic):T.open(c,p,d.logic));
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
  if(!saved&&!c.modes){
    if(plan||full){
      if('READ_LIMIT' in env)q.reads=Number(env.READ_LIMIT);
      if('FIRST_ONLY' in env)q.early=env.FIRST_ONLY?env.FIRST_ONLY.split(','):[];
    }
    if(keep||full){
      for(const [e,k] of [['BEFORE','before'],['LATER','after'],['USES','uses']]){
        if(e in env)q.carry[k]=env[e]?env[e].split(','):[];
      }
      if('READ_LIMIT' in env)q.carry.budget=Number(env.READ_LIMIT);
      if('KEEP_READ_LIMIT' in env)q.carry.budget=Number(env.KEEP_READ_LIMIT);
      q.carry.full=env.FULL_GRID==='1';
      q.carry.legacy=env.OLD_MESSAGE||'';
    }
  }
  const label=result=>recalculation?{recalculation,...result}:result;
  if(keep){
    if(!q.carry)throw Error('No earlier message in this case.');
    const result=require('./carry.js').solve(T,c,q);
    return label({case:c.id,logic:d.logic,question:q.carry,result,...(q.skip.length?{extension:require('./carry.js').extend(T,c,q)}:{}),...(q.carry.full?{grid:c.whole}:{})});
  }
  if(plan){
    const answer=require('./plan.js').solve(T,c,q);
    return label({case:c.id,logic:d.logic,question:q,consultation:answer,...(q.skip.length?{extension:require('./plan.js').extend(T,c,q)}:{})});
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
  return label(result);
}
module.exports=check;
if(require.main===module){
  try{
    const result=check(process.argv.slice(2),process.env);
    if(result!==undefined)console.log(JSON.stringify(result,null,2));
  }catch(error){console.error(error.message);process.exitCode=1}
}
