# Spanish text for the SSRC site. Only the sport needs tool (sport-needs.html) is in
# Spanish so far, so this file holds just the interface around it. Menu and footer links
# to pages that have no Spanish version open the English ones (see PAGES in build.py).

NAME = "Español"
CODE = "ES"

UI = {
    "html_lang": "es",
    "dir": "ltr",
    "fonts": "https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;800&family=Inter:wght@400;500;600&display=swap",
    "tagline": "Centro de ciencias e investigación del deporte",
    "nav": [("index.html", "Inicio"), ("research.html", "Últimos estudios"), ("topics.html", "Temas"), ("sport-needs.html", "Perfil por deporte"),
            ("ai-in-sport.html", "IA y deporte"), ("course.html", "Curso"), ("about.html", "Quiénes somos")],
    "subscribe": "Suscribirse",
    "lang_menu": "Idioma",
    "foot_about": "Una plataforma de conocimiento apoyada en la IA y revisada por científicos, que acerca la investigación más reciente en ciencias del deporte a entrenadores, deportistas y profesionales clínicos en pocos minutos.",
    "foot_explore": "Explorar",
    "foot_links": [("about.html", "Quiénes somos y misión"), ("about.html#board", "Consejo científico asesor"),
                   ("about.html#method", "Cómo resumimos los estudios"), ("legal.html", "Privacidad y aviso legal")],
    "fine": "© 2026 SSRC, Sports Science &amp; Research Center. Constituida en Alberta, Canadá. Los resúmenes son educativos y no constituyen consejo médico. Los artículos originales pertenecen a sus editoriales; enlazamos cada fuente.",
    "arrow": "→",
}

TOPICS = {
    "strength": "Fuerza y acondicionamiento",
    "nutrition": "Nutrición deportiva",
    "injury": "Lesiones y rehabilitación",
    "ai": "IA y tecnología",
}

NEWSLETTER = """<section class="band news" id="newsletter"><div class="wrap ngrid">
<div><h2>La semana en ciencias del deporte, en cinco minutos</h2>
<p>Un correo por semana: los estudios que importan, qué encontraron y cómo usarlos. Gratis y sin spam.</p></div>
<form class="sub" id="subform" novalidate>
<label for="sub-email">Correo electrónico</label>
<div class="row"><input id="sub-email" name="email" type="email" autocomplete="email" placeholder="usted@club.es" required><button type="submit">Suscribirse</button></div>
<label class="chk"><input type="checkbox" id="sub-consent" required> Acepto recibir el boletín de SSRC y puedo darme de baja en cualquier momento.</label>
<p class="msg" id="sub-msg" role="status"></p>
</form></div></section>"""
