"""Extra static pages, built by scripts/build.py:
  questions.html            hub: every chapter's question page
  questions-<slug>.html     one page per chapter with every question, answer, explanation and source
  translator.html           taking the exam with a CSLB-approved translator
  glossary.html             English / Chinese / Spanish exam terms (content/glossary.json)
  exam-outline.html         official CSLB outline mapped to our notes and questions (content/outline.json)
All in English (/), Chinese (/zh/) and Spanish (/es/).
"""
import html, json, os, re, subprocess

E = html.escape
SLUG = {'org': 'licensing', 'fin': 'business-finance', 'emp': 'employment', 'ins': 'insurance-liens',
        'con': 'contracts', 'pub': 'public-works', 'safe': 'safety', 'plan': 'planning-estimating',
        'frame': 'framing', 'core': 'core-trades', 'finish': 'finishing-trades', 'bsafe': 'construction-safety'}
NOTES = {'org': 'org', 'fin': 'fin', 'emp': 'emp', 'ins': 'lien', 'con': 'con', 'pub': 'pub', 'safe': 'safe',
         'plan': 'b', 'frame': 'b', 'core': 'b', 'finish': 'b', 'bsafe': 'b'}
ORDER = {'law': ['org', 'fin', 'emp', 'ins', 'con', 'pub', 'safe'], 'b': ['plan', 'frame', 'core', 'finish', 'bsafe']}
FAQ = 'https://web.cslb.ca.gov/About_Us/Examination_FAQ.aspx'
PREP = 'https://cslb.ca.gov/Resources/Contractors/Journeymen/5_-_PreparingForTheExam_032426.pdf'

T = {
    'zh': {'h1': '{exam} · {topic}：练习题（中英对照）',
           'lead': '本章共 {n} 道题。英文原题附中文对照（真实考试是英文或西语卷），点“答案与解析”查看答案、解析和法规出处。',
           'title': '{topic}练习题（中英对照）· CSLB {exam} | CSLB 备考',
           'desc': 'CSLB {exam}考试「{topic}」{n} 道练习题：英文原题加中文对照，附答案、解析和法规出处，免费、不用注册。',
           'ans': '答案与解析', 'answer': '答案', 'src': '出处', 'report': '报告错误',
           'hub': '全部章节题目', 'notes': '本章讲义', 'drill': '打乱顺序做题、记错题', 'prev': '上一章', 'next': '下一章',
           'hub_h1': 'CSLB 练习题大全：按章节浏览（含答案）',
           'hub_title': 'CSLB 练习题大全（中英对照，含答案）· CSLB 备考',
           'hub_desc': 'CSLB 法律与商务、B 类总包全部 {n} 道练习题，按官方考试大纲分 {c} 章，英文原题加中文对照，附答案和解析。',
           'hub_lead': '共 {n} 道题，按 CSLB 考试大纲分章。每章一页，题目、答案、解析和出处都能直接看；想计时、打乱顺序或记错题，用<a href="practice.html">章节练习</a>和<a href="exam.html">模拟考试</a>。',
           'count': '{n} 题', 'qs': '练习题'},
    'en': {'h1': '{exam}: {topic} practice questions',
           'lead': '{n} questions in this chapter. Open "Answer and explanation" under each question to see the answer, why, and the code section it comes from.',
           'title': '{topic} Practice Questions · CSLB {exam} | CSLB Prep',
           'desc': 'Free CSLB {exam} practice questions on {topic}: {n} questions with answers, explanations and code sources. No signup.',
           'ans': 'Answer and explanation', 'answer': 'Answer', 'src': 'Source', 'report': 'Report an error',
           'hub': 'All chapters', 'notes': 'Study notes for this chapter', 'drill': 'Practice shuffled, track mistakes', 'prev': 'Previous', 'next': 'Next',
           'hub_h1': 'All CSLB practice questions by chapter',
           'hub_title': 'All CSLB Practice Questions with Answers, by Chapter | CSLB Prep',
           'hub_desc': 'All {n} free CSLB Law & Business and General Building (B) practice questions in {c} chapters, with answers, explanations and sources.',
           'hub_lead': '{n} questions arranged by the CSLB exam outline. Each chapter page shows every question with its answer, explanation and source. To time yourself, shuffle or track mistakes, use <a href="practice.html">Practice</a> and the <a href="exam.html">mock exam</a>.',
           'count': '{n} questions', 'qs': 'practice questions'},
    'es': {'h1': '{exam}: {topic} — preguntas de práctica',
           'lead': '{n} preguntas en este capítulo, en español con el texto en inglés (el examen en español permite ver el inglés). Abra “Respuesta y explicación” para ver la respuesta, el porqué y la fuente.',
           'title': '{topic}: preguntas de práctica · CSLB {exam} | CSLB Prep',
           'desc': 'Preguntas de práctica gratis del examen CSLB de {exam} sobre {topic}: {n} preguntas con respuesta, explicación y fuente legal.',
           'ans': 'Respuesta y explicación', 'answer': 'Respuesta', 'src': 'Fuente', 'report': 'Reportar un error',
           'hub': 'Todos los capítulos', 'notes': 'Apuntes de este capítulo', 'drill': 'Practicar en orden aleatorio', 'prev': 'Anterior', 'next': 'Siguiente',
           'hub_h1': 'Todas las preguntas de práctica CSLB por capítulo',
           'hub_title': 'Preguntas de práctica CSLB con respuestas, por capítulo | CSLB Prep',
           'hub_desc': 'Las {n} preguntas gratis de Leyes y Negocios y Construcción General (B) del examen CSLB, en {c} capítulos, con respuestas y explicaciones.',
           'hub_lead': '{n} preguntas ordenadas según el temario de CSLB. Cada capítulo muestra las preguntas con su respuesta, explicación y fuente. Para cronometrarse o practicar en orden aleatorio, use <a href="practice.html">Práctica</a> y el <a href="exam.html">examen de prueba</a>.',
           'count': '{n} preguntas', 'qs': 'preguntas de práctica'},
}



