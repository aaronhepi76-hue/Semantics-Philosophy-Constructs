/* Independent verification. No search for a smallest code and no model.
   Each answer is a digit whose binary places are E mattered, L mattered. */
'use strict';
const AgeCheck=(()=>{
  const yes=(ok,line)=>{if(!ok)throw Error('Age proof does not check · '+line)};
  const key=JSON.stringify;
  const integers=(start,n)=>Array.from({length:n},(_,i)=>start+i);
  const es=integers(4,6),ls=integers(1,6);
  const reflect=s=>s==='-'?s:s.split(' ').map(k=>10-Number(k)).reverse().join(' ');
  const reverse=b=>2*(b%2)+Math.floor(b/2);
  const unique=a=>[...new Set(a)];
  const dis=(a,b)=>a.findIndex((v,i)=>v!==null&&b[i]!==null&&v!==b[i]);
  const code=(groups)=>groups.map(g=>g.slice().sort().join('')).sort().join('/');
  function verify(c){
    yes(c.id==='uses'&&c.whole.length===345,'case');
    const data=new Map(),lines=new Set();
    const sets=unique(c.whole.map(r=>r[0])).sort();
    yes(sets.length===23,'retained sets');
    const get=(s,e,l)=>data.get(key([s,e,l]));
    for(const [s,e,l,a,b,refs] of c.whole){
      yes(typeof a==='boolean'&&typeof b==='boolean'&&es.includes(e)&&ls.includes(l)&&
        e-l>=1&&e-l<=3&&!get(s,e,l)&&refs.length,'unique comparison');
      yes(a===s.split(' ').includes(String(e))&&b===s.split(' ').includes(String(l)),'recorded membership');
      for(const t of refs){
        yes(Number.isInteger(t)&&t>=2&&t<=5833&&!lines.has(t),'archive line');
        lines.add(t);
      }
      data.set(key([s,e,l]),{s,e,l,value:2*Number(a)+Number(b),lines:refs});
    }
    yes(lines.size===5832,'number of lines');
    const positions=[];
    for(const e of es)for(const l of ls)if(l<e&&e-l<=3){
      positions.push([e,l]);
      for(const s of sets){
        const row=get(s,e,l);
        yes(row&&get(reflect(s),10-l,10-e)?.value===reverse(row.value),'crossing and reflected answers');
      }
    }
    const distinct=(ss,what)=>yes(unique(ss.map(key)).length===ss.length,what);
    distinct(sets.map(s=>positions.map(([e,l])=>get(s,e,l).value)),'retained set distinctions');
    distinct(positions.map(([e,l])=>sets.map(s=>get(s,e,l).value)),'age pair distinctions');
    // Compare all assignments up to renaming the first messages. Test
    // compatibility directly on the pair of results. No gap formula needed.
    const clash=(a,b)=>sets.some(s=>ls.some(l=>{
      const x=get(s,a,l),y=get(s,b,l);return x&&y&&x.value!==y.value;
    }));
    const conflicts=new Set();
    for(const x of es)for(const y of es)if(clash(x,y))conflicts.add(x+'-'+y);
    const admissible=new Set();
    let divisions=0;
    function all(i,g){
      if(i===es.length){
        divisions++;
        if(!g.some(p=>p.some(x=>p.some(y=>conflicts.has(x+'-'+y)))))admissible.add(code(g));
        return;
      }
      for(let j=0;j<g.length;j++){
        g[j].push(es[i]);all(i+1,g);g[j].pop();
      }
      all(i+1,[...g,[es[i]]]);
    }
    all(0,[]);
    const proofs=[];
    let totals=0,checks=0;
    for(const certificate of c.ageOrders){
      const {first,messages,apart}=certificate;
      yes(first.every(g=>g.length&&g.every(x=>es.includes(x)))&&first.flat().sort().join('')==='456789','partition');
      yes(admissible.delete(code(first)),'feasible division, once');
      yes(messages.every(x=>typeof x==='string'&&/^[.0123]{6}$/.test(x)),'answer format');
      const records=[];
      let covered=0;
      for(const [i,group] of first.entries())for(const s of sets){
        const table=ls.map(l=>group.map(e=>get(s,e,l)).filter(Boolean));
        const answers=table.map(rows=>{
          if(!rows.length)return null;
          yes(rows.every(row=>row.value===rows[0].value),'same middle input');
          return rows[0].value;
        });
        const output=messages.findIndex(word=>answers.every((v,i)=>v===null||word[i]===String(v)));
        yes(output>=0,'no second message for a block');
        for(const r of table.flat()){
          yes(messages[output][r.l-1]===String(r.value),'decoder gave a wrong answer');
          covered+=r.lines.length;
        }
        records.push({i,s,answers,output,table});
      }
      yes(covered===lines.size,'assignment covers every line');
      totals+=covered;
      const separate=apart.map(([i,s])=>records.find(row=>row.i===i&&row.s===s));
      yes(separate.length===messages.length&&separate.every(Boolean),'equal lower and upper counts');
      for(const [i,a]of separate.entries())for(const b of separate.slice(0,i)){
        yes(dis(a.answers,b.answers)>=0,'a pair in the lower witness can actually share');
        checks++;
      }
      proofs.push({first,messages,records,separate,covered});
    }
    yes(!admissible.size,'missing first division');
    proofs.sort((a,b)=>a.first.length-b.first.length||a.messages.length-b.messages.length);
    const choices=unique(proofs.map(r=>r.first.length)).map(n=>{
      const a=proofs.filter(r=>r.first.length===n);
      return {size:n,least:a[0].messages.length,solutions:a};
    });
    const checked={sets,positions,get,choices,divisions,checks,totals};
    // Check all access orders separately. The functions below receive
    // only the value or message available at the relevant handover.
    for(const order of ['eSl','lSe','Sel','Sle','elS','leS']){
      const rows=order[0]==='S'?[choices.at(-1).solutions[0]]:
        order[2]==='S'?[choices[0].solutions[0]]:proofs;
      for(const row of rows){
        const r=reader(checked,order,row);
        for(const record of data.values()){
          const x={S:record.s,l:record.l,e:record.e};
          const a=r.first(x[order[0]]),b=r.next(a,x[order[1]]);
          yes(r.last(b,x[order[2]])===record.value,'handover for '+order);
        }
      }
    }
    return checked;
  }
  function reader(proof,order,choice){
    const mirror=order.indexOf('l')<order.indexOf('e');
    const mapSet=s=>mirror?reflect(s):s;
    const age=v=>mirror?10-v:v;
    const group=e=>choice.first.findIndex(g=>g.includes(e));
    const history=choice.first.map((g,i)=>new Map(choice.records.filter(t=>t.i===i).map(t=>[t.s,t.output])));
    return {
      first:x=>order[0]==='S'?proof.sets.indexOf(mapSet(x)):group(age(x)),
      next:(a,y)=>{
        if(order[0]==='S')return history[group(age(y))].get(proof.sets[a]);
        if(order[1]==='S')return history[a].get(mapSet(y));
        const ok=proof.positions.flatMap(([e,l],j)=>group(e)===a&&l===age(y)?[j]:[]);
        yes(ok.length===1,'possible age pairs at the middle step');
        return ok[0];
      },
      last:(b,z)=>{
        let word;
        if(order[2]==='S'){
          const [e,l]=proof.positions[b],set=mapSet(z).split(' ');
          word=2*Number(set.includes(String(e)))+Number(set.includes(String(l)));
        }else word=Number(choice.messages[b][age(z)-1]);
        yes(Number.isInteger(word)&&word>=0&&word<=3,'unassigned answer');
        return mirror?reverse(word):word;
      }
    };
  }
  function summary(c){
    const a=verify(c);
    return {case:c.id,scope:'Examiner only. Complete retained-age grid. E age, kept set, L age. Opposite order by reflection.',
      key:'Grid entries are set, E age, L age, E changed, L changed, lines in later.csv. A first group is indexed from 0. A second message gives outcomes at L ages 1 to 6. E changed contributes 2 and L changed 1. A dot is unconstrained. Assign each (first group, set) the first compatible message. Each apart list gives equally many such contexts that cannot share.',
      allFirstDivisions:a.divisions,pairChecks:a.checks,lineChecks:a.totals,
      costs:a.choices.map(({size,least,solutions})=>({first:size,second:least,divisions:solutions.map(r=>
        ({first:r.first,second:r.messages.length}))})),proofs:c.ageOrders,grid:c.whole};
  }
  return {verify,reader,summary,reflect,reverse,dis};
})();
if(typeof module!=='undefined')module.exports=AgeCheck;
