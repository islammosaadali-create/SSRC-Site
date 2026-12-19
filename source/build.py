import html, json, os, sys, datetime, shutil
sys.path.insert(0, os.path.dirname(__file__))
from studies import STUDIES, CATEGORIES
from studies_ar import STUDIES_AR, CATEGORIES_AR, TYPES_AR, EVIDENCE_AR
import pages_ar as AR
from course import COURSE

OUT = sys.argv[1]
E = lambda s: html.escape(str(s), quote=True)
STUDIES.sort(key=lambda s: s["date"], reverse=True)
BY = {s["slug"]: s for s in STUDIES}

missing = [s["slug"] for s in STUDIES if s["slug"] not in STUDIES_AR]
if missing:
    sys.exit("Arabic translation missing in studies_ar.py for: " + ", ".join(missing))

def fdate(d, lang="en"):
    x = datetime.date.fromisoformat(d)
    if lang == "ar":
        return f"{x.day} {AR.MONTHS[x.month - 1]} {x.year}"
    return x.strftime("%-d %b %Y")

def cats(lang):
    return CATEGORIES_AR if lang == "ar" else CATEGORIES

def loc(s, lang):
    """The study with its summary text in the page language. Bibliographic fields stay as published."""
    if lang != "ar":
        return s
    return {**s, **STUDIES_AR[s["slug"]], "type": TYPES_AR.get(s["type"], s["type"])}

# Pages that exist in Arabic, as paths relative to the language root. The language
# switch links to the matching page, or to the Arabic home page if there is none.
AR_PAGES = {"index.html", "research.html", "topics.html", "ai-in-sport.html", "about.html", "legal.html"}
AR_PAGES |= {f"topics/{k}.html" for k in CATEGORIES} | {f"studies/{s['slug']}.html" for s in STUDIES}

EN_UI = {
    "html_lang": "en", "dir": "ltr",
    "fonts": "https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;800&family=Inter:wght@400;500;600&display=swap",
    "tagline": "Sports Science &amp; Research Center",
    "subscribe": "Subscribe", "switch_label": "العربية", "switch_title": "اقرأ هذه الصفحة بالعربية",
    "foot_about": "An AI-first, scientist-reviewed knowledge hub that brings the latest sport-science research to coaches, athletes and clinicians, in minutes and, soon, in their own language.",
    "foot_explore": "Explore",
    "foot_links": [("about.html", "About &amp; mission"), ("about.html#board", "Scientific Advisory Board"),
                   ("about.html#method", "How we summarise"), ("legal.html", "Privacy &amp; disclaimer")],
    "fine": "© 2026 SSRC, Sports Science &amp; Research Center. Incorporated in Alberta, Canada. Summaries are educational and are not medical advice. Original papers belong to their publishers; we link to every source.",
    "arrow": "→",
}

LOGO = '<img src="{r}brand/ssrc-logo-96.png" srcset="{r}brand/ssrc-logo-96.png 1x, {r}brand/ssrc-logo-192.png 2x" width="48" height="48" alt="" class="mark">'

NAV = [("index.html", "Home"), ("research.html", "Latest research"), ("topics.html", "Topics"),
       ("ai-in-sport.html", "AI in sport"), ("course.html", "Course"), ("about.html", "About")]

def page(path, title, desc, body, active="", head="", *, lang="en"):
    # path is relative to the language root; Arabic pages are written under ar/.
    U = AR.UI if lang == "ar" else EN_UI
    pre = "ar/" if lang == "ar" else ""
    lr = "../" * path.count("/")           # this language's root, for links
    r = lr + "../" * pre.count("/")        # site root, for shared files
    nav = "".join(f'<a href="{lr if lang == "en" or h in AR_PAGES else r}{h}"{" aria-current=page" if h == active else ""}{"" if lang == "en" or h in AR_PAGES else " hreflang=en"}>{t}</a>' for h, t in (AR.UI["nav"] if lang == "ar" else NAV))
    if lang == "ar":
        other, olang = r + path, "en"
    else:
        other, olang = r + "ar/" + (path if path in AR_PAGES else "index.html"), "ar"
    switch = f'<a class="lang" href="{other}" hreflang="{olang}" lang="{olang}" title="{U["switch_title"]}">{U["switch_label"]}</a>'
    return f"""<!DOCTYPE html>
<html lang="{U['html_lang']}" dir="{U['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="SSRC, the Sports Science and Research Center website: a multilingual, AI-assisted hub that turns new sport-science studies into short, cited summaries for coaches. Bold blue hero, research feed with topic filters, study pages with key findings and evidence ratings. Similar to a research digest or evidence library.">
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="https://ssrcenter.com/brand/ssrc-logo-512.png">
<link rel="icon" href="{r}brand/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="{r}brand/favicon-32.png">
<link rel="apple-touch-icon" href="{r}brand/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="{U['fonts']}">
<link rel="stylesheet" href="{r}styles.css">
{head}</head>
<body>
<header class="top"><div class="wrap bar">
<a class="brand" href="{lr}index.html">{LOGO.format(r=r)}<span><b>SSRC</b><small>{U['tagline']}</small></span></a>
{switch}
<nav class="nav scroll">{nav}<a class="cta" href="{lr}index.html#newsletter">{U['subscribe']}</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="foot"><div class="wrap fgrid">
<div><a class="brand" href="{lr}index.html">{LOGO.format(r=r)}<span><b>SSRC</b><small>{U['tagline']}</small></span></a>
<p>{U['foot_about']}</p></div>
<div><h4>{U['foot_explore']}</h4>{"".join(f'<a href="{lr}topics/{k}.html">{E(v["name"])}</a>' for k, v in cats(lang).items())}</div>
<div><h4>SSRC</h4>{"".join(f'<a href="{lr}{h}">{t}</a>' for h, t in U['foot_links'])}</div>
</div><div class="wrap fine">{U['fine']}</div></footer>
<script src="{r}app.js"></script>
</body>
</html>"""