def _fit_title(s, limit=70):
    """Drop the brand suffix, then the exam name, when a topic title is wider than Google shows (CJK counts 2)."""
    w = lambda x: sum(2 if ord(c) > 0x2E7F else 1 for c in x)
    if w(s) > limit and ' | ' in s:
        s = s.rsplit(' | ', 1)[0]
    if w(s) > limit and ' · ' in s:
        s = s.split(' · ', 1)[0]
    return s

def load_bank(root):
    js = ("global.window={};require('./content/questions.js');require('./content/questions.es.js');"
          "process.stdout.write(JSON.stringify({Q:window.QUESTIONS,ES:window.QUESTIONS_ES,"
          "T:{zh:window.TOPICS,en:window.TOPICS_EN,es:window.TOPICS_ES}}))")
    return json.loads(subprocess.run(['node', '-e', js], cwd=root, capture_output=True, text=True, check=True).stdout)


def q_html(lang, q, es, n, t):
    L = 'ABCD'
    if lang == 'es' and es:
        stem = f'<p class="qq">{E(es[0])}</p><p class="qalt" lang="en">{E(q["q"])}</p>'
        opts = ''.join(f'<li>{E(es[1][i] or o[0])}' + (f'<span class="qalt" lang="en">{E(o[0])}</span>' if (es[1][i] or o[0]).strip() != o[0].strip() else '') + '</li>' for i, o in enumerate(q['o']))
        expl = es[2]
    elif lang == 'zh':
        stem = f'<p class="qq" lang="en">{E(q["q"])}</p><p class="qalt">{E(q["z"])}</p>'
        opts = ''.join(f'<li><span lang="en">{E(o[0])}</span>' + (f'<span class="qalt">{E(o[1])}</span>' if o[1].strip() != o[0].strip() else '') + '</li>' for o in q['o'])
        expl = q['e']
    else:
        stem = f'<p class="qq">{E(q["q"])}</p>'
        opts = ''.join(f'<li>{E(o[0])}</li>' for o in q['o'])
        expl = q.get('ee') or q['e']
    sep = '：' if lang == 'zh' else ': '
    src = (f'{t["src"]}{sep}<a href="{E(q["s"][1])}" target="_blank" rel="noopener">{E(q["s"][0])}</a> · ') if q.get('s') else ''
    return (f'<article class="sq" id="{q["id"]}"><p class="qn">{n} · {q["id"]}</p>{stem}<ol class="qo" type="A">{opts}</ol>'
            f'<details><summary>{t["ans"]}</summary><p><b>{t["answer"]}{sep}{L[q["a"]]}</b></p><p>{E(expl)}</p>'
            f'<p class="small">{src}<button type="button" class="fbq" data-fb="{q["id"]}">{t["report"]}</button></p></details></article>')


