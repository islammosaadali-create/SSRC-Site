# German text for the SSRC site: interface strings and the long-form pages.
# build.py uses these to write the German site under de/.

NAME = "Deutsch"
CODE = "DE"

UI = {
    "html_lang": "de",
    "dir": "ltr",
    "fonts": "https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;800&family=Inter:wght@400;500;600&display=swap",
    "tagline": "Zentrum für Sportwissenschaft und Forschung",
    "nav": [("index.html", "Start"), ("research.html", "Neueste Forschung"), ("topics.html", "Themen"), ("sport-needs.html", "Sportprofile"),
            ("ai-in-sport.html", "KI im Sport"), ("course.html", "Kurs"), ("about.html", "Über uns")],
    "subscribe": "Abonnieren",
    "lang_menu": "Sprache",
    "foot_about": "Eine KI-gestützte, von Wissenschaftlern geprüfte Wissensplattform, die Trainern, Athleten und Klinikern die neueste sportwissenschaftliche Forschung in Minuten und in ihrer eigenen Sprache bringt.",
    "foot_explore": "Entdecken",
    "foot_links": [("about.html", "Über uns und Mission"), ("about.html#board", "Wissenschaftlicher Beirat"),
                   ("about.html#method", "So fassen wir zusammen"), ("legal.html", "Datenschutz und Haftungsausschluss")],
    "fine": "© 2026 SSRC, Sports Science &amp; Research Center. Eingetragen in Alberta, Kanada. Die Zusammenfassungen dienen der Bildung und sind keine medizinische Beratung. Die Originalarbeiten gehören ihren Verlagen; wir verlinken jede Quelle.",
    "arrow": "→",
}

MONTHS = ["Jan.", "Feb.", "März", "Apr.", "Mai", "Juni", "Juli", "Aug.", "Sept.", "Okt.", "Nov.", "Dez."]


def fdate(d):
    return f"{d.day}. {MONTHS[d.month - 1]} {d.year}"


def studies_n(n):
    return f"{n} {'Studie' if n == 1 else 'Studien'}"


def summaries_n(n):
    return f"{n} {'Zusammenfassung' if n == 1 else 'Zusammenfassungen'}"


HERO_LABELS = ("Hypertrophie · RCT", "Return to Sport · Delphi", "KI-Verletzungsmodelle · SR",
               "Neue Studien, in wenigen Tagen zusammengefasst",
               "Illustration: Laufbahnen mit darauf eingetragenen Forschungsergebnissen")

