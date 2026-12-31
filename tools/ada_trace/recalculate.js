/* Explicitly carry a question from the released reader at 75d2e59. */
'use strict';
const Recalculate=(()=>{
  const previous='cdc6a01bebbd1b4b6e6813bacc6cd519982e85f859182b29cace1ed3e3ac3dcb';
  function question(T,c,packet,logic){
    if(!logic||logic===previous||packet?.logic===logic)
      throw Error('Recalculation requires a question from 75d2e59 and a newer reader. Use Open for current questions.');
    // Pin the supported rules here. Never take the expected version from
    // the file or change its stamp to make it pass the ordinary checks.
    const {q,note}=T.open(c,packet,previous);
    return {q,note,recalculation:{from:previous,to:logic,
      change:'If you assume a common source, Gaps can now use equality where the earlier check stopped for lack of a range. Trace also checks the reported effect at round five against both sequences in each order and accepts only listed switch statements.'}};
  }
  return {previous,question};
})();
if(typeof module!=='undefined')module.exports=Recalculate;
