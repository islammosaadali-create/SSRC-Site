# French text for the SSRC site: interface strings and the long-form pages.
# build.py uses these to write the French site under fr/.

NAME = "Français"
CODE = "FR"

UI = {
    "html_lang": "fr",
    "dir": "ltr",
    "fonts": "https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;800&family=Inter:wght@400;500;600&display=swap",
    "tagline": "Centre de sciences et de recherche du sport",
    "nav": [("index.html", "Accueil"), ("research.html", "Dernières recherches"), ("topics.html", "Thèmes"), ("sport-needs.html", "Besoins par sport"),
            ("ai-in-sport.html", "IA et sport"), ("course.html", "Formation"), ("about.html", "À propos")],
    "subscribe": "S'abonner",
    "lang_menu": "Langue",
    "foot_about": "Une plateforme de connaissances pensée avec l'IA et relue par des scientifiques, qui met les dernières recherches en sciences du sport à la portée des entraîneurs, des athlètes et des cliniciens, en quelques minutes et dans leur langue.",
    "foot_explore": "Explorer",
    "foot_links": [("about.html", "À propos et mission"), ("about.html#board", "Conseil scientifique consultatif"),
                   ("about.html#method", "Notre méthode de synthèse"), ("legal.html", "Confidentialité et avertissement")],
    "fine": "© 2026 SSRC, Sports Science &amp; Research Center. Société constituée en Alberta, Canada. Les synthèses sont éducatives et ne constituent pas un avis médical. Les articles originaux appartiennent à leurs éditeurs ; nous renvoyons vers chaque source.",
    "arrow": "→",
}

MONTHS = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]


def fdate(d):
    return f"{'1er' if d.day == 1 else d.day} {MONTHS[d.month - 1]} {d.year}"


def studies_n(n):
    return f"{n} étude{'s' if n > 1 else ''}"


def summaries_n(n):
    return f"{n} synthèse{'s' if n > 1 else ''}"


HERO_LABELS = ("Hypertrophie · ECR", "Retour au sport · Delphi", "IA et blessures · RS",
               "Études récentes, résumées en quelques jours",
               "Illustration : couloirs d'une piste d'athlétisme sur lesquels sont placés des résultats de recherche")

T = {
    "home_title": "SSRC | Centre de sciences et de recherche du sport",
    "home_desc": "Les dernières recherches en sciences du sport, résumées en quelques minutes pour les entraîneurs, les athlètes et les cliniciens, avec un lien vers chaque article original.",
    "h1": "Les sciences du sport les plus récentes, expliquées en quelques minutes",
    "lead": "SSRC transforme les recherches récemment publiées en synthèses courtes et sourcées pour les entraîneurs, les athlètes et les cliniciens. Chaque synthèse renvoie à l'article original et vous dit ce qu'il change sur le terrain.",
    "btn_read": "Lire les dernières recherches", "btn_news": "Recevoir la lettre hebdomadaire",
    "f_studies": "études résumées", "f_areas": "domaines de recherche", "f_linked": "reliées à la source",
    "f_langs": "langues",
    "latest": "Dernières recherches", "see_all": "Voir les {n} synthèses →",
    "explore": "Explorer par thème",
    "ai_h2": "L'IA en sciences du sport : prometteuse, pas encore prouvée",
    "ai_p": "L'apprentissage automatique arrive dans la prédiction des blessures, le diagnostic, la détection des talents et la prise en charge des commotions. Notre lecture des études les plus récentes : des chiffres de précision impressionnants, mais très peu de validation externe à ce jour. Nous suivons ce qui est prêt à l'emploi et ce qui reste expérimental.",
    "ai_btn": "Lire le dossier IA et sport",
    "course_kick": "Nouveau · Formation en ligne SSRC",
    "course_p": "Une formation en ligne avancée pour les entraîneurs de fitness : leçons animées et commentées sur l'anatomie et la kinésiologie, notes bilingues, références et évaluations.",
    "course_btn": "Découvrir la formation", "course_free": "Essayer la leçon 1 gratuitement",
    "course_note": "La page de la formation est en anglais.",
    "how": "Comment chaque synthèse est réalisée",
    "steps": [("Collectées chaque jour", "Nouveaux articles issus de PubMed et des principales revues de sciences du sport."),
              ("Résumées avec l'IA", "Un modèle fixe : question, participants, résultats chiffrés, limites et conseil pratique."),
              ("Vérifiées à la source", "Chaque chiffre est retracé jusqu'au résumé publié, avec un lien vers le DOI."),
              ("Relues par des scientifiques", "Notre conseil scientifique consultatif relit les synthèses à fort impact et les signe nominativement.")],
    "r_title": "Dernières recherches | SSRC",
    "r_desc": "Études récentes en sciences du sport résumées pour les praticiens, avec des filtres par thème.",
    "r_h1": "Dernières recherches",
    "r_lead": "{studies} récentes, les plus récentes en premier. Chaque synthèse est rédigée à partir du résumé publié et renvoie à l'article complet.",
    "r_all": "Tous les thèmes",
    "r_ph": "Rechercher une étude, ex. créatine, ischio-jambiers, LCA",
    "r_aria": "Rechercher des études",
    "r_empty": "Aucune étude ne correspond encore à cette recherche.",
    "t_title": "Thèmes | SSRC", "t_desc": "Parcourez les recherches en sciences du sport par thème.",
    "t_h1": "Thèmes", "t_lead": "Nous commençons par quatre domaines clés et en ajoutons chaque mois.",
    "t_next": "Bientôt",
    "t_soon": ["Endurance et physiologie", "Psychologie du sport", "Jeunes et sportives", "Biomécanique", "Entraînement et analyse de la performance"],
    "topic_kick": "Thèmes", "topic_title": "Recherches : {name} | SSRC",
    "ai_title": "L'IA en sciences du sport | SSRC",
    "ai_desc": "Ce que montrent les études les plus récentes sur l'apprentissage automatique et l'IA dans le sport, et les questions à poser avant de faire confiance à un outil d'IA.",
    "about_title": "À propos de SSRC | Centre de sciences et de recherche du sport",
    "about_desc": "La mission de SSRC, son conseil scientifique et sa façon de résumer la recherche.",
    "legal_title": "Confidentialité et avertissement | SSRC", "legal_desc": "Politique de confidentialité et avertissement de SSRC.",
}

