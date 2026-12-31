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
