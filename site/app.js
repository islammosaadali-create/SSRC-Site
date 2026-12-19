{
  // Set this to your newsletter provider's form endpoint (e.g. Buttondown, Beehiiv, Formspree) to start collecting sign-ups.
  const NEWSLETTER_ENDPOINT = "";
  const AR = document.documentElement.lang === "ar";
  const T = AR ? {
    n: n => n === 1 ? "دراسة واحدة" : n === 2 ? "دراستان" : (n % 100 >= 3 && n % 100 <= 10) ? n + " دراسات" : n + " دراسة",
    email: "يُرجى إدخال بريد إلكتروني صحيح.",
    consent: "يُرجى تحديد المربع لتأكيد رغبتك في تلقّي النشرة.",
    soon: "تنطلق نشرتنا الأسبوعية قريبًا. يفتح الاشتراك هنا خلال الأسابيع القادمة.",
    ok: "تم اشتراكك. تحقّق من بريدك لتأكيد الاشتراك.",
    err: "حدث خطأ ما. يُرجى المحاولة مرة أخرى."
  } : {
    n: n => n + (n === 1 ? " study" : " studies"),
    email: "Please enter a valid email address.",
    consent: "Please tick the box to confirm you'd like to receive the newsletter.",
    soon: "Our weekly newsletter launches soon. Sign-ups open here in the coming weeks.",
    ok: "You're in. Check your inbox to confirm your subscription.",
    err: "Something went wrong. Please try again."
  };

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
