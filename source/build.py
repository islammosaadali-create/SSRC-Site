import html, json, os, sys, datetime, shutil, importlib
sys.path.insert(0, os.path.dirname(__file__))
from studies import STUDIES, CATEGORIES
from course import COURSE

OUT = sys.argv[1]
E = lambda s: html.escape(str(s), quote=True)
STUDIES.sort(key=lambda s: s["date"], reverse=True)
BY = {s["slug"]: s for s in STUDIES}

# ---------- Languages ----------
# English pages are at the site root; every other language mirrors them in its own folder.
# Each language has pages_<code>.py (interface text and long pages) and, except English,
# studies_<code>.py (the translated study summaries).
LANGS = ["en", "ar", "fr", "de"]
# Spanish has the sport needs tool only, not the whole site (see PAGES below).
ALL_LANGS = LANGS + ["es"]
PRE = {l: "" if l == "en" else f"{l}/" for l in ALL_LANGS}
P = {l: importlib.import_module(f"pages_{l}") for l in ALL_LANGS}

class Studies:
    def __init__(self, lang):
        if lang == "en":
            self.studies, self.cats, self.types, self.evidence = {}, CATEGORIES, {}, None
            return
        m = importlib.import_module(f"studies_{lang}")
        sfx = "_" + lang.upper()
        get = lambda n: getattr(m, n, None) or getattr(m, n + sfx)
        self.studies, self.cats, self.types, self.evidence = get("STUDIES"), get("CATEGORIES"), get("TYPES"), get("EVIDENCE")
        missing = [s["slug"] for s in STUDIES if s["slug"] not in self.studies]
        if missing:
            sys.exit(f"{P[lang].NAME} translation missing in studies_{lang}.py for: " + ", ".join(missing))

S = {l: Studies(l) for l in LANGS}

def fdate(d, lang="en"):
    return P[lang].fdate(datetime.date.fromisoformat(d))

def cats(lang):
    return S[lang].cats

def loc(s, lang):
    """The study with its summary text in the page language. Bibliographic fields stay as published."""
    if lang == "en":
        return s
    return {**s, **S[lang].studies[s["slug"]], "type": S[lang].types.get(s["type"], s["type"])}

def rtl(lang):
    return P[lang].UI["dir"] == "rtl"

def en_attr(lang):
    """Attributes for English text (paper titles, journals) inside a page in another language."""
    if lang == "en":
        return ""
    return ' lang="en" dir="ltr"' if rtl(lang) else ' lang="en"'

def en_text(s, lang):
    return E(s) if lang == "en" else f'<bdi lang="en">{E(s)}</bdi>'

# Pages that exist in every language, as paths relative to the language root. The language
# menu links to the matching page, or to that language's home page if there is none
# (the course pages are in English only).
ALL_PAGES = {"index.html", "research.html", "topics.html", "ai-in-sport.html", "about.html", "legal.html", "sport-needs.html"}
ALL_PAGES |= {f"topics/{k}.html" for k in CATEGORIES} | {f"studies/{s['slug']}.html" for s in STUDIES}
PAGES = {l: ALL_PAGES for l in LANGS} | {"es": {"sport-needs.html"}}

LOGO = """<svg viewBox="0 0 40 40" aria-hidden="true" class="mark"><rect width="40" height="40" rx="10" fill="currentColor"/><path d="M6 24h7l3-9 5 15 4-12 2 6h7" fill="none" stroke="var(--logo-ink)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>"""

GLOBE = """<svg viewBox="0 0 24 24" aria-hidden="true" width="16" height="16"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>"""

def fr_spaces(s):
    """French typography: a non-breaking space inside « » and before : ; ? ! so they never start a line."""
    for a, b in (("« ", "«\u00a0"), (" »", "\u00a0»"), (" :", "\u00a0:"), (" ;", "\u00a0;"), (" ?", "\u00a0?"), (" !", "\u00a0!")):
        s = s.replace(a, b)
    return s