def build_extra(b, shell, sitemap):
    """b: the build module (helpers and constants); shell: notes page with @@MAIN@@; sitemap: list to extend."""
    bank = load_bank(b.ROOT)
    Q, ES, TOP = bank['Q'], bank['ES'], bank['T']
    day = b.lastmod(['content/questions.js', 'content/questions.es.js'])
    chapters = [(x, k) for x in ('law', 'b') for k in ORDER[x]]
    by = {c: [q for q in Q if (q['x'], q['t']) == c] for c in chapters}

    def page(lang, name, title, desc, main_html, crumbs, node, page_kind='chapter'):
        alts = {l: b.SITE + b.PREFIX[l] + name for l in b.LANGS}
        s = shell.replace('@@MAIN@@', f'<main id="main" class="wrap narrow band">\n<div class="l-{lang}">\n{main_html}\n</div>\n</main>')
        g = b.graph(lang, page_kind, title, desc, alts[lang], crumbs, node)
        s = b.put_head(s, lang, b.head(lang, page_kind, title, desc, alts, g))
        b.write(b.PREFIX[lang].lstrip('/') + name, s)
        return alts

    for lang in b.LANGS:
        t, home, ch = T[lang], b.SITE + b.PREFIX[lang], b.CH[lang]
        for i, (x, k) in enumerate(chapters):
            qs = by[(x, k)]
            topic, exam = TOP[lang][x][k], ch[x]
            name = f'questions-{SLUG[k]}.html'
            nav = []
            if i:
                nav.append(f'<a class="btn" href="questions-{SLUG[chapters[i-1][1]]}.html">← {t["prev"]}</a>')
            nav.append(f'<a class="btn" href="questions.html">{t["hub"]}</a>')
            if i < len(chapters) - 1:
                nav.append(f'<a class="btn" href="questions-{SLUG[chapters[i+1][1]]}.html">{t["next"]} →</a>')
            body = (f'<p class="small"><a href="questions.html">{t["hub"]}</a> · {exam}</p>\n'
                    f'<h1>{E(t["h1"].format(exam=exam, topic=topic))}</h1>\n<p class="lead">{t["lead"].format(n=len(qs))}</p>\n'
                    f'<p><a class="btn" href="notes-{NOTES[k]}.html">{t["notes"]}</a> <a class="btn" href="practice.html">{t["drill"]}</a></p>\n'
                    + '\n'.join(q_html(lang, q, ES.get(q['id']), n + 1, t) for n, q in enumerate(qs))
                    + f'\n<div class="qnav">{"".join(nav)}</div>')
            url_ = home + name
            node = {'@type': 'LearningResource', '@id': url_ + '#questions', 'name': t['h1'].format(exam=exam, topic=topic),
                    'url': url_, 'learningResourceType': t['qs'], 'teaches': topic, 'about': {'@type': 'Thing', 'name': exam},
                    'educationalLevel': 'Professional license exam', 'inLanguage': b.HTML_LANG[lang], 'publisher': {'@id': b.ORG_ID},
                    'isPartOf': {'@id': home + 'questions.html#webpage'}}
            crumbs = [(b.NAV[lang]['index'], home), (t['hub'], home + 'questions.html'), (topic, url_)]
            alts = page(lang, name, _fit_title(t['title'].format(topic=topic, exam=exam)), t['desc'].format(topic=topic, exam=exam, n=len(qs)),
                        body, crumbs, node)
            if lang == 'en':
                sitemap.append((alts, day))
        # hub
        rows = []
        for x in ('law', 'b'):
            items = ''.join(f'<li><a href="questions-{SLUG[k]}.html">{E(TOP[lang][x][k])}</a> <span class="small">{t["count"].format(n=len(by[(x, k)]))}</span></li>' for k in ORDER[x])
            rows.append(f'<h2 id="{x}">{ch[x]}</h2>\n<ul class="links">{items}</ul>')
        body = f'<h1>{t["hub_h1"]}</h1>\n<p class="lead">{t["hub_lead"].format(n=len(Q))}</p>\n' + '\n'.join(rows)
        url_ = home + 'questions.html'
        node = {'@type': 'ItemList', '@id': url_ + '#chapters', 'name': t['hub_h1'], 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'url': home + f'questions-{SLUG[k]}.html', 'name': TOP[lang][x][k]}
            for i, (x, k) in enumerate(chapters)]}
        alts = page(lang, 'questions.html', t['hub_title'], t['hub_desc'].format(n=len(Q), c=len(chapters)), body,
                    [(b.NAV[lang]['index'], home), (t['hub'], url_)], node, 'notes')
        if lang == 'en':
            sitemap.append((alts, day))

    for fn in (translator_pages, glossary_pages, outline_pages):
        fn(b, page, sitemap)


