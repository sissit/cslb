#!/usr/bin/env python3
"""Shared page shell for the Texas and EPA 608 practice tests on constructionexam.org.

Moved here from the America First Trades site (tools/guides.py) on 2026-12-22. The exam builders
(examprep*.py) import this module as `guides`; it gives them SITE, LANGS, HTML_LANG, T and page().
page() returns one trilingual page; langsplit.emit() turns it into three single-language pages."""
import html as H, json

SITE = "https://constructionexam.org"
AFT = "https://americafirsttrades.com"
LANGS = ["en", "es", "zh"]
HTML_LANG = {"en": "en", "es": "es", "zh": "zh-CN"}
T = {
 "en": {"home": "← Home", "join": "Sign up", "guides": "Worker guides", "checked": "Last checked against official sources:",
        "cta_t": "Have your license or cards?", "cta_b": "Sign up free. We call you when a job fits your trade and license. We never charge workers.",
        "cta": "Sign up free", "sources": "Sources", "more": "More guides",
        "disc": "This guide is general information, not legal advice. Rules and fees can change, and the agencies named here have the final word. America First Trades is a recruiter, not a school, and we do not sell classes.",
        "safety": "safety cards guide", "elec": "Texas electrician license guide",
        "hub_h1": "Guides for tradespeople", "hub_lede": "Plain answers on licenses and safety cards for electricians and other trades in Texas: what you need, how to get it, what it costs and how long it lasts.",
        "read": "Read the guide →"},
 "es": {"home": "← Inicio", "join": "Regístrese", "guides": "Guías para trabajadores", "checked": "Revisado con fuentes oficiales el:",
        "cta_t": "¿Ya tiene su licencia o tarjetas?", "cta_b": "Regístrese gratis. Le llamamos cuando haya un trabajo para su oficio y licencia. Nunca cobramos a los trabajadores.",
        "cta": "Regístrese gratis", "sources": "Fuentes", "more": "Más guías",
        "disc": "Esta guía es información general, no asesoría legal. Las reglas y cuotas pueden cambiar, y las agencias mencionadas tienen la última palabra. America First Trades es una agencia de reclutamiento, no una escuela, y no vendemos clases.",
        "safety": "guía de tarjetas de seguridad", "elec": "guía de la licencia de electricista en Texas",
        "hub_h1": "Guías para trabajadores de oficios", "hub_lede": "Respuestas claras sobre licencias y tarjetas de seguridad para electricistas y otros oficios en Texas: qué necesita, cómo sacarlo, cuánto cuesta y cuánto dura.",
        "read": "Leer la guía →"},
 "zh": {"home": "← 首页", "join": "报名", "guides": "工人指南", "checked": "最后一次按官方来源核实：",
        "cta_t": "已经有执照或安全证？", "cta_b": "免费报名。有适合你工种和执照的活，我们打电话给你。我们从不向工人收费。",
        "cta": "免费报名", "sources": "资料来源", "more": "更多指南",
        "disc": "本指南只是一般信息，不是法律意见。规定和费用可能会变，以文中各政府机构的官方信息为准。America First Trades 是招聘公司，不是培训学校，我们不卖课程。",
        "safety": "安全证指南", "elec": "德州电工执照指南",
        "hub_h1": "技工指南", "hub_lede": "德州电工和其他技工的执照、安全证，一次讲清楚：要什么证、怎么办、多少钱、多久要重新办。",
        "read": "看指南 →"},
}