def page(path, title, desc, body, active="", head="", *, lang="en"):
    # path is relative to the language root; non-English pages are written under <lang>/.
    L = P[lang]
    U = L.UI
    pre = PRE[lang]
    if lang == "fr":
        body, title, desc = (fr_spaces(x) for x in (body, title, desc))
    lr = "../" * path.count("/")           # this language's root, for links
    r = lr + "../" * pre.count("/")        # site root, for shared files
    shared = path in ALL_PAGES
    here = lambda h: lang == "en" or h.split("#")[0] in PAGES[lang]   # else the link opens the English page
    home = lr if here("index.html") else r
    nav = "".join(f'<a href="{lr if here(h) else r}{h}"{" aria-current=page" if h == active else ""}{"" if here(h) else " hreflang=en"}>{t}</a>' for h, t in U["nav"])
    langs = [o for o in ALL_LANGS if o in LANGS or path in PAGES[o]]
    topics = getattr(L, "TOPICS", None) or {k: v["name"] for k, v in cats(lang).items()}
    signup = f"{lr}index.html#newsletter" if here("index.html") else "#newsletter"
    opts = ""
    for o in langs:
        href = r + PRE[o] + (path if shared or o == "en" else "index.html")
        cur = ' aria-current="true"' if o == lang else ""
        opts += f'<a href="{href}" hreflang="{o}" lang="{o}"{cur}><b>{P[o].CODE}</b>{P[o].NAME}</a>'
    switch = f'<details class="langs"><summary title="{U["lang_menu"]}" aria-label="{U["lang_menu"]}: {L.NAME}">{GLOBE}<span>{L.CODE}</span></summary><div class="langlist">{opts}</div></details>'
    alts = ""
    if shared:
        alts = "".join(f'<link rel="alternate" hreflang="{o}" href="{r}{PRE[o]}{path}">\n' for o in langs)
        alts += f'<link rel="alternate" hreflang="x-default" href="{r}{path}">\n'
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
{alts}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="{U['fonts']}">
<link rel="stylesheet" href="{r}styles.css">
{head}</head>
<body>
<header class="top"><div class="wrap bar">
<a class="brand" href="{home}index.html">{LOGO}<span><b>SSRC</b><small>{U['tagline']}</small></span></a>
{switch}
<nav class="nav scroll">{nav}<a class="cta" href="{signup}">{U['subscribe']}</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="foot"><div class="wrap fgrid">
<div><a class="brand" href="{home}index.html">{LOGO}<span><b>SSRC</b><small>{U['tagline']}</small></span></a>
<p>{U['foot_about']}</p></div>
<div><h4>{U['foot_explore']}</h4>{"".join(f'<a href="{home}topics/{k}.html">{E(v)}</a>' for k, v in topics.items())}</div>
<div><h4>SSRC</h4>{"".join(f'<a href="{home}{h}">{t}</a>' for h, t in U['foot_links'])}</div>
</div><div class="wrap fine">{U['fine']}</div></footer>
<script src="{r}app.js"></script>
</body>
</html>"""

def badge(s, lang="en"):
    ev = S[lang].evidence
    label = ev[s["evidence"]] if ev else P["en"].evidence(s["evidence"])
    return f'<span class="ev ev-{s["evidence"].split()[0].lower()}">{E(label)}</span>'

def card(s, r="", lang="en"):
    c = cats(lang)[s["cat"]]["name"]
    s = loc(s, lang)
    return f"""<article class="card" data-cat="{s['cat']}" data-ev="{E(s['evidence'])}" data-q="{E((s['headline']+' '+s['title']+' '+s['journal']).lower())}">