def badge(s, lang="en"):
    label = EVIDENCE_AR[s["evidence"]] if lang == "ar" else f'{s["evidence"]} evidence'
    return f'<span class="ev ev-{s["evidence"].split()[0].lower()}">{E(label)}</span>'

def card(s, r="", lang="en"):
    c = cats(lang)[s["cat"]]["name"]
    s = loc(s, lang)
    journal = f'<bdi lang="en">{E(s["journal"])}</bdi>' if lang == "ar" else E(s["journal"])
    return f"""<article class="card" data-cat="{s['cat']}" data-ev="{E(s['evidence'])}" data-q="{E((s['headline']+' '+s['title']+' '+s['journal']).lower())}">
<div class="meta"><a class="tag t-{s['cat']}" href="{r}topics/{s['cat']}.html">{E(c)}</a><span>{E(s['type'])}</span></div>
<h3><a href="{r}studies/{s['slug']}.html">{E(s['headline'])}</a></h3>
<p>{E(s['takeaway'])}</p>
<div class="meta low"><span>{journal} · {fdate(s['date'], lang)}</span>{badge(s, lang)}</div>
</article>"""

def newsletter(lang="en"):
    if lang == "ar":
        return AR.NEWSLETTER
    return """<section class="band news" id="newsletter"><div class="wrap ngrid">
<div><h2>The week in sport science, in five minutes</h2>
<p>One email each week: the studies that matter, what they found, and how to use them. Free, and no spam.</p></div>
<form class="sub" id="subform" novalidate>
<label for="sub-email">Email address</label>
<div class="row"><input id="sub-email" name="email" type="email" autocomplete="email" placeholder="you@club.com" required><button type="submit">Subscribe</button></div>
<label class="chk"><input type="checkbox" id="sub-consent" required> I agree to receive the SSRC newsletter and can unsubscribe at any time.</label>
<p class="msg" id="sub-msg" role="status"></p>
</form></div></section>"""

HERO_ART = """<svg class="art" viewBox="0 0 560 420" role="img" aria-label="Illustration: running-track lanes with research findings plotted along them">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".0"/><stop offset="1" stop-color="#ffffff" stop-opacity=".9"/></linearGradient></defs>
<g fill="none" stroke="#ffffff" stroke-opacity=".28" stroke-width="2">
<path d="M-20 380 C 160 380 220 120 600 110"/><path d="M-20 340 C 150 340 210 90 600 70"/><path d="M-20 300 C 140 300 200 60 600 30"/><path d="M-20 260 C 130 260 190 30 600 -10"/></g>
<path d="M-20 320 C 145 320 205 75 600 50" fill="none" stroke="url(#g)" stroke-width="5" stroke-linecap="round"/>
<g font-family="Archivo, sans-serif" font-size="13" font-weight="600">
<circle cx="120" cy="312" r="9" fill="#ff5a36"/><rect x="138" y="290" rx="8" width="148" height="30" fill="#ffffff"/><text x="150" y="310" fill="#0d1020">Hypertrophy · RCT</text>
<circle cx="245" cy="168" r="9" fill="#c8f031"/><rect x="263" y="146" rx="8" width="170" height="30" fill="#ffffff"/><text x="275" y="166" fill="#0d1020">Return to sport · Delphi</text>
<circle cx="360" cy="92" r="9" fill="#ffffff"/><rect x="378" y="70" rx="8" width="160" height="30" fill="#0d1020"/><text x="390" y="90" fill="#ffffff">AI injury models · SR</text>
<circle cx="470" cy="62" r="9" fill="#ff5a36"/>
</g>
<g font-family="Archivo, sans-serif" fill="#ffffff"><text x="22" y="404" font-size="12" opacity=".75">Newly published studies, summarised within days</text></g>
</svg>"""