# ---------------------------------------------------------------- translator page
TR = {
    'zh': {'title': '华人考 CSLB 执照可以带翻译吗？申请方法和规定 | CSLB 备考',
           'desc': 'CSLB 考试没有中文卷。看不懂英文的考生可以带一名经 CSLB 事先批准的翻译：怎么申请、要多久、翻译能做什么不能做什么。',
           'h1': '华人考 CSLB 执照可以带翻译吗？',
           'body': '''<p class="lead">可以。CSLB 考试只有英文卷和部分科目的西语卷，没有中文卷；看不懂英文的考生可以带一名<b>事先经 CSLB 批准</b>的翻译陪考。以下按 CSLB 公布的规定整理，申请前请再向 CSLB 确认自己的安排。</p>
<h2>怎么申请</h2>
<ol class="steps">
<li><b>索取表格。</b>把姓名、申请编号和电话发到 exams@cslb.ca.gov，或打 (800) 321-2752 转 4，索取 Translator Form。执照申请表上也有勾选需要翻译的选项。</li>
<li><b>寄回表格。</b>填好后寄到 CSLB, PO Box 26000, Sacramento, CA 95826。</li>
<li><b>等审核。</b>按收件顺序审核，约 4–6 周，可在 CSLB 网站用申请编号和 PIN 查进度，也会收到信件。</li>
<li><b>约考。</b>批准后 PSI 会联系你安排考期（也可打 (800) 367-1565 转 6750）。带翻译的考试安排在专门的考试日。</li>
</ol>
<h2>翻译能做什么、不能做什么</h2>
<table class="stack"><thead><tr><th>可以</th><th>不可以</th></tr></thead><tbody>
<tr><td>把题目和选项读给你听、翻给你</td><td>解释术语或给提示；遇到不会翻的词只能读英文原词</td></tr>
<tr><td>带有效的政府签发身份证件（没有年龄限制）</td><td>带词典、手机或任何翻译工具（与考生的违禁物品规定相同）</td></tr>
<tr><td></td><td>私下交流：全程由 PSI 监听，帮考生作答会被拒绝申请并禁考一年，还可能被起诉</td></tr>
</tbody></table>
<p>同一名翻译陪考后一年内不能再为人翻译；没考过的话，下次要换一名翻译。</p>
<h2>要注意的一条：有西语卷的科目</h2>
<p>CSLB 写明，法律与商务、B 类等 10 门有西语版的考试，申请翻译的考生<b>须考西语版</b>（西语卷可以随时切换看英文原题）。中文考生在这两门考试里具体怎么安排，原文没有说清楚，<b>申请前请先向 CSLB 确认</b>。</p>
<h2>备考建议</h2>
<ul>
<li>翻译不能解释术语，所以要能直接认出英文关键词：先背<a href="glossary.html">中英西术语表</a>。</li>
<li>做题时看英文原题、对照中文：<a href="questions.html">按章节的全部练习题</a>都是中英对照。</li>
<li>每门考试最长 3.5 小时，只能到 PSI 考场考，不能在线考。带翻译读题会更慢，模拟时留足时间：<a href="exam.html">限时模拟考试</a>。</li>
</ul>
<p class="small">依据：<a href="{faq}">CSLB 考试常见问题</a>、<a href="{prep}">CSLB《Preparing for the Exam》</a>。本站与 CSLB 无关，规定以 CSLB 为准。</p>'''},
    'en': {'title': 'Taking the CSLB Exam with a Translator: How to Apply | CSLB Prep',
           'desc': 'CSLB lets candidates who have trouble reading English bring a CSLB-approved translator. How to apply, how long it takes, and what translators may and may not do.',
           'h1': 'Taking the CSLB exam with a translator',
           'body': '''<p class="lead">CSLB exams come in English, and ten of them also in Spanish. If reading English is hard for you, you may bring a translator <b>approved by CSLB in advance</b>. This page summarizes CSLB's published rules; confirm your own arrangement with CSLB before you apply.</p>
<h2>How to apply</h2>
<ol class="steps">
<li><b>Get the form.</b> Email your name, application number and phone number to exams@cslb.ca.gov, or call (800) 321-2752, option 4, for the Translator Form. The license application also has a box for requesting a translator.</li>
<li><b>Mail it back</b> to CSLB, PO Box 26000, Sacramento, CA 95826.</li>
<li><b>Wait for review.</b> Forms are reviewed in the order received, about 4–6 weeks. Check status online with your application number and PIN; you also get a letter.</li>
<li><b>Schedule.</b> After approval PSI contacts you (or call (800) 367-1565, ext. 6750). Translator exams are held on special testing dates.</li>
</ol>
<h2>What a translator may and may not do</h2>
<table class="stack"><thead><tr><th>May</th><th>May not</th></tr></thead><tbody>
<tr><td>Read and translate the questions and choices to you</td><td>Explain terms or give hints; a word they cannot translate may only be read in English</td></tr>
<tr><td>Bring valid government-issued ID (no age requirement)</td><td>Bring dictionaries, phones or translation tools (same prohibited-items list as candidates)</td></tr>
<tr><td></td><td>Talk privately: PSI monitors all conversations; helping can lead to denial, a one-year exam ban and prosecution</td></tr>
</tbody></table>
<p>A translator cannot translate again for one year. If you fail, you need a different translator next time.</p>
<h2>One rule to check: exams with a Spanish version</h2>
<p>CSLB says candidates who request a translator for one of the 10 exams with a Spanish version, including Law &amp; Business and B, <b>must take the Spanish version</b> (it lets you switch to the English text). If your translator speaks another language, <b>confirm with CSLB</b> how this applies to you before applying.</p>
<h2>How to prepare</h2>
<ul>
<li>Translators cannot explain terms, so learn to recognize the English terms: start with the <a href="glossary.html">exam glossary</a>.</li>
<li>Work through <a href="questions.html">every practice question by chapter</a>.</li>
<li>Each exam allows up to 3.5 hours, in person at a PSI site only. Reading through a translator is slower, so practice under time: <a href="exam.html">timed mock exam</a>.</li>
</ul>
<p class="small">Sources: <a href="{faq}">CSLB exam FAQ</a>, <a href="{prep}">CSLB "Preparing for the Exam"</a>. This site is not affiliated with CSLB; CSLB's rules govern.</p>'''},
    'es': {'title': 'Examen CSLB con traductor: cómo solicitarlo | CSLB Prep',
           'desc': 'CSLB permite llevar un traductor aprobado si le cuesta leer inglés. Cómo solicitarlo, cuánto tarda y qué puede y no puede hacer el traductor.',
           'h1': 'El examen CSLB con traductor',
           'body': '''<p class="lead">Diez exámenes de CSLB tienen versión en español, entre ellos Leyes y Negocios y B. Si le cuesta leer inglés también puede llevar un traductor <b>aprobado por CSLB con anticipación</b>. Esta página resume las reglas publicadas por CSLB; confirme su caso con CSLB antes de solicitar.</p>
<h2>Cómo solicitarlo</h2>
<ol class="steps">
<li><b>Pida el formulario.</b> Envíe su nombre, número de solicitud y teléfono a exams@cslb.ca.gov, o llame al (800) 321-2752, opción 4, para pedir el Translator Form. La solicitud de licencia también tiene una casilla para pedir traductor.</li>
<li><b>Envíelo por correo</b> a CSLB, PO Box 26000, Sacramento, CA 95826.</li>
<li><b>Espere la revisión.</b> Se revisan por orden de llegada, unas 4–6 semanas. Consulte el estado en línea con su número de solicitud y PIN; también recibirá una carta.</li>
<li><b>Programe.</b> Tras la aprobación, PSI lo contacta (o llame al (800) 367-1565, ext. 6750). Los exámenes con traductor se hacen en fechas especiales.</li>
</ol>
<h2>Qué puede y qué no puede hacer el traductor</h2>
<table class="stack"><thead><tr><th>Puede</th><th>No puede</th></tr></thead><tbody>
<tr><td>Leerle y traducirle las preguntas y opciones</td><td>Explicar términos ni dar pistas; si no sabe traducir una palabra, solo puede leerla en inglés</td></tr>
<tr><td>Presentar una identificación oficial vigente (sin requisito de edad)</td><td>Llevar diccionarios, teléfonos ni herramientas de traducción (misma lista de objetos prohibidos)</td></tr>
<tr><td></td><td>Hablar en privado: PSI supervisa todo; ayudar puede causar el rechazo, un año sin examen y acusación penal</td></tr>
</tbody></table>
<p>Un traductor no puede volver a traducir durante un año. Si reprueba, necesita otro traductor la próxima vez.</p>
<h2>Una regla a confirmar</h2>
<p>Según CSLB, quien pide traductor para uno de los 10 exámenes con versión en español <b>debe tomar la versión en español</b> (permite ver el texto en inglés). Confirme con CSLB cómo se aplica a su caso.</p>
<h2>Cómo prepararse</h2>
<ul>
<li>El traductor no puede explicar términos: aprenda a reconocer los términos en inglés con el <a href="glossary.html">glosario del examen</a>.</li>
<li>Practique <a href="questions.html">todas las preguntas por capítulo</a>.</li>
<li>Cada examen dura hasta 3.5 horas, solo en persona en un centro PSI. Con traductor se avanza más lento; practique con tiempo: <a href="exam.html">examen de prueba cronometrado</a>.</li>
</ul>
<p class="small">Fuentes: <a href="{faq}">preguntas frecuentes de CSLB</a>, <a href="{prep}">CSLB "Preparing for the Exam"</a>. Este sitio no está afiliado a CSLB; rigen las reglas de CSLB.</p>'''},
}
TR_NAV = {'zh': '带翻译考试', 'en': 'Exam with a translator', 'es': 'Examen con traductor'}