<div class="meta"><a class="tag t-{s['cat']}" href="{r}topics/{s['cat']}.html">{E(c)}</a><span>{E(s['type'])}</span></div>
<h3><a href="{r}studies/{s['slug']}.html">{E(s['headline'])}</a></h3>
<p>{E(s['takeaway'])}</p>
<div class="meta low"><span>{en_text(s["journal"], lang)} · {fdate(s['date'], lang)}</span>{badge(s, lang)}</div>
</article>"""

def newsletter(lang="en"):
    return P[lang].NEWSLETTER

def hero_art(lang):
    """The hero illustration with its labels in the page language (Arabic has its own right-to-left version)."""
    L = P[lang]
    if hasattr(L, "HERO_ART"):
        return L.HERO_ART
    a, b, c, cap, aria = L.HERO_LABELS
    w = lambda t: round(26 + 7.4 * len(t))
    wc = w(c)
    xc = 378 if 378 + wc <= 552 else 360 - 18 - wc   # put the third label left of its dot if it would run off the edge
    yc = 70 if xc == 378 else 108
    return f"""<svg class="art" viewBox="0 0 560 420" role="img" aria-label="{E(aria)}">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".0"/><stop offset="1" stop-color="#ffffff" stop-opacity=".9"/></linearGradient></defs>
<g fill="none" stroke="#ffffff" stroke-opacity=".28" stroke-width="2">
<path d="M-20 380 C 160 380 220 120 600 110"/><path d="M-20 340 C 150 340 210 90 600 70"/><path d="M-20 300 C 140 300 200 60 600 30"/><path d="M-20 260 C 130 260 190 30 600 -10"/></g>
<path d="M-20 320 C 145 320 205 75 600 50" fill="none" stroke="url(#g)" stroke-width="5" stroke-linecap="round"/>
<g font-family="Archivo, sans-serif" font-size="13" font-weight="600">
<circle cx="120" cy="312" r="9" fill="#ff5a36"/><rect x="138" y="290" rx="8" width="{w(a)}" height="30" fill="#ffffff"/><text x="150" y="310" fill="#0d1020">{E(a)}</text>
<circle cx="245" cy="168" r="9" fill="#c8f031"/><rect x="263" y="146" rx="8" width="{w(b)}" height="30" fill="#ffffff"/><text x="275" y="166" fill="#0d1020">{E(b)}</text>
<circle cx="360" cy="92" r="9" fill="#ffffff"/><rect x="{xc}" y="{yc}" rx="8" width="{wc}" height="30" fill="#0d1020"/><text x="{xc + 12}" y="{yc + 20}" fill="#ffffff">{E(c)}</text>
<circle cx="470" cy="62" r="9" fill="#ff5a36"/>
</g>
<g font-family="Archivo, sans-serif" fill="#ffffff"><text x="22" y="404" font-size="12" opacity=".75">{E(cap)}</text></g>
</svg>"""

def topic_cards(lang, r=""):
    counts = {k: sum(1 for s in STUDIES if s["cat"] == k) for k in CATEGORIES}
    return "".join(f'<a class="topic t-{k}" href="{r}topics/{k}.html"><h3>{E(v["name"])}</h3><p>{E(v["blurb"])}</p><span>{P[lang].summaries_n(counts[k])}</span></a>' for k, v in cats(lang).items())

def build_home(lang="en"):
    T = P[lang].T
    latest = "".join(card(s, lang=lang) for s in STUDIES[:6])
    topics = topic_cards(lang)
    ai = [loc(s, lang) for s in STUDIES if s["cat"] == "ai"][:3]
    ailist = "".join(f'<li><a href="studies/{s["slug"]}.html">{E(s["headline"])}</a><span{en_attr(lang)}>{E(s["journal"])}</span></li>' for s in ai)
    r = "../" * PRE[lang].count("/")       # the course pages live at the site root
    note = f'<p class="cnote">{T["course_note"]}</p>' if T["course_note"] else ""
    steps = "".join(f"<li><b>{b}</b><span>{t}</span></li>" for b, t in T["steps"])
    body = f"""<section class="hero"><div class="wrap hgrid">
<div class="htext">
<h1>{T['h1']}</h1>
<p class="lead">{T['lead']}</p>
<div class="acts"><a class="btn" href="research.html">{T['btn_read']}</a><a class="btn ghost" href="#newsletter">{T['btn_news']}</a></div>
<ul class="facts"><li><b>{len(STUDIES)}</b> {T['f_studies']}</li><li><b>{len(CATEGORIES)}</b> {T['f_areas']}</li><li><b>{len(LANGS)}</b> {T['f_langs']}</li><li><b>100%</b> {T['f_linked']}</li></ul>
</div>
{hero_art(lang)}
</div></section>