def topic_cards(lang, r=""):
    counts = {k: sum(1 for s in STUDIES if s["cat"] == k) for k in CATEGORIES}
    n = (lambda k: AR.summaries_n(counts[k])) if lang == "ar" else (lambda k: f"{counts[k]} summaries")
    return "".join(f'<a class="topic t-{k}" href="{r}topics/{k}.html"><h3>{E(v["name"])}</h3><p>{E(v["blurb"])}</p><span>{n(k)}</span></a>' for k, v in cats(lang).items())

def build_home(lang="en"):
    latest = "".join(card(s, lang=lang) for s in STUDIES[:6])
    topics = topic_cards(lang)
    ai = [loc(s, lang) for s in STUDIES if s["cat"] == "ai"][:3]
    ailist = "".join(f'<li><a href="studies/{s["slug"]}.html">{E(s["headline"])}</a><span{" lang=en dir=ltr" if lang == "ar" else ""}>{E(s["journal"])}</span></li>' for s in ai)
    if lang == "ar":
        body = f"""<section class="hero"><div class="wrap hgrid">
<div class="htext">
<h1>أحدث علوم الرياضة، مشروحة في دقائق</h1>
<p class="lead">يحوّل SSRC الأبحاث المنشورة حديثًا إلى ملخصات قصيرة وموثّقة للمدربين والرياضيين والأخصائيين. كل ملخص يرتبط بالورقة الأصلية ويخبرك بما تعنيه في أرض التدريب.</p>
<div class="acts"><a class="btn" href="research.html">اقرأ أحدث الأبحاث</a><a class="btn ghost" href="#newsletter">احصل على النشرة الأسبوعية</a></div>
<ul class="facts"><li><b>{len(STUDIES)}</b> دراسة ملخّصة</li><li><b>{len(CATEGORIES)}</b> مجالات بحثية</li><li><b>100%</b> مرتبطة بالمصدر</li></ul>
</div>
{AR.HERO_ART}
</div></section>

<section class="wrap sec"><div class="head"><h2>أحدث الأبحاث</h2><a href="research.html">شاهد كل الملخصات ({len(STUDIES)}) ←</a></div>
<div class="grid">{latest}</div></section>

<section class="band alt"><div class="wrap sec"><div class="head"><h2>تصفّح حسب الموضوع</h2></div>
<div class="topics">{topics}</div></div></section>

<section class="band dark"><div class="wrap sec aigrid">
<div><h2>الذكاء الاصطناعي في علوم الرياضة: واعد، لكنه لم يُثبت بعد</h2>
<p>يدخل تعلّم الآلة مجالات التنبؤ بالإصابات والتشخيص واكتشاف المواهب ورعاية الارتجاج. قراءتنا لأحدث الدراسات: أرقام دقة لافتة، لكن تحقق خارجي قليل جدًا حتى الآن. نتابع ما هو جاهز للاستخدام وما يزال تجريبيًا.</p>
<a class="btn light" href="ai-in-sport.html">اقرأ موجز الذكاء الاصطناعي في الرياضة</a></div>
<ul class="ailist">{ailist}</ul>
</div></section>

<section class="wrap sec"><div class="head"><h2>كيف يُصنع كل ملخص</h2></div>
<ol class="steps">
<li><b>يُجمع يوميًا</b><span>أوراق جديدة من PubMed وأبرز مجلات علوم الرياضة.</span></li>
<li><b>يُلخَّص بالذكاء الاصطناعي</b><span>قالب ثابت: السؤال، والمشاركون، والنتائج بالأرقام، والقيود، والخلاصة العملية.</span></li>
<li><b>يُطابَق مع المصدر</b><span>كل رقم يُتتبَّع إلى الملخص المنشور، مع رابط إلى DOI.</span></li>
<li><b>يراجعه علماء</b><span>يراجع مجلسنا العلمي الاستشاري الملخصات عالية الأثر ويوقّعها بالاسم.</span></li>
</ol></section>

{newsletter(lang)}
"""
        return page("index.html", "SSRC | مركز علوم وبحوث الرياضة", "أحدث أبحاث علوم الرياضة، ملخّصة في دقائق للمدربين والرياضيين والأخصائيين، مع روابط إلى كل ورقة أصلية.", body, "index.html", lang=lang)
    body = f"""<section class="hero"><div class="wrap hgrid">
<div class="htext">
<h1>The latest sport science, explained in minutes</h1>
<p class="lead">SSRC turns newly published research into short, cited summaries for coaches, athletes and clinicians. Every summary links to the original paper and tells you what it means on the training ground.</p>
<div class="acts"><a class="btn" href="research.html">Read the latest research</a><a class="btn ghost" href="#newsletter">Get the weekly digest</a></div>
<ul class="facts"><li><b>{len(STUDIES)}</b> studies summarised</li><li><b>{len(CATEGORIES)}</b> research areas</li><li><b>100%</b> linked to the source</li></ul>
</div>
{HERO_ART}
</div></section>

<section class="wrap sec"><div class="head"><h2>Latest research</h2><a href="research.html">See all {len(STUDIES)} summaries →</a></div>
<div class="grid">{latest}</div></section>

<section class="band alt"><div class="wrap sec"><div class="head"><h2>Explore by topic</h2></div>
<div class="topics">{topics}</div></div></section>

<section class="band dark"><div class="wrap sec aigrid">
<div><h2>AI in sport science: promising, not yet proven</h2>
<p>Machine learning is arriving in injury prediction, diagnosis, talent identification and concussion care. Our reading of the newest studies: impressive accuracy figures, but very little external validation so far. We track what is ready to use and what is still experimental.</p>
<a class="btn light" href="ai-in-sport.html">Read the AI in sport briefing</a></div>
<ul class="ailist">{ailist}</ul>
</div></section>

<section class="wrap sec"><div class="head"><h2>How every summary is made</h2></div>
<ol class="steps">
<li><b>Collected daily</b><span>New papers from PubMed and leading sport-science journals.</span></li>
<li><b>Summarised with AI</b><span>A fixed template: question, participants, findings with numbers, limits and practical takeaway.</span></li>
<li><b>Checked against the source</b><span>Every number is traced back to the published abstract, with a link to the DOI.</span></li>
<li><b>Reviewed by scientists</b><span>Our Scientific Advisory Board reviews high-impact summaries and signs off by name.</span></li>
</ol></section>

{newsletter()}
"""
    return page("index.html", "SSRC | Sports Science & Research Center", "The latest sport-science research, summarised in minutes for coaches, athletes and clinicians, with links to every original paper.", body, "index.html")