T = {
    "home_title": "SSRC | Zentrum für Sportwissenschaft und Forschung",
    "home_desc": "Die neueste sportwissenschaftliche Forschung, in Minuten zusammengefasst für Trainer, Athleten und Kliniker, mit Links zu jeder Originalarbeit.",
    "h1": "Die neueste Sportwissenschaft, in Minuten erklärt",
    "lead": "SSRC macht aus frisch veröffentlichter Forschung kurze, belegte Zusammenfassungen für Trainer, Athleten und Kliniker. Jede Zusammenfassung verlinkt die Originalarbeit und sagt Ihnen, was sie auf dem Trainingsplatz bedeutet.",
    "btn_read": "Neueste Forschung lesen", "btn_news": "Wöchentlichen Überblick erhalten",
    "f_studies": "Studien zusammengefasst", "f_areas": "Forschungsbereiche", "f_linked": "mit Quelle verlinkt",
    "f_langs": "Sprachen",
    "latest": "Neueste Forschung", "see_all": "Alle {n} Zusammenfassungen →",
    "explore": "Nach Thema entdecken",
    "ai_h2": "KI in der Sportwissenschaft: vielversprechend, aber noch nicht bewiesen",
    "ai_p": "Maschinelles Lernen hält Einzug in Verletzungsvorhersage, Diagnose, Talentsichtung und die Versorgung von Gehirnerschütterungen. Unsere Lesart der neuesten Studien: beeindruckende Genauigkeitswerte, aber bisher kaum externe Validierung. Wir verfolgen, was einsatzbereit ist und was noch experimentell bleibt.",
    "ai_btn": "Zum Briefing KI im Sport",
    "course_kick": "Neu · SSRC-Onlinekurs",
    "course_p": "Ein fortgeschrittener Onlinekurs für Fitnesstrainer: animierte, vertonte Lektionen zu Anatomie und Kinesiologie, zweisprachige Notizen, Quellen und Tests.",
    "course_btn": "Zum Kurs", "course_free": "Lektion 1 kostenlos testen",
    "course_note": "Die Kursseite ist auf Englisch.",
    "how": "So entsteht jede Zusammenfassung",
    "steps": [("Täglich gesammelt", "Neue Arbeiten aus PubMed und führenden sportwissenschaftlichen Fachzeitschriften."),
              ("Mit KI zusammengefasst", "Eine feste Vorlage: Fragestellung, Teilnehmende, Ergebnisse mit Zahlen, Grenzen und Praxistipp."),
              ("Mit der Quelle abgeglichen", "Jede Zahl wird bis zum veröffentlichten Abstract zurückverfolgt, mit Link zur DOI."),
              ("Von Wissenschaftlern geprüft", "Unser Wissenschaftlicher Beirat prüft wichtige Zusammenfassungen und zeichnet sie namentlich ab.")],
    "r_title": "Neueste Forschung | SSRC",
    "r_desc": "Aktuelle sportwissenschaftliche Studien, für die Praxis zusammengefasst, mit Filtern nach Thema.",
    "r_h1": "Neueste Forschung",
    "r_lead": "{studies}, die neuesten zuerst. Jede Zusammenfassung basiert auf dem veröffentlichten Abstract und verlinkt die vollständige Arbeit.",
    "r_all": "Alle Themen",
    "r_ph": "Studien suchen, z. B. Kreatin, Hamstrings, Kreuzband",
    "r_aria": "Studien suchen",
    "r_empty": "Zu dieser Suche gibt es noch keine Studien.",
    "t_title": "Themen | SSRC", "t_desc": "Sportwissenschaftliche Forschung nach Thema durchsuchen.",
    "t_h1": "Themen", "t_lead": "Wir starten mit vier Kernbereichen und ergänzen jeden Monat weitere.",
    "t_next": "Demnächst",
    "t_soon": ["Ausdauer und Physiologie", "Sportpsychologie", "Nachwuchs- und Frauensport", "Biomechanik", "Coaching und Leistungsanalyse"],
    "topic_kick": "Themen", "topic_title": "Forschung: {name} | SSRC",
    "ai_title": "KI in der Sportwissenschaft | SSRC",
    "ai_desc": "Was die neuesten Studien über maschinelles Lernen und KI im Sport zeigen und was Sie fragen sollten, bevor Sie einem KI-Werkzeug vertrauen.",
    "about_title": "Über SSRC | Zentrum für Sportwissenschaft und Forschung",
    "about_desc": "Die Mission von SSRC, der Wissenschaftliche Beirat und wie wir Forschung zusammenfassen.",
    "legal_title": "Datenschutz und Haftungsausschluss | SSRC", "legal_desc": "Datenschutzerklärung und Haftungsausschluss von SSRC.",
}

STUDY_UI = {"src": "Online veröffentlicht am", "take": "Praxistipp", "q": "Die Fragestellung", "pop": "Wer untersucht wurde",
            "find": "Wichtigste Ergebnisse", "lim": "Grenzen", "orig": "Originalarbeit", "read": "Zur Studie",
            "pm": "PubMed-Eintrag", "more": "Mehr zu", "all": "Alle ansehen →",
            "note": "<b>KI-gestützte Zusammenfassung, Expertenprüfung ausstehend.</b> Diese Zusammenfassung wurde mit KI aus dem veröffentlichten Abstract erstellt, vom SSRC-Redaktionsteam damit abgeglichen und anschließend mit KI-Unterstützung ins Deutsche übersetzt. Sie dient nur der Bildung und ist keine medizinische Beratung. Lesen Sie immer die Originalarbeit, bevor Sie Ihre Praxis ändern."}

NEWSLETTER = """<section class="band news" id="newsletter"><div class="wrap ngrid">
<div><h2>Die Woche in der Sportwissenschaft, in fünf Minuten</h2>
<p>Eine E-Mail pro Woche: die Studien, die zählen, was sie herausgefunden haben und wie Sie sie nutzen. Kostenlos und ohne Spam.</p></div>
<form class="sub" id="subform" novalidate>
<label for="sub-email">E-Mail-Adresse</label>
<div class="row"><input id="sub-email" name="email" type="email" autocomplete="email" placeholder="sie@verein.de" required><button type="submit">Abonnieren</button></div>
<label class="chk"><input type="checkbox" id="sub-consent" required> Ich möchte den SSRC-Newsletter erhalten und kann mich jederzeit abmelden.</label>
<p class="msg" id="sub-msg" role="status"></p>
</form></div></section>"""

