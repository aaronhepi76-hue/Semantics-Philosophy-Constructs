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
  return {revision,pair:pair.join('\n'),seven,repeated};
})();
if(typeof module!=='undefined')module.exports=MessageExamples;