STUDY_UI = {"src": "Publié en ligne le", "take": "Conseil pratique", "q": "La question", "pop": "Population étudiée",
            "find": "Principaux résultats", "lim": "Limites", "orig": "Article original", "read": "Lire l'article",
            "pm": "Notice PubMed", "more": "Plus dans", "all": "Tout voir →",
            "note": "<b>Synthèse assistée par IA, relecture d'expert en attente.</b> Cette synthèse a été rédigée avec l'IA à partir du résumé publié, vérifiée par l'équipe éditoriale de SSRC, puis traduite en français avec l'aide de l'IA. Elle est purement éducative et ne constitue pas un avis médical. Lisez toujours l'article original avant de modifier votre pratique."}

NEWSLETTER = """<section class="band news" id="newsletter"><div class="wrap ngrid">
<div><h2>La semaine en sciences du sport, en cinq minutes</h2>
<p>Un e-mail par semaine : les études qui comptent, ce qu'elles ont trouvé et comment les utiliser. Gratuit, et sans spam.</p></div>
<form class="sub" id="subform" novalidate>
<label for="sub-email">Adresse e-mail</label>
<div class="row"><input id="sub-email" name="email" type="email" autocomplete="email" placeholder="vous@club.fr" required><button type="submit">S'abonner</button></div>
<label class="chk"><input type="checkbox" id="sub-consent" required> J'accepte de recevoir la lettre de SSRC et je peux me désabonner à tout moment.</label>
<p class="msg" id="sub-msg" role="status"></p>
</form></div></section>"""

AI_INTRO = """<section class="pagehead dark"><div class="wrap narrow"><p class="kick">Dossier SSRC · décembre 2026</p><h1>L'IA en sciences du sport : ce que montrent vraiment les dernières études</h1>
<p class="lead">Cinq articles récents sur l'apprentissage automatique dans le sport ont un point commun : une précision affichée élevée, une validation en conditions réelles mince. Voici ce que cela signifie pour les praticiens.</p></div></section>
<div class="wrap narrow body">
<div class="stats"><div><b>0 sur 17</b><span>modèles de prédiction des blessures validés de façon externe sur un jeu de données indépendant</span></div><div><b>0,80</b><span>AUC médiane rapportée par ces modèles</span></div><div><b>55</b><span>études appliquant l'IA aux commotions liées au sport</span></div></div>
<h2>Où l'IA fait son apparition</h2>
<ul class="find">
<li><b>Prédiction du risque de blessure.</b> Les variables les plus courantes sont la charge d'entraînement, les tests neuromusculaires et les antécédents de blessure. La discrimination rapportée est modérée, mais 8 études sur 17 présentaient un risque de biais élevé.</li>
<li><b>Diagnostic dès la première consultation.</b> Un modèle fondé sur sept signes cliniques de routine a repéré les ruptures du LCA avec une AUC de 0,96 sur des données réservées, l'épanchement articulaire portant l'essentiel du signal.</li>
<li><b>Tests de retour au sport.</b> Des capteurs portables associés à l'apprentissage automatique ont distingué le sprint d'avant la blessure de celui du retour au sport après une lésion des ischio-jambiers.</li>
<li><b>Détection des talents.</b> Des modèles explicables ont rendu visibles, par catégorie d'âge, les critères de sélection en football des jeunes, même s'ils apprennent des choix existants des entraîneurs.</li>
<li><b>Prise en charge des commotions.</b> L'IA est testée pour la détection, le suivi des impacts et le pronostic, surtout comme aide à la décision.</li>
</ul>
<h2>Les questions à poser avant de faire confiance à un outil d'IA</h2>
<ol class="find">
<li>A-t-il été validé sur des athlètes extérieurs aux données qui ont servi à le construire ?</li>
<li>Rapporte-t-il la calibration, et pas seulement la précision ou l'AUC ?</li>
<li>Combien de blessures a-t-il vues pendant son apprentissage ?</li>
<li>Peut-il expliquer quelles variables ont guidé chaque prédiction ?</li>
</ol>
<h2>Les études derrière ce dossier</h2>
</div>"""

