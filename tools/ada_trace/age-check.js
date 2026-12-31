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
  // The supplied CSVs have no multiline fields. Read them separately from
  // the Python projection that generated the 345 groups and line lists.
  function archive({starts,later}){
    function rows(text,header,number){
      const raw=text.replace(/\r\n/g,'\n').replace(/\n$/,'').split('\n');
      yes(raw[0]===header&&raw.length===number+1,'CSV heading and row count');
      const fields=header.split(',');
      return raw.slice(1).map((line,i)=>{
        const out=[];
        for(let k=0;k<line.length;){
          let value='';
          if(line[k]==='"'){
            k++;
            while(k<line.length&&line[k]!=='"')value+=line[k++];
            yes(line[k++]==='"','closing quote');
          }else while(k<line.length&&line[k]!==',')value+=line[k++];
          out.push(value);
          if(k<line.length)yes(line[k++]===',','comma after field');
        }
        yes(out.length===fields.length,'CSV width at '+(i+2));
        return Object.fromEntries(fields.map((name,j)=>[name,out[j]]));
      });
    }
    const first=rows(starts,'episode,gap,source,d,immediate,received,sent',18);
    const grid=rows(later,'first,second,kept,gap,source,d,immediate,received,sent,links,words,edit_E,edit_L,change_B_E,change_B_L',5832);
    function ages(r){
      const ts=t=>Array.from(t.matchAll(/[01]/g),m=>m.index);
      const incoming=ts(r.immediate),replies=ts(r.received);
      yes(incoming.length===2&&replies.length===2&&incoming[1]<replies[0]&&replies[1]-replies[0]===4,
        'two openings and fixed return duration');
      return incoming.map(t=>replies[0]-t);
    }
    const all=first.map((item,i)=>{
      yes(item.episode===String(i),'preparation reference');
      return ages(item);
    });
    const uniqueRows=new Set();
    for(const r of grid){
      const a=all[Number(r.first)],b=all[Number(r.second)];
      yes(!!a&&!!b,'known preparations');
      const shared=a.filter(t=>b.includes(t)).sort((x,y)=>x-y);
      yes((shared.join(' ')||'-')===r.kept,'intersection in preparation');
      const [e,l]=ages(r);
      r.e=e;r.l=l;
      r.u=r.words!==r.edit_E;r.v=r.words!==r.edit_L;
      yes(r.u===r.links.includes('E')&&r.v===r.links.includes('L'),'fixed references and edited expressions');
      uniqueRows.add(key([r.first,r.second,r.gap,r.source,r.d]));
    }
    yes(uniqueRows.size===5832,'distinct original cases');
    return {first,grid,all};
  }
  function verify(c){
    yes(c.id==='uses'&&c.whole.length===345,'case');
    const data=new Map(),lines=new Set(),source=archive(c.ageEvidence);
    const sets=unique(c.whole.map(r=>r[0])).sort();
    yes(sets.length===23,'retained sets');
    const get=(s,e,l)=>data.get(key([s,e,l]));
    for(const [s,e,l,a,b,refs] of c.whole){
      yes(typeof a==='boolean'&&typeof b==='boolean'&&es.includes(e)&&ls.includes(l)&&
        e-l>=1&&e-l<=3&&!get(s,e,l)&&refs.length,'unique comparison');
      yes(a===s.split(' ').includes(String(e))&&b===s.split(' ').includes(String(l)),'recorded membership');
      for(const t of refs){
        yes(Number.isInteger(t)&&t>=2&&t<=5833&&!lines.has(t),'archive line');
        const row=source.grid[t-2];
        yes(row.kept===s&&row.e===e&&row.l===l&&row.u===a&&row.v===b,'source comparison on line '+t);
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
        for(const r of table.flat())for(const t of r.lines){
          const row=source.grid[t-2];
          yes(group.includes(row.e)&&row.kept===s&&messages[output][row.l-1]===String(2*Number(row.u)+Number(row.v)),
              'decoder disagrees with original edits on line '+t);
          covered++;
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
      const item={first,messages,records,separate,covered};
      if(certificate.earlier)item.change=repair(item,certificate.earlier);
      proofs.push(item);
    }
    yes(!admissible.size,'missing first division');
    proofs.sort((a,b)=>a.first.length-b.first.length||a.messages.length-b.messages.length);
    const choices=unique(proofs.map(r=>r.first.length)).map(n=>{
      const a=proofs.filter(r=>r.first.length===n);
      return {size:n,least:a[0].messages.length,solutions:a};
    });
    const revisions=proofs.filter(p=>p.change);
    yes(revisions.length===1&&code(revisions[0].first)==='48/59/6/7','earlier attempt on 48 and 59');
    const checked={sets,positions,get,choices,divisions,checks,totals,source,revised:revisions[0]};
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
  // One specific, adequate coding of the information at the second
  // boundary. The old assignment is fixed by the first covering word.
  function repair(proof,earlier){
    const {first,records,messages}=proof;
    yes(earlier.length===messages.length+1&&earlier.every(m=>/^[.0123]{6}$/.test(m)),'older code');
    const all=earlier.map(()=>[]);
    for(const [k,r]of records.entries()){
      const before=earlier.findIndex(w=>r.answers.every((v,j)=>v===null||w[j]===String(v)));
      yes(before>=0,'old instruction omitted a case');
      all[before].push(k);
    }
    yes(all.every(g=>g.length),'every earlier label is actually assigned');
    // Exact conflict witnesses use the rows, not unneeded replies
    // supplied for a branch the earlier record could never reach.
    function objection(a,b){
      for(const x of a)for(const y of b){
        const z=dis(records[x].answers,records[y].answers);
        if(z>=0)return {x,y,z};
      }
      return null;
    }
    const clashes=all.map((a,i)=>all.map((b,j)=>i===j?null:objection(a,b)));
    yes(clashes.every((row,i)=>row.every((v,j)=>i===j||v)),'two old messages can be combined');
    // If only one old group may split, all other groups must be kept
    // distinct. Each freed case can join any compatible group because
    // all members of the split group already agree on common replies.
    const moves=all.map((a,i)=>a.map(x=>({x,into:all.flatMap((b,j)=>
      i!==j&&!objection([x],b)?[j]:[])})));
    const options=moves.flatMap((row,i)=>row.every(r=>r.into.length)?[i]:[]);
    yes(options.length===1,'which old group has a one-group repair');
    const drop=options[0],tags=all.map(g=>g.slice());
    tags[drop]=[];
    for(const {x,into}of moves[drop]){
      yes(into.length===1,'unique destinations');
      tags[into[0]].push(x);
    }
    const next=tags.map(g=>ls.map((_,z)=>{
      const answers=unique(g.map(x=>records[x].answers[z]).filter(v=>v!==null));
      yes(answers.length<=1,'repair changes a required response');
      return answers[0]??null;
    }));
    let count=0;
    for(const [i,g]of tags.entries())for(const x of g)for(const t of records[x].table.flat()){
      yes(next[i][t.l-1]===t.value,'repaired instruction on original row');
      count+=t.lines.length;
    }
    yes(count===proof.covered&&tags.filter(g=>g.length).length===messages.length,'complete repair');
    // Guards for the specific worked explanation, including the two
    // overlap ages and the two particular incompatible destinations.
    yes(all.length===23&&drop===3&&all[drop].length===2,'published old label');
    const [a,b]=moves[drop];
    yes(key([a.into,b.into])==='[[18],[22]]'&&
        key(records[a.x].answers)==='[0,0,0,null,2,3]'&&
        key(records[b.x].answers)==='[null,null,null,2,2,3]'&&
        clashes[drop][18].z===3&&clashes[drop][22].z===2,'published split and witnesses');
    // Prepare each destination while retaining the previous source.
    // Every service still has to work between two changes of the rules.
    const ready=next.map(row=>row.slice());
    ready[drop]=Array.from(earlier[drop],v=>v==='.'?null:Number(v));
    const live=all.map(g=>g.slice()),handover=[];
    function verifyStep(label,reader){
      let lines=0;
      const seen=new Set();
      live.forEach((g,i)=>{
        for(const x of g){
          yes(!seen.has(x),'one address for each earlier situation');
          seen.add(x);
          for(const row of records[x].table.flat()){
            yes(reader[i][row.l-1]===row.value,'intermediate reply on original case');
            lines+=row.lines.length;
          }
        }
      });
      yes(lines===count&&seen.size===records.length,'working intermediate rule');
      handover.push({label,labels:live.filter(g=>g.length).length,lines});
    }
    verifyStep('Reader prepared. Both cases still use 4.',ready);
    for(const {x,into} of moves[drop]){
      live[drop]=live[drop].filter(t=>t!==x);live[into[0]].push(x);
      verifyStep('Sender moved one case to '+(into[0]+1)+'.',ready);
    }
    yes(key(live)===key(tags),'same revised endpoint');
    verifyStep('Retire the old replies to 4.',next);
    const ordinary=standardRoute(proof,all,earlier,tags);
    const replyProof=typeof module==='undefined'?Replies:require('./replies.js');
    const uses=replyProof.archive(records,all,earlier,messages,ordinary);
    return {first,earlier,all,clashes,moves,drop,tags,next,count,ready,handover,ordinary,uses};
  }
  // The certificate of sufficiency for 22 uses another assignment.
  // A slot is a physical channel value. A destination is a group in
  // the certificate. They need not have the same numerical name.
  function standardRoute(proof,old,earlier,repair){
    const {records,messages}=proof;
    const index=old.map(g=>unique(g.map(x=>records[x].output)));
    const split=index.flatMap((g,i)=>g.length>1?[i]:[]);
    const whole=index.flatMap((g,i)=>g.length===1?[i]:[]);
    const here=old.map(g=>g.slice()),readers=earlier.slice(),address=Array(messages.length).fill(null);
    const actions=[],rounds=[];
    function check(op){
      const visited=new Set();
      let lines=0;
      here.forEach((g,i)=>g.forEach(x=>{
        yes(!visited.has(x),'standard route duplicates an early case');visited.add(x);
        for(const row of records[x].table.flat()){
          yes(readers[i][row.l-1]===String(row.value),'standard route changes an answer');
          lines+=row.lines.length;
        }
      }));
      yes(visited.size===records.length&&lines===proof.covered,'full intermediate comparison');
      actions.push({...op,lines,labels:here.filter(g=>g.length).length});
    }
    function prepare(target,i){
      yes(address[target]===null&&!address.includes(i),'assigning a live slot');
      address[target]=i;readers[i]=messages[target];
      check({kind:'reader',slot:i,target});
    }
    for(const i of whole.concat(split)){
      const fresh=index[i].filter(k=>address[k]===null),reuse=fresh.shift();
      // Keep the old reader at i until all cases not staying have left.
      for(const target of fresh){
        const j=here.findIndex((g,a)=>!g.length&&!address.includes(a));
        yes(j>=0,'spare address required on standard route');prepare(target,j);
      }
      for(const x of old[i]){
        const target=records[x].output;
        if(target===reuse)continue;
        const to=address[target];
        yes(to!==null&&i!==to&&here[i].includes(x),'unprepared receiver');
        here[i]=here[i].filter(k=>k!==x);here[to].push(x);
        check({kind:'sender',x,from:i,to});
      }
      if(reuse!==undefined)prepare(reuse,i);
      rounds.push({old:i,after:actions.length,labels:here.filter(g=>g.length).length});
    }
    yes(new Set(address).size===messages.length&&!address.includes(null)&&
      here.every((g,i)=>g.every(x=>address[records[x].output]===i)),'ordinary destination');
    const witness=[357,2752].map(t=>records.findIndex(r=>r.table.flat().some(row=>row.lines.includes(t))));
    yes(witness.every(k=>old[7].includes(k)&&repair[7].includes(k))&&
      key(witness.map(i=>records[i].output+1))==='[16,20]'&&
      key(split.map(i=>i+1))==='[4,8,9,12,15,16]','two distinct endpoints');
    return {split,address,witness,actions,rounds,target:records.map(r=>r.output)};
  }
  function summary(c){
    const a=verify(c);
    return {case:c.id,scope:'Examiner only. Complete retained-age grid. E age, kept set, L age. Opposite order by reflection.',
      key:'Grid entries are set, E age, L age, E changed, L changed, lines in later.csv. A first group is indexed from 0. A second message gives outcomes at L ages 1 to 6. E changed contributes 2 and L changed 1. A dot is unconstrained. Assign each (first group, set) the first compatible message. Each apart list gives equally many such contexts that cannot share.',
      allFirstDivisions:a.divisions,pairChecks:a.checks,lineChecks:a.totals,
      repair:{note:'All array indices here count from zero. Contexts are listed in order. Each label names a list of context indices. tags and handover give the one-group repair. ordinary gives a separate route to the assignment used in the age proof. A reader step puts target replies into a slot. A sender step moves context x. address maps final target to slot. uses gives old and final requirements, exits, blockers and alternative passages. In uses, k is a zero-based L age, x and y are context indices, slot is a fixed physical code, and first counts completed steps from 1. A reader event either prepares the named target or edits only the listed ages. Each slot and age in ever is charged on its first actual different use.',
        contexts:a.revised.records.map(r=>[r.i,r.s,r.answers]),...a.revised.change},
      costs:a.choices.map(({size,least,solutions})=>({first:size,second:least,divisions:solutions.map(r=>
        ({first:r.first,second:r.messages.length}))})),proofs:c.ageOrders,grid:c.whole,source:c.ageEvidence};
  }
  return {verify,reader,summary,reflect,reverse,dis};
})();
if(typeof module!=='undefined')module.exports=AgeCheck;
