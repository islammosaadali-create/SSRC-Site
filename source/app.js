{
  // Set this to your newsletter provider's form endpoint (e.g. Buttondown, Beehiiv, Formspree) to start collecting sign-ups.
  const NEWSLETTER_ENDPOINT = "";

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
      count.textContent = n + (n === 1 ? " study" : " studies");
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
      if (!em.value || !em.checkValidity()) { msg.textContent = "Please enter a valid email address."; em.focus(); return; }
      if (!ok.checked) { msg.textContent = "Please tick the box to confirm you'd like to receive the newsletter."; return; }
      if (!NEWSLETTER_ENDPOINT) { msg.textContent = "Our weekly newsletter launches soon. Sign-ups open here in the coming weeks."; return; }
      try {
        const r = await fetch(NEWSLETTER_ENDPOINT, { method: "POST", headers: { "Accept": "application/json" }, body: new FormData(f) });
        msg.textContent = r.ok ? "You're in. Check your inbox to confirm your subscription." : "Something went wrong. Please try again.";
        if (r.ok) f.reset();
      } catch (err) { msg.textContent = "Something went wrong. Please try again."; }
    });
  }
}
