/* The complete premises of the two elementary message comparisons.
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
  return {revision,pair:pair.join('\n')};
})();
if(typeof module!=='undefined')module.exports=MessageExamples;