def build_research(lang="en"):
    ar = lang == "ar"
    chips = f'<button class="chip on" data-f="all">{"كل الموضوعات" if ar else "All topics"}</button>' + "".join(f'<button class="chip" data-f="{k}">{E(v["name"])}</button>' for k, v in cats(lang).items())
    if ar:
        head = f"""<section class="pagehead"><div class="wrap"><h1>أحدث الأبحاث</h1>
<p class="lead">{AR.studies_n(len(STUDIES))} حديثة، الأحدث أولًا. كل ملخص مكتوب من الملخص المنشور ويرتبط بالورقة الكاملة.</p></div></section>"""
        ph, empty = "ابحث في الدراسات، مثل: كرياتين، العضلة الخلفية، ACL", "لا توجد دراسات تطابق هذا البحث بعد."
    else:
        head = f"""<section class="pagehead"><div class="wrap"><h1>Latest research</h1>
<p class="lead">{len(STUDIES)} recent studies, newest first. Each summary is written from the published abstract and links to the full paper.</p></div></section>"""
        ph, empty = "Search studies, e.g. creatine, hamstring, ACL", "No studies match that search yet."
    body = f"""{head}
<section class="wrap sec">
<div class="filters"><div class="chips scroll" id="chips">{chips}</div>
<input id="q" type="search" placeholder="{ph}" aria-label="{"ابحث في الدراسات" if ar else "Search studies"}"></div>
<p class="count" id="count"></p>
<div class="grid" id="feed">{"".join(card(s, lang=lang) for s in STUDIES)}</div>
<p class="empty" id="empty" hidden>{empty}</p>
</section>{newsletter(lang)}"""
    if ar:
        return page("research.html", "أحدث الأبحاث | SSRC", "دراسات حديثة في علوم الرياضة ملخّصة للممارسين، مع تصفية حسب الموضوع.", body, "research.html", lang=lang)
    return page("research.html", "Latest research | SSRC", "Recent sport-science studies summarised for practitioners, with filters by topic.", body, "research.html")

STUDY_UI = {
    "en": {"src": "Published online", "take": "Practical takeaway", "q": "The question", "pop": "Who was studied",
           "find": "Key findings", "lim": "Limitations", "orig": "Original paper", "read": "Read the paper",
           "pm": "PubMed record", "more": "More in", "all": "See all →",
           "note": "<b>AI-assisted summary, expert review pending.</b> This summary was drafted with AI from the published abstract and checked against it by the SSRC editorial team. It is educational only and is not medical advice. Always read the original paper before changing practice."},
    "ar": {"src": "نُشرت إلكترونيًا في", "take": "الخلاصة العملية", "q": "السؤال", "pop": "من شملتهم الدراسة",
           "find": "أهم النتائج", "lim": "القيود", "orig": "الورقة الأصلية", "read": "اقرأ الورقة",
           "pm": "سجل PubMed", "more": "المزيد في", "all": "شاهد الكل ←",
           "note": "<b>ملخص بمساعدة الذكاء الاصطناعي، بانتظار مراجعة الخبراء.</b> صيغ هذا الملخص بمساعدة الذكاء الاصطناعي من الملخص المنشور، وراجعه فريق التحرير في SSRC مقابل الأصل، ثم تُرجم إلى العربية بمساعدة الذكاء الاصطناعي. وهو للتثقيف فقط وليس نصيحة طبية. اقرأ الورقة الأصلية دائمًا قبل تغيير ممارستك."},
}