def translator_pages(b, page, sitemap):
    for lang in b.LANGS:
        d, home = TR[lang], b.SITE + b.PREFIX[lang]
        url_ = home + 'translator.html'
        body = f'<h1>{d["h1"]}</h1>\n' + d['body'].replace('{faq}', FAQ).replace('{prep}', PREP)
        node = {'@type': 'Article', '@id': url_ + '#article', 'headline': d['h1'], 'url': url_, 'inLanguage': b.HTML_LANG[lang],
                'publisher': {'@id': b.ORG_ID}, 'author': {'@id': b.ORG_ID}, 'dateModified': b.lastmod(['scripts/pages_extra.py']),
                'citation': [FAQ, PREP]}
        alts = page(lang, 'translator.html', d['title'], d['desc'], body,
                    [(b.NAV[lang]['index'], home), (TR_NAV[lang], url_)], node)
        if lang == 'en':
            sitemap.append((alts, b.lastmod(['scripts/pages_extra.py'])))


# ---------------------------------------------------------------- glossary
GL = {
    'zh': {'title': 'CSLB 考试中英西术语表（法律与商务、B 类）| CSLB 备考',
           'desc': 'CSLB 法律与商务和 B 类考试常见英文术语的中文、西语对照和一句话解释。翻译陪考时不能解释术语，考生要能直接认出英文原词。',
           'h1': 'CSLB 考试中英西术语表',
           'lead': '考试时翻译只能读题、不能解释术语（见<a href="translator.html">带翻译考试</a>），所以要能直接认出英文原词。按考试大纲分章，共 {n} 个术语。',
           'cols': ('English', '中文', 'Español', '解释'), 'def': 'def_zh'},
    'en': {'title': 'CSLB Exam Glossary: English, Chinese, Spanish | CSLB Prep',
           'desc': 'Key terms from the CSLB Law & Business and General Building (B) exams with Chinese and Spanish equivalents and a one-line definition.',
           'h1': 'CSLB exam glossary',
           'lead': 'Key terms from the Law &amp; Business and B exams, with Chinese and Spanish equivalents and a short definition, grouped by the exam outline. {n} terms.',
           'cols': ('English', '中文', 'Español', 'Meaning'), 'def': 'def_en'},
    'es': {'title': 'Glosario del examen CSLB: inglés, español y chino | CSLB Prep',
           'desc': 'Términos clave de los exámenes CSLB de Leyes y Negocios y B en inglés, español y chino, con una definición breve.',
           'h1': 'Glosario del examen CSLB',
           'lead': 'Términos clave de Leyes y Negocios y B en inglés, español y chino, con una definición breve, según el temario. El traductor no puede explicar términos (vea <a href="translator.html">examen con traductor</a>). {n} términos.',
           'cols': ('English', '中文', 'Español', 'Significado'), 'def': 'def_es'},
}
GL_NAV = {'zh': '术语表', 'en': 'Glossary', 'es': 'Glosario'}