CSS = r"""
/* Layout: single readable column with language tabs (same pattern as the privacy page), wide tables scroll sideways */
:root{
  --bg:#ffffff; --surface:#ffffff; --ink:#121212; --muted:#56616b; --line:#d9dee2;
  --navy:#2e6f8e; --red:#e3120b; --red-soft:#fbebeb; --ok:#1f7a3f; --ok-soft:#e3ecf0; --plate:#ffffff;
  --f-display:"Source Serif 4",Georgia,"Noto Serif SC",serif;
  --f-body:Inter,"Noto Sans SC","PingFang SC","Microsoft YaHei",system-ui,sans-serif;
  color-scheme:light;
}
@media (prefers-color-scheme: dark){:root{
  --bg:#10191e; --surface:#17252d; --ink:#eef2f4; --muted:#9fb0ba; --line:#2a3a43;
  --navy:#7fb6d1; --red:#ff5a50; --red-soft:#3a1c1c; --ok:#6fd39a; --ok-soft:#17252d; color-scheme:dark}}
*{box-sizing:border-box}
[hidden]{display:none!important}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font-family:var(--f-body);font-size:16.5px;line-height:1.65}
a{color:var(--navy)}
:focus-visible{outline:3px solid var(--red);outline-offset:2px}
.top{background:var(--surface);border-bottom:1px solid var(--line);position:sticky;top:env(safe-area-inset-top,0px);z-index:5}
.top-in{max-width:860px;margin:0 auto;padding:10px 16px;display:flex;align-items:center;gap:12px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:inherit;flex:1;min-width:0}
.brand .tile{background:var(--plate);border-radius:6px;padding:3px;display:grid;place-items:center;flex:none}
.brand img{width:34px;display:block}
.brand b{font-family:var(--f-display);text-transform:uppercase;font-size:1.1rem;letter-spacing:.03em;line-height:1;white-space:nowrap}
.brand b span{color:var(--red)}
@media (max-width:440px){.brand b span{display:block}}
.langs{display:flex;border:1px solid var(--line);border-radius:6px;overflow:hidden;flex:none}
.tnav{display:flex;align-items:center;gap:14px;flex:none}
.tnav a{font-weight:600;font-size:.92rem;text-decoration:none;color:var(--ink);white-space:nowrap}
.tnav a.tjoin{background:var(--red);color:#fff;border-radius:6px;padding:.38rem .7rem}
@media (max-width:720px){.tnav a:not(.tjoin){display:none}.top-in{gap:8px}}
@media (max-width:430px){.brand b{font-size:.95rem}.brand img{width:30px}.langs button{padding:.35rem .45rem}.tnav a.tjoin{padding:.33rem .55rem}}
.langs button{font:inherit;font-size:.85rem;font-weight:600;background:var(--surface);color:var(--muted);border:0;padding:.4rem .6rem;cursor:pointer}
.langs button+button{border-left:1px solid var(--line)}
.langs button[aria-pressed="true"]{background:var(--navy);color:#fff}
main{max-width:860px;margin:0 auto;padding:22px 16px 64px}
.crumbs{font-size:.88rem;color:var(--muted);margin-bottom:14px;display:flex;gap:.4rem;flex-wrap:wrap}
.crumbs a{text-decoration:none;font-weight:600}
h1{font-family:var(--f-display);font-weight:600;font-size:clamp(2rem,5vw,2.9rem);line-height:1.08;margin:0 0 8px;text-wrap:balance}
.date{color:var(--muted);margin:0 0 22px;font-size:.92rem}
.lead{background:var(--ok-soft);border-radius:12px;padding:16px 18px;margin-bottom:28px}
.lead ul{margin:6px 0 0;padding-left:1.2rem}
h2{font-size:1.25rem;margin:34px 0 10px;display:flex;gap:.6rem;align-items:baseline}
h2 .n{font-family:var(--f-display);color:var(--red);font-size:1.5rem}
p{margin:0 0 10px;max-width:68ch}
ul,ol{margin:0 0 10px;padding-left:1.3rem;max-width:68ch}
li{margin-bottom:6px}
.steps li{margin-bottom:12px}
.note{font-size:.88rem;color:var(--muted)}
.tbl{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:var(--surface);margin:6px 0 10px}
.tbl table{border-collapse:collapse;width:100%;min-width:680px;font-size:.93rem;line-height:1.45}
.tbl th,.tbl td{padding:.7rem .8rem;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
.tbl thead th{font-size:.78rem;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);background:var(--bg)}
.tbl tbody th{font-weight:700}
.tbl tbody tr:last-child th,.tbl tbody tr:last-child td{border-bottom:0}
@media (max-width:600px){
.tbl{overflow:visible;border:0;background:none;border-radius:0}
.tbl table{min-width:0}
.tbl thead{display:none}
.tbl table,.tbl tbody,.tbl tr,.tbl th,.tbl td{display:block;width:auto}
.tbl tr{border:1px solid var(--line);border-radius:10px;background:var(--surface);margin-bottom:10px}
.tbl tbody th{border-bottom:1px solid var(--line);font-size:1rem}
.tbl td{border-bottom:0;padding:.45rem .8rem}
.tbl tbody tr:last-child th{border-bottom:1px solid var(--line)}
.tbl td[data-label]::before{content:attr(data-label);display:block;font-size:.72rem;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);margin-bottom:.1rem}
}
.cta{margin:36px 0 10px;background:var(--navy);color:#fff;border-radius:14px;padding:20px 22px;display:flex;flex-wrap:wrap;gap:14px 24px;align-items:center;justify-content:space-between}
@media (prefers-color-scheme: dark){.cta{background:#1b3c8f}}
.cta b{display:block;font-size:1.15rem}
.cta p{margin:4px 0 0;color:#dfe6f6}
.cta a{background:var(--red);color:#fff;text-decoration:none;font-weight:700;padding:.75rem 1.3rem;border-radius:8px;white-space:nowrap}
@media (prefers-color-scheme: dark){.cta a{background:#c8161d}}
.disc{font-size:.88rem;color:var(--muted);border-top:1px solid var(--line);padding-top:14px;margin-top:24px}
.sources{font-size:.88rem;color:var(--muted)}
.sources li{margin-bottom:4px}
.more{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:10px 0 0}
.card{display:block;background:var(--surface);border:1px solid var(--line);border-top:4px solid var(--navy);border-radius:10px;padding:16px 18px;text-decoration:none;color:inherit}
.card:hover{border-top-color:var(--red)}
.card b{display:block;font-family:var(--f-display);font-weight:600;font-size:1.25rem;line-height:1.1;margin-bottom:6px}
.card span{color:var(--muted);font-size:.95rem}
.card i{display:block;font-style:normal;color:var(--red);font-weight:700;margin-top:8px}
@media (max-width:600px){.more{grid-template-columns:1fr}}
.foot{margin-top:36px;padding-top:16px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:12px 20px;color:var(--muted);font-size:.9rem}
.foot a{font-weight:600;text-decoration:none}
@media (max-width:600px){.foot a{display:inline-block;padding:.45rem 0}}

/* constructionexam.org header, footer and feedback */
.brand .dot{width:14px;height:14px;border-radius:50%;background:var(--red);flex:none}
.brand b{font-family:var(--f-display);font-weight:600;font-size:1.15rem;letter-spacing:0;text-transform:none;line-height:1}
.brand b span{color:inherit}
@media (max-width:440px){.brand b span{display:inline}.brand b .tld{display:none}}
.tnav a[aria-current="page"]{box-shadow:inset 0 -2px 0 var(--red)}
.foot{flex-direction:column;gap:10px}
.foot .fl{display:flex;flex-wrap:wrap;gap:8px 18px}
.foot p{margin:0;max-width:none;font-size:.85rem}
.foot button{font:inherit;font-weight:600;color:var(--navy);background:none;border:0;padding:0;cursor:pointer;text-decoration:underline;text-underline-offset:3px}
.fbdlg{border:1px solid var(--line);border-radius:12px;padding:0;max-width:min(520px,92vw);width:100%;background:var(--surface);color:var(--ink)}
.fbdlg::backdrop{background:#0008}
.fbdlg form{display:grid;gap:12px;padding:20px}
.fbdlg h2{margin:0;font-size:1.2rem}
.fbdlg label{display:grid;gap:4px;font-size:.92rem;font-weight:600}
.fbdlg select,.fbdlg input,.fbdlg textarea{font:inherit;font-weight:400;padding:.55rem .65rem;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink)}
.fbdlg .row{display:flex;gap:10px;justify-content:flex-end}
.fbdlg .row button{font:inherit;font-weight:600;padding:.6rem 1.1rem;border-radius:8px;border:1px solid var(--line);background:var(--surface);color:var(--ink);cursor:pointer;min-height:44px}
.fbdlg .row button[type=submit]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.fbdlg .msg{margin:0;font-size:.92rem}
.hp{position:absolute;left:-9999px}
"""

