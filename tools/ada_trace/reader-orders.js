// Display possible pairs. Selecting a cell shows one construction or
// the obstruction. This panel never changes the current archive question.
function startSheet(){
  hideDrawer();
  const shell=div('orderSheet'),settings=div('orderSettings');
  let n=3,k=2,staged=false,a=1,b=0;
  const heat=div('orderGrid'),summary=div('orderSummary'),detail=div('orderDetail');
  detail.setAttribute('aria-live','polite');
  function selectCount(title,maximum,min,value,change){
    const box=h('label','',title),s=elem('select');
    s.setAttribute('aria-label',title);
    for(let i=min;i<=maximum;i++)s.append(h('option','',i));
    s.value=String(value);
    s.onchange=()=>{change(Number(s.value));if(a>=n||b>=n){a=1;b=0}show()};
    box.append(s);return box;
  }
  const permit=elem('input');permit.type='checkbox';
  permit.onchange=()=>{staged=permit.checked;show()};
  const shared=h('label','stagePermit');
  shared.append(permit,txt('Let the rule change between steps. At each step it still applies to both starts.'));
  settings.append(selectCount('Values',8,2,n,v=>{n=v}),selectCount('Steps',24,1,k,v=>{k=v}));
  const more=div('orderActions');
  function focus(){
    const w=Orders.test(n,k,a,b,staged);
    for(const item of heat.querySelectorAll('button'))press(item,item.dataset.pair===a+','+b);
    detail.className='orderDetail '+(w.possible?'works':'fails');
    detail.replaceChildren(cap('Start A = '+a+'    /    Start B = '+b),
      h('h3','',w.possible?'One way this works':'Why this cannot work'));
    if(w.possible){
      for(const [i,seq] of w.paths.entries()){
        const path=div('orderPath');
        path.append(h('b','',i?'B':'A'),txt(seq.join(' → ')));
        detail.append(path);
      }
      const mapping=rule=>rule.map((to,i)=>i+' → '+to).join('   ·   ');
      detail.append(p((staged&&k>1?'First step · ':'At every step · ')+mapping(w.first),'mini tight'));
      if(staged&&k>1)detail.append(p('At each later step keep the value unchanged.','mini tight'));
      if(w.minimumCycle)detail.append(p('The shortest cycle allowing this exchange has '+w.minimumCycle+' values.','mini tight'));
    }else{
      let why;
      if(w.reason==='same')why='The two paths start at the same value. Applying the same rule to both at each step keeps them together. They cannot end at 0 and 1.';
      else if(w.reason==='reversed'){
        why='For 0 and 1 to trade places after '+k+' steps, the shortest possible cycle has '+w.minimumCycle+' values. There are only '+n+' here.';
        if(k===2)why+=' Cycles of one or two values return to the start after two steps. A cycle of three fails to return after four steps. Four values are enough.';
      }else why='These starts need three different values in succession when we look every '+k+' steps. Every shorter cycle returns to its starting point after '+k+' steps. By then every path feeding a shorter cycle has reached it. A cycle using all '+n+' values returns after '+(2*k)+' steps. Neither gives those three different values.';
      detail.append(p(why,'tight'));
    }
    const record=JSON.stringify({rules:ed.logic,comparison:w},null,2);
    detail.append(button('Save this comparison',()=>download('starting-values.json',record+'\n','application/json'),'link'));
  }
  function show(){
    const grid=Orders.grid(n,k,staged),number=grid.flat().filter(Boolean).length;
    const values=grid.map((_,i)=>i);
    const as=values.filter(i=>grid[i].some(Boolean)),bs=values.filter(j=>grid.some(row=>row[j]));
    summary.replaceChildren(h('h3','',number+' possible '+(number===1?'pair':'pairs')+' out of '+n*n),
      p('A can start at '+as.join(', ')+'. B can start at '+bs.join(', ')+'.','tight'));
    if(number===1)summary.append(p('Both starts are determined. This need not determine the rule.','mini tight'));
    else if(as.length===n&&bs.length===n&&number<n*(n-1))
      summary.append(p('Each value is possible on each side, yet even some unequal pairs fail.','mini tight'));
    heat.replaceChildren(h('span','axis','A / B'));
    heat.style.setProperty('--count',n);
    for(const v of values)heat.append(h('span','axis',v));
    for(const i of values){
      heat.append(h('span','axis',i));
      for(const j of values){
        const ok=grid[i][j];
        const cell=button(ok?'✓':'×',()=>{a=i;b=j;focus()},ok?'possible':'excluded');
        cell.dataset.pair=i+','+j;
        cell.setAttribute('aria-label','A '+i+', B '+j+', '+(ok?'possible':'impossible'));
        heat.append(cell);
      }
    }
    focus();
    more.replaceChildren();
    const worksheet=Orders.sheet(n,k,staged);
    if(worksheet)more.append(button('Open these rows in the worksheet',()=>{blankDraft=worksheet;blankSheet(['?a','?b'])},'link'));
    else more.append(p('The worksheet would need more than 4,096 fillings. The cycle argument still decides these pairs.','mini'));
    if(staged&&k>1){
      more.append(p('For any unequal starts the first rule can take A to 0 and B to 1. Every later rule can leave the values unchanged.','mini'));return;
    }
    const el=fold('Why the cycle length matters',more);
    el.append(p('To exchange 0 and 1 after k steps, a cycle must return in 2k steps but fail to return in k. For two steps that means a cycle of four. For three steps two values already suffice.','tight'),
      p('The reader tries one possible rule for each working pair separately. Equal inputs share a reply at every permitted step. There is no extra memory or new input. This comparison does not identify how a real device was built.','mini'));
  }
  shell.append(p('Two readings, A and B, pass through the same unknown rule. A ends at 0 and B ends at 1. Which values could they have started with?','tight'),
    settings,shared,summary,p('Choose a pair. Rows give A, columns give B. A tick means possible.','mini tight'),heat,detail,more);
  show();modal('Which starting values were possible?',shell);
}
$('starts').onclick=startSheet;
