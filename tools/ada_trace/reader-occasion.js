function entryIllustration(root){
  const make=(tag,cl,text)=>{
    const el=document.createElement(tag);el.className=cl;
    if(text!==undefined)el.textContent=text;
    return el;
  };
  const button=(name,fn)=>{
    const el=make('button','',name);el.type='button';el.onclick=fn;return el;
  };
  const bits=[0,1,0],allow=[true,false];
  const bar=make('div','oeSignals'),switches=make('div','oeSwitches'),record=make('div','oeResult');
  record.setAttribute('aria-live','polite');
  const signals=bits.map((v,i)=>{
    const btn=button(v,()=>{bits[i]=1-bits[i];show()});
    bar.append(btn);return btn;
  });
  const gates=allow.map((on,i)=>{
    const btn=button('',()=>{allow[i]=!allow[i];show()});
    switches.append(btn);return btn;
  });
  function show(){
    const e=Occasions.entry(bits.join(''),allow.map(Number).join(''));
    signals.forEach((btn,i)=>{
      btn.textContent=bits[i];
      btn.setAttribute('aria-label','Reading '+(i+1)+' is '+bits[i]+'. Change it.');
    });
    gates.forEach((btn,i)=>{
      btn.setAttribute('aria-pressed',String(allow[i]));
      btn.replaceChildren(make('span','oeStep',(i?'Second':'First')+' pair · '+bits[i]+' → '+bits[i+1]),
        make('b','',allow[i]?'Entry enabled':'Entry blocked'),
        make('span','oeState',e.made[i]?'Entered '+bits[i]:e.changed[i]?'Missed '+bits[i]:'No change'));
    });
    const replies=make('div','oeReplies');
    for(const [title,value] of [['Last actual entry',e.left],['From readings alone¹',e.inferred]]){
      const col=make('div','');col.append(make('span','',title),make('strong','',value));replies.append(col);
    }
    const why=e.left!==e.inferred?
      'The two answers differ. A calculation using only the readings cannot tell which entries were made.':
      e.inferred==='None'?'No change occurred. Neither opportunity could produce an entry.':
      'The answers agree here. Either operation could give this answer. Try blocking the last change.';
    record.replaceChildren(replies,make('p','oeWhy',why));
  }
  const reset=button('Restore 010 with the last entry blocked',()=>{
    bits.splice(0,3,0,1,0);allow.splice(0,2,true,false);show();
  });
  reset.className='oeReset';
  root.classList.add('occasionFigure');
  root.append(make('p','oeLabel','THREE READINGS IN ORDER'),bar,
    make('p','oeHint','At each change, the first operation tries to enter the value just left. Tap a reading to change it. Tap either control below to allow or block an entry.'),switches,record,
    make('p','oeHint','¹ The second operation gives the opposite of the last reading if both values occurred. Otherwise it gives no entry. It never learns which entries were blocked.'),reset);
  show();
}
function messagesIllustration(root){
  const make=(tag,cl,text)=>{
    const e=document.createElement(tag);e.className=cl;
    if(text!==undefined)e.textContent=text;
    return e;
  };
  const controls=make('div','oeChoose'),results=make('div','oeResult');
  results.setAttribute('aria-live','polite');
  const chapters=[
    ['latest','Latest','Give the start of the new delivery. Only which values appeared earlier can matter.'],
    ['first','First','Give the start of the first delivery. Compare 010 and 100. The values that appeared were the same. The first one differed.'],
    ['any','Any early','The early position is supplied only after the message is sent. Each group must work for all three selections. Read each answer in order for positions 1, 2 and 3.']
  ];
  const buttons=chapters.map(([use,label],i)=>{
    const b=make('button','',label);b.type='button';b.onclick=()=>show(i);controls.append(b);return b;
  });
  function show(i){
    const [use,label,explanation]=chapters[i];
    buttons.forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));
    const list=Occasions.groups(use);
    const table=make('table','oeTable'),headers=make('tr','');
    for(const c of ['Early readings','Later 0','Later 1'])headers.append(make('th','',c));
    table.append(headers);
    for(const {words,replies} of list){
      const row=make('tr','');
      row.append(make('td','',words.join('   ')));
      for(const answer of replies)row.append(make('td',answer==='Open'?'oeOpen':'',answer));
      table.append(row);
    }
    results.replaceChildren(make('h3','oeHeadline',list.length+' different messages needed'),make('p','oeWhy',explanation),table,
      make('p','oeHint','Each row can share one message. Two different rows need different replies for at least one later input.'));
  }
  root.classList.add('occasionFigure');
  root.append(make('p','oeLabel','THREE EARLY READINGS  /  ONE LATER'),
    make('p','oeHint','The same unknown operation on 0 and 1 is applied twice each time. If both values appear, each start equals its delivery. Otherwise the required response is open. Which start is wanted?'),controls,results);
  show(0);
}
function writeIllustration(root){
  const node=(tag,cl,text)=>{const e=document.createElement(tag);e.className=cl;
    if(text!==undefined)e.textContent=text;return e};
  const btn=(name,fn)=>{const b=node('button','',name);b.type='button';b.onclick=fn;return b};
  const results=node('div','oeResult'),examples=node('div','oeChoose');
  root.classList.add('occasionFigure');
  root.append(node('p','oeLabel','WHAT THE RECORD LEAVES OPEN'),
    node('p','oeHint','Use one digit per delivery. A dash is the empty store. On each change the value just left can be written or blocked. Count a write even when the content stays the same.'));
  function input(label,value){
    const name=node('label','oeField',label),item=node('input','');
    item.type='text';item.value=value;item.autocomplete='off';item.spellcheck=false;
    item.oninput=show;name.append(item);root.append(name);return item;
  }
  const x=input('Deliveries','0101'),r=input('Contents after each delivery','-000');
  function show(){
    results.replaceChildren();
    for(const b of examples.children)b.setAttribute('aria-pressed',String(b.dataset.record===x.value+'/'+r.value));
    let facts;
    try{facts=Occasions.writes(x.value,r.value)}
    catch(e){results.append(node('p','oeWhy',e.message));return}
    if(!facts.possible){
      results.append(node('p','oeWhy','No history fits. At delivery '+facts.position+' · '+facts.why));return;
    }
    const {free,forced,latest,histories}=facts;
    const positions=items=>items.length?items.join(', '):'none';
    results.append(node('h3','oeHeadline',histories+(histories==='1'?' possible write history':' possible write histories')),
      node('p','oeWhy','Certain writes at deliveries · '+positions(forced)),
      node('p','oeWhy','Last write could be at · '+positions(latest)));
    if(!free.length){
      results.append(node('p','oeHint','The record settles every write under these rules.'));return;
    }
    const switches=node('div','oeOptional'),current=node('p','oeWhy');
    function update(){
      const chosen=free.filter((_,i)=>switches.children[i].getAttribute('aria-pressed')==='true');
      const items=[...forced,...chosen].sort((a,b)=>a-b);
      current.textContent='Selected writes · '+positions(items)+'. The same stored record results.';
    }
    for(const i of free){
      const b=btn('',()=>{toggle();update()});
      function toggle(){
        const on=b.getAttribute('aria-pressed')!=='true';
        b.setAttribute('aria-pressed',String(on));b.textContent=(on?'Write at ':'Block at ')+i;
      }
      b.setAttribute('aria-pressed','true');toggle();switches.append(b);
    }
    update();
    results.append(node('p','oeHint','At each of these deliveries either action works. Tap to switch between them.'),switches,current);
  }
  for(const [title,d,c] of [['Four','0101','-000'],['Eight','01010101','-0000000'],['Later 1','01010','-0001']]){
    const b=btn(title,()=>{x.value=d;r.value=c;show()});
    b.dataset.record=d+'/'+c;examples.append(b);
  }
  results.setAttribute('aria-live','polite');
  root.append(examples,results);show();
}