<section class="wrap sec"><div class="head"><h2>{T['latest']}</h2><a href="research.html">{T['see_all'].format(n=len(STUDIES))}</a></div>
<div class="grid">{latest}</div></section>

<section class="band alt"><div class="wrap sec"><div class="head"><h2>{T['explore']}</h2></div>
<div class="topics">{topics}</div></div></section>

<section class="wrap sec"><div class="promo">
<div><p class="kick">{T['course_kick']}</p><h2 lang="en">{E(COURSE['title'])}</h2><p>{T['course_p']}</p>{note}</div>
<div class="acts"><a class="btn" href="{r}course.html" hreflang="en">{T['course_btn']}</a><a class="btn ghost" href="{r}learn/{COURSE['free_lesson']}">{T['course_free']}</a></div>
</div></section>

<section class="band dark"><div class="wrap sec aigrid">
<div><h2>{T['ai_h2']}</h2>
<p>{T['ai_p']}</p>
<a class="btn light" href="ai-in-sport.html">{T['ai_btn']}</a></div>
<ul class="ailist">{ailist}</ul>
</div></section>

<section class="wrap sec"><div class="head"><h2>{T['how']}</h2></div>
<ol class="steps">{steps}</ol></section>

{newsletter(lang)}
"""
    return page("index.html", T["home_title"], T["home_desc"], body, "index.html", lang=lang)

def build_research(lang="en"):
    L, T = P[lang], P[lang].T
    chips = f'<button class="chip on" data-f="all">{T["r_all"]}</button>' + "".join(f'<button class="chip" data-f="{k}">{E(v["name"])}</button>' for k, v in cats(lang).items())
    body = f"""<section class="pagehead"><div class="wrap"><h1>{T['r_h1']}</h1>
<p class="lead">{T['r_lead'].format(studies=L.studies_n(len(STUDIES)))}</p></div></section>
<section class="wrap sec">
<div class="filters"><div class="chips scroll" id="chips">{chips}</div>
<input id="q" type="search" placeholder="{T['r_ph']}" aria-label="{T['r_aria']}"></div>
<p class="count" id="count"></p>
<div class="grid" id="feed">{"".join(card(s, lang=lang) for s in STUDIES)}</div>
<p class="empty" id="empty" hidden>{T['r_empty']}</p>
</section>{newsletter(lang)}"""
    return page("research.html", T["r_title"], T["r_desc"], body, "research.html", lang=lang)

def build_study(s, lang="en"):
    c = cats(lang)[s["cat"]]
    t = P[lang].STUDY_UI
    rel = [x for x in STUDIES if x["cat"] == s["cat"] and x is not s][:3]
    s = loc(s, lang)
    findings = "".join(f"<li>{E(f)}</li>" for f in s["findings"])
    en = en_attr(lang)
    doi = f'· DOI: <bdi dir="ltr">{E(s["doi"])}</bdi>' if rtl(lang) else f'(DOI: {E(s["doi"])})'
    pmid = f'· PMID {E(s["pmid"])}' if rtl(lang) else f'(PMID {E(s["pmid"])})'
    body = f"""<article class="study">