def build_study(s, lang="en"):
    c = cats(lang)[s["cat"]]
    t = STUDY_UI[lang]
    rel = [x for x in STUDIES if x["cat"] == s["cat"] and x is not s][:3]
    s = loc(s, lang)
    findings = "".join(f"<li>{E(f)}</li>" for f in s["findings"])
    en = ' lang="en" dir="ltr"' if lang == "ar" else ""
    journal = f'<bdi lang="en">{E(s["journal"])}</bdi>' if lang == "ar" else E(s["journal"])
    body = f"""<article class="study">
<section class="pagehead"><div class="wrap narrow">
<div class="meta"><a class="tag t-{s['cat']}" href="../topics/{s['cat']}.html">{E(c['name'])}</a><span>{E(s['type'])}</span>{badge(s, lang)}</div>
<h1>{E(s['headline'])}</h1>
<p class="src">{journal} · {t['src']} {fdate(s['date'], lang)}</p>
</div></section>
<div class="wrap narrow body">
<div class="take"><h2>{t['take']}</h2><p>{E(s['takeaway'])}</p></div>
<h2>{t['q']}</h2><p>{E(s['question'])}</p>
<h2>{t['pop']}</h2><p>{E(s['population'])}</p>
<h2>{t['find']}</h2><ul class="find">{findings}</ul>
<h2>{t['lim']}</h2><p>{E(s['limits'])}</p>
<aside class="cite"><h2>{t['orig']}</h2>
<p class="ttl"{en}>{E(s['title'])}</p>
<p{en}>{E(s['authors'])}. <i>{E(s['journal'])}</i>. {E(s['cite'])}.</p>
<p class="links"><a href="https://doi.org/{E(s['doi'])}" rel="noopener" target="_blank">{t['read']} {"· DOI: " if lang == "ar" else "(DOI: "}<bdi dir="ltr">{E(s['doi'])}</bdi>{"" if lang == "ar" else ")"}</a><a href="https://pubmed.ncbi.nlm.nih.gov/{E(s['pmid'])}/" rel="noopener" target="_blank">{t['pm']} {"· PMID " if lang == "ar" else "(PMID "}{E(s['pmid'])}{"" if lang == "ar" else ")"}</a></p>
</aside>
<p class="note">{t['note']}</p>
</div>
<section class="band alt"><div class="wrap sec"><div class="head"><h2>{t['more']} {E(c['name'])}</h2><a href="../topics/{s['cat']}.html">{t['all']}</a></div>
<div class="grid">{"".join(card(x, "../", lang) for x in rel)}</div></div></section>
</article>{newsletter(lang)}"""
    return page(f"studies/{s['slug']}.html", f"{s['headline']} | SSRC", s["takeaway"], body, "research.html", lang=lang)

def build_topic(k, v, lang="en"):
    items = [s for s in STUDIES if s["cat"] == k]
    kick = "الموضوعات" if lang == "ar" else "Topics"
    body = f"""<section class="pagehead t-{k}-head"><div class="wrap"><p class="kick"><a href="../topics.html">{kick}</a></p><h1>{E(v['name'])}</h1><p class="lead">{E(v['blurb'])}</p></div></section>
<section class="wrap sec"><div class="grid">{"".join(card(s, "../", lang) for s in items)}</div></section>{newsletter(lang)}"""
    title = f"أبحاث {v['name']} | SSRC" if lang == "ar" else f"{v['name']} research | SSRC"
    return page(f"topics/{k}.html", title, v["blurb"], body, "topics.html", lang=lang)

def build_topics(lang="en"):
    if lang == "ar":
        soon = ["التحمّل وعلم وظائف الأعضاء", "علم النفس الرياضي", "الناشئون والرياضيات", "الميكانيكا الحيوية", "التدريب وتحليل الأداء"]
        h1, lead, nxt = "الموضوعات", "نبدأ بأربعة مجالات أساسية، ونضيف المزيد كل شهر.", "قريبًا"
    else:
        soon = ["Endurance & Physiology", "Sport Psychology", "Youth & Female Athletes", "Biomechanics", "Coaching & Performance Analysis"]
        h1, lead, nxt = "Topics", "We are starting with four core areas and adding more every month.", "Coming next"
    body = f"""<section class="pagehead"><div class="wrap"><h1>{h1}</h1><p class="lead">{lead}</p></div></section>
<section class="wrap sec"><div class="topics">{topic_cards(lang)}</div>
<h2 class="sub2">{nxt}</h2><ul class="soon">{"".join(f"<li>{E(x)}</li>" for x in soon)}</ul></section>"""
    if lang == "ar":
        return page("topics.html", "الموضوعات | SSRC", "تصفّح أبحاث علوم الرياضة حسب الموضوع.", body, "topics.html", lang=lang)
    return page("topics.html", "Topics | SSRC", "Browse sport-science research by topic.", body, "topics.html")