def glossary_pages(b, page, sitemap):
    path = os.path.join(b.ROOT, 'content', 'glossary.json')
    if not os.path.exists(path):
        return
    data = json.load(open(path))
    terms = data['terms']
    bank = load_bank(b.ROOT)
    for lang in b.LANGS:
        d, home, ch = GL[lang], b.SITE + b.PREFIX[lang], b.CH[lang]
        url_ = home + 'glossary.html'
        parts = []
        for x in ('law', 'b'):
            parts.append(f'<h2 id="{x}">{ch[x]}</h2>')
            for k in ORDER[x]:
                rows = [t for t in terms if t['g'] == k]
                if not rows:
                    continue
                trs = ''.join(f'<tr><td lang="en"><b>{E(t["en"])}</b></td><td lang="zh-CN">{E(t["zh"])}</td><td lang="es">{E(t["es"])}</td><td>{E(t[d["def"]])}</td></tr>' for t in rows)
                parts.append(f'<h3 id="g-{k}">{E(bank["T"][lang][x][k])} <a class="h2link" href="questions-{SLUG[k]}.html">{T[lang]["qs"]} →</a></h3>'
                             f'<table class="stack"><thead><tr>{"".join(f"<th>{c}</th>" for c in d["cols"])}</tr></thead><tbody>{trs}</tbody></table>')
        body = f'<h1>{d["h1"]}</h1>\n<p class="lead">{d["lead"].format(n=len(terms))}</p>\n' + '\n'.join(parts)
        node = {'@type': 'DefinedTermSet', '@id': url_ + '#terms', 'name': d['h1'], 'url': url_, 'inLanguage': b.HTML_LANG[lang],
                'hasDefinedTerm': [{'@type': 'DefinedTerm', 'name': t['en'], 'alternateName': [t['zh'], t['es']],
                                    'description': t[d['def']], 'inDefinedTermSet': url_ + '#terms'} for t in terms]}
        alts = page(lang, 'glossary.html', d['title'], d['desc'], body, [(b.NAV[lang]['index'], home), (GL_NAV[lang], url_)], node)
        if lang == 'en':
            sitemap.append((alts, b.lastmod(['content/glossary.json'])))