<section class="pagehead"><div class="wrap narrow">
<div class="meta"><a class="tag t-{s['cat']}" href="../topics/{s['cat']}.html">{E(c['name'])}</a><span>{E(s['type'])}</span>{badge(s, lang)}</div>
<h1>{E(s['headline'])}</h1>
<p class="src">{en_text(s["journal"], lang)} · {t['src']} {fdate(s['date'], lang)}</p>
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
<p class="links"><a href="https://doi.org/{E(s['doi'])}" rel="noopener" target="_blank">{t['read']} {doi}</a><a href="https://pubmed.ncbi.nlm.nih.gov/{E(s['pmid'])}/" rel="noopener" target="_blank">{t['pm']} {pmid}</a></p>
</aside>
<p class="note">{t['note']}</p>
</div>
<section class="band alt"><div class="wrap sec"><div class="head"><h2>{t['more']} {E(c['name'])}</h2><a href="../topics/{s['cat']}.html">{t['all']}</a></div>
<div class="grid">{"".join(card(x, "../", lang) for x in rel)}</div></div></section>
</article>{newsletter(lang)}"""
    return page(f"studies/{s['slug']}.html", f"{s['headline']} | SSRC", s["takeaway"], body, "research.html", lang=lang)

def build_topic(k, v, lang="en"):
    T = P[lang].T
    items = [s for s in STUDIES if s["cat"] == k]
    body = f"""<section class="pagehead t-{k}-head"><div class="wrap"><p class="kick"><a href="../topics.html">{T['topic_kick']}</a></p><h1>{E(v['name'])}</h1><p class="lead">{E(v['blurb'])}</p></div></section>
<section class="wrap sec"><div class="grid">{"".join(card(s, "../", lang) for s in items)}</div></section>{newsletter(lang)}"""
    return page(f"topics/{k}.html", T["topic_title"].format(name=v["name"]), v["blurb"], body, "topics.html", lang=lang)

def build_topics(lang="en"):
    T = P[lang].T
    body = f"""<section class="pagehead"><div class="wrap"><h1>{T['t_h1']}</h1><p class="lead">{T['t_lead']}</p></div></section>
<section class="wrap sec"><div class="topics">{topic_cards(lang)}</div>
<h2 class="sub2">{T['t_next']}</h2><ul class="soon">{"".join(f"<li>{E(x)}</li>" for x in T['t_soon'])}</ul></section>"""
    return page("topics.html", T["t_title"], T["t_desc"], body, "topics.html", lang=lang)

def build_ai(lang="en"):
    T = P[lang].T
    ai = [s for s in STUDIES if s["cat"] == "ai"]
    cards = f"""<section class="wrap sec"><div class="grid">{"".join(card(s, lang=lang) for s in ai)}</div></section>{newsletter(lang)}"""
    return page("ai-in-sport.html", T["ai_title"], T["ai_desc"], P[lang].AI_INTRO + "\n" + cards, "ai-in-sport.html", lang=lang)

def build_about(lang="en"):
    T = P[lang].T
    return page("about.html", T["about_title"], T["about_desc"], P[lang].ABOUT + newsletter(lang), "about.html", lang=lang)

def build_legal(lang="en"):
    T = P[lang].T
    return page("legal.html", T["legal_title"], T["legal_desc"], P[lang].LEGAL, lang=lang)

# ---------- Sport needs tool ----------
# sport_needs.json holds the text in every language; each page gets only its own language.
with open(os.path.join(os.path.dirname(__file__), "sport_needs.json"), encoding="utf-8") as f:
    SPORT_NEEDS = json.load(f)

def in_lang(x, lang, where="sport_needs.json"):
    if isinstance(x, list):
        return [in_lang(v, lang, f"{where}[{i}]") for i, v in enumerate(x)]
    if not isinstance(x, dict):
        return x
    if "en" in x:                          # one text, written in every language
        if not x.get(lang):
            sys.exit(f"{P[lang].NAME} translation missing in {where}")
        return x[lang]
    return {k: in_lang(v, lang, f"{where}.{k}") for k, v in x.items()}

def sport_needs_data(lang):
    return {"lang": lang, **in_lang(SPORT_NEEDS, lang)}

def build_sport_needs(lang="en"):
    D = sport_needs_data(lang)
    U = D["ui"]
    r = "../" * PRE[lang].count("/")
    data = json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    body = f"""<div class="sn" id="sn">