UI = {
 "en": {"all": "All exams", "tx": "Texas", "ca": "California CSLB", "nas": "NASCLA", "st": "State business & law", "aft": "Trade jobs in Texas: America First Trades", "fb": "Feedback", "priv": "Privacy policy",
        "legal": "An independent study site, not affiliated with TDLR, TSBPE, PSI, Prometric, NFPA, ICC, IAPMO or the EPA. Questions are original practice items written from public sources, not actual or recalled exam questions. Nothing here is legal advice. Code MIT · Questions CC BY-NC-SA 4.0 · <a href=\"https://github.com/sissit/cslb\">Source on GitHub</a>",
        "fbt": "Send feedback", "kind": "Type", "kinds": [["question", "Error in a question"], ["site", "Website problem"], ["idea", "Suggestion"]],
        "qid": "Question no. (optional)", "msg": "Details", "contact": "Email or phone (optional, only to reply to you)", "send": "Send", "cancel": "Cancel",
        "ok": "Received, thank you! We will check it soon.", "err": "Could not send. Please try again later."},
 "es": {"all": "Todos los exámenes", "tx": "Texas", "ca": "California CSLB", "nas": "NASCLA", "st": "Negocios y leyes estatales", "aft": "Trabajo de oficios en Texas: America First Trades", "fb": "Sugerencias", "priv": "Política de privacidad",
        "legal": "Sitio de estudio independiente, sin relación con TDLR, TSBPE, PSI, Prometric, NFPA, ICC, IAPMO ni la EPA. Las preguntas son de práctica, escritas a partir de fuentes públicas; no son preguntas reales ni recordadas del examen. Nada aquí es asesoría legal. Código MIT · Preguntas CC BY-NC-SA 4.0 · <a href=\"https://github.com/sissit/cslb\">Código en GitHub</a>",
        "fbt": "Enviar comentarios", "kind": "Tipo", "kinds": [["question", "Error en una pregunta"], ["site", "Problema del sitio"], ["idea", "Sugerencia"]],
        "qid": "N.º de pregunta (opcional)", "msg": "Detalles", "contact": "Correo o teléfono (opcional, solo para responderle)", "send": "Enviar", "cancel": "Cancelar",
        "ok": "¡Recibido, gracias! Lo revisaremos pronto.", "err": "No se pudo enviar. Intente más tarde."},
 "zh": {"all": "全部考试", "tx": "德州", "ca": "加州 CSLB", "nas": "NASCLA", "st": "各州商务法律", "aft": "在德州找技工工作：America First Trades", "fb": "提意见", "priv": "隐私政策",
        "legal": "本站为独立的备考学习网站，与 TDLR、TSBPE、PSI、Prometric、NFPA、ICC、IAPMO、EPA 均无关联。题目为根据公开资料原创编写的练习题，不是真题，也不是考生回忆的题目。本站内容不构成法律意见。代码 MIT · 题库 CC BY-NC-SA 4.0 · <a href=\"https://github.com/sissit/cslb\">GitHub 源码</a>",
        "fbt": "提意见", "kind": "类型", "kinds": [["question", "题目有误"], ["site", "网站问题"], ["idea", "建议"]],
        "qid": "题号（选填）", "msg": "具体内容", "contact": "联系方式（选填，只用于回复你）", "send": "提交", "cancel": "取消",
        "ok": "已收到，谢谢！我们会尽快核对。", "err": "提交失败，请稍后再试。"},
}