def build_ai(lang="en"):
    ai = [s for s in STUDIES if s["cat"] == "ai"]
    cards = f"""<section class="wrap sec"><div class="grid">{"".join(card(s, lang=lang) for s in ai)}</div></section>{newsletter(lang)}"""
    if lang == "ar":
        return page("ai-in-sport.html", "الذكاء الاصطناعي في علوم الرياضة | SSRC", "ماذا تُظهر أحدث الدراسات عن تعلّم الآلة والذكاء الاصطناعي في الرياضة، وما الذي تسأل عنه قبل الوثوق بأداة ذكاء اصطناعي.", AR.AI_INTRO + "\n" + cards, "ai-in-sport.html", lang=lang)
    body = f"""<section class="pagehead dark"><div class="wrap narrow"><p class="kick">SSRC briefing · December 2026</p><h1>AI in sport science: what the latest studies really show</h1>
<p class="lead">Five recent papers on machine learning in sport share one pattern: strong headline accuracy, thin real-world validation. Here is what that means for practitioners.</p></div></section>
<div class="wrap narrow body">
<div class="stats"><div><b>0 of 17</b><span>injury-prediction models externally validated on an independent dataset</span></div><div><b>0.80</b><span>median AUC reported by those models</span></div><div><b>55</b><span>studies applying AI to sport-related concussion</span></div></div>
<h2>Where AI is showing up</h2>
<ul class="find">
<li><b>Injury risk prediction.</b> The most common inputs are training load, neuromuscular tests and injury history. Reported discrimination is moderate, but 8 of 17 studies carried a high risk of bias.</li>
<li><b>Diagnosis at first presentation.</b> A model built on seven routine clinical signs flagged ACL tears with an AUC of 0.96 on held-out data, with joint effusion carrying most of the signal.</li>
<li><b>Return-to-sport testing.</b> Wearable sensors plus machine learning distinguished pre-injury from return-to-sport sprinting after hamstring injury.</li>
<li><b>Talent identification.</b> Explainable models made youth football selection criteria visible by age group, though they learn coaches' existing choices.</li>
<li><b>Concussion care.</b> AI is being tested for detection, impact monitoring and prognosis, mostly as decision support.</li>
</ul>
<h2>What to ask before you trust an AI tool</h2>
<ol class="find">
<li>Was it validated on athletes outside the data it was built on?</li>
<li>Does it report calibration, not just accuracy or AUC?</li>
<li>How many injury events did it learn from?</li>
<li>Can it explain which inputs drove each prediction?</li>
</ol>
<h2>The studies behind this briefing</h2>
</div>
<section class="wrap sec"><div class="grid">{"".join(card(s) for s in ai)}</div></section>{newsletter()}"""
    return page("ai-in-sport.html", "AI in sport science | SSRC", "What the newest studies show about machine learning and AI in sport, and what to ask before trusting an AI tool.", body, "ai-in-sport.html")

def build_about(lang="en"):
    if lang == "ar":
        return page("about.html", "من نحن | SSRC، مركز علوم وبحوث الرياضة", "رسالة SSRC ومجلسه العلمي وطريقة تلخيصه للأبحاث.", AR.ABOUT + AR.NEWSLETTER, "about.html", lang=lang)
    body = """<section class="pagehead"><div class="wrap narrow"><h1>Closing the gap between the lab and the field</h1>
<p class="lead">Thousands of sport-science papers are published every month. Most coaches never see them, and most are only available in English. SSRC exists to change that.</p></div></section>
<div class="wrap narrow body">
<h2>Our mission</h2><p>Any coach, in Cairo, Calgary or Madrid, should be able to read the latest evidence in their own language, in minutes, in a form they can apply the next morning.</p>
<h2>Our vision</h2><p>To become the world's leading multilingual platform for sport-science knowledge: built with artificial intelligence and reviewed by scientists.</p>
<h2>What makes SSRC different</h2>
<ul class="find"><li><b>Speed.</b> New studies summarised within days of publication, not months.</li>
<li><b>Languages.</b> English and Arabic now, with Spanish, Portuguese, French and Turkish to follow.</li>
<li><b>Practical.</b> Every summary ends with what it means for training, nutrition or rehab.</li>
<li><b>Transparent.</b> Every summary links to the original paper and shows the strength of the evidence.</li>
<li><b>Scientist-reviewed.</b> Experts in each field review and sign the summaries that matter most.</li></ul>
<h2 id="board">Scientific Advisory Board</h2>
<p>SSRC is forming a founding Scientific Advisory Board of international researchers and practitioners across strength and conditioning, sports nutrition, sports medicine and rehabilitation, and data science. Board members review high-impact summaries, guide our editorial standards and appear on the platform under their own names.</p>
<p class="note">Founding board members will be announced in early 2027. Researchers interested in joining the board are welcome to get in touch.</p>
<h2 id="method">How we summarise</h2>
<ol class="find"><li><b>Collect.</b> We monitor PubMed and leading journals such as Sports Medicine, BJSM, JSCR, IJSPP and MSSE.</li>
<li><b>Summarise.</b> AI drafts each summary in a fixed structure: question, participants, findings with numbers, limitations and practical takeaway.</li>
<li><b>Verify.</b> Every number is checked against the published abstract, and retracted papers are excluded.</li>
<li><b>Review.</b> High-impact summaries are reviewed by our scientific board. Each summary is labelled as either "AI-assisted" or "Expert-reviewed".</li>
<li><b>Grade.</b> We label the strength of evidence: High, Moderate, Low, Preliminary, or Expert consensus.</li></ol>
<h2>Who we are</h2><p>SSRC (Sports Science &amp; Research Center) is an independent company incorporated in Alberta, Canada.</p>
</div>""" + newsletter()
    return page("about.html", "About SSRC | Sports Science & Research Center", "SSRC's mission, scientific board and how we summarise research.", body, "about.html")

