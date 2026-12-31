'use strict';
(()=>{
  const $=id=>document.getElementById(id);
  const all=(selector,root=document)=>[...root.querySelectorAll(selector)];
  const el=(tag,text,kind)=>{
    const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(kind)e.className=kind;return e;
  };
  const p=(s,k)=>el('p',s,k);
  function button(title,fn,kind){
    const b=el('button',title,kind);b.type='button';b.onclick=fn;return b;
  }
  const parsed=id=>JSON.parse($(id).textContent);
  const storage=parsed('shelfdata');
  const pair=parsed('pairdata');
  const owns=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
  const onfile=key=>owns(storage,key);
  const raw=x=>JSON.stringify(x,null,2);
  const articlePaths=new Map(all('article').map(x=>[x.dataset.path,x.id]));
  const go=key=>{if($(key))$(key).scrollIntoView({block:'start'})};
  // Mark the current entry, but never move the reading position on scroll.
  const pages=all('#toc a').map(a=>[a,$(a.hash.slice(1))]);
  let last,pageQueued=false;
  function highlight(){
    pageQueued=false;
    const top=document.querySelector('header').getBoundingClientRect().bottom+90;
    const active=pages.filter(([a,section])=>section.getBoundingClientRect().top<=top).at(-1)?.[0]||pages[0][0];
    if(last!==active){
      last?.classList.remove('current');last?.removeAttribute('aria-current');
      active.classList.add('current');active.setAttribute('aria-current','location');
      last=active;
      if(innerWidth>810){
        const anchor=active.getBoundingClientRect(),menu=$('toc').getBoundingClientRect();
        if(anchor.top<menu.top+10||anchor.bottom>menu.bottom-10)$('toc').scrollTop+=anchor.top-menu.top-menu.height*.4;
      }
    }
    $('progress').style.width=Math.min(100,Math.max(0,scrollY*100/Math.max(1,document.documentElement.scrollHeight-innerHeight)))+'%';
  }
  function nextPos(){if(!pageQueued){requestAnimationFrame(highlight);pageQueued=true}}
  window.addEventListener('scroll',nextPos,{passive:true});
  window.addEventListener('resize',nextPos);
  function menu(open){
    document.body.classList.toggle('menu',open);
    $('menuBtn').setAttribute('aria-expanded',String(open));
    document.querySelector('main').inert=open;
  }
  $('menuBtn').onclick=()=>menu(!document.body.classList.contains('menu'));
  window.matchMedia('(max-width:810px)').addEventListener('change',()=>menu(false));
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&document.body.classList.contains('menu'))menu(false)});
  // History display. All values come from the named records, no next state
  // or edited outcome is inferred from a response rule.
  let mode='both',step=5;
  const modes={both:'Both wires',apart:'Neither wire',AtoB:'A to B only',BtoA:'B to A only'};
  const side=s=>s==='R'?'Right':'Left';
  const label=(v,b)=>el('span',v,b?'different':'');
  function history(){
    const rec=pair.modes[mode];
    const current=rec.map(r=>step===6?r.fresh:r.steps[step]);
    const different=(k,i)=>current[0][k][i]!==current[1][k][i];
    const draws=$('tworows');
    draws.replaceChildren();
    for(const [j,reading] of current.entries()){
      const run=el('div',undefined,'run'),name=el('div',undefined,'runhead');
      const w=el('span',undefined,'word');
      for(const [i,v]of [...pair.words[j]].entries())w.append(el(step===i?'b':'span',v));
      name.append(w,el('span',step===6?'Wires cut':'Input '+reading.x));
      const path=el('div',undefined,'path');
      function machine(i){
        const m=el('div',undefined,'machine');
        m.append(el('b',i?'B':'A'),label(reading.old[i],different('old',i)),
                 label(reading.after[i],different('after',i)));
        return m;
      }
      const mid=el('div');
      const ab=step<6&&['both','AtoB'].includes(mode);
      const ba=step<6&&['both','BtoA'].includes(mode);
      mid.append(el('div',ab?reading.incoming[1]+' →':'No A to B',ab?'wire'+(different('incoming',1)?' different':''):'quiet'),
                 el('div',ba?'← '+reading.incoming[0]:'No B to A',ba?'wire'+(different('incoming',0)?' different':''):'quiet'));
      path.append(machine(0),mid,machine(1));
      run.append(name,path,el('div','A took the '+side(reading.fetched[0]).toLowerCase()+' reading','out'));
      draws.append(run);
    }
    all('#example [data-mode]').forEach(b=>b.setAttribute('aria-pressed',String(mode===b.dataset.mode)));
    all('#example [data-step]').forEach(b=>b.setAttribute('aria-pressed',String(step===+b.dataset.step)));
    const describe=(k,i)=>different(k,i)?'differs':'agrees';
    $('what').textContent=step===6?
      'There is no further message. A uses '+(different('fetched',0)?'different sides':'the same side')+' in these two histories.':
      'At contact '+(step+1)+', A’s prior bit '+describe('old',0)+'. What reaches A '+describe('incoming',0)+'. The bit A retains '+describe('after',0)+'.'+
      (step===5?' Select “After cut” to see its next private act.':'');
  }
  all('#example [data-mode]').forEach(b=>b.onclick=()=>{mode=b.dataset.mode;history()});
  all('#example [data-step]').forEach(b=>b.onclick=()=>{step=+b.dataset.step;history()});
  const outcomes=el('details',undefined,'columns-help');
  const table=el('table');
  for(const key of ['',...Object.keys(modes)]){
    const row=el('tr');
    const names=key?[modes[key],...pair.modes[key].map(v=>side(v.fresh.fetched[0]))]:['A’s private side',...pair.words];
    names.forEach((name,i)=>row.append(el(!i||!key?'th':'td',name)));
    table.append(row);
  }
  const area=el('div',undefined,'overflow');area.append(table);
  outcomes.append(el('summary','Compare the four arrangements'),area);
  $('what').after(outcomes);history();
  // Source lookup. Manuscripts and records are displayed as text.

  const titleOf=(name,text)=>{
    const title=text.match(/^\s*#\s+(.{1,180})/m)?.[1];
    return name.endsWith('.md')&&title?title.replaceAll('*','').replaceAll('\x60',''):name.split('/').at(-1);
  };
  const paths=Object.keys(storage).sort((a,b)=>{
    const priority=k=>articlePaths.has(k)?0:k.startsWith('reports/')?1:k.startsWith('papers/')?2:3;
    return priority(a)-priority(b)||a.localeCompare(b,'en');
  });
  const docs=paths.map(name=>({name,title:titleOf(name,storage[name]),key:name.toLowerCase()}));
  let scheduled,limit=30;
  const shelf=$('shelf'),tracePane=$('tracePane');
  function panels(original){
    menu(false);
    if(!shelf.open)shelf.showModal();
    $('searchPanel').hidden=original;
    $('sourcePanel').hidden=!original;
    $('backSearch').hidden=!original;
  }
  function find(){
    const terms=$('query').value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    const permitted=docs.flatMap(d=>{
      const heading=(d.title+' '+d.key).toLowerCase();
      const body=storage[d.name];
      if(!d.lower)d.lower=body.toLowerCase();
      const text=d.lower,more=terms.filter(s=>!heading.includes(s));
      if(!more.every(s=>text.includes(s)))return [];
      const i=terms.length?text.indexOf(more[0]||terms[0]):-1;
      const start=i<0?0:Math.max(0,i-77);
      return [{d,start,i,title:!more.length}];
    });
    if(terms.length)permitted.sort((a,b)=>Number(b.title)-Number(a.title));
    const list=$('hits');list.replaceChildren();
    $('count').textContent=permitted.length+' matching files. '+(permitted.length?'Every search word must occur somewhere in the file or its title.':'Try fewer words.');
    for(const {d,start,i} of permitted.slice(0,limit)){
      const text=storage[d.name],n=i<0?1:text.slice(0,i).split('\n').length;
      const b=button('',()=>readDoc(d.name,'L'+n));
      b.append(el('small',d.name),el('b',d.title),el('span',(start?'… ':'')+text.slice(start,start+195).replace(/\s+/g,' ').trim()+'…'));
      list.append(b);
    }
    if(limit<permitted.length)list.append(button('Show more',()=>{limit+=30;find()}));
  }
  function search(text){
    panels(false);
    if(typeof text==='string')$('query').value=text;
    limit=30;find();$('query').focus();
  }
  for(const key of ['the two partners','which entry','suppression','identity','earlier message'])
    $('presets').append(button(key,()=>search(key)));
  $('query').oninput=()=>{
    clearTimeout(scheduled);scheduled=setTimeout(()=>{limit=30;find()},140);
  };
  $('searchBtn').onclick=()=>search();
  $('backSearch').onclick=()=>search();
  $('closeShelf').onclick=()=>shelf.close();
  function closeSources(){
    shelf.close();if(tracePane.open)tracePane.close();
  }
  // The CSV files in this edition have one physical line per record.
  function csvLine(line){
    const out=[];let quoted=false,cell='';
    for(let i=0;i<line.length;i++){
      const c=line[i];
      if(c==='"'){
        if(quoted&&line[i+1]==='"'){cell+='"';i++}
        else quoted=!quoted;
      }else if(c===','&&!quoted){out.push(cell);cell=''}
      else cell+=c;
    }
    if(quoted)throw Error('Record extends beyond this line');
    out.push(cell);return out;
  }
  function readDoc(name,position=''){
    if(!onfile(name))return;
    panels(true);
    const area=$('readout'),bar=$('dochead'),data=storage[name];
    const lines=data.split('\n');if(lines.at(-1)==='')lines.pop();
    area.replaceChildren();bar.replaceChildren();
    const head=el('h3',titleOf(name,data));
    bar.append(head,el('div',name,'address'));
    const controls=el('div',undefined,'go-line');
    const goTo=el('input');goTo.type='number';goTo.min=1;goTo.max=lines.length;goTo.setAttribute('aria-label','Source line');
    const open=button('Go to line',()=>{
      if(goTo.checkValidity()&&goTo.value)display(Number(goTo.value),Number(goTo.value));
    });
    goTo.onkeydown=e=>{if(e.key==='Enter')open.click()};
    const inArticle=articlePaths.get(name);
    controls.append(goTo,open,el('span','of '+lines.length.toLocaleString('en')));
    if(inArticle)controls.append(button('Read as chapter',()=>{closeSources();go(inArticle)}));
    bar.append(controls);
    const csv=name.endsWith('.csv'),heading=csv?csvLine(lines[0]):null;
    const requested=String(position).match(/^\/(\d+)\/([,\d]+)$/);
    function showRecord(n){
      const row=csvLine(lines[n-1]);
      if(row.length!==heading.length)throw Error('Unexpected number of CSV fields');
      const chosen=requested&&Number(requested[1])+1===n?requested[2].split(',').map(Number):[];
      const column=el('div',undefined,'named');
      column.append(el('b','Line '+n+' · fields in the original order'));
      const table=el('dl');
      heading.forEach((field,j)=>{
        const label=el('dt',field),value=el('dd',row[j]);
        if(chosen.includes(j)){label.className=value.className='selected'}
        table.append(label,value);
      });
      column.append(table);
      if(n>2)column.append(button('Previous row',()=>display(n-1)));
      if(n<lines.length)column.append(button('Next row',()=>display(n+1)));
      column.append(button('Original lines',()=>area.querySelector('.spot').scrollIntoView({block:'center'})));
      area.append(column);
    }
    function display(start,end=start){
      const n=Math.max(1,Math.min(lines.length,start));goTo.value=n;
      const from=Math.max(1,n-32),to=Math.min(lines.length,Math.max(n,end)+74);
      area.replaceChildren();area.scrollTop=0;
      if(csv&&n>1)showRecord(n);
      if(from>1)area.append(button('Earlier lines',()=>display(Math.max(1,from-30))));
      let focus;
      for(let i=from;i<=to;i++){
        const row=el('div',undefined,'line');
        const text=lines[i-1];
        if(/^\s*#/.test(text)&&name.endsWith('.md'))row.classList.add('heading');
        if(!name.endsWith('.md'))row.classList.add('linesource');
        if(i>=n&&i<=end)row.classList.add('spot');
        if(i===n)focus=row;
        row.append(el('code',String(i)),el('span',text));area.append(row);
      }
      if(to<lines.length)area.append(button('Later lines',()=>display(to+1)));
      requestAnimationFrame(()=>{
        if(!csv&&focus?.isConnected)area.scrollTop+=focus.getBoundingClientRect().top-area.getBoundingClientRect().top-60;
      });
    }
    const point=String(position);
    const loc=point.match(/^L(\d+)(?:[–-]L?(\d+))?$/);
    if(loc)return display(+loc[1],+(loc[2]||loc[1]));
    if(point.startsWith('/')&&name.endsWith('.csv')){
      const n=Number(point.split('/')[1])+1;
      if(Number.isInteger(n))return display(n);
    }
    if(point.startsWith('/')&&name.endsWith('.json')){
      try{
        let part=JSON.parse(data);
        for(const k of point.split('/').slice(1)){
          if(!part||!owns(part,k))throw Error('Missing path');
          part=part[k];
        }
        area.append(p('Entry in the original record'),el('code',point),el('pre',raw(part)),
          button('See the full file from line 1',()=>display(1)));
        area.scrollTop=0;goTo.value=1;return;
      }catch(e){bar.append(p('Could not locate this path. Showing the beginning.'))}
    }
    if(point){
      const slug=t=>t.toLowerCase().replace(/^#+\s*/,'').replace(/[^\p{L}0-9 _-]/gu,'').replace(/ /g,'-');
      const row=lines.findIndex(x=>x.startsWith('#')&&slug(x)===point);
      if(row>=0)return display(row+1);
    }
    display(1);
  }
  let frame,loaded=false,nextCase='';
  function openTrace(to=''){
    menu(false);
    if(!tracePane.open)tracePane.showModal();
    nextCase=to;
    function show(){if(nextCase)frame.contentWindow.postMessage({kind:'case',to:nextCase},'*')}
    if(!frame){
      frame=el('iframe');
      frame.title='Trace a claim in Fable';
      frame.setAttribute('sandbox','allow-scripts allow-downloads');
      frame.onload=()=>{loaded=true;show()};
      frame.srcdoc=parsed('framedata');
      $('frame').append(frame);
    }else if(loaded)show();
  }
  window.addEventListener('message',event=>{
    if(!frame||event.source!==frame.contentWindow||!tracePane.open)return;
    if(event.data?.kind==='read-file'&&typeof event.data.path==='string'&&onfile(event.data.path))
      readDoc(event.data.path,event.data.ptr);
  });
  $('probes').onclick=()=>openTrace();
  $('closeTrace').onclick=()=>tracePane.close();
  function route(dest){
    menu(false);
    if(dest==='search')return search();
    if(dest.startsWith('trace-'))return openTrace(dest.slice(6));
    if($(dest)){go(dest);nextPos()}
  }
  document.addEventListener('click',e=>{
    const a=e.target.closest('a');
    if(!a)return;
    menu(false);
    if(a.dataset.doc){e.preventDefault();return readDoc(a.dataset.doc,a.dataset.ptr)}
    const href=a.getAttribute('href')||'';
    if(!href.startsWith('#'))return;
    const dest=href.slice(1);
    if(dest.startsWith('trace-')||dest==='search'){e.preventDefault();return route(dest)}
    if(!$(dest))return;
    if(e.ctrlKey||e.metaKey||e.shiftKey)return;
    e.preventDefault();
    try{window.history.replaceState(null,'','#'+dest)}catch{}
    route(dest);
  });
  window.addEventListener('hashchange',()=>route(location.hash.slice(1)));
  if(location.hash)route(location.hash.slice(1));
  nextPos();
})();
