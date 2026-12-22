/* Home-page question card: one practice question at a time from every exam, with instant feedback.
   Data: assets/hub-cards.js (window.HUBCARDS, option 0 correct; built by scripts/hubcard.py). */
(function(){
const D=window.HUBCARDS,box=document.getElementById('qcard');
if(!D||!box||!D.q.length)return;
const L=/^\/zh\//.test(location.pathname)?'zh':/^\/es\//.test(location.pathname)?'es':'en';
const base=L==='en'?'/':'/'+L+'/';
const W={zh:{try:'试一题',next:'下一题',ok:'答对了',no:'答错了，正确答案是',score:'本次答对',of:'/',all:'去做这门考试的整套练习 →',pick:'选一个答案'},
  en:{try:'Try a question',next:'Next question',ok:'Correct',no:'Not quite. The answer is',score:'Correct so far:',of:' of ',all:'Practice this whole exam →',pick:'Pick an answer'},
  es:{try:'Pruebe una pregunta',next:'Siguiente pregunta',ok:'Correcto',no:'No. La respuesta es',score:'Aciertos:',of:' de ',all:'Practique todo este examen →',pick:'Elija una respuesta'}}[L];
const E=x=>String(x).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
/* order: shuffle, then spread so the same exam does not come twice in a row when avoidable */
let deck=[],seen=0,right=0,last='';
const refill=()=>{const s=shuffle(D.q);deck=[];while(s.length){let k=s.findIndex(q=>q.x!==last);if(k<0)k=0;const q=s.splice(k,1)[0];deck.push(q);last=q.x}};
const track=(name,detail)=>{try{window.CSLB&&window.CSLB.track&&window.CSLB.track({type:'ev',name,detail})}catch(e){}};
function show(){
  if(!deck.length)refill();
  const q=deck.shift(),ex=D.exams[q.x],m=q[L],en=q.en;
  const order=shuffle([0,1,2,3]);
  const sub=(a,b)=>L==='en'||!b||a===b?'':`<span class="ozh">${E(b)}</span>`;
  box.innerHTML=`<p class="meta"><span>${W.try}</span><span class="tag">${E(ex.n[L])}</span></p>
<p class="q" id="qc-q">${E(m.q)}</p>${L==='en'?'':`<p class="zh" lang="en">${E(en.q)}</p>`}
<ol class="opts" aria-labelledby="qc-q">${order.map((k,i)=>`<li><button type="button" class="opt" data-k="${k}"><span class="bub">${'ABCD'[i]}</span><span>${E(m.o[k])}${sub(m.o[k],en.o[k])}</span></button></li>`).join('')}</ol>
<div class="qc-res" aria-live="polite"></div>`;
  const res=box.querySelector('.qc-res');
  box.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{
    const k=+b.dataset.k,ok=k===0;seen++;if(ok)right++;
    box.querySelectorAll('.opt').forEach(x=>{x.disabled=true;if(+x.dataset.k===0)x.classList.add('right')});
    if(!ok)b.classList.add('wrong');
    const letter='ABCD'[order.indexOf(0)];
    res.innerHTML=`<div class="exp"><b>${ok?W.ok:W.no+' '+letter}</b>${E(m.e)}</div>
<div class="row qc-row"><button type="button" class="btn pri qc-next">${W.next}</button><a class="qc-all" href="${base}${ex.h}">${W.all}</a></div>
<p class="small qc-score">${W.score} ${right}${W.of}${seen}</p>`;
    res.querySelector('.qc-next').onclick=()=>{show();box.querySelector('.opt').focus()};
    track('qcard',q.id+(ok?':1':':0'));
  });
}
show();
})();