def build_legal(lang="en"):
    if lang == "ar":
        return page("legal.html", "الخصوصية وإخلاء المسؤولية | SSRC", "سياسة الخصوصية وإخلاء المسؤولية في SSRC.", AR.LEGAL, lang=lang)
    body = """<section class="pagehead"><div class="wrap narrow"><h1>Privacy &amp; disclaimer</h1></div></section>
<div class="wrap narrow body">
<h2>Not medical advice</h2><p>SSRC summaries are for education only. They do not replace advice from a qualified physician, physiotherapist, dietitian or coach who knows the individual athlete.</p>
<h2>Sources and copyright</h2><p>Summaries are written in our own words from publicly available abstracts and bibliographic data. We do not reproduce full texts or figures from publishers. Every summary links to the original paper through its DOI and PubMed record.</p>
<h2>Use of AI</h2><p>We use AI to draft and translate summaries. Each summary states whether it has been reviewed by an expert. If you spot an error, tell us and we will correct it publicly.</p>
<h2>Privacy</h2><p>If you subscribe to the newsletter we store your email address only to send it, and you can unsubscribe at any time. We do not sell personal data. We follow Canada's PIPEDA and, for visitors in Europe, the GDPR.</p>
</div>"""
    return page("legal.html", "Privacy & disclaimer | SSRC", "SSRC privacy policy and disclaimer.", body)

# ---------- Paid course ----------
LESSONS = [l for m in COURSE["modules"] for l in m["lessons"]]
NOINDEX = '<meta name="robots" content="noindex">\n'

def lhref(l):
    return l["page"] or f'{l["slug"]}.html'

def course_outline(link=False):
    out = []
    for m in COURSE["modules"]:
        items = ""
        for l in m["lessons"]:
            t = E(l["title"])
            if link:
                t = f'<a href="{lhref(l)}">{t}</a>'
            mins = f' <span>{l["minutes"]} min</span>' if l["minutes"] else ""
            items += f"<li>{t}{mins}</li>"
        out.append(f'<div class="mod"><h3>{E(m["title"])}</h3><ol>{items}</ol></div>')
    return "".join(out)

def build_course():
    c = COURSE
    buy = f"""<div class="buy"><p class="price">{E(c['price'])}</p><p class="pnote">{E(c['price_note'])}</p>
<form method="post" action="/api/checkout"><button class="btn" type="submit">Enrol now</button></form>
<p class="pnote"><a href="learn/module-1/m1-l1.html">Try lesson 1 free →</a></p>
<p class="pnote">Secure payment by Stripe. Already enrolled? <a href="course-access.html">Access your course</a>.</p></div>"""
    body = f"""<section class="hero"><div class="wrap hgrid">
<div class="htext"><p class="kick">SSRC online course</p><h1>{E(c['title'])}</h1>
<p class="lead">{E(c['subtitle'])}</p>
<ul class="facts"><li><b>{len(c['modules'])}</b> modules</li><li><b>{len(LESSONS)}</b> lessons</li><li><b>100%</b> online</li></ul></div>
{buy}
</div></section>
<section class="wrap sec narrow"><h2>What you will learn</h2><ul class="find">{"".join(f"<li>{E(o)}</li>" for o in c['outcomes'])}</ul>
<div class="stats"><div><b>{E(c['level'])}</b><span>Level</span></div><div><b>{E(c['duration'])}</b><span>Format</span></div><div><b>{E(c['language'])}</b><span>Language</span></div></div></section>
<section class="band alt"><div class="wrap sec narrow"><h2>Course outline</h2><div class="outline">{course_outline()}</div></div></section>
<section class="wrap sec narrow"><h2>How it works</h2><ol class="steps">
<li><b>Enrol</b><span>Pay once through Stripe's secure checkout.</span></li>
<li><b>Start straight away</b><span>You are taken to the course as soon as payment goes through.</span></li>
<li><b>Come back any time</b><span>On a new device, sign in with the email you paid with.</span></li></ol>
<p class="note">The course is educational and does not replace advice from a physician or qualified coach. Check with a doctor before starting a new exercise programme. Questions about payment or refunds: contact SSRC.</p></section>"""
    return page("course.html", f"{c['title']} | SSRC online course", c["subtitle"], body, "course.html")