AI_INTRO = """<section class="pagehead dark"><div class="wrap narrow"><p class="kick">SSRC-Briefing · Dezember 2026</p><h1>KI in der Sportwissenschaft: was die neuesten Studien wirklich zeigen</h1>
<p class="lead">Fünf aktuelle Arbeiten zu maschinellem Lernen im Sport folgen einem Muster: hohe Genauigkeit in der Schlagzeile, dünne Validierung in der Praxis. Das bedeutet es für Praktiker.</p></div></section>
<div class="wrap narrow body">
<div class="stats"><div><b>0 von 17</b><span>Modellen zur Verletzungsvorhersage extern an einem unabhängigen Datensatz validiert</span></div><div><b>0,80</b><span>mediane AUC, die diese Modelle berichten</span></div><div><b>55</b><span>Studien, die KI bei sportbedingten Gehirnerschütterungen einsetzen</span></div></div>
<h2>Wo KI auftaucht</h2>
<ul class="find">
<li><b>Vorhersage des Verletzungsrisikos.</b> Die häufigsten Eingangsgrößen sind Trainingsbelastung, neuromuskuläre Tests und Verletzungsvorgeschichte. Die berichtete Trennschärfe ist moderat, doch 8 von 17 Studien hatten ein hohes Verzerrungsrisiko.</li>
<li><b>Diagnose beim Erstkontakt.</b> Ein Modell auf Basis von sieben routinemäßigen klinischen Zeichen erkannte vordere Kreuzbandrisse mit einer AUC von 0,96 auf zurückgehaltenen Daten; der Gelenkerguss trug den größten Teil des Signals.</li>
<li><b>Return-to-Sport-Tests.</b> Wearable-Sensoren mit maschinellem Lernen unterschieden Sprints vor der Verletzung von Sprints bei der Rückkehr nach einer Hamstring-Verletzung.</li>
<li><b>Talentsichtung.</b> Erklärbare Modelle machten Auswahlkriterien im Nachwuchsfußball je Altersklasse sichtbar, lernen aber aus den bisherigen Entscheidungen der Trainer.</li>
<li><b>Versorgung von Gehirnerschütterungen.</b> KI wird für Erkennung, Überwachung von Einschlägen und Prognose getestet, meist als Entscheidungshilfe.</li>
</ul>
<h2>Was Sie fragen sollten, bevor Sie einem KI-Werkzeug vertrauen</h2>
<ol class="find">
<li>Wurde es an Athleten außerhalb der Daten validiert, mit denen es gebaut wurde?</li>
<li>Berichtet es die Kalibrierung, nicht nur Genauigkeit oder AUC?</li>
<li>Aus wie vielen Verletzungsereignissen hat es gelernt?</li>
<li>Kann es erklären, welche Eingangsgrößen jede Vorhersage bestimmt haben?</li>
</ol>
<h2>Die Studien hinter diesem Briefing</h2>
</div>"""

