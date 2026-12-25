// node scripts/check.cjs — validates the California bank (content/) and every built bank in assets/*-bank.js
// Run scripts/build.py first: the assets/ banks are generated.
const fs=require('fs'),vm=require('vm'),path=require('path');
const ROOT=path.join(__dirname,'..');
const load=(...f)=>{const ctx={window:{}};for(const p of f)vm.runInNewContext(fs.readFileSync(path.join(ROOT,p),'utf8'),ctx);return ctx.window};
let bad=0;const err=m=>{bad++;console.error('ERROR '+m)},warn=m=>console.warn('warn  '+m);
// share of questions whose correct option is strictly the longest; about 25% is what chance gives
const longest=(name,rows)=>{const n=rows.filter(([o,a])=>o.every((s,i)=>i===a||s.length<o[a].length)).length,p=Math.round(n/rows.length*100);if(p>40)warn(`${name}: the correct option is the longest in ${p}% of questions`);return p};

{ // California
  const W=load('content/questions.js','content/questions.es.js'),{QUESTIONS:Q,QUESTIONS_ES:ES,TOPICS:T}=W,ids=new Set();
  for(const q of Q){
    const e=m=>err(q.id+': '+m);
    if(ids.has(q.id))e('duplicate id');ids.add(q.id);
    if(!T[q.x]||!T[q.x][q.t])e('unknown exam/topic '+q.x+'/'+q.t);
    if(!q.q||!q.z||!q.e||!q.ee)e('missing text');
    if(!Array.isArray(q.s)||q.s.length!==2||!/^https:\/\//.test(q.s[1]))e('missing source s:[label,url]');
    if(!Array.isArray(q.o)||q.o.length!==4||q.o.some(o=>o.length!==2||!o[0]||!o[1]))e('options must be 4 [en,zh] pairs');
    if(!(q.a>=0&&q.a<4))e('bad answer index');
    if(new Set(q.o.map(o=>o[0])).size!==4)e('duplicate option');
    const s=ES[q.id];
    if(!s||!s[0]||!Array.isArray(s[1])||s[1].length!==4||!s[2])e('missing Spanish');
    // Chapter 3 of the California Residential Code was reorganised in the 2025 edition
    if(/Residential Code R(305\.1|308\.4|310\.2|311\.[27]|312\.1|313\.2|314\.3|315|317\.1)/.test(q.s[0])&&!/R313\.1/.test(q.s[0]))e('pre-2025 CRC section number: '+q.s[0]);
  }
  for(const id of Object.keys(ES))if(!ids.has(id))err(id+': Spanish text without a question');
  const by={};Q.forEach(q=>{const k=q.x+'/'+q.t;by[k]=(by[k]||0)+1});
  console.log('ca',Q.length+' questions',by,'answer spread',[0,1,2,3].map(i=>Q.filter(q=>q.a===i).length),'longest '+longest('ca',Q.map(q=>[q.o.map(o=>o[0]),q.a]))+'%');
}
for(const f of fs.readdirSync(path.join(ROOT,'assets')).filter(f=>/-bank\.js$/.test(f)).sort()){
  const w=load('assets/'+f),D=w.XPDATA||w.TXJE,n=f.replace('-bank.js',''),ids=new Set(),stems=new Map();
  for(const x of D.q){
    const e=m=>err(n+' '+x.id+': '+m);
    if(ids.has(x.id))e('duplicate id');ids.add(x.id);
    if(!x.r)e('missing reference');
    if(!D.areas.en[x.t])e('unknown area '+x.t);
    for(const l of['en','es','zh']){const y=x[l];
      if(!y||!y.q||!y.e||!Array.isArray(y.o)||y.o.length!==4||y.o.some(s=>!s))e(l+': missing text');
      else if(new Set(y.o.map(s=>s.trim())).size!==4)e(l+': duplicate option')}
    const k=x.en.q.trim();if(stems.has(k))warn(`${n}: ${x.id} has the same question text as ${stems.get(k)}`);stems.set(k,x.id);
  }
  for(const id of Object.keys(D.mock)){const m=D.mock[id],pool=D.q.filter(x=>id==='a'||x.p===id||(m.areas&&m.areas.includes(String(x.t))));
    if(pool.length<m.n)err(`${n}: mock ${id} needs ${m.n} questions, pool has ${pool.length}`)}
  console.log(n,D.q.length+' questions','longest '+longest(n,D.q.map(x=>[x.en.o,0]))+'%');
}
console.log(bad?bad+' error(s)':'all banks OK');
process.exit(bad?1:0);
