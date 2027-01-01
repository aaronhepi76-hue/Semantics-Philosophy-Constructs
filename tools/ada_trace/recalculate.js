/* Bring a saved question into this edition with explicit permission. */
'use strict';
const Recalculate=(()=>{
  const previous='cdc6a01bebbd1b4b6e6813bacc6cd519982e85f859182b29cace1ed3e3ac3dcb';
  const published='953997d00bfe6e456daf757184f300158c05138c1d07f8f04e8ff68737a5849e';
  const supported=stamp=>stamp===previous||stamp===published;
  function question(T,c,packet,logic){
    if(!logic||supported(logic)||packet?.logic===logic||!supported(packet?.logic))
      throw Error('Use an earlier question from 75d2e59 or 0bab416 with this reader. Use Open for current questions.');
    // Pin the supported rules here. Never take the expected version from
    // the file or change its stamp to make it pass the ordinary checks.
    const old=packet.logic===previous,from=old?previous:published;
    const {q,note}=T.open(c,packet,from);
    const intro=old?'The reader can now use a common source when a range is missing. It also checks reported changes at round five and the wording of switch requirements. ':'';
    return {q,note,recalculation:{from,to:logic,revision:old?'75d2e59':'0bab416',
      change:intro+'The worksheet now retains possible pairs after a complete search. An undeclared range stays unknown when compared with a declared one.'+
        (c.custom?' The supplied table has no independent source copy.':'')}};
  }
  return {previous,published,supported,question};
})();
if(typeof module!=='undefined')module.exports=Recalculate;