ABOUT = """<section class="pagehead"><div class="wrap narrow"><h1>Wir schließen die Lücke zwischen Labor und Platz</h1>
<p class="lead">Jeden Monat erscheinen Tausende sportwissenschaftliche Arbeiten. Die meisten Trainer sehen sie nie, und die meisten gibt es nur auf Englisch. SSRC will das ändern.</p></div></section>
<div class="wrap narrow body">
<h2>Unsere Mission</h2><p>Jeder Trainer, ob in Kairo, Calgary, Paris oder München, sollte die neueste Evidenz in seiner eigenen Sprache lesen können, in Minuten und in einer Form, die er am nächsten Morgen anwenden kann.</p>
<h2>Unsere Vision</h2><p>Die weltweit führende mehrsprachige Plattform für sportwissenschaftliches Wissen zu werden: mit künstlicher Intelligenz gebaut und von Wissenschaftlern geprüft.</p>
<h2>Was SSRC auszeichnet</h2>
<ul class="find"><li><b>Tempo.</b> Neue Studien werden wenige Tage nach der Veröffentlichung zusammengefasst, nicht Monate später.</li>
<li><b>Sprachen.</b> Schon jetzt auf Englisch, Arabisch, Französisch und Deutsch, später auch auf Spanisch, Portugiesisch und Türkisch.</li>
<li><b>Praxisnah.</b> Jede Zusammenfassung endet damit, was sie für Training, Ernährung oder Reha bedeutet.</li>
<li><b>Transparent.</b> Jede Zusammenfassung verlinkt die Originalarbeit und zeigt die Stärke der Evidenz.</li>
<li><b>Wissenschaftlich geprüft.</b> Fachleute jedes Bereichs prüfen und zeichnen die wichtigsten Zusammenfassungen ab.</li></ul>
<h2 id="board">Wissenschaftlicher Beirat</h2>
<p>SSRC baut einen Gründungsbeirat aus internationalen Forschenden und Praktikern auf, aus den Bereichen Kraft- und Athletiktraining, Sporternährung, Sportmedizin und Rehabilitation sowie Datenwissenschaft. Die Mitglieder prüfen wichtige Zusammenfassungen, prägen unsere redaktionellen Standards und erscheinen auf der Plattform unter ihrem eigenen Namen.</p>
<p class="note">Die Gründungsmitglieder des Beirats werden Anfang 2027 bekannt gegeben. Interessierte Forschende sind eingeladen, sich bei uns zu melden.</p>
<h2 id="method">So fassen wir zusammen</h2>
<ol class="find"><li><b>Sammeln.</b> Wir verfolgen PubMed und führende Fachzeitschriften wie Sports Medicine, BJSM, JSCR, IJSPP und MSSE.</li>
<li><b>Zusammenfassen.</b> KI entwirft jede Zusammenfassung in einer festen Struktur: Fragestellung, Teilnehmende, Ergebnisse mit Zahlen, Grenzen und Praxistipp.</li>
<li><b>Prüfen.</b> Jede Zahl wird mit dem veröffentlichten Abstract abgeglichen, zurückgezogene Arbeiten werden ausgeschlossen.</li>
<li><b>Begutachten.</b> Wichtige Zusammenfassungen prüft unser Wissenschaftlicher Beirat. Jede Zusammenfassung ist als „KI-gestützt“ oder „Von Experten geprüft“ gekennzeichnet.</li>
<li><b>Bewerten.</b> Wir kennzeichnen die Stärke der Evidenz: hoch, mittel, niedrig, vorläufig oder Expertenkonsens.</li>
<li><b>Übersetzen.</b> Die Zusammenfassungen werden mit KI-Unterstützung ins Deutsche übersetzt. Die Angaben zur Originalarbeit (Titel, Autoren, Zeitschrift) bleiben in ihrer Sprache.</li></ol>
<h2>Wer wir sind</h2><p>SSRC (Sports Science &amp; Research Center) ist ein unabhängiges Unternehmen mit Sitz in Alberta, Kanada.</p>
</div>"""

LEGAL = """<section class="pagehead"><div class="wrap narrow"><h1>Datenschutz und Haftungsausschluss</h1></div></section>
<div class="wrap narrow body">
<h2>Keine medizinische Beratung</h2><p>Die Zusammenfassungen von SSRC dienen nur der Bildung. Sie ersetzen nicht den Rat eines Arztes, Physiotherapeuten, Ernährungsberaters oder qualifizierten Trainers, der den einzelnen Athleten kennt.</p>
<h2>Quellen und Urheberrecht</h2><p>Die Zusammenfassungen sind in eigenen Worten auf Basis öffentlich zugänglicher Abstracts und bibliografischer Daten verfasst. Wir geben keine Volltexte oder Abbildungen der Verlage wieder. Jede Zusammenfassung verlinkt die Originalarbeit über ihre DOI und ihren PubMed-Eintrag.</p>
<h2>Einsatz von KI</h2><p>Wir nutzen KI, um Zusammenfassungen zu entwerfen und zu übersetzen. Jede Zusammenfassung gibt an, ob sie von Experten geprüft wurde. Wenn Sie einen Fehler entdecken, teilen Sie ihn uns mit, und wir korrigieren ihn öffentlich. Weicht die deutsche Fassung von der englischen ab, gilt die englische Fassung.</p>
<h2>Datenschutz</h2><p>Wenn Sie den Newsletter abonnieren, speichern wir Ihre E-Mail-Adresse nur für den Versand, und Sie können sich jederzeit abmelden. Wir verkaufen keine personenbezogenen Daten. Wir halten uns an das kanadische PIPEDA und, für Besucher in Europa, an die DSGVO.</p>
</div>"""
