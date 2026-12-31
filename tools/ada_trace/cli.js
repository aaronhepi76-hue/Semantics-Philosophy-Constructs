#!/usr/bin/env node
'use strict';
const T=require('./reason.js');
const fs=require('node:fs');
const path=require('node:path');
function data(){
  return JSON.parse(fs.readFileSync(path.join(__dirname,'edition.json'),'utf8'));
}
const d=data();
const [id,fields,target]=process.argv.slice(2);
if(!id){for(const c of d.cases)console.log(c.id,c.title)}
else{
  const c=d.cases.find(x=>x.id===id);
  if(!c)throw Error('Comparison not found');
  const q=T.blank(c);
  if(fields){
    if(c.modes)q.mode=fields;
    else q.view=fields==='-'?[]:fields.split(',');
  }
  if(target)q.target=target;
  if(c.modes){
    console.log(JSON.stringify(T.examine(c,q),null,2));
    process.exitCode=0;
    return;
  }
  const a=T.infer(c,q);
  const witness=a.conflicts[0];
  console.log(JSON.stringify({subject:c.title,scope:c.grant,fields:c.columns,question:q,
      verdict:a.state,collisions:a.conflicts.length,first:witness&&[witness.i,witness.j].map(i=>
        ({row:c.rows[i].name,values:Object.fromEntries([...q.view,q.target].map(x=>[x,c.rows[i].cells[x].v]))})),
      atPointOfUse:T.access(c,q),minimalOnTheseRows:T.minimal(c,q),limit:c.limit},null,2));
}
