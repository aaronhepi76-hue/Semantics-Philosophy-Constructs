// Three exact results. Both are about grants made by the examiner.
function bounds(){
  const box=div(),controls=div('numberbox'),live=div(),witness=div(),settings={};
  function input(parent,key,name,min,max,value,fn){
    const label=h('label','',name),spin=elem('input');
    settings[key]=spin;
    Object.assign(spin,{min,max,step:1,type:'number',value});
    spin.oninput=fn;label.append(spin);parent.append(label);
  }
  function read(key){return settings[key].valueAsNumber}
  box.append(p('The actual value has not arrived yet. All sites will report it, except for a known set that can report anything. The earlier sender knows the exception set. What is the least information it must pass on?'),
    p('Anyone may inspect the chosen readings one at a time. The later reader gets no other clue about the exceptions. The answer must hold for every permitted set and value.','mini'));
  const choices=div('chips');
  let exempt=new Set();
  function preset(n,t,b){
    settings.n.value=n;settings.t.value=t;settings.b.value=b;update();
  }
  choices.append(button('One exception',()=>preset(3,1,1)),
      button('Two triples',()=>preset(7,3,3)),button('Read everything',()=>preset(5,3,5)),
      button('1,000 senses',()=>preset(1000,1,1)));
  function blockText({count,width}){
    return count+' '+(count===1?'group':'groups')+' of '+width+' '+(width===1?'site':'sites');
  }
  function sketch(a){
    witness.replaceChildren();
    if(a.n>36)return;
    const picture=div('blockdiagram');
    const lines=Array.from({length:a.m},()=>[]);
    let pos=1,idx=0;
    for(const part of a.blocks)for(let j=0;j<part.count;j++){
      for(let s=0;s<part.width;s++)lines[idx].push(pos++);
      idx++;
    }
    const pick=lines.findIndex(ls=>ls.filter(x=>!exempt.has(x)).length*2>ls.length);
    function dot(number){
      const b=press(button(String(number),()=>{
        if(exempt.has(number))exempt.delete(number);else if(exempt.size<a.t)exempt.add(number);
        sketch(a);
      }),exempt.has(number));
      b.ariaLabel='Site '+number+(exempt.has(number)?' · exception':' · must report the common value');
      b.disabled=!exempt.has(number)&&exempt.size===a.t;
      return b;
    }
    for(const [index,ls]of lines.entries()){
      const d=div('block '+(index===pick&&exempt.size===a.t?'chosen':''));
      d.append(cap('Group '+(index+1)));
      const dots=div('dots');for(const v of ls)dots.append(dot(v));d.append(dots);picture.append(d);
    }
    if(a.used<a.n){
      const extra=div('block');extra.append(cap('Unused'));
      const dots=div('dots');for(let j=a.used+1;j<=a.n;j++)dots.append(dot(j));extra.append(dots);
      picture.append(extra);
    }
    witness.append(cap('Where would the early message direct us?'),
      p('Orange marks a site free to disagree. Unmark one to move the exception. Green identifies the first group certain to have a dependable majority.','mini'),picture);
    if(exempt.size===a.t){
      const members=lines[pick],known=members.filter(i=>!exempt.has(i)).length;
      witness.append(p('Use group '+(pick+1)+'. At least '+known+' of its '+members.length+' must report the common value. The sender can give this instruction before knowing that value.'));
    }else witness.append(p('Select '+(a.t-exempt.size)+' more to complete the example.'));
  }
  function update(){
    live.replaceChildren();witness.replaceChildren();
    let v;
    try{v=Bounds.earlier(read('n'),read('t'),read('b'))}catch(e){live.append(p(e.message,'mini'));return}
    const bitText=v.bits?(v.bits+' '+(v.bits===1?'bit':'bits')):'No variable message needed';
    live.append(info(v.m+' possible '+(v.m===1?'message':'messages')+' · '+bitText,
        'Use '+v.blocks.map(blockText).join(' and ')+'. The sender indicates a group in which more than half the sites must agree. The recipient reads just that group.'),
      p('The limit on later inspections requires at least '+v.reading+' '+(v.reading===1?'message.':'messages.')+
        (v.coverage>1?' Even with every reading, disjoint dependable sets impose a lower bound of '+v.coverage+'.':' There is no stronger constraint from disjoint dependable sets.'),'mini tight'));
    exempt=new Set(Array.from({length:Math.min(36,v.t)},(_,i)=>i+1));
    sketch(v);
  }
  input(controls,'n','Sites',1,1000000,7,update);
  input(controls,'t','Exceptions',0,999999,3,update);
  input(controls,'b','Later readings',1,1000000,3,update);
  live.ariaLive='polite';box.append(choices,controls,live,witness);
  const why=fold('Check the arithmetic and assumptions',box);
  why.append(p('Round half the number of permitted readings upwards. Divide the number of exceptions plus one by that result and round upwards. Compare that bound with twice the number of exceptions plus two, less the number of sites. Keep the larger bound.'),
    p('The proof gives a matching construction even if the reader is allowed to choose each further inspection after earlier replies. The earlier process has already been given the exception set.'),
    h('pre','','papers/which-reading-can-wait.md'));
  const other=fold('A different problem · one opportunity to read the field',box),out=div();
  other.append(p('A known finite family of pasts can be prepared in one isolated field. All its sites can be driven independently. How many first reports might be needed to identify a past up to possible effects, continuing on one copy?'));
  function coded(){
    out.replaceChildren();
    try{
      const r=Bounds.first(read('sites'));
      out.append(p('Separate site readings · '+r.raw+' sites at first contact.'),
       p('A joint code · '+r.messages+' distinct first messages. That needs '+r.bits+' bits of fixed width.'),
       p('The bound permits the code to be read again and later contacts chosen in light of the first report. After clearing all activity one site can suffice for the remaining distinctions.','mini'));
    }catch(e){out.append(p(e.message))}
  }
  const settings2=div('numberbox');other.append(settings2);
  input(settings2,'sites','Sites in field',3,128,4,coded);
  other.append(out,h('pre','','papers/one-chance-to-tell.md'));
  const repeat=fold('A position reported twice',box);
  repeat.append(p('A position arrives, then an arbitrary row of bits, then the same position again. The last reader must report the bit that was there. Each step has only the previous message and its own input.'),
    p('The first message can group positions. When the bits arrive we must keep the bits at every position still possible in that group. The largest group decides how many possibilities the second message must have.','mini'));
  const sizes=div('numberbox'),price=div();repeat.append(sizes,price);
  function cost(){
    price.replaceChildren();
    try{
      const result=Stages.returning(read('places'),read('early'));
      price.append(p('Smallest possible largest group · '+result.largest),
        p('The second message needs '+result.second+' possible values. This takes '+result.largest+(result.largest===1?' bit.':' bits.')),
        p('With the position known exactly when the bits arrive, two values suffice. Without any earlier clue, the whole row must survive. The repeated position is a condition imposed by the examiner.','mini'));
    }catch(e){price.append(p(e.message))}
  }
  input(sizes,'places','Positions',1,1000000,9,cost);
  input(sizes,'early','First messages',1,1000000,3,cost);
  cost();
  box.append(p('These are deductions under specified permissions. The reader does not run Ada.','mini tight'));
  modal('What must be kept before the reading exists?',box);
  update();coded();
}