<section class="sn-hero"><div class="wrap"><h1>{E(U['h1'])}</h1><p class="lead">{E(U['lead'])}</p>
<div class="sn-pick" role="group" aria-label="{E(U['pick'])}"></div><noscript><p>{E(U['noscript'])}</p></noscript></div></section>
<div class="sn-out"></div>
</div>
<script type="application/json" id="sn-data">{data}</script>
<script src="{r}sport-needs.js"></script>
{newsletter(lang)}"""
    return page("sport-needs.html", U["page_title"], U["page_desc"], body, "sport-needs.html",
                f'<link rel="stylesheet" href="{r}sport-needs.css">\n', lang=lang)

# ---------- Paid course ----------
LESSONS = [l for m in COURSE["modules"] for l in m["lessons"]]
NOINDEX = '<meta name="robots" content="noindex">\n'

def lhref(l):
    return l["page"] or f'{l["slug"]}.html'

def course_outline(link=False, pre=""):
    out = []
    for m in COURSE["modules"]:
        items = ""
        for l in m["lessons"]:
            t = E(l["title"])
            if link:
                t = f'<a href="{pre}{lhref(l)}">{t}</a>'
            mins = f' <span>{l["minutes"]} min</span>' if l["minutes"] else ""
            items += f"<li>{t}{mins}</li>"
        out.append(f'<div class="mod"><h3>{E(m["title"])}</h3><ol>{items}</ol></div>')
    return "".join(out)

def build_course():
    c = COURSE
    prev = c.get("open_preview", False)
    prev_note = '<p class="note"><b>Open preview:</b> every lesson is open for now. Click a lesson to start.</p>' if prev else ""
    buy = f"""<div class="buy"><p class="price">{E(c['price'])}</p><p class="pnote">{E(c['price_note'])}</p>
<form method="post" action="/api/checkout"><button class="btn" type="submit">Enrol now</button></form>
<p class="pnote"><a href="learn/{c['free_lesson']}">Try a free lesson →</a></p>
<p class="pnote">Secure payment by Stripe. Already enrolled? <a href="course-access.html">Access your course</a>.</p></div>"""
    body = f"""<section class="hero"><div class="wrap hgrid">
<div class="htext"><p class="kick">SSRC online course</p><h1>{E(c['title'])}</h1>
<p class="lead">{E(c['subtitle'])}</p>
<ul class="facts"><li><b>{len(c['modules'])}</b> modules</li><li><b>{len(LESSONS)}</b> lessons</li><li><b>100%</b> online</li></ul></div>
{buy}
</div></section>
<section class="wrap sec narrow"><h2>What you will learn</h2><ul class="find">{"".join(f"<li>{E(o)}</li>" for o in c['outcomes'])}</ul>
<div class="stats"><div><b>{E(c['level'])}</b><span>Level</span></div><div><b>{E(c['duration'])}</b><span>Format</span></div><div><b>{E(c['language'])}</b><span>Language</span></div></div></section>
<section class="band alt"><div class="wrap sec narrow"><h2>Course outline</h2>{prev_note}<div class="outline">{course_outline(prev, "learn/")}</div></div></section>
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
<script>{const m={sent:"If that email has a paid enrolment, a sign-in link is on its way. Check your inbox and spam folder. The link works for 30 minutes.",expired:"That sign-in link has expired or is not valid. Enter your email to get a new one.",unpaid:"We could not confirm that payment. If you were charged, contact SSRC and we will sort it out.",signin:"Please sign in to open the course.",cancel:"Payment was cancelled. You have not been charged.",soon:"Enrolment opens very soon. In the meantime, try the free lesson from the course page.",error:"Something went wrong on our side. Please try again in a minute."};const k=new URLSearchParams(location.search).get("m");const n=document.getElementById("acc-note");if(m[k]){n.textContent=m[k];n.hidden=false}}</script>"""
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

for lang in LANGS:
    pre = PRE[lang]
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
for lang in ALL_LANGS:
    write(PRE[lang] + "sport-needs.html", build_sport_needs(lang))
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
for f in ("styles.css", "app.js", "sport-needs.css", "sport-needs.js", "_headers"):
    shutil.copy(os.path.join(here, f), os.path.join(OUT, f))
print("pages:", len(LANGS) * (6 + len(CATEGORIES) + len(STUDIES)) + len(ALL_LANGS) + 3 + len(LESSONS))
