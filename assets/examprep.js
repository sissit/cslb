/* Exam practice + timed mock exams (Texas electrician exams). Data: window.XPDATA (or legacy window.TXJE) from the exam bank file; D.key = localStorage prefix */
(function(){
"use strict";
var D=window.XPDATA||window.TXJE, PFX=(D&&D.key)||"aft-je-", root=document.getElementById("xp");
if(!D||!root) return;
var S={get:function(k,d){try{var v=localStorage.getItem(PFX+k);return v===null?d:JSON.parse(v)}catch(e){return d}},
       set:function(k,v){try{localStorage.setItem(PFX+k,JSON.stringify(v))}catch(e){}}};
var T={
 en:{home:"Choose how to study",pcard:"Practice by topic",pdesc:"See the answer and explanation after every question.",mk:"Mock exam: NEC knowledge",mc:"Mock exam: Calculations",wdesc:"Questions you missed, saved on this device.",exit:"Exit",exitq:"Leave this mock exam? Your answers will not be saved.",leave:"Leave",back:"Back to all options",n:function(n){return n+" questions"},practice:"Practice",mock:"Mock exam",wrong:"My wrong answers",part:"Part",k:"NEC knowledge",c:"Calculations",area:"Topic",all:"All topics",start:"Start",
     qn:function(i,n){return "Question "+i+" of "+n},right:"Correct.",wrongA:function(l){return "Not quite. The answer is "+l+"."},ref:"NEC 2026:",check:"Check this section in your own 2026 code book.",
     next:"Next",prev:"Back",finish:"See results",flag:"Flag",unflag:"Unflag",submit:"Submit exam",timeup:"Time is up",
     confirm:function(n){return n?n+" questions are unanswered. Submit anyway?":"Submit your exam?"},yes:"Submit",no:"Keep working",
     score:function(r,n){return r+" of "+n+" correct"},pass:"Pass (70% or better)",fail:"Not yet: you need 70%",byarea:"By topic",review:"Review your misses",yours:"Your answer:",none:"none",ans:"Answer:",
     again:"Try again",empty:"No wrong answers saved yet. Answer some questions first.",clear:"Clear list",
     mockinfo:function(n,m){return n+" questions · "+m+" minutes · 70% to pass (like the real PSI portion)"},
     pick:"Pick a part:",sub:"Show Spanish",answered:function(n){return n+" answered"},
     mocknote:"Questions are drawn in the same topic mix as the PSI outline. No answers are shown until you submit."},
 es:{home:"Escoja cómo estudiar",pcard:"Practicar por tema",pdesc:"Vea la respuesta y la explicación después de cada pregunta.",mk:"Examen de prueba: conocimiento del NEC",mc:"Examen de prueba: cálculos",wdesc:"Las preguntas que falló, guardadas en este aparato.",exit:"Salir",exitq:"¿Salir de este examen de prueba? Sus respuestas no se guardarán.",leave:"Salir",back:"Volver a las opciones",n:function(n){return n+" preguntas"},practice:"Práctica",mock:"Examen de prueba",wrong:"Mis errores",part:"Parte",k:"Conocimiento del NEC",c:"Cálculos",area:"Tema",all:"Todos los temas",start:"Empezar",
     qn:function(i,n){return "Pregunta "+i+" de "+n},right:"¡Correcto!",wrongA:function(l){return "No. La respuesta es "+l+"."},ref:"NEC 2026:",check:"Verifique esta sección en su propio libro del código 2026.",
     next:"Siguiente",prev:"Atrás",finish:"Ver resultados",flag:"Marcar",unflag:"Desmarcar",submit:"Entregar examen",timeup:"Se acabó el tiempo",
     confirm:function(n){return n?"Hay "+n+" preguntas sin contestar. ¿Entregar de todos modos?":"¿Entregar el examen?"},yes:"Entregar",no:"Seguir",
     score:function(r,n){return r+" de "+n+" correctas"},pass:"Aprobado (70% o más)",fail:"Todavía no: necesita 70%",byarea:"Por tema",review:"Repase sus errores",yours:"Su respuesta:",none:"ninguna",ans:"Respuesta:",
     again:"Intentar de nuevo",empty:"Todavía no tiene errores guardados. Conteste algunas preguntas primero.",clear:"Borrar lista",
     mockinfo:function(n,m){return n+" preguntas · "+m+" minutos · 70% para aprobar (como la parte real de PSI)"},
     pick:"Escoja una parte:",sub:"Mostrar inglés",answered:function(n){return n+" contestadas"},
     mocknote:"Las preguntas siguen la misma mezcla de temas del programa de PSI. No se muestran respuestas hasta que entregue."},
 zh:{home:"选择练习方式",pcard:"按考点练习",pdesc:"每答一题马上显示答案和解析。",mk:"模拟考试：NEC 法规",mc:"模拟考试：计算",wdesc:"做错的题，保存在这台设备上。",exit:"退出",exitq:"确定退出这次模拟考试？作答不会保存。",leave:"退出",back:"返回练习首页",n:function(n){return n+" 题"},practice:"练习",mock:"模拟考试",wrong:"我的错题",part:"部分",k:"NEC 法规知识",c:"计算",area:"考点",all:"全部考点",start:"开始",
     qn:function(i,n){return "第 "+i+" 题，共 "+n+" 题"},right:"答对了。",wrongA:function(l){return "答错了，正确答案是 "+l+"。"},ref:"NEC 2026：",check:"请用你自己的 2026 版 NEC 原书核对这一条。",
     next:"下一题",prev:"上一题",finish:"看成绩",flag:"标记",unflag:"取消标记",submit:"交卷",timeup:"时间到",
     confirm:function(n){return n?"还有 "+n+" 题没答，确定交卷？":"确定交卷？"},yes:"交卷",no:"继续答题",
     score:function(r,n){return "答对 "+r+" / "+n+" 题"},pass:"通过（70 分及以上）",fail:"还差一点：要 70 分",byarea:"各考点得分",review:"错题回顾",yours:"你的答案：",none:"未答",ans:"答案：",
     again:"再考一次",empty:"还没有错题。先做几道题吧。",clear:"清空错题",
     mockinfo:function(n,m){return n+" 题 · "+m+" 分钟 · 70 分及格（和 PSI 真考一样）"},
     pick:"选择部分：",sub:"显示中文",answered:function(n){return "已答 "+n+" 题"},
     mocknote:"按 PSI 考试大纲的考点比例抽题。交卷前不显示答案。"}
};
if(D.labels)Object.keys(D.labels).forEach(function(l){if(!T[l])return;Object.keys(D.labels[l]).forEach(function(k){var v=D.labels[l][k];T[l][k]=k==="mockinfo"?function(n,m){return v.replace("{n}",n).replace("{m}",m)}:v})});
function mockIds(){return D.mocks||(D.mock.a?["a"]:["k","c"])}
function mockTitle(id){var t=T[lang()],m=D.mock[id];return m.title?m.title[lang()]:(id==="a"?t.mock:t[id==="k"?"mk":"mc"])}
function parts(){return["k","c"].filter(function(p){return D.q.some(function(x){return x.p===p})})}
var LET="ABCD";
function lang(){var l=(document.documentElement.lang||"en").slice(0,2);return T[l]?l:"en"}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function shuffle(a){a=a.slice();for(var k=a.length-1;k>0;k--){var j=Math.floor(Math.random()*(k+1)),t=a[k];a[k]=a[j];a[j]=t}return a}
/* each question: show main language; second line = English (es) or 中文 (zh) when the toggle is on */
function txt(x,f){var l=lang();if(l==="zh")return{m:x.en[f],s:x.zh[f]};if(l==="es")return{m:x.es[f],s:x.en[f]};return{m:x.en[f],s:""}}
function opt(x,k){var l=lang();if(l==="zh")return{m:x.en.o[k],s:x.zh.o[k]};if(l==="es")return{m:x.es.o[k],s:x.en.o[k]};return{m:x.en.o[k],s:""}}
function sub(s){return s?'<span class="xp-sub">'+esc(s)+"</span>":""}
function prep(list){return list.map(function(x){var idx=shuffle([0,1,2,3]);return{x:x,ord:idx,a:idx.indexOf(0)}})}
function wrongs(){return S.get("wrong",[])}
function markWrong(id,bad){var w=wrongs().filter(function(i){return i!==id});if(bad)w.push(id);S.set("wrong",w)}
function areaName(t){return D.areas[lang()][t]}
var state={mode:S.get("mode","practice"),part:S.get("part","k"),area:"all"};
var timer=null;

var started=false;
function focus(on){var was=document.body.classList.contains("xp-focus");document.body.classList.toggle("xp-focus",!!on);if(on)window.scrollTo({top:0});else if(was)window.scrollTo({top:Math.max(root.offsetTop-80,0)})}
function shell(){
  var t=T[lang()],l=lang();
  clearInterval(timer);focus(false);
  var tog=l==="en"?"":'<label class="xp-tog"><input type="checkbox" id="xp-sub" '+(S.get("sub",l==="zh")?"checked":"")+"> "+t.sub+"</label>";
  var nk=D.q.filter(function(x){return x.p==="k"}).length,nc=D.q.filter(function(x){return x.p==="c"}).length,nw=wrongs().length;
  function card(id,h,d,meta,pri){return '<button type="button" class="xp-card-btn'+(pri?" pri":"")+'" data-go="'+id+'"><b>'+h+"</b><span>"+d+'</span><i>'+meta+"</i></button>"}
  root.innerHTML='<div class="xp-head"><h2 class="xp-h">'+t.home+"</h2>"+tog+'</div><div class="xp-grid">'+
    card("p",t.pcard,t.pdesc,parts().map(function(p){return t[p]+" "+(p==="k"?nk:nc)}).join(" · "),true)+
    mockIds().map(function(id){return card("m"+id,mockTitle(id),t.mockinfo(D.mock[id].n,D.mock[id].min),t.start+" →")}).join("")+
    card("w",t.wrong+" ("+nw+")",t.wdesc,nw?t.start+" →":"—")+'</div><p class="xp-note">'+t.mocknote+'</p><div id="xp-body"></div>';
  root.classList.toggle("no-sub",!S.get("sub",l==="zh"));
  var cb=document.getElementById("xp-sub");if(cb)cb.onchange=function(){S.set("sub",cb.checked);root.classList.toggle("no-sub",!cb.checked)};
  root.querySelectorAll("[data-go]").forEach(function(b){b.onclick=function(){var g=b.dataset.go;
    if(g==="p")setupPractice();
    else if(g.charAt(0)==="m"&&D.mock[g.slice(1)]){state.part=g.slice(1);runMock(drawMock(state.part),D.mock[state.part].min)}
    else if(wrongs().length)runner(t.wrong,null,function(){runPractice(D.q.filter(function(x){return wrongs().indexOf(x.id)>=0}),true)})}});
}
/* full-screen runner: page text hidden, sticky bar with exit (+ clock for mocks) */
function runner(title,clock,start,confirmExit){
  var t=T[lang()],l=lang();
  var tog=l==="en"?"":'<label class="xp-tog"><input type="checkbox" id="xp-sub" '+(S.get("sub",l==="zh")?"checked":"")+"> "+t.sub+"</label>";
  root.innerHTML='<div class="xp-run"><div class="xp-topbar"><button type="button" class="xp-x" id="xp-x">✕ '+t.exit+'</button><b class="xp-title">'+esc(title)+"</b>"+(clock?'<span class="xp-clock" id="xp-clock"></span>':"<span></span>")+'</div>'+tog+'<div id="xp-exitq"></div><div id="xp-body"></div></div>';
  var cb=document.getElementById("xp-sub");if(cb)cb.onchange=function(){S.set("sub",cb.checked);root.classList.toggle("no-sub",!cb.checked)};
  document.getElementById("xp-x").onclick=function(){
    if(!confirmExit||!confirmExit()){shell();return}
    document.getElementById("xp-exitq").innerHTML='<div class="xp-exp"><b>'+t.exitq+'</b><p class="xp-nav"><button type="button" class="xp-btn pri" id="xp-lv">'+t.leave+'</button><button type="button" class="xp-btn" id="xp-st">'+t.no+"</button></p></div>";
    document.getElementById("xp-lv").onclick=shell;document.getElementById("xp-st").onclick=function(){document.getElementById("xp-exitq").innerHTML=""}};
  focus(true);start();
}
function partChips(){
  var t=T[lang()];
  if(parts().length<2)return "";
  return '<div class="xp-chips">'+parts().map(function(p){var n=D.q.filter(function(x){return x.p===p}).length;return '<button type="button" class="xp-chip" aria-pressed="'+(state.part===p)+'" data-p="'+p+'">'+t[p]+" <small>"+n+"</small></button>"}).join("")+"</div>";
}
function bindParts(redraw){root.querySelectorAll("[data-p]").forEach(function(b){b.onclick=function(){state.part=b.dataset.p;state.area="all";S.set("part",state.part);redraw()}})}
function setupPractice(){
  var t=T[lang()];
  if(parts().indexOf(state.part)<0)state.part=parts()[0];
  runner(t.pcard,null,function(){
    var body=document.getElementById("xp-body");
    function draw(){
      var areas=Object.keys(D.areas.en).filter(function(a){return D.q.some(function(x){return x.p===state.part&&String(x.t)===a})});
      body.innerHTML='<div class="xp-card"><p class="xp-lbl">'+t.pick+"</p>"+partChips()+'<p class="xp-lbl">'+t.area+'</p><select id="xp-area" class="xp-sel"><option value="all">'+t.all+"</option>"+
        areas.map(function(a){var n=D.q.filter(function(x){return x.p===state.part&&String(x.t)===a}).length;return '<option value="'+a+'"'+(state.area===a?" selected":"")+">"+esc(areaName(a))+" ("+n+")</option>"}).join("")+
        '</select><p><button type="button" class="xp-btn pri" id="xp-go">'+t.start+"</button></p></div>";
      bindParts(draw);
      document.getElementById("xp-area").onchange=function(e){state.area=e.target.value};
      document.getElementById("xp-go").onclick=function(){runPractice(shuffle(D.q.filter(function(x){return x.p===state.part&&(state.area==="all"||String(x.t)===state.area)})),false)};
    }
    draw();
  });
}
function optsHTML(it,picked,reveal){
  return '<ol class="xp-opts">'+it.ord.map(function(src,k){var o=opt(it.x,src),c="xp-opt";
    if(reveal){if(k===it.a)c+=" right";else if(k===picked)c+=" bad"}else if(k===picked)c+=" pick";
    return '<li><button type="button" class="'+c+'" data-k="'+k+'"'+(reveal?" disabled":"")+'><span class="xp-bub">'+LET[k]+"</span><span>"+esc(o.m)+sub(o.s)+"</span></button></li>"}).join("")+"</ol>";
}
function explain(it){
  var t=T[lang()],e=txt(it.x,"e");
  return '<div class="xp-exp">'+esc(e.m)+sub(e.s)+'<p class="xp-ref">'+t.ref+" "+esc(it.x.r)+(it.x.v==="o"?' · <span class="xp-chk">'+t.check+"</span>":"")+"</p></div>";
}
function qHead(it,i,n,extra){
  var t=T[lang()],q=txt(it.x,"q");
  return '<div class="xp-meta"><span>'+t.qn(i,n)+(extra||"")+'</span><span class="xp-tag">'+t[it.x.p]+" · "+esc(areaName(it.x.t))+"</span></div>"+
    '<p class="xp-q">'+esc(q.m)+sub(q.s)+"</p>";
}
function runPractice(list,isWrong){
  var t=T[lang()],body=document.getElementById("xp-body");
  if(!list.length){body.innerHTML='<p class="xp-empty">'+t.empty+"</p>";return}
  var items=prep(list),i=0,ans=items.map(function(){return null});
  function show(){
    var it=items[i],p=ans[i],done=p!==null;
    body.innerHTML='<div class="xp-card">'+qHead(it,i+1,items.length)+optsHTML(it,p,done)+
      (done?'<p class="xp-verdict '+(p===it.a?"ok":"no")+'">'+(p===it.a?t.right:t.wrongA(LET[it.a]))+"</p>"+explain(it):"")+
      '<div class="xp-nav"><button type="button" class="xp-btn" id="xp-prev"'+(i?"":" disabled")+">"+t.prev+'</button><button type="button" class="xp-btn pri" id="xp-next"'+(done?"":" disabled")+">"+(i===items.length-1?t.finish:t.next)+"</button></div>"+
      (isWrong?'<p><button type="button" class="xp-link" id="xp-clear">'+t.clear+"</button></p>":"")+"</div>";
    body.querySelectorAll(".xp-opt").forEach(function(b){b.onclick=function(){ans[i]=+b.dataset.k;markWrong(it.x.id,ans[i]!==it.a);show();var n=document.getElementById("xp-next");if(n)n.focus()}});
    document.getElementById("xp-prev").onclick=function(){i--;show()};
    document.getElementById("xp-next").onclick=function(){if(i<items.length-1){i++;show()}else results(items,ans,function(){runPractice(shuffle(list),isWrong)})};
    var cl=document.getElementById("xp-clear");if(cl)cl.onclick=function(){S.set("wrong",[]);shell()};
  }
  show();
}
function drawMock(p){
  var M=D.mock[p],out=[],used={},pool=D.q.filter(function(x){return p==="a"||x.p===p||(M.areas&&M.areas.indexOf(String(x.t))>=0)});
  Object.keys(D.outline[p]).forEach(function(a){shuffle(pool.filter(function(x){return String(x.t)===a})).slice(0,D.outline[p][a]).forEach(function(x){out.push(x);used[x.id]=1})});
  var rest=shuffle(pool.filter(function(x){return!used[x.id]}));
  while(out.length<D.mock[p].n&&rest.length)out.push(rest.shift());
  return shuffle(out);
}
function setupMock(){
  var t=T[lang()],body=document.getElementById("xp-body"),m=D.mock[state.part];
  body.innerHTML='<p class="xp-lbl">'+t.pick+"</p>"+partChips()+'<p class="xp-info">'+t.mockinfo(m.n,m.min)+'</p><p class="xp-note">'+t.mocknote+'</p><p><button type="button" class="xp-btn pri" id="xp-go">'+t.start+"</button></p>";
  bindParts(setupMock);
  document.getElementById("xp-go").onclick=function(){runMock(drawMock(state.part),m.min)};
}
function runMock(list,minutes){
  var t0=T[lang()],answered0=false;
  runner(mockTitle(state.part),true,function(){runMock2(list,minutes)},function(){return true});
}
function runMock2(list,minutes){
  var t=T[lang()],body=document.getElementById("xp-body"),items=prep(list),i=0,left=minutes*60,ans=items.map(function(){return null}),flag={};
  function fmt(s){return Math.floor(s/3600)+":"+String(Math.floor(s%3600/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0")}
  function submit(){clearInterval(timer);items.forEach(function(it,k){markWrong(it.x.id,ans[k]!==it.a)});results(items,ans,function(){runMock(drawMock(state.part),minutes)})}
  function tick(){left--;var el=document.getElementById("xp-clock");if(el){el.textContent=fmt(Math.max(left,0));el.classList.toggle("low",left<300)}if(left<=0){alertless();submit()}}
  function alertless(){var el=document.getElementById("xp-clock");if(el)el.textContent=t.timeup}
  function show(){
    var it=items[i],nA=ans.filter(function(v){return v!==null}).length;
    body.innerHTML='<div class="xp-card">'+
      qHead(it,i+1,items.length," · "+t.answered(nA))+optsHTML(it,ans[i],false)+
      '<div class="xp-nav"><span><button type="button" class="xp-btn" id="xp-prev"'+(i?"":" disabled")+">"+t.prev+'</button> <button type="button" class="xp-btn" id="xp-flag">'+(flag[i]?t.unflag:t.flag)+"</button></span><span>"+
      (i<items.length-1?'<button type="button" class="xp-btn pri" id="xp-next">'+t.next+"</button> ":"")+'<button type="button" class="xp-btn'+(i===items.length-1?" pri":"")+'" id="xp-sub">'+t.submit+"</button></span></div>"+
      '<div class="xp-pal">'+items.map(function(_,k){return '<button type="button" data-k="'+k+'" class="'+(ans[k]!==null?"done ":"")+(k===i?"cur ":"")+(flag[k]?"flag":"")+'">'+(k+1)+"</button>"}).join("")+'</div><div id="xp-conf"></div></div>';
    body.querySelectorAll(".xp-opt").forEach(function(b){b.onclick=function(){ans[i]=+b.dataset.k;show()}});
    body.querySelectorAll(".xp-pal button").forEach(function(b){b.onclick=function(){i=+b.dataset.k;show()}});
    document.getElementById("xp-prev").onclick=function(){i--;show()};
    var nx=document.getElementById("xp-next");if(nx)nx.onclick=function(){i++;show()};
    document.getElementById("xp-flag").onclick=function(){flag[i]=!flag[i];show()};
    document.getElementById("xp-sub").onclick=function(){var un=ans.filter(function(v){return v===null}).length;
      document.getElementById("xp-conf").innerHTML='<div class="xp-exp"><b>'+t.confirm(un)+'</b><p class="xp-nav"><button type="button" class="xp-btn pri" id="xp-yes">'+t.yes+'</button><button type="button" class="xp-btn" id="xp-no">'+t.no+"</button></p></div>";
      document.getElementById("xp-yes").onclick=submit;document.getElementById("xp-no").onclick=show};
  }
  clearInterval(timer);timer=setInterval(tick,1000);show();var ck=document.getElementById("xp-clock");if(ck)ck.textContent=fmt(left);
}
function results(items,ans,again){
  var t=T[lang()],body=document.getElementById("xp-body");
  var right=items.filter(function(it,k){return ans[k]===it.a}).length,n=items.length,pct=Math.round(right/n*100),g={};
  items.forEach(function(it,k){var a=it.x.t;(g[a]=g[a]||{r:0,n:0}).n++;if(ans[k]===it.a)g[a].r++});
  var miss=items.map(function(it,k){return{it:it,k:k}}).filter(function(o){return ans[o.k]!==o.it.a});
  var ok=D.passfrac?right/n>=D.passfrac-1e-9:pct>=(D.pass||70);
  body.innerHTML='<div class="xp-card"><p class="xp-score">'+pct+'%</p><p class="xp-verdict '+(ok?"ok":"no")+'">'+t.score(right,n)+" · "+(ok?t.pass:t.fail)+"</p>"+
    "<h3>"+t.byarea+"</h3>"+Object.keys(g).sort(function(a,b){return a-b}).map(function(a){var p=Math.round(g[a].r/g[a].n*100);return '<div class="xp-bar"><div class="xp-bl"><span>'+esc(areaName(a))+"</span><span>"+g[a].r+"/"+g[a].n+'</span></div><div class="xp-m"><i style="width:'+p+'%"></i><b></b></div></div>'}).join("")+
    (miss.length?"<h3>"+t.review+"</h3>"+miss.map(function(o){var q=txt(o.it.x,"q"),ao=opt(o.it.x,0),e=txt(o.it.x,"e");return '<div class="xp-rv"><p><b>'+esc(q.m)+"</b>"+sub(q.s)+"</p><p>"+t.yours+" "+(ans[o.k]===null?t.none:LET[ans[o.k]])+" · "+t.ans+" "+LET[o.it.a]+". "+esc(ao.m)+sub(ao.s)+'</p><p class="xp-small">'+esc(e.m)+" ("+esc(o.it.x.r)+")</p></div>"}).join(""):"")+
    '<p class="xp-nav"><button type="button" class="xp-btn pri" id="xp-again">'+t.again+'</button><button type="button" class="xp-btn" id="xp-home">'+t.back+"</button></p></div>";
  document.getElementById("xp-again").onclick=again;document.getElementById("xp-home").onclick=shell;
  var ck=document.getElementById("xp-clock");if(ck)ck.textContent="";window.scrollTo({top:0});
}
/* re-render when the page language changes (language buttons set <html lang>) */
new MutationObserver(function(){shell()}).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]});
shell();
})();