# ---------------------------------------------------------------- official outline
OL = {
    'zh': {'title': 'CSLB 官方考试大纲对照：法律与商务、B 类考点 | CSLB 备考',
           'desc': '按 CSLB 官方学习指南列出法律与商务和 B 类考试的考试大纲、各部分占比和考点，每部分对应本站讲义和练习题。',
           'h1': 'CSLB 官方考试大纲对照',
           'lead': 'CSLB 官方学习指南只列考试大纲，没有题目。下面按官方大纲逐部分列出占比和考点（中文为本站概括），每部分链到对应的讲义和练习题。',
           'w': '占比', 'notes': '讲义', 'qs': '练习题', 'src': '官方学习指南'},
    'en': {'title': 'CSLB Exam Outline Mapped to Study Notes and Questions | CSLB Prep',
           'desc': 'The official CSLB Law & Business and General Building (B) exam outlines with section weights and topics, each linked to study notes and practice questions.',
           'h1': 'Official CSLB exam outline, mapped',
           'lead': 'The CSLB study guides list the exam outline but no questions. Below is each official section with its weight and topics (summarized), linked to our notes and practice questions.',
           'w': 'Weight', 'notes': 'Notes', 'qs': 'Questions', 'src': 'Official study guide'},
    'es': {'title': 'Temario oficial del examen CSLB con apuntes y preguntas | CSLB Prep',
           'desc': 'Temario oficial de los exámenes CSLB de Leyes y Negocios y B, con el peso de cada sección y sus temas, enlazado a apuntes y preguntas.',
           'h1': 'Temario oficial del examen CSLB',
           'lead': 'Las guías de CSLB solo traen el temario, sin preguntas. Aquí cada sección oficial con su peso y temas (resumidos), enlazada a nuestros apuntes y preguntas.',
           'w': 'Peso', 'notes': 'Apuntes', 'qs': 'Preguntas', 'src': 'Guía oficial'},
}
OL_NAV = {'zh': '考试大纲对照', 'en': 'Exam outline', 'es': 'Temario'}


