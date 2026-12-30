# English text for the SSRC site: interface strings and the long-form pages.
# Every language module (pages_en, pages_ar, pages_fr, pages_de) has the same
# names, and build.py writes one copy of the site per module.

NAME = "English"          # the language's own name, shown in the language menu
CODE = "EN"

UI = {
    "html_lang": "en",
    "dir": "ltr",
    "fonts": "https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;800&family=Inter:wght@400;500;600&display=swap",
    "tagline": "Sports Science &amp; Research Center",
    "nav": [("index.html", "Home"), ("research.html", "Latest research"), ("topics.html", "Topics"), ("sport-needs.html", "Sport needs"),
            ("ai-in-sport.html", "AI in sport"), ("course.html", "Course"), ("about.html", "About")],
    "subscribe": "Subscribe",
    "lang_menu": "Language",
    "foot_about": "An AI-first, scientist-reviewed knowledge hub that brings the latest sport-science research to coaches, athletes and clinicians, in minutes and in their own language: English, Arabic, French and German.",
    "foot_explore": "Explore",
    "foot_links": [("about.html", "About &amp; mission"), ("about.html#board", "Scientific Advisory Board"),
                   ("about.html#method", "How we summarise"), ("legal.html", "Privacy &amp; disclaimer")],
    "fine": "© 2026 SSRC, Sports Science &amp; Research Center. Incorporated in Alberta, Canada. Summaries are educational and are not medical advice. Original papers belong to their publishers; we link to every source.",
    "arrow": "→",
}

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def fdate(d):
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def studies_n(n):
    return f"{n} {'study' if n == 1 else 'studies'}"


def summaries_n(n):
    return f"{n} {'summary' if n == 1 else 'summaries'}"


def evidence(level):
    return f"{level} evidence"


# Labels for the hero illustration: three findings and a caption.
HERO_LABELS = ("Hypertrophy · RCT", "Return to sport · Delphi", "AI injury models · SR",
               "Newly published studies, summarised within days",
               "Illustration: running-track lanes with research findings plotted along them")

T = {
    "home_title": "SSRC | Sports Science & Research Center",
    "home_desc": "The latest sport-science research, summarised in minutes for coaches, athletes and clinicians, with links to every original paper.",
    "h1": "The latest sport science, explained in minutes",
    "lead": "SSRC turns newly published research into short, cited summaries for coaches, athletes and clinicians. Every summary links to the original paper and tells you what it means on the training ground.",
    "btn_read": "Read the latest research", "btn_news": "Get the weekly digest",
    "f_studies": "studies summarised", "f_areas": "research areas", "f_linked": "linked to the source",
    "f_langs": "languages",
    "latest": "Latest research", "see_all": "See all {n} summaries →",
    "explore": "Explore by topic",
    "ai_h2": "AI in sport science: promising, not yet proven",
    "ai_p": "Machine learning is arriving in injury prediction, diagnosis, talent identification and concussion care. Our reading of the newest studies: impressive accuracy figures, but very little external validation so far. We track what is ready to use and what is still experimental.",
    "ai_btn": "Read the AI in sport briefing",
    "course_kick": "New · SSRC online course",
    "course_p": "An advanced online course for fitness trainers: animated, narrated lessons on anatomy and kinesiology, bilingual notes, references and assessments.",
    "course_btn": "Discover the course", "course_free": "Try lesson 1 free",
    "course_note": "",
    "how": "How every summary is made",
    "steps": [("Collected daily", "New papers from PubMed and leading sport-science journals."),
              ("Summarised with AI", "A fixed template: question, participants, findings with numbers, limits and practical takeaway."),
              ("Checked against the source", "Every number is traced back to the published abstract, with a link to the DOI."),
              ("Reviewed by scientists", "Our Scientific Advisory Board reviews high-impact summaries and signs off by name.")],
    "r_title": "Latest research | SSRC",
    "r_desc": "Recent sport-science studies summarised for practitioners, with filters by topic.",
    "r_h1": "Latest research",
    "r_lead": "{studies} recent, newest first. Each summary is written from the published abstract and links to the full paper.",
    "r_all": "All topics",
    "r_ph": "Search studies, e.g. creatine, hamstring, ACL",
    "r_aria": "Search studies",
    "r_empty": "No studies match that search yet.",
    "t_title": "Topics | SSRC", "t_desc": "Browse sport-science research by topic.",
    "t_h1": "Topics", "t_lead": "We are starting with four core areas and adding more every month.",
    "t_next": "Coming next",
    "t_soon": ["Endurance & Physiology", "Sport Psychology", "Youth & Female Athletes", "Biomechanics", "Coaching & Performance Analysis"],
    "topic_kick": "Topics", "topic_title": "{name} research | SSRC",
    "ai_title": "AI in sport science | SSRC",
    "ai_desc": "What the newest studies show about machine learning and AI in sport, and what to ask before trusting an AI tool.",
    "about_title": "About SSRC | Sports Science & Research Center",
    "about_desc": "SSRC's mission, scientific board and how we summarise research.",
    "legal_title": "Privacy & disclaimer | SSRC", "legal_desc": "SSRC privacy policy and disclaimer.",
}