def page(title_en, desc, url, body, ld, titles=None):
    titles = titles or {l: title_en for l in LANGS}
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{H.escape(title_en)}</title>
<meta name="description" content="{H.escape(desc)}">
<meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="ConstructionExam.org">
<meta property="og:title" content="{H.escape(title_en)}">
<meta property="og:description" content="{H.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-en.png">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="es_US">
<meta property="og:locale:alternate" content="zh_CN">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;600&family=Source+Serif+4:wght@600&display=swap">
<style>{CSS}</style>
</head>
<body>
<header class="top">
  <div class="top-in">
    <a class="brand" href="/" data-h="/"><span class="dot"></span><b>ConstructionExam<span class="tld">.org</span></b></a>
    <nav class="tnav" aria-label="Main"><a data-k="all" data-h="/" href="/">All exams</a><a data-k="tx" data-h="/tx/" href="/tx/">Texas</a><a data-k="ca" data-h="/ca/" href="/ca/">California CSLB</a><a data-k="nas" data-h="/us/nascla-commercial.html" href="/us/nascla-commercial.html">NASCLA</a><a data-k="st" data-h="/#state-bl" href="/#state-bl">State business &amp; law</a></nav>
    <div class="langs" role="group" aria-label="Language / Idioma / 语言">
      <button type="button" data-l="en">EN</button><button type="button" data-l="zh">中文</button><button type="button" data-l="es">ES</button>
    </div>
  </div>