def outline_pages(b, page, sitemap):
    path = os.path.join(b.ROOT, 'content', 'outline.json')
    if not os.path.exists(path):
        return
    data = json.load(open(path))
    bank = load_bank(b.ROOT)
    for lang in b.LANGS:
        d, home, ch = OL[lang], b.SITE + b.PREFIX[lang], b.CH[lang]
        url_ = home + 'exam-outline.html'
        parts = []
        for x in ('law', 'b'):
            src = data.get('source', {}).get(x, {})
            parts.append(f'<h2 id="{x}">{ch[x]}</h2><p class="small">{d["src"]}{"：" if lang == "zh" else ": "}<a href="{E(src.get("url", ""))}" target="_blank" rel="noopener">{E(src.get("version") or src.get("url", ""))}</a></p>')
            for sec in data[x]:
                k = sec['key']
                w = f' <span class="badge">{d["w"]} {E(sec["weight"])}</span>' if sec.get('weight') else ''
                items = ''.join(f'<li>{E(it[lang])}</li>' for it in sec.get('items', []))
                local = '' if lang == 'en' else f' · {E(bank["T"][lang][x][k])}'
                parts.append(f'<h3><span lang="en">{E(sec["official"])}</span>{local}{w}</h3><ul>{items}</ul>'
                             f'<p><a class="btn" href="notes-{NOTES[k]}.html">{d["notes"]}</a> <a class="btn" href="questions-{SLUG[k]}.html">{d["qs"]}</a></p>')
        body = f'<h1>{d["h1"]}</h1>\n<p class="lead">{d["lead"]}</p>\n' + '\n'.join(parts)
        node = {'@type': 'LearningResource', '@id': url_ + '#outline', 'name': d['h1'], 'url': url_, 'inLanguage': b.HTML_LANG[lang],
                'learningResourceType': OL_NAV[lang], 'publisher': {'@id': b.ORG_ID},
                'isBasedOn': [s['url'] for s in data.get('source', {}).values() if isinstance(s, dict) and s.get('url')]}
        alts = page(lang, 'exam-outline.html', d['title'], d['desc'], body, [(b.NAV[lang]['index'], home), (OL_NAV[lang], url_)], node)
        if lang == 'en':
            sitemap.append((alts, b.lastmod(['content/outline.json'])))