STUDY_UI = {"src": "Published online", "take": "Practical takeaway", "q": "The question", "pop": "Who was studied",
            "find": "Key findings", "lim": "Limitations", "orig": "Original paper", "read": "Read the paper",
            "pm": "PubMed record", "more": "More in", "all": "See all →",
            "note": "<b>AI-assisted summary, expert review pending.</b> This summary was drafted with AI from the published abstract and checked against it by the SSRC editorial team. It is educational only and is not medical advice. Always read the original paper before changing practice."}

NEWSLETTER = """<section class="band news" id="newsletter"><div class="wrap ngrid">
<div><h2>The week in sport science, in five minutes</h2>
<p>One email each week: the studies that matter, what they found, and how to use them. Free, and no spam.</p></div>
<form class="sub" id="subform" novalidate>
<label for="sub-email">Email address</label>
<div class="row"><input id="sub-email" name="email" type="email" autocomplete="email" placeholder="you@club.com" required><button type="submit">Subscribe</button></div>
<label class="chk"><input type="checkbox" id="sub-consent" required> I agree to receive the SSRC newsletter and can unsubscribe at any time.</label>
<p class="msg" id="sub-msg" role="status"></p>
</form></div></section>"""

AI_INTRO = """<section class="pagehead dark"><div class="wrap narrow"><p class="kick">SSRC briefing · December 2026</p><h1>AI in sport science: what the latest studies really show</h1>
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
</div>"""

ABOUT = """<section class="pagehead"><div class="wrap narrow"><h1>Closing the gap between the lab and the field</h1>
<p class="lead">Thousands of sport-science papers are published every month. Most coaches never see them, and most are only available in English. SSRC exists to change that.</p></div></section>
<div class="wrap narrow body">
<h2>Our mission</h2><p>Any coach, in Cairo, Calgary, Paris or Munich, should be able to read the latest evidence in their own language, in minutes, in a form they can apply the next morning.</p>
<h2>Our vision</h2><p>To become the world's leading multilingual platform for sport-science knowledge: built with artificial intelligence and reviewed by scientists.</p>
<h2>What makes SSRC different</h2>
<ul class="find"><li><b>Speed.</b> New studies summarised within days of publication, not months.</li>
<li><b>Languages.</b> English, Arabic, French and German now, with Spanish, Portuguese and Turkish to follow.</li>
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
<li><b>Grade.</b> We label the strength of evidence: High, Moderate, Low, Preliminary, or Expert consensus.</li>
<li><b>Translate.</b> Summaries are translated into Arabic, French and German with AI assistance. The original paper's details (title, authors, journal) stay in their own language.</li></ol>
<h2>Who we are</h2><p>SSRC (Sports Science &amp; Research Center) is an independent company incorporated in Alberta, Canada.</p>
</div>"""

LEGAL = """<section class="pagehead"><div class="wrap narrow"><h1>Privacy &amp; disclaimer</h1></div></section>
<div class="wrap narrow body">
<h2>Not medical advice</h2><p>SSRC summaries are for education only. They do not replace advice from a qualified physician, physiotherapist, dietitian or coach who knows the individual athlete.</p>
<h2>Sources and copyright</h2><p>Summaries are written in our own words from publicly available abstracts and bibliographic data. We do not reproduce full texts or figures from publishers. Every summary links to the original paper through its DOI and PubMed record.</p>
<h2>Use of AI</h2><p>We use AI to draft and translate summaries. Each summary states whether it has been reviewed by an expert. If you spot an error, tell us and we will correct it publicly. Where a translation differs from the English version, the English version prevails.</p>
<h2>Privacy</h2><p>If you subscribe to the newsletter we store your email address only to send it, and you can unsubscribe at any time. We do not sell personal data. We follow Canada's PIPEDA and, for visitors in Europe, the GDPR.</p>
</div>"""
