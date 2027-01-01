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
  return {entry,groups};
})();
if(typeof module!=='undefined')module.exports=Occasions;
