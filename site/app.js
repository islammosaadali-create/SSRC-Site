{
  // Set this to your newsletter provider's form endpoint (e.g. Buttondown, Beehiiv, Formspree) to start collecting sign-ups.
  const NEWSLETTER_ENDPOINT = "";
  const LANG = document.documentElement.lang;
  const TEXT = {
    ar: {
      n: n => n === 1 ? "دراسة واحدة" : n === 2 ? "دراستان" : (n % 100 >= 3 && n % 100 <= 10) ? n + " دراسات" : n + " دراسة",
      email: "يُرجى إدخال بريد إلكتروني صحيح.",
      consent: "يُرجى تحديد المربع لتأكيد رغبتك في تلقّي النشرة.",
      soon: "تنطلق نشرتنا الأسبوعية قريبًا. يفتح الاشتراك هنا خلال الأسابيع القادمة.",
      ok: "تم اشتراكك. تحقّق من بريدك لتأكيد الاشتراك.",
      err: "حدث خطأ ما. يُرجى المحاولة مرة أخرى."
    },
    fr: {
      n: n => n + (n > 1 ? " études" : " étude"),
      email: "Veuillez saisir une adresse e-mail valide.",
      consent: "Veuillez cocher la case pour confirmer que vous souhaitez recevoir la lettre.",
      soon: "Notre lettre hebdomadaire arrive bientôt. Les inscriptions ouvriront ici dans les prochaines semaines.",
      ok: "C'est fait. Consultez votre boîte de réception pour confirmer votre abonnement.",
      err: "Une erreur s'est produite. Veuillez réessayer."
    },
    de: {
      n: n => n + (n === 1 ? " Studie" : " Studien"),
      email: "Bitte geben Sie eine gültige E-Mail-Adresse ein.",
      consent: "Bitte setzen Sie das Häkchen, um zu bestätigen, dass Sie den Newsletter erhalten möchten.",
      soon: "Unser wöchentlicher Newsletter startet bald. Die Anmeldung öffnet hier in den kommenden Wochen.",
      ok: "Geschafft. Bitte bestätigen Sie Ihr Abonnement über den Link in Ihrem Posteingang.",
      err: "Etwas ist schiefgelaufen. Bitte versuchen Sie es erneut."
    },
    es: {
      n: n => n + (n === 1 ? " estudio" : " estudios"),
      email: "Introduzca un correo electrónico válido.",
      consent: "Marque la casilla para confirmar que desea recibir el boletín.",
      soon: "Nuestro boletín semanal llega pronto. Las suscripciones se abrirán aquí en las próximas semanas.",
      ok: "Listo. Revise su bandeja de entrada para confirmar la suscripción.",
      err: "Algo ha fallado. Inténtelo de nuevo."
    },
    en: {
      n: n => n + (n === 1 ? " study" : " studies"),
      email: "Please enter a valid email address.",
      consent: "Please tick the box to confirm you'd like to receive the newsletter.",
      soon: "Our weekly newsletter launches soon. Sign-ups open here in the coming weeks.",
      ok: "You're in. Check your inbox to confirm your subscription.",
      err: "Something went wrong. Please try again."
    }
  };
  const T = TEXT[LANG] || TEXT.en;

  // Language menu: close it on a click outside or on Escape.
  const langs = document.querySelector(".langs");
  if (langs) {
    document.addEventListener("click", e => { if (langs.open && !langs.contains(e.target)) langs.open = false; });
    document.addEventListener("keydown", e => { if (e.key === "Escape" && langs.open) { langs.open = false; langs.querySelector("summary").focus(); } });
  }

  const feed = document.getElementById("feed");
  if (feed) {
    const cards = [...feed.querySelectorAll(".card")];
    const q = document.getElementById("q"), count = document.getElementById("count"), empty = document.getElementById("empty");
    let cat = "all";
    try { const h = location.hash.slice(1); if (["strength","nutrition","injury","ai"].includes(h)) cat = h; } catch (e) {}
    const apply = () => {
      const t = q.value.trim().toLowerCase();
      let n = 0;
      cards.forEach(c => {
        const ok = (cat === "all" || c.dataset.cat === cat) && (!t || c.dataset.q.includes(t));
        c.hidden = !ok; if (ok) n++;
      });
      document.querySelectorAll(".chip").forEach(b => b.classList.toggle("on", b.dataset.f === cat));
      count.textContent = T.n(n);
      empty.hidden = n > 0;
    };
    document.getElementById("chips").addEventListener("click", e => {
      const b = e.target.closest(".chip"); if (!b) return;
      cat = b.dataset.f; apply();
    });
    q.addEventListener("input", apply);
    apply();
  }

  const f = document.getElementById("subform");
  if (f) {
    f.addEventListener("submit", async e => {
      e.preventDefault();
      const em = document.getElementById("sub-email"), ok = document.getElementById("sub-consent"), msg = document.getElementById("sub-msg");
      if (!em.value || !em.checkValidity()) { msg.textContent = T.email; em.focus(); return; }
      if (!ok.checked) { msg.textContent = T.consent; return; }
      if (!NEWSLETTER_ENDPOINT) { msg.textContent = T.soon; return; }
      try {
        const r = await fetch(NEWSLETTER_ENDPOINT, { method: "POST", headers: { "Accept": "application/json" }, body: new FormData(f) });
        msg.textContent = r.ok ? T.ok : T.err;
        if (r.ok) f.reset();
      } catch (err) { msg.textContent = T.err; }
    });
  }
}
