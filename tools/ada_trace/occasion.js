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
  // Read a supplied log. A dash is the empty store, never a signal.
  // Count completed transmissions, ignoring permissions on nonchanges.
  function writes(deliveries,contents){
    if(typeof deliveries!=='string'||typeof contents!=='string'||
       deliveries.length!==contents.length||!(/^[0-9]{1,256}$/).test(deliveries)||
       !(/^[0-9-]{1,256}$/).test(contents))
      throw Error('Give one digit per reading and one digit or dash per stored value. Use the same length, from 1 to 256.');
    const fail=(i,why)=>({deliveries,contents,possible:false,position:i+1,why});
    if(contents[0]!=='-')return fail(0,'The first reading sets up the comparison. The store must be empty.');
    const forced=[],free=[];
    for(let i=1;i<deliveries.length;i++){
      const prior=deliveries[i-1],old=contents[i-1],now=contents[i];
      if(deliveries[i]===prior){
        if(now!==old)return fail(i,'An unchanged reading cannot offer a write.');
      }else if(now!==old){
        if(now!==prior)return fail(i,'A change can enter only the value just left.');
        forced.push(i+1);
      }else if(prior===old)free.push(i+1);
    }
    const final=forced.at(-1);
    const latest=final?[final,...free.filter(i=>i>final)]:[];
    return {deliveries,contents,possible:true,forced,free,latest,histories:(1n<<BigInt(free.length)).toString()};
  }
  return {entry,groups,writes};
})();
if(typeof module!=='undefined')module.exports=Occasions;