ABOUT = """<section class="pagehead"><div class="wrap narrow"><h1>Combler le fossé entre le laboratoire et le terrain</h1>
<p class="lead">Des milliers d'articles en sciences du sport paraissent chaque mois. La plupart des entraîneurs ne les voient jamais, et la plupart n'existent qu'en anglais. SSRC existe pour changer cela.</p></div></section>
<div class="wrap narrow body">
<h2>Notre mission</h2><p>Tout entraîneur, au Caire, à Calgary, à Paris ou à Munich, devrait pouvoir lire les preuves les plus récentes dans sa langue, en quelques minutes, sous une forme applicable dès le lendemain matin.</p>
<h2>Notre vision</h2><p>Devenir la première plateforme multilingue au monde pour les connaissances en sciences du sport : construite avec l'intelligence artificielle et relue par des scientifiques.</p>
<h2>Ce qui distingue SSRC</h2>
<ul class="find"><li><b>Rapidité.</b> Les nouvelles études sont résumées quelques jours après leur publication, pas des mois.</li>
<li><b>Langues.</b> En anglais, arabe, français et allemand dès maintenant, puis en espagnol, portugais et turc.</li>
<li><b>Pratique.</b> Chaque synthèse se termine par ce qu'elle implique pour l'entraînement, la nutrition ou la rééducation.</li>
<li><b>Transparent.</b> Chaque synthèse renvoie à l'article original et indique la solidité des preuves.</li>
<li><b>Relu par des scientifiques.</b> Des experts de chaque domaine relisent et signent les synthèses les plus importantes.</li></ul>
<h2 id="board">Conseil scientifique consultatif</h2>
<p>SSRC constitue un conseil scientifique consultatif fondateur réunissant des chercheurs et praticiens internationaux en force et préparation physique, nutrition sportive, médecine du sport et rééducation, et science des données. Ses membres relisent les synthèses à fort impact, orientent nos standards éditoriaux et apparaissent sur la plateforme sous leur propre nom.</p>
<p class="note">Les membres fondateurs du conseil seront annoncés début 2027. Les chercheurs intéressés sont invités à nous contacter.</p>
<h2 id="method">Notre méthode de synthèse</h2>
<ol class="find"><li><b>Collecter.</b> Nous suivons PubMed et des revues de référence comme Sports Medicine, BJSM, JSCR, IJSPP et MSSE.</li>
<li><b>Résumer.</b> L'IA rédige chaque synthèse selon une structure fixe : question, participants, résultats chiffrés, limites et conseil pratique.</li>
<li><b>Vérifier.</b> Chaque chiffre est contrôlé par rapport au résumé publié, et les articles rétractés sont exclus.</li>
<li><b>Relire.</b> Les synthèses à fort impact sont relues par notre conseil scientifique. Chaque synthèse est marquée « Assistée par IA » ou « Relue par un expert ».</li>
<li><b>Évaluer.</b> Nous indiquons la solidité des preuves : solides, modérées, faibles, préliminaires ou consensus d'experts.</li>
<li><b>Traduire.</b> Les synthèses sont traduites en français avec l'aide de l'IA. Les données de l'article original (titre, auteurs, revue) restent dans leur langue.</li></ol>
<h2>Qui sommes-nous</h2><p>SSRC (Sports Science &amp; Research Center) est une société indépendante constituée en Alberta, au Canada.</p>
</div>"""

LEGAL = """<section class="pagehead"><div class="wrap narrow"><h1>Confidentialité et avertissement</h1></div></section>
<div class="wrap narrow body">
<h2>Pas un avis médical</h2><p>Les synthèses de SSRC sont purement éducatives. Elles ne remplacent pas l'avis d'un médecin, kinésithérapeute, diététicien ou entraîneur qualifié qui connaît l'athlète.</p>
<h2>Sources et droits d'auteur</h2><p>Les synthèses sont rédigées avec nos propres mots à partir de résumés et de données bibliographiques accessibles au public. Nous ne reproduisons ni textes intégraux ni figures des éditeurs. Chaque synthèse renvoie à l'article original via son DOI et sa notice PubMed.</p>
<h2>Utilisation de l'IA</h2><p>Nous utilisons l'IA pour rédiger et traduire les synthèses. Chaque synthèse indique si elle a été relue par un expert. Si vous repérez une erreur, signalez-la-nous et nous la corrigerons publiquement. En cas de divergence entre la version française et la version anglaise, la version anglaise fait foi.</p>
<h2>Confidentialité</h2><p>Si vous vous abonnez à la lettre, nous conservons votre adresse e-mail uniquement pour vous l'envoyer, et vous pouvez vous désabonner à tout moment. Nous ne vendons pas de données personnelles. Nous respectons la loi canadienne LPRPDE (PIPEDA) et, pour les visiteurs en Europe, le RGPD.</p>
</div>"""