def build_access():
    body = """<section class="pagehead"><div class="wrap narrow"><h1>Access your course</h1>
<p class="lead">Enter the email address you used to pay. We will email you a sign-in link.</p></div></section>
<div class="wrap narrow body">
<p class="note" id="acc-note" hidden></p>
<form class="sub" method="post" action="/api/login">
<label for="acc-email">Email address</label>
<div class="row"><input id="acc-email" name="email" type="email" autocomplete="email" required><button type="submit">Send sign-in link</button></div>
</form>
<p>Not enrolled yet? <a href="course.html">See the course</a>.</p>
</div>
<script>{const m={sent:"If that email has a paid enrolment, a sign-in link is on its way. Check your inbox and spam folder. The link works for 30 minutes.",expired:"That sign-in link has expired or is not valid. Enter your email to get a new one.",unpaid:"We could not confirm that payment. If you were charged, contact SSRC and we will sort it out.",signin:"Please sign in to open the course.",cancel:"Payment was cancelled. You have not been charged.",soon:"Enrolment opens very soon. In the meantime, try lesson 1 for free from the course page.",error:"Something went wrong on our side. Please try again in a minute."};const k=new URLSearchParams(location.search).get("m");const n=document.getElementById("acc-note");if(m[k]){n.textContent=m[k];n.hidden=false}}</script>"""
    return page("course-access.html", "Access your course | SSRC", "Sign in to the SSRC online course.", body, "course.html", NOINDEX)

def lesson_nav(i):
    prev = f'<a href="{lhref(LESSONS[i-1])}">← {E(LESSONS[i-1]["title"])}</a>' if i > 0 else "<span></span>"
    nxt = f'<a href="{lhref(LESSONS[i+1])}">{E(LESSONS[i+1]["title"])} →</a>' if i + 1 < len(LESSONS) else '<a href="index.html">Back to course home</a>'
    return f'<nav class="lnav">{prev}{nxt}</nav>'

def build_learn_home():
    body = f"""<section class="pagehead dark"><div class="wrap narrow"><p class="kick">Your course</p><h1>{E(COURSE['title'])}</h1>
<p class="lead">Welcome. Work through the lessons in order, at your own pace.</p></div></section>
<div class="wrap narrow body"><div class="outline">{course_outline(link=True)}</div>
<p><a href="/api/logout">Sign out</a></p></div>"""
    return page("learn/index.html", f"{COURSE['title']} | SSRC", "Course home", body, "course.html", NOINDEX)

def build_lesson(i, l):
    mod = next(m for m in COURSE["modules"] if l in m["lessons"])
    video = (f'<div class="video"><iframe src="{E(l["video"])}" title="{E(l["title"])}" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>'
             if l["video"] else '<div class="video empty"><p>Video coming soon.</p></div>')
    body = f"""<section class="pagehead"><div class="wrap narrow"><p class="kick"><a href="index.html">{E(COURSE['title'])}</a> · {E(mod['title'])}</p><h1>{E(l['title'])}</h1></div></section>
<div class="wrap narrow body">{video}
<p>Lesson notes will appear here.</p>
{lesson_nav(i)}</div>"""
    return page(f"learn/{l['slug']}.html", f"{l['title']} | {COURSE['title']}", l["title"], body, "course.html", NOINDEX)

def write(p, s):
    fp = os.path.join(OUT, p)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(s)

for lang, pre in (("en", ""), ("ar", "ar/")):
    write(pre + "index.html", build_home(lang))
    write(pre + "research.html", build_research(lang))
    write(pre + "topics.html", build_topics(lang))
    write(pre + "ai-in-sport.html", build_ai(lang))
    write(pre + "about.html", build_about(lang))
    write(pre + "legal.html", build_legal(lang))
    for k in CATEGORIES:
        write(f"{pre}topics/{k}.html", build_topic(k, cats(lang)[k], lang))
    for s in STUDIES:
        write(f"{pre}studies/{s['slug']}.html", build_study(s, lang))
# The course pages are English only (the lessons themselves are bilingual).
write("course.html", build_course())
write("course-access.html", build_access())
write("learn/index.html", build_learn_home())
shutil.copytree(os.path.join(os.path.dirname(__file__), "learn"), os.path.join(OUT, "learn"), dirs_exist_ok=True)
for i, l in enumerate(LESSONS):
    if l["page"]:
        continue
    write(f"learn/{l['slug']}.html", build_lesson(i, l))
here = os.path.dirname(__file__)
shutil.copytree(os.path.join(here, "brand"), os.path.join(OUT, "brand"), dirs_exist_ok=True)
shutil.copy(os.path.join(here, "brand", "favicon.ico"), os.path.join(OUT, "favicon.ico"))
for f in ("styles.css", "app.js", "_headers"):
    shutil.copy(os.path.join(here, f), os.path.join(OUT, f))
print("pages:", 2 * (6 + len(CATEGORIES) + len(STUDIES)) + 3 + len(LESSONS))
