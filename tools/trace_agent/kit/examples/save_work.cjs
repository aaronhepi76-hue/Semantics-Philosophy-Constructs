'use strict';
const fs=require('node:fs'), path=require('node:path'), tool=require('../trace.cjs');
if (process.argv.length!==3) throw Error('Give one new output name.');
const packet=tool.make(fs.readFileSync(path.join(__dirname,'repeat.txt'),'utf8'),require('./roles.json'));
const finding=tool.report(packet,'Question');
if(finding.state!=='conflict'||finding.conflicts!==4)throw Error('Inspect the changed comparison before reusing this conclusion.');
const book=tool.revise(tool.memory.fresh('Repeating a reading'),[
 {action:'add',item:{kind:'Check',title:'Is the final setting sufficient?',mode:'Question',packet,text:'Only f3 can be read.'}},
 {action:'add',item:{kind:'Conclusion',title:'The last value can be identical',text:'First low and Same low require different acts even though both leave 0.',depends:['M1']}},
 {action:'checkpoint',step:{title:'Identify the earlier contribution',last:'Checked all six stated cases.',next:'Compare the earlier setting with the later setting.',why:'A claim about real use requires more than a table.',depends:['M2']}}
]);
fs.writeFileSync(process.argv[2],JSON.stringify(book.data)+'\n',{flag:'wx',mode:0o600});
console.log(tool.memory.text(book));