</header>
<main id="main">
{body}
<div class="foot">
  <div class="fl"><a data-k="all" data-h="/" href="/">All exams</a><a data-k="tx" data-h="/tx/" href="/tx/">Texas</a><a data-k="ca" data-h="/ca/" href="/ca/">California CSLB</a><a data-k="nas" data-h="/us/nascla-commercial.html" href="/us/nascla-commercial.html">NASCLA</a><a data-k="st" data-h="/#state-bl" href="/#state-bl">State business &amp; law</a><a data-k="aft" href="{AFT}/join?src=constructionexam">Trade jobs in Texas</a><a data-k="priv" data-h="/privacy.html" href="/privacy.html">Privacy policy</a><button type="button" class="fbopen" data-k="fb">Feedback</button></div>
  <p data-k="legal"></p>
</div>
</main>
<script>
(function(){{
  var U={json.dumps(UI, ensure_ascii=False)};
  var TITLES={json.dumps(titles, ensure_ascii=False)};
  var FIX=document.documentElement.getAttribute("data-fixed")||"en", t=U[FIX]||U.en, pre=FIX==="en"?"":"/"+FIX;
  document.querySelectorAll("[data-k]").forEach(function(a){{var k=a.dataset.k;if(k==="legal")a.innerHTML=t.legal;else if(t[k])a.textContent=t[k];}});
  document.querySelectorAll("[data-h]").forEach(function(a){{a.setAttribute("href",pre+a.dataset.h)}});
  var here=location.pathname.replace(/^\\/(zh|es)(?=\\/)/,"");
  document.querySelectorAll(".tnav a").forEach(function(a){{if((here.indexOf(a.dataset.h)===0&&a.dataset.h!=="/")||(a.dataset.k==="st"&&/^\\/(nv|fl|az|nc|ga)\\//.test(here)))a.setAttribute("aria-current","page")}});
  var aft=document.querySelector('.foot [data-k="aft"]');if(aft&&FIX!=="en")aft.href+="#"+FIX;
  var ALT={{}};document.querySelectorAll('link[rel="alternate"][hreflang]').forEach(function(k){{var h=k.getAttribute("hreflang").slice(0,2);if(U[h])ALT[h]=k.href}});
  document.querySelectorAll("[data-l]").forEach(function(b){{b.setAttribute("aria-pressed",String(b.dataset.l===FIX));b.addEventListener("click",function(){{var l=b.dataset.l;if(l===FIX)return;try{{localStorage.setItem("cslb-lang",JSON.stringify(l))}}catch(e){{}}track({{type:"ev",name:"lang",detail:l}});if(ALT[l])location.href=new URL(ALT[l]).pathname}})}});
  try{{localStorage.setItem("cslb-lang",JSON.stringify(FIX))}}catch(e){{}}
  /* visits: same anonymous counter as the rest of the site (random local id, no IP) */
  function get(k,d){{try{{var v=localStorage.getItem("cslb-"+k);return v===null?d:JSON.parse(v)}}catch(e){{return d}}}}
  function set(k,v){{try{{localStorage.setItem("cslb-"+k,JSON.stringify(v))}}catch(e){{}}}}
  function rid(){{var a=new Uint8Array(8);crypto.getRandomValues(a);return Array.from(a,function(b){{return b.toString(16).padStart(2,"0")}}).join("")}}
  var vid=get("vid",""),nv=false;if(!/^[0-9a-f]{{16}}$/.test(vid)){{vid=rid();nv=true;set("vid",vid)}}
  var ss=get("ss",null);if(!ss||!ss.id||Date.now()-ss.t>1800000)ss={{id:rid(),t:0}};
  var pv=rid(),pg=location.pathname.replace(/^\\/(zh|es)\\//,"/").replace(/^\\//,"").replace(/\\.html$/,"").replace(/\\/$/,"/index").slice(0,64);
  function track(o){{if(/^(localhost|127\\.)/.test(location.hostname))return;ss.t=Date.now();set("ss",ss);try{{navigator.sendBeacon("/api/hit",JSON.stringify(Object.assign({{lang:FIX,vid:vid,sid:ss.id,pv:pv,page:pg}},o)))}}catch(e){{}}}}
  track({{ref:document.referrer,nv:nv}});
  var t0=Date.now();addEventListener("pagehide",function(){{track({{type:"leave",dur:Math.round((Date.now()-t0)/1000)}})}});
  /* feedback: goes to the same inbox as the California pages */
  var d=document.createElement("dialog");d.className="fbdlg";
  d.innerHTML='<form method="dialog"><h2>'+t.fbt+'</h2><label>'+t.kind+'<select name="kind">'+t.kinds.map(function(k){{return '<option value="'+k[0]+'">'+k[1]+'</option>'}}).join("")+'</select></label><label>'+t.qid+'<input name="qid" maxlength="6" placeholder="K12"></label><label>'+t.msg+'<textarea name="message" rows="5" required></textarea></label><label>'+t.contact+'<input name="contact" maxlength="120"></label><input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><p><a href="'+pre+'/privacy.html" target="_blank" rel="noopener">'+t.priv+'</a></p><p class="msg" role="status"></p><div class="row"><button type="button" value="cancel">'+t.cancel+'</button><button type="submit">'+t.send+'</button></div></form>';
  document.body.appendChild(d);var f=d.querySelector("form"),m=d.querySelector(".msg");
  d.querySelector('button[value=cancel]').onclick=function(){{d.close()}};
  document.querySelectorAll(".fbopen").forEach(function(b){{b.onclick=function(){{m.textContent="";f.reset();d.showModal()}}}});
  f.onsubmit=function(e){{e.preventDefault();var s=f.querySelector("[type=submit]");s.disabled=true;
    fetch("/api/feedback",{{method:"POST",headers:{{"Content-Type":"application/json"}},body:JSON.stringify({{kind:f.kind.value,qid:f.qid.value.trim().toUpperCase(),message:f.message.value,contact:f.contact.value,website:f.website.value,page:location.pathname,lang:FIX}})}})
    .then(function(r){{if(!r.ok)throw 0;m.textContent=t.ok;track({{type:"ev",name:"feedback"}});setTimeout(function(){{d.close()}},1500)}}).catch(function(){{m.textContent=t.err}}).finally(function(){{s.disabled=false}})}};
  document.documentElement.lang=FIX==="zh"?"zh-CN":FIX;
}})();
</script>
</body>
</html>
'''
