function showInBook(path,ptr=''){
  if(!insideVolume.has(path))return;
  parent.postMessage({kind:'read-file',path,ptr},'*');
}
window.addEventListener('message',e=>{
  if(e.source!==parent||e.data?.kind!=='case'||typeof e.data.to!=='string')return;
  if(!e.data.to)return;
  if($('dialog').open)close();
  hideDrawer();
  route(e.data.to);
});
